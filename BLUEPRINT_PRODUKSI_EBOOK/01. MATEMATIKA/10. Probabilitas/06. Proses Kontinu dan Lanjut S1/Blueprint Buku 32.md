<h1>Proses Poisson Kompaun dan Superposisi</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> Konstruksi formal proses Poisson kompaun pada jenjang S1, ekspektasi (identitas Wald), variansi dan kovariansi, sifat inkrement bebas stasioner, distribusi marginal konvolusi, MGF/PGF, fungsi karakteristik dan keterbagian tak terhingga, kasus khusus ukuran lonjakan diskret dan kontinu, superposisi homogen/nonhomogen/kompaun, penipisan (thinning), proses Poisson bertanda, Teorema Campbell, model campuran laju dasar, aproksimasi Normal (CLT), batas ekor Chernoff, simulasi Monte Carlo, dan aplikasi non-aktuaria dasar. <strong>Pengecualian tegas:</strong> proses Poisson dasar dibahas di Buku 26; proses Markov waktu kontinu di Buku 30; teori risiko asuransi, probabilitas kebangkrutan, dan kredibilitas aktuaria tingkat lanjut dibahas pada cabang Matematika Keuangan.</p>

<details>
<summary><h2>Bab 1: Gagasan, Definisi Formal, dan Asumsi Proses Poisson Kompaun</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang gagasan, definisi formal, dan asumsi proses poisson kompaun beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Pengertian jumlah acak dari variabel acak i.i.d. pada jendela waktu [0, t]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: pengertian jumlah acak dari variabel acak i.i.d. pada jendela waktu [0, t].</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Memahami jumlah acak sebagai model akumulasi lompatan selama interval waktu, serta menurunkan distribusi, nilai harapan, dan variansnya dari proses Poisson dan besar lompatan.</p>
<h4>Poin bahasan</h4><ul><li>Hitungan kejadian N(t) berdistribusi Poisson dengan parameter λt.</li><li>Akumulasi S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ; jumlah kosong ditetapkan 0.</li><li>Transformasi Laplace dan momen S(t) melalui pengondisian pada N(t).</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett dan Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil λ&gt;0 dan t≥0. N(t) menghitung kejadian proses Poisson homogen pada [0,t], sehingga N(t)~Poisson(λt). Misalkan X₁,X₂,… variabel acak i.i.d. bernilai riil, saling bebas dan bebas dari N(t). Definisikan S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ, dengan S(t)=0 jika N(t)=0. Inilah nilai proses Poisson kompaun pada waktu t; lompatan boleh positif, nol, atau negatif bila momen yang dibahas ada.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk fungsi pembangkit momen M_X(u) yang ada, pengondisian memberi M_S(u)=E[(M_X(u))ᴺ⁽ᵗ⁾]=exp{λt(M_X(u)−1)}. Dengan E[X²]&lt;∞, E[S(t)]=λtE[X] dan Var(S(t))=λtE[X²]=λt(Var(X)+(E[X])²). Rumus varians memakai momen kedua, bukan hanya Var(X): varians bersyarat menyumbang λtVar(X), sedangkan variasi jumlah kejadian menyumbang λt(E[X])².</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2 per jam, t=1 jam, dan Xᵢ bernilai 1 atau 5 dengan peluang masing-masing 1/2. Maka E[X]=3 dan E[X²]=13. Jadi E[S(1)]=2·3=6 dan Var(S(1))=2·13=26; simpangan baku √26≈5,10. Nilai akhir terverifikasi dari rumus kompaun.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibatasi pada Matematika Keuangan. Di sini fokus pada definisi, distribusi satu waktu, dan momen.</p>
<h4>Keterkaitan</h4><p>Superposisi proses Poisson dapat membentuk hitungan kejadian gabungan; penandaan tiap kejadian dengan besar X menghasilkan akumulasi kompaun. Struktur ini menghubungkan hitungan Poisson dengan model jumlah kerugian dan proses lompatan.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan S(t) dengan N(t): hitungan tidak memuat besar lompatan. Jangan menganggap S(t) Poisson kecuali syarat khusus terpenuhi. Pastikan kebebasan Xᵢ dari N(t), penanganan jumlah kosong, serta keberadaan momen sebelum memakai rumus.</p>
  </details>

  <details>
  <summary><h3>B. Independensi antara proses hitung N(t) ~ Poisson(λt) dan barisan ukuran klaim/lonjakan Yi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: independensi antara proses hitung n(t) ~ poisson(λt) dan barisan ukuran klaim/lonjakan yi.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menjelaskan asumsi independensi antara waktu kedatangan yang diringkas oleh proses hitung dan ukuran lonjakan, serta menurunkan konsekuensinya bagi jumlah kumulatif.</p>
<h4>Poin bahasan</h4><ul><li>Untuk λ&gt;0, N(t) menghitung kedatangan pada (0,t] dan berdistribusi Poisson(λt).</li><li>Ukuran Y₁,Y₂,… saling bebas, identik berdistribusi, dan independen dari seluruh proses N.</li><li>Dengan S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, distribusi bersyaratnya ialah S(t)|N(t)=n ≍ ∑ᵢ₌₁ⁿYᵢ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>N(0)=0; N(t) bernilai bulat tak-negatif, memiliki kenaikan independen dan stasioner, serta N(t)~Poisson(λt), t≥0. Yᵢ adalah peubah acak pada ruang ukuran (misalnya ℝ), dengan hukum bersama produk F<sup>⊗n</sup> untuk setiap n dan independen dari σ(N(s):s≥0). Tetapkan S(t)=0 bila N(t)=0. Asumsikan E|Y₁|&lt;∞ saat menghitung rerata.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk n≥0, P(N(t)=n)=e<sup>−λt</sup>(λt)ⁿ/n!, dan hukum S(t)|N(t)=n adalah F<sup>*n</sup> (konvolusi n kali; F<sup>*0</sup>=δ₀). Maka E[e<sup>iuS(t)</sup>]=exp{λt(φ<sub>Y</sub>(u)−1)}, dengan φ<sub>Y</sub>(u)=E[e<sup>iuY₁</sup>]. Jika E|Y₁| terbatas, E[S(t)]=λtE[Y₁].</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2 per jam, t=1,5 jam, dan Yᵢ=1 atau 2 dengan peluang masing-masing 1/2, independen dari N. Maka E[Yᵢ]=1,5 dan E[S(t)]=2×1,5×1,5=4,5. Karena semua ukuran positif, P(S(t)=0)=P(N(t)=0)=e<sup>−3</sup>≈0,0498.</p>
<h4>Batas Cakupan</h4><p>Hukum Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penetapan premi, cadangan, dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Independensi memungkinkan pengondisian pada N(t) dan menjadi dasar transformasi proses kompaun. Penandaan serta superposisi menggabungkan arus Poisson; keduanya memerlukan pemeriksaan asumsi laju dan independensi.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa N dan Y independen hanya karena N(t) Poisson. Yang diasumsikan ialah seluruh barisan ukuran independen dari proses hitung. Jangan pula menyamakan S(t) dengan N(t): nilainya baru sama jika setiap Yᵢ=1.</p>
  </details>

  <details>
  <summary><h3>C. Konvensi jumlah kosong S(t) = 0 ketika N(t) = 0 dan sifat lintasan sampel càdlàg</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: konvensi jumlah kosong s(t) = 0 ketika n(t) = 0 dan sifat lintasan sampel càdlàg.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menetapkan konvensi jumlah kosong dan menjelaskan mengapa proses Poisson kompaun memiliki lintasan càdlàg, termasuk perilaku pada waktu kedatangan.</p>
<h4>Poin bahasan</h4><ul><li>Jumlah hingga: nilai proses saat tidak ada kedatangan.</li><li>Asumsi independensi waktu kedatangan dan besar lompatan.</li><li>Kontinuitas kanan, limit kiri, serta lompatan pada waktu kedatangan.</li><li>Sumber: Ross (2019, §5.4.2); Resnick (2005, Bab 4); Grimmett–Stirzaker (2020, Bab 5–6); Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk t≥0, ambil N(0)=0 sebagai proses Poisson berintensitas λ&gt;0, dan (Xᵢ)ᵢ≥1 peubah acak i.i.d. bernilai riil, independen dari N. Definisikan S(t)=∑ᵢ₌₁^{N(t)}Xᵢ; secara konvensi, ∑ᵢ₌₁⁰Xᵢ=0, sehingga S(t)=0 bila N(t)=0. Tidak disyaratkan Xᵢ positif atau bermomen hingga.</p>
<h4>Rumus &amp; prosedur</h4><p>Hampir pasti, N memiliki berhingga banyak kedatangan pada setiap interval terbatas dan tidak ada kedatangan berimpit. Maka S konstan di antara kedatangan, kontinu kanan, serta memiliki limit kiri: S(t−)=∑ᵢ₌₁^{N(t−)}Xᵢ. Jika Tₖ waktu kedatangan ke-k, S(Tₖ)−S(Tₖ−)=Xₖ. Jadi S càdlàg pada [0,∞), dengan S(0)=0.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2 per jam dan Xᵢ∈{1,3} dengan peluang masing-masing 1/2. Dalam satu jam, E[S(1)]=E[N(1)]E[X₁]=2·2=4. Karena semua tanda positif, S(1)=0 tepat bila N(1)=0; jadi P(S(1)=0)=e⁻²≈0,1353. Konvensi jumlah kosong menghasilkan nilai nol, bukan jumlah tak terdefinisi.</p>
<h4>Batas Cakupan</h4><p>Teori Poisson dasar dirujuk ke Buku 26; proses Markov waktu kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas di Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Konvensi ini melengkapi distribusi S(t) dan memungkinkan superposisi proses kompaun dianalisis melalui penjumlahan lompatan serta penggabungan laju kedatangan.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap jumlah kosong tak terdefinisi, menyamakan S(t)=0 dengan N(t)=0 bila tanda lompatan dapat berbeda, atau menyebut lintasan kontinu: lompatan umumnya terjadi di Tₖ.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan proses Poisson biasa (Buku 26) versus proses Poisson kompaun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: perbedaan proses poisson biasa (buku 26) versus proses poisson kompaun.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Membedakan proses Poisson biasa dari proses Poisson kompaun melalui struktur lompatan, distribusi, dan momen; memahami superposisi proses independen tanpa menyamakan jumlah kejadian dengan total besar lompatan.</p>
<h4>Poin bahasan</h4><ul><li>Proses biasa menghitung kejadian: N(t) berdistribusi Poisson dengan parameter λt.</li><li>Proses kompaun menjumlahkan besar lompatan acak: X(t)=∑<sub>i=1</sub><sup>N(t)</sup>Y<sub>i</sub>.</li><li>Jika E[Y]=μ dan E[Y²]&lt;∞, E[X(t)]=λtμ dan Var[X(t)]=λtE[Y²], bukan λt Var(Y).</li><li>Superposisi proses independen berintensitas λ<sub>j</sub> adalah Poisson berintensitas ∑λ<sub>j</sub>; sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk t≥0, N(0)=0 ialah proses Poisson homogen berintensitas λ&gt;0, dengan inkremen independen dan N(t)−N(s)∼Pois(λ(t−s)), 0≤s&lt;t. Variabel Y<sub>i</sub> iid, bernilai di ruang terukur, independen dari N; X(0)=0 dan X(t)=∑<sub>i=1</sub><sup>N(t)</sup>Y<sub>i</sub> (jumlah kosong nol). Lompatan boleh positif atau bertanda.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk u real saat fungsi karakteristik ada, E[e<sup>iuX(t)</sup>]=exp{λt(φ<sub>Y</sub>(u)−1)}. Mengondisikan pada N(t)=n menghasilkan φ<sub>Y</sub>(u)<sup>n</sup>; penjumlahan terhadap peluang Poisson memberi rumus itu. Pada superposisi, jumlah hitungan independen Pois(λ<sub>j</sub>t) berdistribusi Pois(t∑λ<sub>j</sub>); sumber kejadian berlabel j dengan peluang λ<sub>j</sub>/∑λ<sub>k</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2 per jam dan Y<sub>i</sub>=3 pasti. Dalam satu jam, N∼Pois(2), X=3N. Maka P(X=0)=P(N=0)=e<sup>−2</sup>≈0,1353, E[X]=6, dan Var(X)=18. Bandingkan dengan hitungan biasa: E[N]=Var(N)=2.</p>
<h4>Batas Cakupan</h4><p>Distribusi dan sifat Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibatasi pada Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Superposisi menghubungkan proses bertanda, penipisan, dan teorema Campbell; pilihan mark menentukan distribusi agregat, sedangkan intensitas menentukan frekuensi kejadian.</p>
<h4>Kesalahan umum</h4><p>Menganggap X(t)=N(t), memakai Var(Y) sebagai pengganti E[Y²], atau menyimpulkan P(X=0)=P(N=0) tanpa memeriksa kemungkinan mark nol. Rumus superposisi mensyaratkan proses sumber independen.</p>
  </details>

  <details>
  <summary><h3>E. Contoh klasik pemodelan: total kedatangan paket, hujan kumulatif, dan lonjakan beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: contoh klasik pemodelan: total kedatangan paket, hujan kumulatif, dan lonjakan beban.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Memodelkan akumulasi besaran dari kejadian acak, menurunkan momen totalnya, dan membedakan model ini dari proses Poisson biasa.</p>
<h4>Poin bahasan</h4><ul><li>Paket: jumlah kedatangan dikalikan ukuran paket acak.</li><li>Hujan: intensitas kejadian dan kedalaman tiap kejadian menentukan akumulasi.</li><li>Lonjakan beban: tiap kejadian menambah beban; superposisi menggabungkan sumber independen.</li><li>Jika laju sumber ke-i ialah λᵢ, superposisinya berlaju Σᵢλᵢ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk t≥0, N(t) ialah proses Poisson berlaju λ&gt;0. Besaran kejadian X₁,X₂,… bernilai di [0,∞), saling bebas dan identik distribusinya, serta bebas dari N. Proses kompaun S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ; jumlah kosong bernilai 0. Asumsi ini mewakili kejadian homogen dan tanda independen.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan E[X]=μ dan E[X²]=m₂ terbatas, pengondisian pada N(t) memberi E[S(t)]=λtμ dan Var(S(t))=λt m₂=λt(Var(X)+μ²). Transformasi Laplace-nya E[e⁻ˢˢ⁽ᵗ⁾]=exp{λt(E[e⁻ˢˣ]−1)}, s≥0. Untuk sumber independen, laju total adalah jumlah laju; tanda campuran mengikuti bobot λᵢ/Σλᵢ.</p>
<h4>Contoh &amp; latihan</h4><p>Hujan dimodelkan dengan λ=3 kejadian/jam; kedalaman tiap kejadian X bernilai 1 atau 3 mm, masing-masing berpeluang 1/2. Maka μ=2, m₂=5. Dalam satu jam, E[S]=3·2=6 mm dan Var(S)=3·5=15 mm². Jadi jawaban numerik: akumulasi harapan 6 mm, varians 15 mm².</p>
<h4>Batas Cakupan</h4><p>Proses Poisson dasar dirujuk ke Buku 26; Markov kontinu ke Buku 30. Penetapan premi, klaim agregat, dan teori risiko asuransi lanjut berada di Matematika Keuangan, bukan subbab ini.</p>
<h4>Keterkaitan</h4><p>Model ini menghubungkan proses Poisson bertanda, superposisi, dan akumulasi. Pilihan distribusi X menyesuaikan satuan serta mekanisme paket, hujan, atau lonjakan beban.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan Var(S(t)) dengan λt Var(X): suku μ² juga berkontribusi. Jangan menganggap total tetap Poisson kecuali tanda satuan yang sesuai; satuan laju, waktu, dan besaran harus konsisten.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Harapan (Ekspektasi) Jumlah Total dan Identitas Wald</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang harapan (ekspektasi) jumlah total dan identitas wald beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Penurunan E[X(t)] menggunakan hukum ekspektasi total bersyarat pada N(t)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: penurunan e[x(t)] menggunakan hukum ekspektasi total bersyarat pada n(t).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Menurunkan harapan proses Poisson kompaun melalui pengondisian pada banyaknya kejadian, serta menjelaskan peran laju, waktu, dan rerata lompatan dalam hasilnya.</p>
<h4>Poin bahasan</h4><ul><li>Distribusi bersyarat jumlah total jika N(t)=n.</li><li>Hukum ekspektasi total: E[X(t)]=E[E[X(t)|N(t)]].</li><li>Identitas E[X(t)]=λtμ dan syarat integrabilitasnya.</li><li>Superposisi proses Poisson independen dan penjumlahan kontribusi harapan.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) proses Poisson homogen berlaju λ&gt;0, t≥0. Lompatan Y₁,Y₂,… saling bebas dan identik, independen dari N, dengan E|Y₁|&lt;∞ dan μ=E[Y₁]. Definisikan X(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ; jumlah kosong bernilai 0. Lompatan boleh bernilai negatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk n≥0, E[X(t)|N(t)=n]=nμ, sebab X(t) bersyarat merupakan jumlah n lompatan. Maka E[X(t)]=E[N(t)μ]=μE[N(t)]=λtμ. Secara ekuivalen, jumlahkan atas n dengan P(N(t)=n)=e⁻λᵗ(λt)ⁿ/n!. Untuk proses independen Xⱼ berlaju λⱼ dan rerata lompatan μⱼ, linearitas memberi E[ΣⱼXⱼ(t)]=tΣⱼλⱼμⱼ; bila lompatan positif dan proses digabung, lajunya Σⱼλⱼ.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=3 kejadian per jam dan lompatan rata-rata μ=2 unit. Pada t=4 jam, E[N(4)]=12 dan E[X(4)]=3×4×2=24 unit. Verifikasi melalui pengondisian: E[X(4)|N(4)=n]=2n, sehingga E[2N(4)]=24. Latihan: jika μ=−1,5 dengan λ dan t sama, hasilnya −18 unit.</p>
<h4>Batas Cakupan</h4><p>Dasar distribusi dan sifat proses Poisson dirujuk ke Buku 26; Markov waktu kontinu ke Buku 30. Pembahasan ini tidak mencakup penilaian aktuaria atau model risiko asuransi lanjut; rujuk Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini merupakan bentuk sederhana identitas Wald untuk jumlah acak, menjadi dasar menghitung laju rata-rata akumulasi, dan melengkapi superposisi proses melalui penjumlahan ekspektasi.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap E[X(t)]=λtμ sebagai distribusi X(t), atau menyamakan μ dengan λ. Independensi lompatan dari N diperlukan untuk rerata bersyarat nμ; tanpa E|Y₁|&lt;∞, ekspektasi dapat tidak terdefinisi. Superposisi independen tidak menuntut laju sama.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk tertutup E[X(t)] = λt · E[Y] dan syarat keberadaan momen pertama E[|Y|] < ∞</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: bentuk tertutup e[x(t)] = λt · e[y] dan syarat keberadaan momen pertama e[|y|] < ∞.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan nilai harapan proses Poisson kompaun dan menjelaskan syarat momen yang menjamin rumusnya berlaku, termasuk ketika besar lompatan dapat bernilai negatif.</p>
<h4>Poin bahasan</h4><ul><li>Jumlah lompatan hingga waktu t: N(t) berdistribusi Poisson dengan parameter λt.</li><li>Dengan tanda Yᵢ yang iid dan independen dari N, X(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ.</li><li>Jika E[|Y|]&lt;∞, maka E[X(t)]=λt E[Y]; tidak perlu Y≥0.</li><li>Superposisi proses Poisson independen berlaju λⱼ menghasilkan laju total ∑ⱼλⱼ.</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil t≥0, λ≥0, dan {N(t)} proses Poisson homogen berintensitas λ. Tanda {Yᵢ} iid, bernilai real, saling independen serta independen dari N; tetapkan X(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, dengan jumlah kosong nol. Asumsikan E[|Y₁|]&lt;∞, sehingga E[Y₁] terdefinisi hingga.</p>
<h4>Rumus &amp; prosedur</h4><p>Kondisikan pada N(t)=n. Independensi memberi E[X(t)|N(t)=n]=nE[Y]. Maka, menurut hukum ekspektasi total, E[X(t)]=E[N(t)]E[Y]=λt·E[Y]. Integrabilitas terjamin karena E[∑ᵢ₌₁ᴺ⁽ᵗ⁾|Yᵢ|]=λtE[|Y|]&lt;∞. Jika E[|Y|]=∞, rumus berhingga ini tidak dijamin.</p>
<h4>Contoh &amp; latihan</h4><p>Kedatangan berintensitas λ=2,5 per jam membawa tanda iid dengan peluang 1/4 bernilai −2 dan peluang 3/4 bernilai 6. E[Y]=(1/4)(−2)+(3/4)(6)=4; untuk t=1 jam, E[X(1)]=2,5×4=10. Jawaban: 10 satuan bersih per jam pengamatan.</p>
<h4>Batas Cakupan</h4><p>Dasar distribusi Poisson dirujuk ke Buku 26; proses Markov kontinu ke Buku 30. Penetapan premi, cadangan, dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Rumus ini adalah kasus diskret dari teorema Campbell untuk proses bertanda dan mendasari identitas Wald. Superposisi dapat membentuk proses kedatangan gabungan; jika jenis kedatangan memberi distribusi tanda berbeda, rata-rata tanda gabungan harus dihitung menurut proporsi lajunya.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan E[X(t)] dengan λt tanpa faktor E[Y]. Mengganti E[Y] oleh E[|Y|] keliru, demikian pula mengabaikan kemungkinan tanda negatif. Independensi tanda dari N dan E[|Y|]&lt;∞ adalah syarat penting; keberadaan E[Y] saja tanpa integrabilitas absolut tidak cukup untuk argumen ini.</p>
  </details>

  <details>
  <summary><h3>C. Peran linieritas laju λ terhadap skala pertumbuhan rata-rata kumulatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: peran linieritas laju λ terhadap skala pertumbuhan rata-rata kumulatif.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan hubungan antara laju Poisson dan harapan jumlah kumulatif pada proses Poisson kompaun, serta menjelaskan dampak superposisi terhadap skala rata-rata.</p>
<h4>Poin bahasan</h4><ul><li>Identitas Wald: harapan total bersyarat pada banyak kejadian.</li><li>Linearitas laju: superposisi proses Poisson independen.</li><li>Perbedaan rata-rata kumulatif dan laju pertumbuhan rata-rata.</li><li>Sumber: Ross (2019, Bab 5.4.2); Resnick (2005, Bab 4); Grimmett dan Stirzaker (2020, Bab 5–6); Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) proses Poisson homogen berlaju λ&gt;0, t≥0, dan X₁,X₂,… peubah acak i.i.d. tak negatif, independen dari N, dengan E[X₁]=μ&lt;∞. Proses kompaun S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ, dengan jumlah kosong nol, menyatakan total akumulasi hingga t.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan mengondisikan pada N(t)=n, E[S(t)|N(t)=n]=nμ. Maka E[S(t)]=μE[N(t)]=λtμ. Jadi laju pertumbuhan rata-rata adalah E[S(t)]/t=λμ untuk t&gt;0. Untuk m proses independen dengan laju λⱼ dan nilai harapan tanda μⱼ, superposisinya memberi E[S(t)]=t∑ⱼλⱼμⱼ; jika μⱼ=μ, laju totalnya μ∑ⱼλⱼ.</p>
<h4>Contoh &amp; latihan</h4><p>Kedatangan terjadi dengan λ=3 per jam; setiap kedatangan membawa muatan rata-rata μ=2 kg. Dalam 4 jam, E[N(4)]=12 dan E[S(4)]=12×2=24 kg; laju rata-rata kumulatifnya 24/4=6 kg per jam. Jika ditambah aliran independen berlaju 1 per jam dengan muatan rata-rata sama, total harapan menjadi 4×(3+1)×2=32 kg.</p>
<h4>Batas Cakupan</h4><p>Distribusi dan sifat dasar Poisson dirujuk ke Buku 26; Markov kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan identitas Wald pada jumlah acak dan melengkapi superposisi: laju kejadian dijumlahkan, lalu dikalikan rata-rata tanda untuk memperoleh laju nilai total.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan λ dengan laju nilai total: yang terakhir ialah λμ. Rumus memerlukan μ berhingga dan tanda independen serta identik; superposisi memakai penjumlahan laju hanya untuk proses Poisson independen.</p>
  </details>

  <details>
  <summary><h3>D. Contoh terhitung untuk ukuran lonjakan Bernoulli, eksponensial, dan seragam</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: contoh terhitung untuk ukuran lonjakan bernoulli, eksponensial, dan seragam.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menghitung harapan dan varians jumlah lonjakan pada proses Poisson kompaun untuk tiga hukum ukuran lonjakan, serta mengaitkannya dengan superposisi dan identitas Wald.</p>
<h4>Poin bahasan</h4><ul><li>Jika N(t)~Pois(λt) dan lonjakan iid Xᵢ independen dari N, S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ.</li><li>E[S(t)]=λtE[X]; bila E[X²]&lt;∞, Var S(t)=λtE[X²].</li><li>Untuk Bernoulli(p), eksponensial(θ) berparameter laju θ, dan seragam(a,b), hitung momen pertama-kedua.</li><li>Superposisi proses Poisson independen berlaju λⱼ tetap Poisson berlaju Σλⱼ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil λ&gt;0, t≥0, N(t)~Pois(λt), dan X₁,X₂,… iid bernilai riil, independen dari N. Definisikan S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ, dengan jumlah kosong 0. Asumsikan E|X|&lt;∞ untuk harapan; momen kedua hingga diperlukan bagi varians.</p>
<h4>Rumus &amp; prosedur</h4><p>Kondisikan pada N: E[S|N]=NE[X], Var(S|N)=N Var(X). Maka E[S]=λtμ dan Var(S)=λt(Var X+μ²)=λtE[X²]. Bernoulli(p): (μ,E[X²])=(p,p); Exp(θ): (1/θ,2/θ²); U(a,b): ((a+b)/2,(a²+ab+b²)/3). Untuk superposisi, jumlah hitungan independen Poisson berparameter λⱼt; fungsi pembangkitnya menghasilkan Pois(tΣλⱼ).</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2 per jam, t=3 jam. Jika X~Bernoulli(0,4), E[S]=6(0,4)=2,4 dan Var(S)=2,4. Jika X~Exp(2), E[S]=6/2=3 dan Var(S)=6·2/2²=3. Jika X~U(0,2), E[X]=1, E[X²]=4/3; jadi E[S]=6 dan Var(S)=8. Nilai akhir mengikuti rumus di atas.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30; pemodelan aktuaria dan risiko asuransi lanjut ke Matematika Keuangan. Tidak membahas dependensi lonjakan atau intensitas acak.</p>
<h4>Keterkaitan</h4><p>Identitas Wald memberi E[Σᵢ₌₁ᴺXᵢ]=E[N]E[X] dalam asumsi independensi yang sesuai. Penandaan lonjakan menghubungkan superposisi dengan pemisahan proses menurut kelas ukuran.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan Var(S)=λtVar(X): suku μ² juga muncul. Jangan menganggap parameter eksponensial θ sebagai skala. Untuk U(a,b), gunakan E[X²], bukan (E[X])², dalam rumus varians S.</p>
  </details>

  <details>
  <summary><h3>E. Interpretasi praktis dan bahaya menyamakan E[X(t)] dengan nilai tipikal bila Y berekor berat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: interpretasi praktis dan bahaya menyamakan e[x(t)] dengan nilai tipikal bila y berekor berat.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Menafsirkan ekspektasi proses Poisson kompaun, membedakannya dari nilai tipikal, dan mengenali dampak ekor berat serta asumsi momen.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju kedatangan λ dan loncatan i.i.d. Yᵢ, jumlah S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ memiliki E[S(t)]=λtE[Y] bila E|Y|<∞.</li><li>Var(S(t))=λtE[Y²] bila E[Y²]<∞; varians tak hingga tidak membatalkan rumus harapan.</li><li>Superposisi proses Poisson independen berlaju λⱼ menghasilkan laju ∑ⱼλⱼ; tanda atau jenis kejadian dapat dimodelkan lewat penandaan.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>N(t) berdistribusi Poisson(λt), λ&gt;0, dan Y₁,Y₂,… saling bebas, identik, serta bebas dari N. Definisikan S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, dengan jumlah kosong nol. Asumsikan E|Y|&lt;∞ untuk harapan; Y dapat bernilai nonnegatif. “Nilai tipikal” bukan satu ukuran baku dan dapat merujuk pada median atau modus.</p>
<h4>Rumus &amp; prosedur</h4><p>Kondisikan pada N(t)=n: E[S(t)|N=n]=nμ, μ=E[Y]. Maka E[S(t)]=μE[N(t)]=λtμ. Jika E[Y²]&lt;∞, hukum varians total memberi Var(S(t))=λtE[Y²]. Untuk ekor berat dengan E[Y²]=∞, rumus varians tidak berlaku sebagai nilai hingga; harapan tetap ada jika E|Y|&lt;∞.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2 per jam dan Y Pareto dengan P(Y&gt;y)=y⁻³ᐟ² untuk y≥1. E[Y]=3, median Y=2²ᐟ³≈1,587, sedangkan E[Y²]=∞. Setelah satu jam, E[S(1)]=2·3=6. Selain itu, P(S(1)=0)=P(N(1)=0)=e⁻²≈0,1353. Jadi 6 adalah rata-rata, bukan jaminan nilai yang akan teramati; varians jumlah tak hingga.</p>
<h4>Batas Cakupan</h4><p>Proses Poisson dasar dirujuk ke Buku 26, Markov kontinu ke Buku 30, dan aplikasi aktuaria atau risiko asuransi lanjut ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan pengondisian dan identitas Wald pada jumlah acak, lalu menghubungkannya dengan superposisi, penandaan, dan teorema Campbell.</p>
<h4>Kesalahan umum</h4><p>Menyamakan E[S(t)] dengan hasil lazim atau median; menganggap ekor berat selalu berarti harapan tak hingga; serta memakai rumus varians tanpa E[Y²]&lt;∞. Periksa momen yang diperlukan sebelum menyimpulkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Variansi, Kovariansi, dan Korelasi Proses Poisson Kompaun</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang variansi, kovariansi, dan korelasi proses poisson kompaun beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Hukum variansi total (Eve's Law): Var(X(t)) = E[Var(X(t)|N(t))] + Var(E[X(t)|N(t)])</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: hukum variansi total (eve's law): var(x(t)) = e[var(x(t)|n(t))] + var(e[x(t)|n(t)]).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Menurunkan variansi proses Poisson kompaun dengan hukum variansi total serta menjelaskan dampak superposisi terhadap laju kedatangan.</p>
<h4>Poin bahasan</h4><ul><li>Pengondisian pada jumlah kejadian mengubah jumlah acak menjadi jumlah tetap.</li><li>Untuk tanda bermean μ dan bervariansi σ², variansi total mencakup variasi tanda dan variasi banyak kejadian.</li><li>Superposisi proses Poisson independen berlaju λᵢ menghasilkan proses Poisson berlaju Σᵢλᵢ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk t≥0, misalkan N(t)~Poisson(λt), λ&gt;0, dan Y₁,Y₂,… tanda iid yang independen dari N, dengan E[Yᵢ]=μ dan Var(Yᵢ)=σ²&lt;∞. Definisikan X(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ; jumlah kosong bernilai 0. Tanda boleh bernilai negatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Diberikan N(t)=n, E[X(t)|N(t)=n]=nμ dan Var(X(t)|N(t)=n)=nσ². Maka hukum variansi total memberi Var(X(t))=E[N(t)σ²]+Var(N(t)μ)=λtσ²+λtμ²=λtE[Y₁²]. Secara umum, gabungkan proses independen berlaju λᵢ: laju superposisi Λ=Σᵢλᵢ; bila tandanya mengikuti distribusi sama, rumus variansi berlaku dengan λ=Λ.</p>
<h4>Contoh &amp; latihan</h4><p>Jika λ=2 per satuan waktu, t=3, E[Y]=4, dan Var(Y)=5, maka E[N]=6. Jadi Var(X(3))=6·5+6·4²=30+96=<strong>126</strong>. Nilai akhir terverifikasi; suku 96 berasal dari variasi jumlah kedatangan.</p>
<h4>Batas Cakupan</h4><p>Proses Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Rumus menghubungkan momen tanda dengan momen proses, menjadi dasar kovariansi serta korelasi proses kompaun. Superposisi memungkinkan pemodelan beberapa sumber kedatangan independen.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan Var(X(t)) dengan λtσ² saja: suku λtμ² tidak hilang kecuali μ=0. Pastikan tanda independen dan momen kedua berhingga; superposisi memerlukan proses Poisson independen.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Var(X(t)) = λt · E[Y²] dan pembedaan dari λt · Var(Y)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: penurunan var(x(t)) = λt · e[y²] dan pembedaan dari λt · var(y).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan variansi proses Poisson kompaun dan menjelaskan mengapa hasilnya melibatkan momen kedua klaim, bukan hanya variansi besar klaim.</p>
<h4>Poin bahasan</h4><ul><li>Pengondisian pada banyak kejadian: hukum variansi total.</li><li>Pemisahan variasi jumlah kejadian dan variasi besar lompatan.</li><li>Identitas E[Y²] = Var(Y) + (E[Y])².</li><li>Superposisi proses independen: laju dijumlahkan; variansi total mengikuti jumlah variansi.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett dan Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk t ≥ 0, definisikan X(t) = Σᵢ₌₁ᴺ⁽ᵗ⁾ Yᵢ, dengan jumlah kosong bernilai 0. N(t) berdistribusi Poisson(λt), λ &gt; 0; Yᵢ saling bebas, identik sebarannya, dan bebas dari N(t). Asumsikan E[Y²] &lt; ∞; Y dapat bernilai riil, termasuk negatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan mengondisikan N(t), E[X|N] = N E[Y] dan Var(X|N) = N Var(Y). Maka Var(X) = E[Var(X|N)] + Var(E[X|N]) = λt Var(Y) + λt(E[Y])² = λt E[Y²]. Suku λt Var(Y) sendiri hanya kontribusi variasi Y pada N yang tetap; ia mengabaikan variasi N.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ = 2, t = 3, dan P(Y = 1) = P(Y = 3) = 1/2. E[Y] = 2, Var(Y) = 1, E[Y²] = 5. Jadi Var(X(3)) = 6 × 5 = 30; memakai λt Var(Y) saja memberi 6, bukan 30. Selisih 24 berasal dari variasi jumlah kejadian.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penerapan aktuaria dan risiko asuransi tingkat lanjut dibatasi dan dirujuk ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini menghubungkan momen jumlah Poisson dengan momen lompatan dan menjadi dasar kovariansi serta korelasi proses kompaun. Untuk superposisi proses independen, X₁ + X₂ memiliki variansi Var(X₁) + Var(X₂).</p>
<h4>Kesalahan umum</h4><p>Mengganti E[Y²] dengan Var(Y) menghilangkan suku λt(E[Y])². Kekeliruan lain ialah menganggap Y harus positif atau mengabaikan syarat momen kedua berhingga.</p>
  </details>

  <details>
  <summary><h3>C. Perhitungan kovariansi Cov(X(s), X(t)) = λ · min(s, t) · E[Y²]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: perhitungan kovariansi cov(x(s), x(t)) = λ · min(s, t) · e[y²].</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan kovariansi proses Poisson kompaun dan menjelaskan peran waktu tumpang tindih serta momen kedua besar lompatan.</p>
<h4>Poin bahasan</h4><ul><li>Penguraian X(t) menjadi kontribusi sebelum dan sesudah waktu yang lebih kecil.</li><li>Independensi kenaikan Poisson kompaun pada interval tak beririsan.</li><li>Identitas E[X(u)] = λuE[Y] dan Var(X(u)) = λuE[Y²].</li><li>Simetri kovariansi dan syarat momen yang menjamin nilainya berhingga.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk t ≥ 0, tetapkan X(t) = ∑<sub>i=1</sub><sup>N(t)</sup> Y<sub>i</sub>, dengan N proses Poisson berlaju λ &gt; 0 dan Y<sub>i</sub> peubah acak i.i.d. yang saling bebas serta bebas dari N. Asumsikan E[Y²] &lt; ∞. Kovariansi didefinisikan sebagai Cov(X(s),X(t)) = E[X(s)X(t)] − E[X(s)]E[X(t)].</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil u = min(s,t) dan v = max(s,t). Misalnya s ≤ t, maka X(t) = X(s) + [X(t) − X(s)]. Kenaikan dalam kurung bebas dari X(s), sehingga Cov(X(s),X(t)) = Var(X(s)) = λsE[Y²]. Kasus t ≤ s serupa; jadi Cov(X(s),X(t)) = λ min(s,t) E[Y²]. Identitas variansi mengikuti pengondisian pada N(u): ragam bersyarat N(u)Var(Y), sedangkan ragam nilai harapannya E[Y]N(u); jumlahnya λuE[Y²].</p>
<h4>Contoh &amp; latihan</h4><p>Jika λ = 2, s = 2, t = 5, dan P(Y = 1) = P(Y = 3) = 1/2, maka E[Y²] = (1 + 9)/2 = 5. Jadi Cov(X(2),X(5)) = 2 × 2 × 5 = 20.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Aplikasi aktuaria dan risiko asuransi tingkat lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Rumus ini melengkapi variansi proses pada s = t dan menunjukkan bahwa kovariansi hanya bergantung pada panjang interval bersama. Korelasi dapat diperoleh dengan membagi kovariansi oleh hasil kali simpangan baku.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti E[Y²] dengan Var(Y) atau (E[Y])²: keduanya tidak sama secara umum. Menganggap X(s) dan X(t) bebas juga keliru saat s,t &gt; 0; yang bebas ialah kenaikannya pada interval tak beririsan.</p>
  </details>

  <details>
  <summary><h3>D. Koefisien korelasi antar-waktu Corr(X(s), X(t)) = √(min(s,t)/max(s,t))</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: koefisien korelasi antar-waktu corr(x(s), x(t)) = √(min(s,t)/max(s,t)).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menurunkan korelasi antar-waktu proses Poisson kompaun dan menjelaskan asumsi yang membuatnya hanya bergantung pada rasio waktu.</p>
<h4>Poin bahasan</h4><ul><li>Modelkan akumulasi lompatan melalui jumlah Poisson dan besar lompatan acak.</li><li>Gunakan momen kedua lompatan untuk menghitung variansi dan kovariansi.</li><li>Normalisasi kovariansi menghasilkan korelasi untuk waktu positif.</li><li>Sumber: Ross (2019, §5.4.2); Resnick (2005, Bab 4); Grimmett &amp; Stirzaker (2020, Bab 5–6); Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil N(t), t≥0, proses Poisson homogen berintensitas λ&gt;0. Definisikan X(t)=∑<sub>i=1</sub><sup>N(t)</sup>Y<sub>i</sub>, dengan Y<sub>i</sub> iid, saling bebas dari N, E[Y<sub>1</sub>]=μ, Var(Y<sub>1</sub>)=σ²&lt;∞, dan E[Y<sub>1</sub>²]=μ²+σ²&gt;0. Untuk s,t&gt;0, korelasi terdefinisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk u≥0, E[X(u)]=λuμ dan Var(X(u))=λuE[Y<sub>1</sub>²]. Jika s≤t, tulis X(t)=X(s)+[X(t)−X(s)]; suku dalam kurung bebas dari X(s), sehingga Cov(X(s),X(t))=Var(X(s))=λsE[Y<sub>1</sub>²]. Dengan simetri, Cov=λmin(s,t)E[Y<sub>1</sub>²]. Maka Corr=Cov/√(Var(X(s))Var(X(t)))=√(min(s,t)/max(s,t)).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk λ=2, μ=3, σ²=1, s=2, t=8, E[Y²]=10; variansi masing-masing 40 dan 160, kovariansi 40. Jadi Corr=40/√(40·160)=0,5. Latihan: s=3, t=12; jawaban: 0,5.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; proses Markov kontinu ke Buku 30. Aplikasi aktuaria dan risiko asuransi lanjut dibahas di Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil bertumpu pada independensi kenaikan proses Poisson dan menghubungkan kovariansi dengan variansi pada waktu bersama. Bentuk korelasi tidak bergantung pada λ maupun distribusi lompatan, selama momen kedua positif dan berhingga.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai E[Y]² sebagai pengganti E[Y²] dalam variansi. Jangan menganggap X(s) dan X(t) bebas saat s&lt;t: X(s) terkandung dalam X(t). Pada s=0 atau t=0, variansi X(0)=0 sehingga korelasi tidak terdefinisi.</p>
  </details>

  <details>
  <summary><h3>E. Dekomposisi variansi akibat acaknya jumlah kejadian vs acaknya ukuran lonjakan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: dekomposisi variansi akibat acaknya jumlah kejadian vs acaknya ukuran lonjakan.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Menurunkan variansi proses Poisson kompaun dengan memisahkan kontribusi jumlah kejadian dan ukuran lonjakan, serta menafsirkan asumsi yang diperlukan.</p>
<h4>Poin bahasan</h4><ul><li>Pengondisian pada jumlah kejadian N(t): rata-rata bersyarat dan variansi bersyarat.</li><li>Hukum variansi total sebagai dekomposisi dua sumber keragaman.</li><li>Superposisi proses independen: laju dijumlahkan; tanda lonjakan menentukan apakah besaran dijumlahkan atau saling mengimbangi.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk t≥0, N(t) berdistribusi Poisson(λt), λ&gt;0. Ambil X₁,X₂,… iid, independen dari N, dengan E[X]=μ dan Var(X)=σ²&lt;∞; X bernilai real. Proses kompaun S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ, dengan jumlah kosong 0. Lonjakan boleh bertanda; asumsi momen kedua menjamin variansi hingga.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan mengondisikan pada N(t)=n, E[S|N]=Nμ dan Var(S|N)=Nσ². Maka Var(S)=E[Var(S|N)]+Var(E[S|N])=λtσ²+λtμ²=λtE[X²]. Suku pertama ialah variasi ukuran lonjakan pada jumlah tetap; suku kedua ialah variasi jumlah kejadian. Selain itu E[S]=λtμ. Untuk proses independen, variansi jumlahnya menjumlah, termasuk bila laju atau hukum lonjakan berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan λ=2 per satuan waktu, t=3, μ=4, dan σ²=9. Maka E[N]=6, E[S]=6·4=24. Kontribusi ukuran lonjakan: 6·9=54; kontribusi jumlah kejadian: 6·4²=96. Jadi Var(S)=54+96=150, sama dengan 6(9+16)=150. Periksa bahwa mengabaikan salah satu sumber menghasilkan nilai yang keliru.</p>
<h4>Batas Cakupan</h4><p>Distribusi dan sifat proses Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Aplikasi aktuaria dan risiko asuransi lanjut, termasuk agregasi klaim dan penilaian risiko, dibahas dalam Matematika Keuangan. Di sini fokus pada momen dan dekomposisi, bukan estimasi parameter atau teori risiko.</p>
<h4>Keterkaitan</h4><p>Hasil ini memakai hukum variansi total dan momen Poisson, lalu menjadi dasar kovariansi proses kompaun: untuk s≤t, Cov(S(s),S(t))=λsE[X²] pada asumsi yang sama. Superposisi memperlihatkan bagaimana sumber kejadian independen menambah variansi.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan Var(X) dengan E[X²]: E[X²]=σ²+μ². Menggunakan hanya λtσ² menghilangkan variasi jumlah kejadian. Rumus juga memerlukan independensi lonjakan dari N dan momen kedua hingga; ketergantungan atau lonjakan tak identik menuntut penurunan ulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Sifat Inkrement Bebas, Stasioner, dan Fungsi Peluang Marginal</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang sifat inkrement bebas, stasioner, dan fungsi peluang marginal beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Bukti inkrement bebas pada selang waktu saling lepas (s1, t1] dan (s2, t2]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: bukti inkrement bebas pada selang waktu saling lepas (s1, t1] dan (s2, t2].</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Membuktikan bahwa proses Poisson kompaun memiliki inkremen bebas pada selang waktu saling lepas, dengan memisahkan peran cacah kedatangan dan besar lompatan.</p>
<h4>Poin bahasan</h4><ul><li>Cacah Poisson pada selang saling lepas saling bebas.</li><li>Lompatan iid dan bebas dari proses kedatangan.</li><li>Penjumlahan lompatan mempertahankan kebebasan antarinkremen.</li><li>Superposisi proses Poisson bebas menghasilkan proses Poisson dengan laju jumlah laju.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) proses Poisson berlaju λ&gt;0, dan (Yᵢ) iid, bernilai pada ℝ, bebas dari N. Definisikan X(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, dengan X(0)=0. Untuk 0≤s₁&lt;t₁≤s₂&lt;t₂, inkremen ialah Δ₁=X(t₁)−X(s₁) dan Δ₂=X(t₂)−X(s₂).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis Δⱼ sebagai jumlah Yᵢ yang indeks kedatangannya berada di (sⱼ,tⱼ]. Cacah Nⱼ=N(tⱼ)−N(sⱼ) bebas, dengan Nⱼ∼Poisson(λ(tⱼ−sⱼ)). Karena himpunan indeksnya tak beririsan dan tanda lompatan bebas serta iid, pasangan kumpulan lompatan juga bebas. Maka Δ₁ ⟂ Δ₂. Secara formal, untuk u,v∈ℝ, E[eⁱᵘΔ₁⁺ⁱᵛΔ₂]=exp{λ(t₁−s₁)(φY(u)−1)+λ(t₂−s₂)(φY(v)−1)}, yang memfaktor.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2, panjang selang pertama 1 dan kedua 2; tiap lompatan Bernoulli(1/2). Penipisan memberi cacah lompatan bernilai 1 yang masing-masing Poisson berlaju 1. Jadi P(Δ₁=1)=e⁻¹ dan P(Δ₂=2)=2e⁻²; kebebasan memberi P(Δ₁=1,Δ₂=2)=2e⁻³≈0,0996.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas di Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini mendasari fungsi peluang marginal inkremen, fungsi karakteristik proses kompaun, serta superposisi proses bertanda. Untuk proses bebas dengan laju λ₁,…,λₖ, superposisinya berlaju Σλᵢ.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan kebebasan hanya dari kovarians nol. Selang harus saling lepas; laju sama bukan syarat. Asumsi lompatan iid dan bebas dari N penting. Batas waktu bersama harus ditangani dengan partisi menjadi selang tak beririsan.</p>
  </details>

  <details>
  <summary><h3>B. Sifat inkrement stasioner: distribusi X(t+h) − X(t) sama dengan X(h)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: sifat inkrement stasioner: distribusi x(t+h) − x(t) sama dengan x(h).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Mahasiswa membuktikan bahwa inkremen proses Poisson kompaun stasioner dalam distribusi, membedakannya dari kesamaan lintasan, serta menghitung peluang inkremen melalui banyak kejadian dan besar lompatan.</p>
<h4>Poin bahasan</h4><ul><li>Representasi X(t)=∑<sub>i=1</sub><sup>N(t)</sup>Y<sub>i</sub> dan asumsi independensi.</li><li>Untuk 0≤t, h, inkremen X(t+h)−X(t) adalah jumlah tanda pada jendela (t,t+h].</li><li>Fungsi karakteristik inkremen: φ<sub>h</sub>(u)=exp{λh(φ<sub>Y</sub>(u)−1)}.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil N(t), t≥0, proses Poisson homogen berintensitas λ&gt;0, dan Y<sub>i</sub>, i≥1, peubah acak i.i.d. bernilai real dengan hukum F<sub>Y</sub>, saling bebas dan bebas dari N. Definisikan X(0)=0 serta X(t)=∑<sub>i=1</sub><sup>N(t)</sup>Y<sub>i</sub> (jumlah kosong nol). Inkrement stasioner berarti X(t+h)−X(t)≡<sub>d</sub>X(h) untuk setiap t,h≥0.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan K=N(t+h)−N(t)∼Poisson(λh), jumlah tanda pada jendela itu, bersyarat K=n, berdistribusi sebagai ∑<sub>i=1</sub><sup>n</sup>Y<sub>i</sub>. Maka inkremen memiliki hukum campuran ∑<sub>n=0</sub><sup>∞</sup>e<sup>−λh</sup>(λh)<sup>n</sup>F<sub>Y</sub><sup>*n</sup>/n!, yang juga merupakan hukum X(h). Secara ekuivalen, φ<sub>X(t+h)−X(t)</sub>(u)=exp{λh(φ<sub>Y</sub>(u)−1)}; hasil tidak bergantung pada t. Ini kesamaan distribusi, bukan kesamaan nilai pada tiap lintasan.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan λ=2 per jam dan setiap tanda Y<sub>i</sub>=3. Untuk t=1 dan h=0,5 jam, X(t+h)−X(t)=3K dengan K∼Poisson(1). Jadi peluang inkremen bernilai 6 ialah P(K=2)=e<sup>−1</sup>/2=0,18394. Nilai ini sama untuk setiap t≥0.</p>
<h4>Batas Cakupan</h4><p>Distribusi dan sifat dasar proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Aplikasi aktuaria dan risiko asuransi tingkat lanjut dibahas dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Sifat ini melengkapi inkremen bebas: keduanya menjadi ciri penting proses dengan inkremen stasioner dan bebas. Superposisi proses Poisson juga dapat membentuk proses kompaun, dengan tanda mengikuti hukum campuran yang sesuai.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan X(t+h)−X(t) dengan X(h) sebagai peubah acak yang identik pada setiap lintasan; yang berlaku ialah kesamaan hukum. Jangan pula mengabaikan kebebasan tanda dari N atau memakai parameter Poisson λt untuk jendela berdurasi h; parameternya λh.</p>
  </details>

  <details>
  <summary><h3>C. Rumus distribusi marginal via penjumlahan konvolusi n-lipat F_Y^{*n}(x)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: rumus distribusi marginal via penjumlahan konvolusi n-lipat f_y^{*n}(x).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan distribusi marginal proses Poisson kompaun melalui campuran atas banyaknya lompatan, serta menjelaskan kaitannya dengan superposisi proses.</p>
<h4>Poin bahasan</h4><ul><li>Pengondisian pada jumlah kejadian Poisson menghasilkan campuran berbobot peluang Poisson.</li><li>Konvolusi n-lipat menyatakan hukum jumlah n lompatan independen.</li><li>Kasus n=0 memberi massa di nol; atom lain dapat muncul bergantung pada hukum lompatan.</li><li>Superposisi proses Poisson independen menjumlahkan laju; hukum tanda lompatan menjadi campuran berbobot laju.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t)~Pois(λt), λ&gt;0, dan Y₁,Y₂,… saling bebas, identik berdistribusi F_Y, serta bebas dari N. Definisikan S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, dengan jumlah kosong 0. Untuk n≥1, F_Y^{*n} ialah CDF konvolusi n hukum lompatan; tetapkan F_Y^{*0}(x)=1{x≥0}. Lompatan boleh bernilai real; bila nonnegatif, S(t) juga nonnegatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk x∈R, hukum marginal ialah F_S(t)(x)=P(S(t)≤x)=Σₙ₌₀^∞P(N(t)=n)F_Y^{*n}(x)=e⁻ᵐᵘΣₙ₌₀^∞μⁿF_Y^{*n}(x)/n!, μ=λt. Identitas diperoleh dengan mengondisikan pada N(t)=n; deret konvergen karena setiap CDF berada di [0,1] dan bobot Poisson berjumlah satu. Untuk n=0, kontribusinya e⁻ᵐᵘ1{x≥0}, bukan CDF kontinu. Jika beberapa proses independen berlaju λⱼ disuperposisikan, laju total Λ=Σλⱼ; tipe sumber lompatan terpilih dengan peluang λⱼ/Λ.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil μ=1 dan Yᵢ=2 pasti. Maka S=2N dan F_S(2)=P(N≤1)=e⁻¹(1+1)=2/e≈0,7358. Periksa pula P(S=0)=P(N=0)=e⁻¹≈0,3679; angka ini menegaskan adanya atom di nol.</p>
<h4>Batas Cakupan</h4><p>Distribusi Poisson dasar dirujuk ke Buku 26; proses Markov kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Rumus marginal melengkapi sifat inkremen bebas dan stasioner: hukum S(t+s)−S(s) sama dengan hukum S(t). Superposisi menjelaskan pembentukan satu proses dari beberapa sumber independen.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai F_Y^{*n} sebagai peluang bersyarat tanpa mengalikan bobot Poisson, menghilangkan suku n=0, atau menganggap F_Y^{*0} sebagai CDF lompatan biasa. Superposisi hanya berlaju jumlah bila proses Poisson komponennya independen.</p>
  </details>

  <details>
  <summary><h3>D. Atom massa peluang pada titik nol P(X(t) = 0) = e^{−λt} (untuk Y > 0)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: atom massa peluang pada titik nol p(x(t) = 0) = e^{−λt} (untuk y > 0).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menurunkan atom peluang di nol bagi proses Poisson kompaun dan menjelaskan syarat yang membuatnya sama dengan peluang tidak terjadi kedatangan.</p>
<h4>Poin bahasan</h4><ul><li>Kedatangan berintensitas λ menghasilkan N(t) ~ Poisson(λt).</li><li>Untuk X(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, tanda positif semua Yᵢ menentukan kejadian X(t)=0.</li><li>Karena P(N(t)=0)=e⁻λᵗ, massa di nol tidak bergantung pada besar distribusi lompatan.</li><li>Superposisi proses independen berintensitas λⱼ memberi intensitas total Σⱼλⱼ dan atom nol e⁻ᵗΣⱼλⱼ.</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil t≥0 dan λ&gt;0. N(t) adalah proses Poisson homogen dengan laju λ; Y₁,Y₂,… i.i.d., independen dari N, bernilai hingga dan P(Yᵢ&gt;0)=1. Definisikan X(0)=0 dan X(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, dengan jumlah kosong bernilai 0. Asumsi positif ketat mencegah pembatalan lompatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika N(t)=0, jumlah kosong memberi X(t)=0. Jika N(t)≥1, setiap suku positif sehingga X(t)&gt;0. Maka {X(t)=0}={N(t)=0} hampir pasti, dan P(X(t)=0)=P(N(t)=0)=e⁻λᵗ(λt)⁰/0!=e⁻λᵗ. Rumus berlaku juga pada t=0; untuk superposisi independen, jumlah hitungan tetap Poisson dengan laju total.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan λ=0,8 per jam dan t=2 jam, dengan Yᵢ&gt;0 hampir pasti. Maka P(X(2)=0)=e⁻¹·⁶≈0,2018965; jadi peluang tidak ada akumulasi adalah sekitar 20,19%. Nilai lompatan, misalnya konstan 3, tidak mengubah hasil.</p>
<h4>Batas Cakupan</h4><p>Distribusi dan sifat Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Pemodelan aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini melengkapi fungsi peluang marginal proses kompaun: untuk x&gt;0, massa dapat bergantung pada distribusi Y, sedangkan atom nol ditentukan oleh peluang tanpa kedatangan. Superposisi mengubah laju, bukan logika kejadian nol.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan P(X(t)=0) dengan P(N(t)=0) tanpa syarat Y&gt;0 hampir pasti. Lompatan nol atau lompatan bertanda yang saling meniadakan dapat membuat X(t)=0 meski N(t)&gt;0. Jangan pula memakai λ sebagai laju tiap proses setelah superposisi.</p>
  </details>

  <details>
  <summary><h3>E. Hubungan ke keluarga proses Lévy lompatan murni pada tingkat pengantar S1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: hubungan ke keluarga proses lévy lompatan murni pada tingkat pengantar s1.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Memahami bagaimana superposisi proses Poisson dan penjumlahan lompatan bertanda menghasilkan proses Poisson kompaun, serta mengenali hubungan pengantarnya dengan proses Lévy lompatan murni.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi proses Poisson independen berintensitas \(\lambda_i\) berintensitas total \(\lambda=\sum_i\lambda_i\).</li><li>Penandaan kejadian dengan peubah acak \(Y_k\) menghasilkan \(S(t)=\sum_{k=1}^{N(t)}Y_k\).</li><li>Inkrement \(S(t+h)-S(t)\) bebas dari masa lalu dan distribusinya hanya bergantung pada \(h\).</li><li>Sumber: Ross (2019, §5.4.2); Resnick (2005, Bab 4); Grimmett &amp; Stirzaker (2020, Bab 5–6); Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk \(t\ge0\), misalkan \(N(t)\) proses Poisson berintensitas \(\lambda>0\), dan \(Y_1,Y_2,\ldots\) iid, independen dari \(N\), dengan hukum \(F\). Definisikan \(S(0)=0\), \(S(t)=\sum_{k=1}^{N(t)}Y_k\) (jumlah kosong nol). Asumsikan \(Y_k\) bernilai hingga; untuk momen, syaratkan momen terkait berhingga. Jika \(N_i\) independen berintensitas \(\lambda_i\), superposisinya \(\sum_iN_i\).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk \(u\in\mathbb R\), fungsi karakteristiknya ialah \(\mathbb E[e^{iuS(t)}]=\exp\{t\lambda(\mathbb E[e^{iuY_1}]-1)\}\), dari pengondisian pada \(N(t)\). Maka \(\mathbb E S(t)=t\lambda\mathbb E Y_1\) dan \(\operatorname{Var}S(t)=t\lambda\mathbb E[Y_1^2]\), bila momen ada. Eksponen linear terhadap \(t\) menyatakan inkremen stasioner; penjumlahan inkremen bebas memberi sifat Lévy. Lompatan bertanda tetap tak nol memberi lompatan murni, bukan difusi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil \(\lambda=2\), \(t=1\), dan \(P(Y=1)=P(Y=2)=1/2\). Hitung \(P(S(1)=2)\). Nilai 2 terjadi bila ada satu kejadian bertanda 2, atau dua kejadian bertanda 1: \(e^{-2}(2)(1/2)+e^{-2}(2^2/2!)(1/2)^2=1{,}5e^{-2}\approx0{,}2030\). Selain itu, \(\mathbb E S(1)=2(1{,}5)=3\).</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Teori Lévy umum, ukuran Lévy, dan aplikasi aktuaria atau risiko asuransi lanjut berada di luar cakupan; rujuk Matematika Keuangan untuk topik risiko.</p>
<h4>Keterkaitan</h4><p>Subbab ini memperluas inkremen bebas dan stasioner ke proses bernilai jumlah lompatan, serta menyiapkan pembahasan proses Lévy dan teorema penandaan atau penipisan Poisson.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan laju superposisi dengan laju tiap komponen, menganggap \(S(t)\) selalu Poisson, atau menghitung varians sebagai \(t\lambda\operatorname{Var}(Y)\): varians yang benar memakai \(\mathbb E[Y^2]\), sebab jumlah kejadian juga acak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Fungsi Pembangkit Momen (MGF) dan Fungsi Pembangkit Peluang (PGF)</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang fungsi pembangkit momen (mgf) dan fungsi pembangkit peluang (pgf) beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Penurunan MGF kompaun M_X(t)(u) = exp(λt (M_Y(u) − 1)) dengan kondisi bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: penurunan mgf kompaun m_x(t)(u) = exp(λt (m_y(u) − 1)) dengan kondisi bersyarat.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Menurunkan MGF proses Poisson kompaun dengan mengondisikan jumlah kejadian, serta menjelaskan asumsi dan domain berlakunya rumus.</p>
<h4>Poin bahasan</h4><ul><li>Pengondisian pada N(t)=n mengubah jumlah acak menjadi jumlah n peubah loncatan.</li><li>Independensi N(t) dan loncatan menghasilkan pangkat M_Y(u)^n.</li><li>Penjumlahan terhadap peluang Poisson memberi eksponensial; finiteness M_Y(u) menentukan domain.</li><li>Superposisi proses Poisson independen menjumlahkan laju; penandaan dapat mengubah distribusi loncatan.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil N(t)~Poisson(λt), λ&gt;0, dan Y₁,Y₂,… saling bebas, identik, serta independen dari N. Definisikan X(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, dengan jumlah kosong 0. M_Y(u)=E[e^(uY₁)] harus berhingga; domain rumus ialah u real yang memenuhi syarat ini.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk N(t)=n, independensi memberi E[e^(uX(t))|N(t)=n]=M_Y(u)^n. Maka, dengan hukum ekspektasi total, M_X(t)(u)=∑ₙ₌₀∞e^(−λt)(λt)ⁿM_Y(u)^n/n!=exp(λt(M_Y(u)−1)). Pada u=0 hasilnya 1. Rumus berlaku bila deret hingga; tak mensyaratkan Y nonnegatif.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan λ=2, t=3, dan setiap Y bernilai 1 dengan peluang 0,4 serta 0 dengan peluang 0,6. Untuk u=ln 2, M_Y(u)=0,6+0,4·2=1,4. Jadi M_X(3)(ln 2)=exp(6·0,4)=e²·⁴≈11,0232. Verifikasi: kejadian loncatan 1 membentuk Poisson berparameter 2,4, sehingga MGF-nya sama.</p>
<h4>Batas Cakupan</h4><p>Hukum Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas di Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>MGF menghasilkan momen melalui turunan di u=0: E[X(t)]=λtE[Y] dan Var(X(t))=λtE[Y²], bila momen terkait ada. Superposisi menghubungkan laju gabungan dengan struktur proses.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti M_Y(u)^n dengan nM_Y(u), mengasumsikan loncatan independen dari N tanpa menyatakannya, atau memakai rumus di luar domain finiteness M_Y. MGF yang ada pada nol tidak otomatis ada untuk semua u.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan PGF untuk ukuran lonjakan diskret G_X(t)(s) = exp(λt (G_Y(s) − 1))</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: penurunan pgf untuk ukuran lonjakan diskret g_x(t)(s) = exp(λt (g_y(s) − 1)).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan PGF jumlah lonjakan pada proses Poisson kompaun dan menjelaskan kaitannya dengan superposisi proses independen.</p>
<h4>Poin bahasan</h4><ul><li>Pengondisian terhadap banyaknya kejadian Poisson.</li><li>Peran independensi ukuran lonjakan dalam faktorisasi PGF.</li><li>Superposisi: laju dijumlahkan; hukum tanda gabungan dibobot laju.</li><li>Uji rumus melalui evaluasi PGF dan contoh Bernoulli.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) berdistribusi Poisson(λt), λ&gt;0, t≥0. Ukuran lonjakan Y₁,Y₂,… adalah peubah acak i.i.d. bernilai di ℤ₊, saling bebas dan bebas dari N. Tetapkan X(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, dengan jumlah kosong nol. PGF G_Y(s)=E[sʸ] terdefinisi untuk 0≤s≤1; PGF X(t) ialah G_X(t)(s)=E[sˣ⁽ᵗ⁾].</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk N(t)=n, independensi memberi E[sˣ⁽ᵗ⁾|N(t)=n]=G_Y(s)ⁿ. Maka G_X(t)(s)=∑ₙ₌₀∞e⁻ˡᵃᵐᵇᵈᵃᵗ(λt)ⁿG_Y(s)ⁿ/n!=exp(λt(G_Y(s)−1)). Jika beberapa proses kompaun independen memiliki laju λⱼ dan PGF tanda Gⱼ, PGF jumlahnya exp(t∑ⱼλⱼ(Gⱼ(s)−1)); laju total Λ=∑ⱼλⱼ, dengan tanda campuran berbobot λⱼ/Λ.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2, t=1, dan P(Y=1)=0,4, P(Y=0)=0,6. Untuk s=0,5, G_Y(s)=0,6+0,4(0,5)=0,8. Jadi G_X(1)(0,5)=exp(2(0,8−1))=e⁻⁰·⁴≈0,6703. Nilai ini adalah E[0,5ˣ⁽¹⁾], bukan P(X(1)=0).</p>
<h4>Batas Cakupan</h4><p>Proses Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>PGF mengubah penjumlahan lonjakan menjadi komposisi eksponensial, memudahkan perhitungan peluang, momen melalui turunan, serta pembuktian sifat superposisi dan penipisan.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap X(t) Poisson kecuali lonjakan selalu satu; lonjakan nol diperbolehkan. Jangan menghilangkan syarat bebas atau mengganti tanda campuran dengan campuran tak berbobot. Pastikan s berada pada domain PGF; turunan di s=1 memerlukan momen terkait yang berhingga.</p>
  </details>

  <details>
  <summary><h3>C. Ekstraksi momen ke-1 hingga ke-4 melalui diferensiasi MGF di u = 0</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: ekstraksi momen ke-1 hingga ke-4 melalui diferensiasi mgf di u = 0.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan momen mentah ke-1 hingga ke-4 proses Poisson kompaun dari MGF, lalu mengaitkannya dengan superposisi proses.</p>
<h4>Poin bahasan</h4><ul><li>MGF jumlah acak dengan banyak suku Poisson.</li><li>Diferensiasi di nol dan rumus momen pertama–keempat.</li><li>Superposisi proses independen dan penjumlahan lajunya.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk t≥0, N(t)~Poisson(λt), λ&gt;0, dan X₁,X₂,… iid, independen dari N, dengan MGF M_X(u)=E[e^(uX)] hingga pada lingkungan terbuka u=0. Definisikan S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ (jumlah kosong 0), serta μᵣ=E[Xʳ] hingga untuk r=1,…,4. MGF S ada pada lingkungan tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan a=λt, pengondisian pada N memberi M_S(u)=exp{a[M_X(u)−1]}. Karena M_S⁽ʳ⁾(0)=E[Sʳ], diferensiasi menghasilkan E[S]=aμ₁; E[S²]=aμ₂+a²μ₁²; E[S³]=aμ₃+3a²μ₁μ₂+a³μ₁³; E[S⁴]=aμ₄+a²(4μ₁μ₃+3μ₂²)+6a³μ₁²μ₂+a⁴μ₁⁴. Untuk proses independen, laju superposisi ialah jumlah laju; MGF jumlahnya ialah hasil kali MGF masing-masing.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil a=2 dan P(X=1)=P(X=2)=1/2. Maka (μ₁,μ₂,μ₃,μ₄)=(1,5; 2,5; 4,5; 8,5). Substitusi memberi E[S]=3, E[S²]=14, E[S³]=81, dan E[S⁴]=551. Latihan: verifikasi M_S(u)=exp{2[(eᵘ+e²ᵘ)/2−1]} dengan diferensiasi.</p>
<h4>Batas Cakupan</h4><p>Proses Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30; aplikasi aktuaria dan risiko asuransi lanjut ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>PGF diperoleh dengan substitusi z=eᵘ untuk peubah cacah. Superposisi mempertahankan sifat Poisson; penandaan dapat menghasilkan distribusi lompatan campuran.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti μᵣ dengan momen pusat; μᵣ adalah momen mentah. Jangan menganggap MGF jumlah kompaun sebagai M_X(u) pangkat a, sebab N acak. Pastikan independensi dan keberadaan momen sebelum mendiferensiasi.</p>
  </details>

  <details>
  <summary><h3>D. Batas eksistensi MGF ketika distribusi ukuran Y tidak memiliki ekor eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: batas eksistensi mgf ketika distribusi ukuran y tidak memiliki ekor eksponensial.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menentukan kapan MGF jumlah Poisson kompaun ada, menjelaskan akibat ekor ukuran yang lebih berat daripada eksponensial, dan menghubungkan hasilnya dengan superposisi proses.</p>
<h4>Poin bahasan</h4><ul><li>Jumlah bertanda pada waktu tetap: \(S(t)=\sum_{j=1}^{N(t)}Y_j\).</li><li>Eksistensi MGF ditentukan oleh \(M_Y(u)\), bukan oleh MGF hitungan Poisson saja.</li><li>Ekor tanpa momen eksponensial positif membuat MGF \(S(t)\) tak hingga untuk \(u>0\).</li><li>Superposisi proses Poisson independen menambahkan laju; distribusi tanda gabungan berupa campuran berbobot laju.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan \(N(t)\sim\mathrm{Poisson}(\lambda t)\), \(\lambda&gt;0\), dan \(Y_j\) iid, independen dari \(N\). Ambil \(S(0)=0\), dengan MGF \(M_Z(u)=\mathbb E[e^{uZ}]\), bernilai di \([0,\infty]\). Asumsi ukuran \(Y_j\ge0\); “tanpa ekor eksponensial” di sini berarti \(M_Y(u)=\infty\) untuk setiap \(u&gt;0\).</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan mengondisikan pada \(N(t)=n\), \(\mathbb E[e^{uS(t)}\mid N=n]=M_Y(u)^n\). Maka \(M_{S(t)}(u)=\exp\{\lambda t[M_Y(u)-1]\}\) bila \(M_Y(u)&lt;\infty\); jika \(M_Y(u)=\infty\) dan \(t&gt;0\), MGF tak hingga. Untuk superposisi laju \(\lambda_i\), laju total \(\Lambda=\sum_i\lambda_i\), dan tanda gabungan memilih sumber \(i\) dengan peluang \(\lambda_i/\Lambda\).</p>
<h4>Contoh &amp; latihan</h4><p>Ambil \(\Pr(Y=k)=6/(\pi^2k^2)\), \(k=1,2,\ldots\), dan \(\lambda=2\). Karena deret \(\sum_k e^{uk}/k^2\) divergen untuk setiap \(u&gt;0\), \(M_{S(1)}(u)=\infty\). Namun \(\Pr(S(1)=0)=\Pr(N(1)=0)=e^{-2}\approx0{,}1353\). Jadi ketiadaan MGF positif tidak menghalangi peluang ini dihitung.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; proses Markov kontinu ke Buku 30. Model aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>PGF hitungan kompaun dapat tetap dipakai ketika MGF positif gagal. Superposisi mempertahankan sifat Poisson, sementara hukum tanda gabungan mengikuti campuran berbobot laju.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan MGF jumlah selalu ada hanya karena MGF \(N(t)\) ada. Periksa \(M_Y(u)\) pada argumen yang sama; jangan pula menukar superposisi dengan penjumlahan tanda tanpa memperhitungkan laju sumber.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi MGF untuk membuktikan penutupan jumlah dua proses kompaun bebas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: aplikasi mgf untuk membuktikan penutupan jumlah dua proses kompaun bebas.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Menurunkan melalui MGF bahwa jumlah dua proses Poisson kompaun yang saling bebas kembali merupakan proses Poisson kompaun, serta mengidentifikasi laju dan distribusi loncatannya.</p>
<h4>Poin bahasan</h4><ul><li>Representasi proses sebagai jumlah loncatan acak hingga waktu t.</li><li>MGF proses kompaun: eksponensial dari laju dan MGF satu loncatan.</li><li>Perkalian MGF akibat kebebasan dan interpretasi campuran distribusi loncatan.</li><li>Kesamaan MGF pada domain bersama menentukan hukum jumlah.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett dan Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk i=1,2, misalkan Nᵢ(t) proses Poisson homogen berlaju λᵢ&gt;0 dan Xᵢⱼ loncatan i.i.d. dengan hukum Fᵢ, bebas dari Nᵢ serta dari seluruh komponen proses lain. Definisikan Sᵢ(t)=Σⱼ₌₁ᴺⁱ⁽ᵗ⁾Xᵢⱼ, dengan jumlah kosong 0. Mᵢ(θ)=E[e^{θXᵢ₁}] harus berhingga pada suatu lingkungan nol. Tulis S=S₁+S₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Pengondisian pada Nᵢ(t) memberi E[e^{θSᵢ(t)}]=exp{tλᵢ(Mᵢ(θ)−1)}. Karena kedua proses bebas, M_S(t)(θ)=exp{t[λ₁(M₁(θ)−1)+λ₂(M₂(θ)−1)]}. Ambil Λ=λ₁+λ₂ dan M(θ)=[λ₁M₁(θ)+λ₂M₂(θ)]/Λ. Maka M_S(t)(θ)=exp{tΛ(M(θ)−1)}, MGF proses kompaun berlaju Λ dengan hukum loncatan campuran F=(λ₁F₁+λ₂F₂)/Λ. Kesamaan MGF berlaku pada lingkungan nol; argumen serupa untuk kenaikan bebas dan stasioner.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil t=1, λ₁=2 dengan loncatan pasti 1, dan λ₂=3 dengan loncatan pasti 2. Pada θ=ln 2, M₁=2 dan M₂=4; jadi E[2^{S(1)}]=exp{2(2−1)+3(4−1)}=e¹¹≈59.874,14. Laju gabungan 5; loncatan bernilai 1 dengan peluang 2/5 dan 2 dengan peluang 3/5.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penetapan harga, cadangan, dan model risiko asuransi lanjut dibahas dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini menghubungkan MGF dengan superposisi proses Poisson bertanda; bentuk campuran menunjukkan bagaimana asal proses menentukan distribusi loncatan gabungan.</p>
<h4>Kesalahan umum</h4><p>Jangan menjumlahkan laju tanpa mencampurkan hukum loncatan dengan bobot λᵢ/Λ. Kebebasan diperlukan untuk mengalikan MGF; laju sama saja tidak menjamin proses bebas. Pastikan MGF kedua loncatan berhingga pada domain yang sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Fungsi Karakteristik dan Keterbagian Tak Terhingga (Infinite Divisibility)</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang fungsi karakteristik dan keterbagian tak terhingga (infinite divisibility) beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Definisi fungsi karakteristik φ_X(t)(ω) = exp(λt (φ_Y(ω) − 1)) yang selalu eksis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: definisi fungsi karakteristik φ_x(t)(ω) = exp(λt (φ_y(ω) − 1)) yang selalu eksis.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Menurunkan fungsi karakteristik proses Poisson kompaun, menjelaskan mengapa fungsi itu selalu ada, serta menghubungkannya dengan superposisi proses independen.</p>
<h4>Poin bahasan</h4><ul><li>Jumlah kedatangan Poisson sebagai banyaknya suku dalam jumlah acak.</li><li>Transformasi fungsi karakteristik melalui pengondisian pada banyak kedatangan.</li><li>Superposisi proses independen: laju menjumlah dan hukum tanda menjadi campuran berbobot laju.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) ialah proses Poisson berlaju λ&gt;0, dan Y₁,Y₂,… ialah peubah acak riil iid, independen dari N. Tetapkan X(t)=Σₖ₌₁ᴺ⁽ᵗ⁾Yₖ, dengan jumlah kosong nol. Untuk ω∈ℝ, φY(ω)=E[e^{iωY₁}] dan φX(t)(ω)=E[e^{iωX(t)}]. Tidak diperlukan momen Y; fungsi karakteristik ada karena |e^{iωY₁}|=1.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan mengondisikan pada N(t)=n, diperoleh E[e^{iωX(t)}|N(t)=n]=φY(ω)ⁿ. Maka φX(t)(ω)=Σₙ₌₀∞e⁻λᵗ(λt)ⁿφY(ω)ⁿ/n!=exp{λt[φY(ω)−1]}. Ini sah untuk setiap ω karena |φY(ω)|≤1. Untuk dua proses independen berlaju λ₁,λ₂, superposisinya berlaju λ₁+λ₂; tanda hasil gabungan berasal dari proses pertama dengan peluang λ₁/(λ₁+λ₂), dan kedua dengan peluang λ₂/(λ₁+λ₂).</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2, t=1, dan Y≡1. Maka φX(1)(π)=exp{2(e^{iπ}−1)}=e⁻⁴≈0,0183. Sebagai pemeriksaan, X(1)=N(1), sehingga φX(1)(π)=E[(-1)ᴺ]=e⁻⁴; kedua cara memberi hasil sama.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penerapan aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Eksponensial ini menunjukkan keterbagian tak terhingga: untuk setiap m≥1, proses dapat diuraikan menjadi m proses Poisson kompaun independen berlaju λ/m dengan hukum tanda sama.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan laju λ dengan rata-rata X(t), yang mungkin tidak berhingga atau tidak terdefinisi. Jangan menganggap tanda harus positif; fungsi karakteristik bernilai kompleks. Independensi tanda dan N juga merupakan asumsi penting.</p>
  </details>

  <details>
  <summary><h3>B. Bukti keunikan dan penentuan distribusi marginal melalui teorema keunikan Lévy</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: bukti keunikan dan penentuan distribusi marginal melalui teorema keunikan lévy.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan fungsi karakteristik proses Poisson kompaun, memakai keunikan fungsi karakteristik untuk mengidentifikasi distribusi marginal, serta membuktikan hukum superposisi proses independen.</p>
<h4>Poin bahasan</h4><ul><li>Untuk lompatan berpenanda, fungsi karakteristik marginal berbentuk eksponensial.</li><li>Kesamaan fungsi karakteristik pada semua u menentukan kesamaan distribusi.</li><li>Superposisi proses independen menjumlahkan ukuran intensitas lompatan.</li><li>Sumber: Ross (2019, Bab 5.4.2); Resnick (2005, Bab 4); Grimmett dan Stirzaker (2020, Bab 5–6); Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N<sub>t</sub> proses Poisson berintensitas λ&gt;0 dan Y<sub>k</sub> peubah i.i.d. bernilai riil, bebas dari N. Proses X<sub>t</sub>=∑<sub>k=1</sub><sup>N<sub>t</sub></sup>Y<sub>k</sub>, dengan jumlah kosong 0, memiliki fungsi karakteristik φ<sub>t</sub>(u)=E[e<sup>iuX<sub>t</sub></sup>], u∈ℝ, t≥0.</p>
<h4>Rumus &amp; prosedur</h4><p>Kondisikan pada N<sub>t</sub>: φ<sub>t</sub>(u)=∑<sub>n≥0</sub>e<sup>−λt</sup>(λt)<sup>n</sup>φ<sub>Y</sub>(u)<sup>n</sup>/n!=exp{λt(φ<sub>Y</sub>(u)−1)}. Teorema keunikan menyatakan φ menentukan distribusi secara tunggal. Untuk X dan Z independen dengan parameter (λ<sub>1</sub>,Y) dan (λ<sub>2</sub>,W), fungsi karakteristik jumlahnya ialah exp{t[λ<sub>1</sub>(φ<sub>Y</sub>−1)+λ<sub>2</sub>(φ<sub>W</sub>−1)]}; identifikasi ini memberi marginal superposisi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil dua proses independen berlompatan tetap 1, masing-masing berintensitas 1 dan 2. Pada t=1, fungsi karakteristik jumlahnya exp{3(e<sup>iu</sup>−1)}, sehingga jumlah berdistribusi Poisson(3). Maka P(X=2)=e<sup>−3</sup>3²/2=4,5e<sup>−3</sup>≈0,2240.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30; penerapan aktuaria dan risiko asuransi lanjut ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini menghubungkan fungsi karakteristik dengan keterbagian tak terhingga: untuk setiap n, X<sub>t</sub> dapat dinyatakan sebagai jumlah n peubah i.i.d. bermarginal φ<sub>t</sub><sup>1/n</sup>.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan laju superposisi dengan laju lompatan tertentu jika hukum tanda berbeda; jangan menghilangkan massa di nol saat N<sub>t</sub>=0. Keunikan berlaku bagi fungsi karakteristik lengkap, bukan beberapa momennya saja.</p>
  </details>

  <details>
  <summary><h3>C. Sifat keterbagian tak terhingga (infinite divisibility) untuk setiap bilangan bulat n ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: sifat keterbagian tak terhingga (infinite divisibility) untuk setiap bilangan bulat n ≥ 1.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan hukum proses Poisson kompaun melalui superposisi, lalu membuktikan bahwa distribusi nilai proses pada waktu tetap terbagi tak hingga untuk setiap bilangan bulat n ≥ 1.</p>
<h4>Poin bahasan</h4><ul><li>Penandaan kedatangan Poisson dengan peubah acak loncatan yang bebas dan identik distribusinya.</li><li>Fungsi karakteristik proses kompaun dan bentuk eksponensialnya.</li><li>Superposisi n proses Poisson bebas menghasilkan proses Poisson dengan laju jumlah laju.</li><li>Pemecahan laju dan distribusi nilai pada waktu tetap menjadi n komponen identik yang bebas.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t), t ≥ 0, proses Poisson berlaju λ &gt; 0, dan Y₁,Y₂,… peubah acak riil i.i.d. dengan hukum μ, bebas dari N. Proses Poisson kompaun ialah S(t) = Σᵢ₌₁ᴺ⁽ᵗ⁾ Yᵢ, dengan jumlah kosong 0. Untuk u ∈ ℝ, φY(u) = E[eⁱᵘʸ].</p>
<h4>Rumus &amp; prosedur</h4><p>Pengondisian pada N(t) memberi φS(t)(u) = exp{λt[φY(u) − 1]}. Untuk n ≥ 1, ambil n proses kompaun bebas Sⱼ dengan laju λ/n dan hukum loncatan μ. Fungsi karakteristik tiap Sⱼ(t) ialah exp{(λt/n)[φY(u) − 1]}; hasil kali n fungsi itu sama dengan φS(t). Jadi S(t) berdistribusi sama dengan jumlah n peubah bebas identik, membuktikan keterbagian tak hingga. Secara proses, superposisi kedatangan berlabel mempertahankan laju λ.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ = 3, t = 2, dan Yᵢ = 2 pasti. Maka S(2) = 2N(2), dengan N(2) berdistribusi Poisson(6). Untuk n = 4, tiap komponen bernilai dua kali Poisson(1,5); peluang jumlah total nol ialah [e⁻¹·⁵]⁴ = e⁻⁶ ≈ 0,002479. Hasil langsung, P(S(2)=0), juga e⁻⁶.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Aplikasi aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Hasil ini menghubungkan fungsi karakteristik, superposisi, dan keterbagian tak hingga. Pemecahan laju menjadi komponen bebas merupakan konstruksi eksplisit hukum akar konvolusi.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan laju λ dengan nilai harapan S(t), yang memerlukan E|Y| &lt; ∞ dan bernilai λtE[Y]. Superposisi mensyaratkan kebebasan; kesamaan fungsi karakteristik, bukan kesamaan lintasan, yang membuktikan kesamaan distribusi.</p>
  </details>

  <details>
  <summary><h3>D. Konvolusi distribusi Poisson kompaun dan keterkaitannya dengan jumlah variabel acak bebas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: konvolusi distribusi poisson kompaun dan keterkaitannya dengan jumlah variabel acak bebas.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menurunkan hukum jumlah proses Poisson kompaun bebas melalui fungsi karakteristik, serta membedakan superposisi laju sama dan berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju λ dan lompatan Y, fungsi karakteristik proses pada waktu t ialah exp{λt(φ<sub>Y</sub>(u)−1)}.</li><li>Produk fungsi karakteristik variabel bebas menjumlahkan eksponen; ukuran Lévy kompaun pun saling menjumlah.</li><li>Superposisi dua proses Poisson bebas berlaju λ₁, λ₂ menghasilkan laju λ₁+λ₂; label sumber lompatan berpeluang λᵢ/(λ₁+λ₂).</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil N(t) proses Poisson berlaju λ&gt;0 dan lompatan i.i.d. Y<sub>k</sub>, independen dari N, bernilai riil dengan hukum F. Proses kompaun ialah S(t)=∑<sub>k=1</sub><sup>N(t)</sup>Y<sub>k</sub>, dengan jumlah kosong 0 dan φ<sub>Y</sub>(u)=E[e<sup>iuY</sup>], u∈ℝ. Semua proses yang disuperposisikan diasumsikan independen.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan mengondisikan pada N(t)=n, E[e<sup>iuS(t)</sup>|N=n]=φ<sub>Y</sub>(u)<sup>n</sup>. Merata-ratakan terhadap Poisson memberi φ<sub>S(t)</sub>(u)=exp{λt(φ<sub>Y</sub>(u)−1)}. Untuk m proses dengan pasangan (λᵢ,Fᵢ), hasil jumlahnya memiliki fungsi karakteristik exp{t∑ᵢλᵢ(φ<sub>Fᵢ</sub>(u)−1)}. Jika λ=∑ᵢλᵢ&gt;0, ini Poisson kompaun berlaju λ dengan hukum lompatan campuran ∑ᵢ(λᵢ/λ)Fᵢ.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan S(1)=N₁+2N₂, dengan N₁∼Poisson(2), N₂∼Poisson(3), bebas. S(1)=0 tepat ketika N₁=N₂=0, sehingga P(S(1)=0)=e<sup>−2</sup>e<sup>−3</sup>=e<sup>−5</sup>≈0,006738. Sebagai cek, E[S(1)]=2+2·3=8.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Aplikasi aktuaria dan risiko asuransi lanjut dibatasi pada Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini menghubungkan konvolusi dengan keterbagian tak terhingga: untuk setiap n, S(t) dapat dinyatakan sebagai jumlah n variabel i.i.d. berfungsi karakteristik exp{(λt/n)(φ<sub>Y</sub>−1)}.</p>
<h4>Kesalahan umum</h4><p>Jangan menjumlahkan hukum lompatan tanpa bobot laju, menganggap superposisi mempertahankan hukum lompatan bila Fᵢ berbeda, atau mengabaikan independensi. Parameter waktu t juga tidak boleh tertukar dengan laju λ.</p>
  </details>

  <details>
  <summary><h3>E. Rumus kumulan κ_k(X(t)) = λt · E[Y^k] dan kepraktisannya untuk skewness & kurtosis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: rumus kumulan κ_k(x(t)) = λt · e[y^k] dan kepraktisannya untuk skewness & kurtosis.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Menurunkan kumulan proses Poisson kompaun, memahami syarat keberlakuannya, dan menggunakannya untuk memperoleh momen terpusat, skewness, serta kurtosis tanpa menghitung distribusi penuh.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi lompatan menghasilkan fungsi pembangkit kumulan (FPK) linear terhadap waktu.</li><li>Untuk orde k, κ<sub>k</sub>(X(t)) = λt E[Y<sup>k</sup>], bila momen ke-k hingga.</li><li>Skewness = κ<sub>3</sub>/κ<sub>2</sub><sup>3/2</sup>; kurtosis berlebih = κ<sub>4</sub>/κ<sub>2</sub><sup>2</sup>.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil N(t) proses Poisson homogen berparameter λ&gt;0, dan Y<sub>i</sub> peubah acak i.i.d. bernilai riil, saling bebas dari N. Definisikan X(t)=Σ<sub>i=1</sub><sup>N(t)</sup>Y<sub>i</sub>, dengan jumlah kosong nol. Untuk k≥1, andaikan E|Y|<sup>k</sup>&lt;∞. κ<sub>k</sub> ialah kumulan ke-k; varians dan kumulan ke-2 berimpit.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika M<sub>Y</sub>(s)=E[e<sup>sY</sup>] ada di sekitar nol, maka K<sub>X(t)</sub>(s)=log E[e<sup>sX(t)</sup>]=λt(M<sub>Y</sub>(s)−1). Turunkan k kali di s=0: κ<sub>k</sub>=λtE[Y<sup>k</sup>]. Secara formal, rumus tiap orde tetap berlaku bila momen terkait ada, melalui turunan karakteristik di nol. Karena μ=κ<sub>1</sub>, σ²=κ<sub>2</sub>, momen pusat orde empat =κ<sub>4</sub>+3κ<sub>2</sub>², sehingga kurtosis =3+κ<sub>4</sub>/κ<sub>2</sub>².</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan λt=2 dan P(Y=1)=P(Y=3)=1/2. Maka E[Y²]=5, E[Y³]=14, E[Y⁴]=41. Jadi κ₂=10, κ₃=28, κ₄=82; skewness =28/(10√10)≈0,8854 dan kurtosis berlebih =82/100=0,82 (kurtosis =3,82). Latihan: hitung E[X(t)]; hasilnya κ₁=2E[Y]=4.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; Markov kontinu ke Buku 30. Pembahasan tidak mencakup aktuaria atau risiko asuransi lanjut; rujuk Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Rumus ini menyatakan keterbagian tak terhingga: untuk setiap n, X(t) dapat dinyatakan sebagai jumlah n peubah i.i.d. berdistribusi X(t/n). Superposisi laju independen menjumlahkan parameter λ, sedangkan tanda lompatan tetap mengikuti hukum Y.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti momen mentah E[Y<sup>k</sup>] dengan kumulan lompatan κ<sub>k</sub>(Y); keduanya berbeda untuk k≥2. Jangan pula menyebut κ₄/κ₂² sebagai kurtosis penuh: besaran itu adalah kurtosis berlebih. Jika κ₂=0, skewness dan kurtosis terstandar tidak terdefinisi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Kasus Khusus Ukuran Lonjakan Diskret</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang kasus khusus ukuran lonjakan diskret beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Ukuran lonjakan bernilai 1–2–3 (distribusi multinomial diskret) dan dekomposisi kanal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: ukuran lonjakan bernilai 1–2–3 (distribusi multinomial diskret) dan dekomposisi kanal.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Memodelkan akumulasi lonjakan bernilai 1, 2, atau 3 sebagai proses Poisson kompaun, serta membuktikan bahwa pemisahan kejadian menurut besar lonjakan menghasilkan kanal Poisson independen.</p>
<h4>Poin bahasan</h4><ul><li>Distribusi multinomial jumlah tanda tiap jenis lonjakan dengan peluang p₁,p₂,p₃.</li><li>Superposisi dan pemisahan (thinning): laju kanal λpⱼ.</li><li>Fungsi pembangkit peluang dan momen jumlah kumulatif.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil N(t) proses Poisson homogen berlaju λ&gt;0, dan tanda Xₖ saling bebas, bebas dari N, dengan P(Xₖ=j)=pⱼ, j∈{1,2,3}, pⱼ≥0, ∑ⱼpⱼ=1. Definisikan S(t)=∑ₖ₌₁ᴺ⁽ᵗ⁾Xₖ (jumlah kosong nol) serta Nⱼ(t)=#{k≤N(t):Xₖ=j}. Waktu t≥0; tanda tidak berubah menurut waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Bersyarat N(t)=n, (N₁,N₂,N₃) bermultinomial dengan parameter n dan (p₁,p₂,p₃). Penipisan Poisson memberi Nⱼ(t) saling independen dan Nⱼ(t)~Pois(λtpⱼ); S=∑ⱼjNⱼ. Karena itu E[z^S]=exp{λt(∑ⱼpⱼzʲ−1)}, |z|≤1; E[S]=λt∑ⱼjpⱼ dan Var(S)=λt∑ⱼj²pⱼ. Identitas pembangkit mengikuti pengondisian pada N(t), lalu ekspansi fungsi pembangkit Poisson.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk λ=2, t=1, (p₁,p₂,p₃)=(0,5; 0,3; 0,2), hitung P(S=3). Rata-rata kanal (N₁,N₂,N₃) ialah (1; 0,6; 0,4). Kemungkinan: (0,0,1), (1,1,0), atau (3,0,0). Maka P(S=3)=e⁻²(0,4+0,6+1/6)=0,1579 (empat angka desimal).</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; Markov kontinu ke Buku 30. Penetapan premi, cadangan, dan risiko asuransi lanjut dibatasi ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan penandaan dan superposisi Poisson dengan distribusi diskret jumlah lonjakan; hasilnya menjadi dasar menghitung peluang agregat dan momen proses.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan S(t) dengan N(t): lonjakan berbobot. Kanal independen hanya setelah penipisan dengan tanda independen; laju kanal λpⱼ, bukan λ. Var(S) memakai E[X²], bukan Var(X) saja.</p>
  </details>

  <details>
  <summary><h3>B. Ukuran lonjakan Geometri dan hubungannya dengan distribusi Pólya–Aeppli</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: ukuran lonjakan geometri dan hubungannya dengan distribusi pólya–aeppli.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan hukum jumlah lonjakan pada proses Poisson kompaun berukuran geometri, mengenali distribusi Pólya–Aeppli, dan menjelaskan superposisi proses independen.</p>
<h4>Poin bahasan</h4><ul><li>Penandaan kejadian Poisson dengan lonjakan geometri independen.</li><li>Fungsi pembangkit peluang dan massa peluang Pólya–Aeppli.</li><li>Superposisi proses kompaun serta penjumlahan intensitas.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett dan Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) proses Poisson berintensitas λ&gt;0 dan J₁,J₂,… saling bebas, juga bebas dari N, dengan P(J=j)=p(1−p)^(j−1), j∈{1,2,…}, 0&lt;p≤1. Untuk S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Jᵢ, tetapkan a=λt dan q=1−p. Jumlah kosong bernilai nol.</p>
<h4>Rumus &amp; prosedur</h4><p>PGF satu lonjakan ialah G(z)=pz/[1−qz]. Pengondisian pada N(t) memberi E[z^S]=exp{a(G(z)−1)}=exp{a p(z−1)/(1−qz)}. Maka P(S=0)=e^(−a), dan untuk k≥1, P(S=k)=e^(−a)Σₙ₌₁ᵏ(aⁿ/n!)C(k−1,n−1)pⁿq^(k−n). Bentuk ini diperoleh dengan mengondisikan N=n dan menghitung komposisi k menjadi n bilangan positif. Untuk proses independen dengan intensitas λᵣ, superposisi menghimpun laju lonjakan λᵣpᵣ pada tiap ukuran r.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil a=1 dan p=1/2. Peluang S=2 berasal dari satu lonjakan 2 atau dua lonjakan 1: e^(−1)[(1/2)(1/2)+(1/2)²/2]=3/(8e)≈0,13796. Jadi peluang numerik akhirnya 0,13796.</p>
<h4>Batas Cakupan</h4><p>Proses Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30; aktuaria dan risiko asuransi lanjut ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan penandaan proses Poisson, PGF, distribusi Pólya–Aeppli, dan superposisi; nilai harapan S(t)=λt/p.</p>
<h4>Kesalahan umum</h4><p>Jangan memasukkan lonjakan nol pada geometri ini, menyamakan parameter p dengan intensitas, atau melupakan massa P(S=0). Rumus untuk k≥1 harus menjumlahkan semua kemungkinan banyaknya lonjakan n.</p>
  </details>

  <details>
  <summary><h3>C. Ukuran lonjakan Logaritmik yang menghasilkan distribusi Binomial Negatif (NBD)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: ukuran lonjakan logaritmik yang menghasilkan distribusi binomial negatif (nbd).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan hubungan antara proses Poisson kompaun berukuran lonjakan logaritmik dan distribusi Binomial Negatif (NBD), serta memahami peran superposisi proses.</p>
<h4>Poin bahasan</h4><ul><li>Ukuran lonjakan logaritmik dan fungsi pembangkit peluangnya.</li><li>Penurunan PGF jumlah lonjakan pada waktu tetap menjadi PGF NBD.</li><li>Superposisi proses Poisson independen dan penjumlahan laju.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil laju \(\lambda&gt;0\), waktu \(t\ge0\), dan \(q\in(0,1)\). Misalkan \(N(t)\sim\mathrm{Poisson}(\lambda t)\), sedangkan lonjakan \(J_i\) saling bebas, identik, dan bebas dari \(N\), dengan \(\Pr(J_i=k)=-q^k/[k\ln(1-q)]\), \(k=1,2,\ldots\). Jumlah \(S(t)=\sum_{i=1}^{N(t)}J_i\), dengan jumlah kosong nol, adalah proses Poisson kompaun.</p>
<h4>Rumus &amp; prosedur</h4><p>PGF lonjakan ialah \(G_J(z)=\ln(1-qz)/\ln(1-q)\). Maka \(G_{S(t)}(z)=\exp\{\lambda t[G_J(z)-1]\}=[(1-q)/(1-qz)]^r\), dengan \(r=-\lambda t/\ln(1-q)&gt;0\). Koefisiennya memberi \(\Pr(S(t)=n)=\Gamma(n+r)[\Gamma(r)n!]^{-1}(1-q)^r q^n\), \(n\ge0\), yakni NBD. Akibatnya, \(\mathbb E S=rq/(1-q)\) dan \(\operatorname{Var}S=rq/(1-q)^2\). Untuk proses independen, superposisi Poisson berlaju \(\lambda_j\) berlaju total \(\sum_j\lambda_j\); tanda sumber lonjakan dipilih sebanding dengan lajunya.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil \(q=1/2\) dan \(\lambda t=2\ln2\), sehingga \(r=2\). Peluang tepat tiga lonjakan total ialah \(\Pr(S=3)=\binom{4}{3}(1/2)^2(1/2)^3=1/8=0{,}125\). Rataan totalnya \(2\), sesuai \(rq/(1-q)\).</p>
<h4>Batas Cakupan</h4><p>Proses Poisson dasar dirujuk ke Buku 26; Markov kontinu ke Buku 30. Aplikasi aktuaria dan risiko asuransi lanjut dibahas di Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan penandaan lonjakan dengan PGF, serta menunjukkan NBD sebagai hukum jumlah acak lonjakan, bukan banyaknya kedatangan Poisson semata.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan \(N(t)\) dengan \(S(t)\): yang pertama menghitung kedatangan, yang kedua menjumlahkan ukuran lonjakan. Perhatikan tanda minus pada parameter logaritmik dan bahwa \(r=-\lambda t/\ln(1-q)\), bukan \(\lambda t\). Rumus NBD di sini menghitung kegagalan sebelum \(r\) keberhasilan, dengan peluang \(q\) pada faktor pangkat \(n\).</p>
  </details>

  <details>
  <summary><h3>D. Distribusi nilai pada sumbu bulat non-negatif dan cara menghitung P(X(t) = k) kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: distribusi nilai pada sumbu bulat non-negatif dan cara menghitung p(x(t) = k) kecil.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menentukan peluang nilai kecil proses Poisson kompaun pada kisi bilangan bulat tak-negatif, serta menjelaskan bagaimana superposisi proses Poisson membentuk laju gabungan dan distribusi lonjakan.</p>
<h4>Poin bahasan</h4><ul><li>Representasi \(X(t)=\sum_{i=1}^{N(t)}Y_i\), dengan peluang massa melalui koefisien fungsi pembangkit.</li><li>Rekursi peluang \(p_k(t)\) dari laju kedatangan dan distribusi ukuran lonjakan.</li><li>Superposisi proses independen: laju bertambah, sedangkan jenis lonjakan bercampur menurut bobot laju.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil \(N(t)\sim\mathrm{Poisson}(\lambda t)\), \(\lambda&gt;0\), dan lonjakan i.i.d. \(Y_i\in\mathbb Z_{\ge0}\), independen dari \(N\), dengan \(q_j=P(Y=j)\). Tetapkan \(X(t)=\sum_{i=1}^{N(t)}Y_i\), jumlah kosong nol, dan \(p_k(t)=P(X(t)=k)\). Asumsikan \(q_0=0\) agar kedatangan nol tidak mengubah proses.</p>
<h4>Rumus &amp; prosedur</h4><p>Fungsi pembangkit peluangnya \(G_t(z)=\mathbb E[z^{X(t)}]=\exp\{\lambda t(Q(z)-1)\}\), \(Q(z)=\sum_{j\ge1}q_jz^j\); maka \(p_k(t)=[z^k]G_t(z)\). Dari \(G'_t=\lambda(Q-1)G_t\), \(p'_k=\lambda(\sum_{j=1}^kq_jp_{k-j}-p_k)\), dengan \(p_0(0)=1\), \(p_{k&gt;0}(0)=0\). Untuk proses independen berlaju \(\lambda_r\), superposisinya berlaju \(\Lambda=\sum_r\lambda_r\), dengan peluang jenis \(r\) sebesar \(\lambda_r/\Lambda\).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan \(\lambda t=0{,}4\), dan \(P(Y=1)=P(Y=2)=1/2\). Untuk \(X(t)=2\), kemungkinan ialah satu lonjakan 2 atau dua lonjakan 1. Jadi \(p_2=e^{-0,4}(0,4\cdot0,5+(0,4)^2(0,5)^2/2)=0,22e^{-0,4}\approx0,14747\). Latihan: hitung \(p_0=e^{-0,4}\approx0,67032\).</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan fungsi pembangkit, konvolusi distribusi diskret, dan penandaan proses Poisson; ia menghubungkan superposisi dengan model jumlah klaim berfrekuensi Poisson.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan peluang \(X(t)=k\) dengan peluang tepat \(k\) kedatangan: ukuran lonjakan dapat melebihi satu. Jangan mengabaikan kontribusi beberapa lonjakan, atau menjumlahkan laju tanpa asumsi independensi.</p>
  </details>

  <details>
  <summary><h3>E. Rekursi dasar Panjer pada tingkat pengantar untuk distribusi hitung Poisson kompaun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: rekursi dasar panjer pada tingkat pengantar untuk distribusi hitung poisson kompaun.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Memahami bagaimana superposisi proses Poisson menghasilkan laju gabungan, lalu menghitung distribusi jumlah klaim diskret melalui rekursi Panjer untuk kasus Poisson kompaun.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi proses Poisson independen dengan laju \(\lambda_r\) memiliki laju total \(\lambda=\sum_r\lambda_r\).</li><li>Penandaan setiap kedatangan dengan lonjakan acak independen membentuk jumlah kompaun.</li><li>Rekursi Panjer untuk frekuensi Poisson menghubungkan peluang agregat \(p_k\) dengan peluang ukuran lonjakan \(f_j\).</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett dan Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan \(N(t)\sim\mathrm{Poisson}(\lambda t)\), \(\lambda>0\), dan ukuran lonjakan \(X_i\) saling bebas, identik, serta bebas dari \(N\), dengan \(X_i\in\{1,2,\ldots\}\) dan \(\Pr(X_i=j)=f_j\). Definisikan \(S(t)=\sum_{i=1}^{N(t)}X_i\), dengan jumlah kosong nol, serta \(p_k(t)=\Pr(S(t)=k)\).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk \(t\) tetap, tulis \(\mu=\lambda t\). Fungsi pembangkit peluangnya \(P(z)=\exp\{\mu(F(z)-1)\}\), dengan \(F(z)=\sum_{j\ge1}f_jz^j\). Dari \(P'(z)=\mu F'(z)P(z)\), samakan koefisien \(z^{k-1}\): \(p_0=e^{-\mu}\) dan \(p_k=\frac{\mu}{k}\sum_{j=1}^{k}j f_jp_{k-j}\), \(k\ge1\). Hitung berurutan; peluang \(f_j\) yang tidak tercantum bernilai nol.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil \(\mu=1\), \(f_1=f_2=1/2\), dan \(f_j=0\) untuk \(j\ge3\). Maka \(p_0=e^{-1}\), \(p_1=\tfrac12e^{-1}\), serta \(p_2=\tfrac12(\tfrac12p_1+2\cdot\tfrac12p_0)=\tfrac58e^{-1}\). Jadi \(\Pr(S\le2)=\tfrac{17}{8e}\approx0{,}78174\). Periksa bahwa \(p_2\approx0{,}22992\).</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; proses Markov kontinu ke Buku 30. Penetapan premi, cadangan, dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Superposisi menjelaskan penggabungan sumber kedatangan, sedangkan distribusi lonjakan menentukan hukum agregat. Rekursi mengubah hubungan fungsi pembangkit menjadi algoritme peluang diskret.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai \(p_0=1\): peluang tanpa lonjakan ialah \(e^{-\mu}\). Jangan memasukkan \(j=0\) sebagai ukuran lonjakan positif atau menghilangkan faktor \(j\). Pastikan asumsi kebebasan dan indeks \(k-j\) dipenuhi.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan ketepatan aproksimasi Poisson biasa versus Pólya–Aeppli pada data bergerombol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F: perbandingan ketepatan aproksimasi poisson biasa versus pólya–aeppli pada data bergerombol.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab F.</p>
  <h4>Tujuan</h4><p>Menilai kapan model Poisson biasa meremehkan peluang lonjakan agregat akibat pengelompokan, serta membandingkannya secara kuantitatif dengan model Pólya–Aeppli.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi proses Poisson independen berintensitas λᵢ menghasilkan proses Poisson berintensitas Σλᵢ.</li><li>Penandaan peristiwa dengan ukuran lonjakan acak menghasilkan proses Poisson kompaun.</li><li>Lompatan geometrik memberi distribusi Pólya–Aeppli; bandingkan rerata, varians, dan peluang massa.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett dan Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) berdistribusi Poisson(λt), λ&gt;0, dan ukuran lonjakan Jᵢ saling bebas, juga bebas dari N, dengan P(Jᵢ=k)=p(1−p)ᵏ⁻¹, k∈{1,2,…}, 0&lt;p≤1. Tetapkan S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Jᵢ. Maka S(t) berdistribusi Pólya–Aeppli; model Poisson biasa untuk total memakai rerata yang sama, λt/p.</p>
<h4>Rumus &amp; prosedur</h4><p>Fungsi pembangkit peluang S(t) ialah exp{λt[G(z)−1]}, dengan G(z)=pz/[1−(1−p)z]. Untuk n≥1, P(S(t)=n)=e⁻ˡᵗ Σⱼ₌₁ⁿ (λt)ʲ/j! · C(n−1,j−1)pʲ(1−p)ⁿ⁻ʲ; P(S=0)=e⁻ˡᵗ. Bandingkan dengan e⁻ᵐᵐⁿ/n!, m=λt/p. Varians kompaun λt(2−p)/p² melebihi reratanya λt/p bila p&lt;1.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λt=2 dan p=1/2; rerata total m=4. Pólya–Aeppli memberi P(S=0)=e⁻²≈0,1353 dan P(S=1)=e⁻²(2)(1/2)=e⁻²≈0,1353? Koreksi: untuk n=1, peluangnya e⁻²·2·1/2=0,1353. Poisson(4) memberi P(0)=e⁻⁴≈0,0183 dan P(1)=4e⁻⁴≈0,0733. Jadi peluang nol pada model kompaun sekitar 7,39 kali peluang Poisson biasa.</p>
<h4>Batas Cakupan</h4><p>Dasar Poisson dirujuk ke Buku 26; Markov kontinu ke Buku 30; aktuaria dan risiko asuransi lanjut ke Matematika Keuangan. Pembahasan ini mengasumsikan laju konstan dan ukuran lonjakan geometrik.</p>
<h4>Keterkaitan</h4><p>Superposisi menjelaskan penggabungan arus kejadian, sedangkan penandaan memperluasnya menjadi lonjakan acak. Model ini menghubungkan proses Poisson dengan distribusi hitungan berekor dan berkelompok.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan laju klaster λ dengan rerata total λ/p. Poisson pembanding harus disetarakan reratanya; kesetaraan rerata tidak menyamakan varians atau peluang nol. Pastikan pula dukungan J dimulai dari 1, bukan 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Kasus Khusus Ukuran Lonjakan Kontinu</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang kasus khusus ukuran lonjakan kontinu beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Ukuran lonjakan Eksponensial(β): fungsi kepadatan dengan deret fungsi Bessel termodifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: ukuran lonjakan eksponensial(β): fungsi kepadatan dengan deret fungsi bessel termodifikasi.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Menurunkan hukum proses Poisson kompaun berukuran lonjakan eksponensial, termasuk atom di nol dan kepadatan kontinu berbentuk deret Bessel termodifikasi; memahami peran superposisi dalam menggabungkan proses independen.</p>
<h4>Poin bahasan</h4><ul><li>Pengondisian pada banyaknya kejadian: hukum campuran Poisson atas jumlah lonjakan.</li><li>Konvolusi gamma untuk jumlah n lonjakan dan pemisahan massa di nol dari bagian kontinu.</li><li>Identitas deret Bessel termodifikasi jenis pertama I₁ dan pemeriksaan normalisasi.</li><li>Superposisi proses Poisson independen serta makna penggabungan laju.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil N(t) proses Poisson laju λ&gt;0, dan lonjakan Yᵢ iid, independen dari N, dengan kepadatan f(y)=βe<sup>−βy</sup>, y&gt;0, β&gt;0. Untuk S(t)=∑<sub>i=1</sub><sup>N(t)</sup>Yᵢ, dengan jumlah kosong nol, berlaku P(S(t)=0)=e<sup>−λt</sup>; untuk t&gt;0, bagian kontinu berada pada x&gt;0.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika N(t)=n≥1, S(t) berdistribusi Gamma(n,β), berkepadatan βⁿx<sup>n−1</sup>e<sup>−βx</sup>/(n−1)!. Kalikan dengan P(N(t)=n), lalu jumlahkan: f<sub>S(t)</sub>(x)=e<sup>−λt−βx</sup>∑<sub>n=1</sub><sup>∞</sup>(λt)ⁿβⁿx<sup>n−1</sup>/[n!(n−1)!]=e<sup>−λt−βx</sup>√(λtβ/x) I₁(2√(λtβx)), x&gt;0. Identitas I₁(z)=∑<sub>k=0</sub><sup>∞</sup>(z/2)<sup>2k+1</sup>/[k!(k+1)!] memberi kesetaraan; atom ditambahkan terpisah. Untuk proses independen berlaju λⱼ, superposisi berlaju ∑λⱼ.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk λt=1, β=2, x=1, diperoleh f<sub>S(t)</sub>(1)=e<sup>−3</sup>∑<sub>n≥1</sub>2ⁿ/[n!(n−1)!]=2e<sup>−3</sup>∑<sub>k≥0</sub>2ᵏ/[k!(k+1)!]≈0,2384. Atom di nol bernilai e<sup>−1</sup>≈0,3679; keduanya bukan nilai kepadatan yang sama.</p>
<h4>Batas Cakupan</h4><p>Proses Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Aplikasi aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan pencampuran distribusi, konvolusi gamma, fungsi khusus, dan superposisi. Transformasi Laplace memberi pemeriksaan alternatif: E[e<sup>−sS(t)</sup>]=exp{λt(β/(β+s)−1)}, s≥0.</p>
<h4>Kesalahan umum</h4><p>Jangan menghilangkan atom e<sup>−λt</sup>, memasukkan x=0 ke rumus kepadatan, atau menukar parameter laju β dengan skala 1/β. Superposisi menjumlahkan laju, bukan parameter lonjakan; lonjakan gabungan tetap harus ditentukan menurut proses asalnya.</p>
  </details>

  <details>
  <summary><h3>B. Ukuran lonjakan Gamma(α, β) dan kestabilan konvolusi n-lipat menjadi Gamma(nα, β)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: ukuran lonjakan gamma(α, β) dan kestabilan konvolusi n-lipat menjadi gamma(nα, β).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan kestabilan konvolusi ukuran lonjakan Gamma dan menghubungkannya dengan jumlah acak pada proses Poisson kompaun serta superposisi.</p>
<h4>Poin bahasan</h4><ul><li>Parameterisasi Gamma(shape α, rate β) dan syarat α,β&gt;0.</li><li>Konvolusi n peubah Gamma independen dengan parameter sama.</li><li>Jumlah lonjakan bersyarat pada banyak kejadian Poisson.</li><li>Superposisi proses Poisson independen dan laju gabungannya.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk α,β&gt;0, X~Gamma(α,β) bermakna f(x)=β^α x^(α−1)e^(−βx)/Γ(α), x&gt;0. Ambil X₁,…,Xₙ saling independen dengan hukum ini; Sₙ=ΣᵢXᵢ. Proses kompaun ditulis Y(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ, dengan N(t)~Poisson(λt), λ&gt;0, dan lonjakan independen dari N.</p>
<h4>Rumus &amp; prosedur</h4><p>Transformasi Laplace X adalah (β/(β+s))^α, s≥0. Karena independensi, transformasi Sₙ ialah hasil kali n faktor, (β/(β+s))^(nα), sehingga Sₙ~Gamma(nα,β). Bersyarat N(t)=n, Y(t)~Gamma(nα,β) untuk n≥1; jika n=0, Y(t)=0. Maka E[Y(t)]=λtα/β. Untuk proses Poisson independen berlaju λⱼ, superposisinya berlaju Σⱼλⱼ.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan Xᵢ~Gamma(2,3) dan N(t)~Poisson(2). Untuk tepat tiga lonjakan, jumlahnya Gamma(6,3), dengan rataan 6/3=2 dan varians 6/3²=2/3. Tanpa pengondisian, E[Y(t)]=2·2/3=4/3; jadi jawaban numeriknya 4/3.</p>
<h4>Batas Cakupan</h4><p>Teori Poisson dasar dirujuk ke Buku 26, Markov kontinu ke Buku 30, sedangkan aktuaria dan risiko asuransi lanjut ke Matematika Keuangan. Di sini fokus pada hukum lonjakan Gamma dan superposisi.</p>
<h4>Keterkaitan</h4><p>Hasil ini memakai transformasi Laplace dan sifat penjumlahan peubah bebas; ia menjadi contoh ukuran lonjakan kontinu dalam proses Poisson kompaun.</p>
<h4>Kesalahan umum</h4><p>Jangan mencampur parameter laju β dengan skala 1/β, menganggap jumlah lonjakan selalu Gamma (kasus N=0 memberi massa di nol), atau menjumlahkan bentuk tanpa asumsi independensi.</p>
  </details>

  <details>
  <summary><h3>C. Ukuran lonjakan Normal dan sifat simetri proses Poisson kompaun bertanda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: ukuran lonjakan normal dan sifat simetri proses poisson kompaun bertanda.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan hukum, momen, dan simetri proses Poisson kompaun dengan lonjakan Normal, serta menjelaskan bagaimana superposisi proses independen menghasilkan proses bertanda yang tetap kompaun-Poisson.</p>
<h4>Poin bahasan</h4><ul><li>Transformasi karakteristik jumlah lonjakan melalui pengondisian pada banyaknya kedatangan.</li><li>Simetri jumlah lonjakan dari simetri tanda Normal, termasuk massa peluang di nol.</li><li>Superposisi: laju dijumlahkan; distribusi tanda mengikuti campuran berbobot laju.</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) adalah proses Poisson laju λ&gt;0 dan J₁,J₂,… adalah lonjakan i.i.d. Normal(μ,σ²), σ&gt;0, independen dari N. Definisikan X(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Jᵢ, dengan jumlah kosong nol. Untuk μ=0, ukuran lonjakan simetris terhadap nol; X(t) juga simetris, tetapi memiliki atom e⁻λᵗ di nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan φJ(u)=exp(iuμ−σ²u²/2), pengondisian pada N(t) memberi φX(t)(u)=exp{λt[φJ(u)−1]}. Maka E[X(t)]=λtμ dan Var[X(t)]=λt(σ²+μ²). Jika μ=0, φX(t)(u)=exp{λt[exp(−σ²u²/2)−1]}, fungsi genap yang membuktikan simetri. Untuk proses independen dengan laju λₖ dan hukum tanda Fₖ, superposisi memiliki laju Λ=∑λₖ dan hukum tanda ∑(λₖ/Λ)Fₖ.</p>
<h4>Contoh &amp; latihan</h4><p>Dua proses independen masing-masing berlaju 2 dan 3 per satuan waktu, dengan lonjakan Normal(0,1). Pada t=2, superposisinya berlaju 5; jumlah lonjakan ber-mean 0 dan varians 5·2·1=10. Jadi simpangan bakunya √10≈3,162; peluang tepat nol mencakup kasus tanpa kedatangan, sebesar e⁻¹⁰≈0,0000454.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibatasi pada Matematika Keuangan. Tidak dibahas inferensi parameter atau aproksimasi difusi.</p>
<h4>Keterkaitan</h4><p>Hasil ini menghubungkan penandaan dan superposisi Poisson dengan fungsi karakteristik, momen, serta distribusi campuran. Simetri berguna untuk memeriksa konsistensi model, bukan untuk menyimpulkan bahwa X(t) Normal.</p>
<h4>Kesalahan umum</h4><p>Jangan menyatakan X(t) Normal: ia campuran atas N(t), dengan atom di nol. Jangan memakai Var[X(t)]=λtσ² saat μ≠0; suku μ² wajib. Laju superposisi dijumlahkan, sedangkan hukum tanda dirata-ratakan berbobot laju.</p>
  </details>

  <details>
  <summary><h3>D. Ukuran lonjakan Seragam(a, b) dan perhitungan momen eksak serta koefisien variasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: ukuran lonjakan seragam(a, b) dan perhitungan momen eksak serta koefisien variasi.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menurunkan momen eksak proses Poisson kompaun dengan lonjakan seragam, menghitung koefisien variasinya, serta menjelaskan dampak superposisi proses independen.</p>
<h4>Poin bahasan</h4><ul><li>Momen lonjakan: E[X]=(a+b)/2 dan E[X²]=(a²+ab+b²)/3.</li><li>Untuk jumlah S(t), E[S(t)]=λtE[X] dan Var[S(t)]=λtE[X²].</li><li>Koefisien variasi (CV) membandingkan simpangan baku dengan rerata; nilainya bergantung pada λt.</li><li>Superposisi proses Poisson independen berintensitas λᵢ menghasilkan intensitas total Σλᵢ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil a,b∈ℝ dengan 0≤a&lt;b, λ&gt;0, dan t&gt;0. Misalkan N(t) proses Poisson homogen berintensitas λ. Lonjakan X₁,X₂,… saling bebas, identik, independen dari N, dan berdistribusi Seragam(a,b). Definisikan S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ, dengan jumlah nol bernilai 0. CV didefinisikan sebagai √Var[S(t)]/E[S(t)]; asumsi a≥0 menjamin rerata positif.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk X seragam, integrasi kerapatan 1/(b−a) memberi m₁=(a+b)/2 dan m₂=(b³−a³)/(3(b−a))=(a²+ab+b²)/3. Dengan mengondisikan pada N(t), E[S(t)]=λtm₁. Hukum varians total memberi Var[S(t)]=λt Var(X)+λt m₁²=λtm₂. Maka CV=√[m₂/(λt m₁²)]=√[4(a²+ab+b²)/(3λt(a+b)²)]. Untuk beberapa proses independen, intensitas superposisi adalah Σλᵢ; bila semua memakai hukum lonjakan sama, rumus berlaku dengan λ diganti Σλᵢ.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil a=1, b=3, λ=2, t=4. Diperoleh m₁=2, m₂=13/3, sehingga E[S(4)]=16 dan Var[S(4)]=104/3. Jadi CV=√(104/3)/16=√(13/6)/8≈0,368. Verifikasi bahwa peluang N(4)=0 tidak mengubah rumus momen tak bersyarat tersebut.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penerapan aktuaria dan risiko asuransi lanjut dibahas di Matematika Keuangan. Bahasan ini berfokus pada momen agregat, bukan distribusi penuh S(t) atau penaksiran parameter.</p>
<h4>Keterkaitan</h4><p>Rumus momen menghubungkan distribusi lonjakan dengan agregasi acak. Superposisi menjelaskan penggabungan arus kejadian, sedangkan penandaan Poisson dapat memodelkan kelas lonjakan berlainan.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Var(X), bukan E[X²], sebagai pengali λt untuk varians S(t); mengabaikan peluang N(t)=0; atau menjumlahkan varians lonjakan tanpa memasukkan variasi jumlah kejadian. CV juga tak terdefinisi jika rerata nol.</p>
  </details>

  <details>
  <summary><h3>E. Strategi menghitung peluang ekor P(X(t) > c) dengan kondisioning pada N(t) = n</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: strategi menghitung peluang ekor p(x(t) > c) dengan kondisioning pada n(t) = n.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Menghitung peluang ekor proses Poisson kompaun dengan memisahkan variasi jumlah lonjakan dari variasi besar lonjakan, lalu merakit peluang bersyarat menjadi peluang tak bersyarat.</p>
<h4>Poin bahasan</h4><ul><li>Distribusi bersyarat jumlah lonjakan: \(N(t)\sim\operatorname{Pois}(\lambda t)\).</li><li>Jumlah \(n\) lonjakan berdistribusi sebagai konvolusi \(F^{*n}\), dengan \(F^{*0}=\delta_0\).</li><li>Ekor campuran: \(P(X(t)>c)=\sum_{n\ge0}P(N(t)=n)P(S_n>c)\).</li><li>Perhitungan numerik melalui fungsi distribusi jumlah lonjakan atau konvolusi.</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil \(\lambda,t\ge0\), lonjakan i.i.d. \(Y_i\ge0\) berdistribusi \(F\), independen dari \(N(t)\sim\operatorname{Pois}(\lambda t)\). Definisikan \(S_n=\sum_{i=1}^nY_i\), \(S_0=0\), dan \(X(t)=S_{N(t)}\). Untuk \(c\in\mathbb R\), gunakan \(q_n(c)=P(S_n>c)\); asumsi nonnegativitas memastikan model ukuran lonjakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hukum probabilitas total memberi \(P(X(t)>c)=\sum_{n=0}^{\infty}e^{-\lambda t}(\lambda t)^nq_n(c)/n!\). Tetapkan \(q_0(c)=\mathbf1_{\{0>c\}}\); untuk \(n\ge1\), \(q_n(c)=\int\mathbf1_{\{y_1+\cdots+y_n>c\}}\prod_{i=1}^nF(dy_i)\). Hitung suku hingga galat ekor Poisson terkendali, atau gunakan \(q_n=1-F^{*n}(c)\).</p>
<h4>Contoh &amp; latihan</h4><p>Jika \(N(t)\) berparameter \(2\) dan \(Y_i\sim\mathrm{Exp}(1)\), maka bersyarat \(N(t)=2\), \(X(t)\sim\mathrm{Gamma}(2,1)\). Untuk \(c=2\), \(P(X(t)>2\mid N(t)=2)=e^{-2}(1+2)=3e^{-2}\approx0{,}4060\). Latihan: turunkan \(q_1(2)\); hasilnya \(e^{-2}\approx0{,}1353\).</p>
<h4>Batas Cakupan</h4><p>Distribusi Poisson dasar dirujuk ke Buku 26; Markov kontinu ke Buku 30. Penetapan premi, cadangan, dan risiko asuransi lanjut berada di Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Kondisioning menghubungkan proses Poisson dengan konvolusi distribusi lonjakan; superposisi beberapa sumber Poisson dapat ditangani dengan menggabungkan laju dan menandai sumber lonjakan.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti \(P(S_n>c)\) dengan \(P(Y_1>c)\) saat \(n>1\), mengabaikan atom \(S_0=0\), atau menjumlahkan peluang bersyarat tanpa bobot Poisson. Periksa pula apakah ekor memakai \(>\) atau \(\ge\), khususnya bila \(F\) memiliki atom.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Superposisi Proses Poisson Homogen</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang superposisi proses poisson homogen beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Definisi superposisi N(t) = N_1(t) + N_2(t) + … + N_m(t) dari proses bebas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: definisi superposisi n(t) = n_1(t) + n_2(t) + … + n_m(t) dari proses bebas.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Menjelaskan kapan superposisi proses Poisson homogen yang saling bebas tetap merupakan proses Poisson, serta menentukan laju dan distribusi hitungannya.</p>
<h4>Poin bahasan</h4><ul><li>Penjumlahan hitungan pada setiap waktu dan independensi proses penyusun.</li><li>Laju total sebagai jumlah laju individual: λ = ∑ᵢ₌₁ᵐ λᵢ.</li><li>Distribusi hitungan pada interval dan independensi kenaikan superposisi.</li><li>Peluang sebuah kejadian berasal dari proses ke-i, bersyarat pada satu kejadian: λᵢ/λ, untuk λ &gt; 0.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993), bagian Superposition.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk t ≥ 0, misalkan Nᵢ(t), i = 1,…,m, proses Poisson homogen dengan laju konstan λᵢ ≥ 0, saling bebas sebagai proses. Definisikan N(0)=0 dan N(t)=∑ᵢ₌₁ᵐNᵢ(t). Laju total λ=∑ᵢ₌₁ᵐλᵢ. Proses berlangsung pada waktu kontinu; bila λ=0, semua proses nol hampir pasti.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk 0 ≤ s &lt; t, kenaikan ΔN=N(t)−N(s)=∑ᵢΔNᵢ. Kenaikan penyusun saling bebas dan ΔNᵢ berdistribusi Poisson(λᵢ(t−s)); perkalian fungsi pembangkit peluang memberi GΔN(z)=∏ᵢ exp[λᵢ(t−s)(z−1)]=exp[λ(t−s)(z−1)]. Jadi ΔN berdistribusi Poisson(λ(t−s)). Kenaikan pada interval tak tumpang-tindih independen karena masing-masing proses memiliki sifat itu dan proses-prosesnya bebas. Maka N adalah proses Poisson homogen berlaju λ.</p>
<h4>Contoh &amp; latihan</h4><p>Dua loket menerima kedatangan bebas dengan laju λ₁=2 dan λ₂=3 pelanggan per jam. Selama satu jam, laju gabungan λ=5, sehingga P(N(1)=0)=e⁻⁵≈0,006738. Jawaban numerik: peluang tak ada kedatangan sekitar 0,6738%.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Pembahasan ini tidak mencakup aktuaria atau risiko asuransi lanjut, yang dirujuk ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Superposisi menggabungkan sumber kejadian independen; peluang λᵢ/λ memberi dasar penandaan asal kejadian. Hasil ini menjadi landasan bagi proses Poisson bertanda dan proses kompaun, tetapi tidak menyatakan bahwa besar dampak tiap kejadian ikut dijumlahkan.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap laju gabungan sebagai hasil kali laju, atau menyimpulkan sifat Poisson hanya dari kesamaan distribusi marginal tanpa independensi proses. Pastikan laju konstan dan sumber independen; proses yang saling bergantung umumnya tidak memenuhi kesimpulan ini.</p>
  </details>

  <details>
  <summary><h3>B. Bukti distribusi jumlah melalui MGF dan sifat inkrement bebas stasioner</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: bukti distribusi jumlah melalui mgf dan sifat inkrement bebas stasioner.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Membuktikan dengan fungsi pembangkit momen (MGF) bahwa superposisi proses Poisson homogen independen berdistribusi Poisson, lalu memeriksa inkremen bebas dan stasionernya sebagai dasar bagi proses Poisson kompaun.</p>
<h4>Poin bahasan</h4><ul><li>MGF jumlah cacah independen adalah hasil kali MGF masing-masing proses.</li><li>Parameter proses superposisi ialah jumlah laju: Λ=∑ᵢλᵢ.</li><li>Distribusi inkremen pada interval sepanjang h bergantung pada h, bukan pada waktu awal.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan Nᵢ(t), i=1,…,m, proses Poisson homogen saling independen dengan laju λᵢ&gt;0, t≥0, dan N(t)=∑ᵢNᵢ(t). Untuk proses kompaun, C(t)=∑ⱼ₌₁ᴺ⁽ᵗ⁾Xⱼ, dengan Xⱼ i.i.d., independen dari N, serta Mₓ(θ)=E[e^(θX)] ada pada lingkungan nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk θ riil, E[e^(θN(t))]=∏ᵢexp{λᵢt(e^θ−1)}=exp{Λt(e^θ−1)}, MGF Poisson(Λt); jadi N(t)~Poisson(Λt). Jika 0≤s&lt;t, N(t)−N(s)=∑ᵢ[Nᵢ(t)−Nᵢ(s)]~Poisson(Λ(t−s)). Inkremen pada selang saling lepas bebas karena demikian untuk tiap Nᵢ dan proses-prosesnya independen. Maka N berinkremen bebas dan stasioner. Untuk kompaun, E[e^(θC(t))]=exp{Λt(Mₓ(θ)−1)} bila MGF mark ada.</p>
<h4>Contoh &amp; latihan</h4><p>Dua aliran independen berlaju 2 dan 3 kejadian per jam. Dalam 1,5 jam, Λ=5 dan μ=7,5; peluang total tepat dua kejadian ialah e^(−7,5)7,5²/2!=0,01555 (dibulatkan). Verifikasi dengan mengalikan MGF kedua aliran.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas di Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Superposisi menggabungkan sumber kejadian; penandaan dapat mengidentifikasi asal tiap kejadian. MGF kompaun menghubungkan laju kedatangan dengan distribusi besar mark.</p>
<h4>Kesalahan umum</h4><p>Jangan menjumlahkan laju tanpa asumsi independensi dan homogenitas. Inkremen bebas bukan berarti nilai N(s) dan N(t) bebas. Pada proses kompaun, jangan menyamakan cacah N(t) dengan total mark C(t).</p>
  </details>

  <details>
  <summary><h3>C. Laju gabungan Λ = λ_1 + λ_2 + … + λ_m dan validitas syarat independensi antar-sumber</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: laju gabungan λ = λ_1 + λ_2 + … + λ_m dan validitas syarat independensi antar-sumber.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan laju superposisi proses Poisson homogen dan menguji syarat independensi yang menjamin hasilnya tetap Poisson.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi menghitung seluruh kejadian dari sumber-sumber berbeda.</li><li>Untuk laju λᵢ, laju gabungan Λ=∑ᵢ₌₁ᵐλᵢ.</li><li>Independensi proses mencegah kejadian serentak dengan peluang positif.</li><li>Sumber: Ross (2019, §5.4.2); Resnick (2005, Bab 4); Grimmett dan Stirzaker (2020, Bab 5–6); Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada ruang waktu t≥0, misalkan Nᵢ(t), i=1,…,m, adalah proses Poisson homogen dengan laju tetap λᵢ≥0. Asumsikan proses-proses saling independen, memiliki kenaikan independen dan stasioner, serta Nᵢ(0)=0. Definisikan N(t)=∑ᵢNᵢ(t); Λ=∑ᵢλᵢ.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk s<t, kenaikan N(t)−N(s)=∑ᵢXᵢ, dengan Xᵢ saling independen dan Xᵢ~Pois(λᵢ(t−s)). Konvolusi Poisson memberi N(t)−N(s)~Pois(Λ(t−s)); kenaikan pada interval tak tumpang tindih juga independen. Jadi N adalah Poisson homogen berlaju Λ. Ekuivalen, fungsi pembangkit peluangnya exp[Λ(t−s)(z−1)]. Independensi antarsumber esensial: laju marginal saja tidak menentukan hukum jumlah bila sumber bergantung.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga sumber independen berlaju 2, 3, dan 1 kejadian per jam memberi Λ=6. Peluang tepat 4 kejadian gabungan dalam satu jam ialah P{N(1)=4}=e⁻⁶6⁴/4!=54e⁻⁶≈0,13385. Jawaban numerik terverifikasi: sekitar 13,385%.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas di Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Superposisi berkaitan dengan penandaan: pada setiap kejadian gabungan, peluang berasal dari sumber i adalah λᵢ/Λ (jika Λ&gt;0). Ini mendasari penguraian kembali proses gabungan.</p>
<h4>Kesalahan umum</h4><p>Jangan menjumlahkan laju untuk sumber yang bergantung tanpa pembuktian; jangan pula menganggap peluang sumber i pada suatu kejadian sama, kecuali semua λᵢ sama. Laju berdimensi waktu⁻¹, sedangkan Λt tak berdimensi.</p>
  </details>

  <details>
  <summary><h3>D. Peluang bahwa kedatangan berikutnya berasal dari sumber ke-i: λ_i / Λ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: peluang bahwa kedatangan berikutnya berasal dari sumber ke-i: λ_i / λ.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menurunkan peluang bahwa kedatangan pertama setelah waktu pengamatan berasal dari sumber ke-i, serta menjelaskan syarat berlakunya rasio laju λᵢ/Λ pada superposisi proses Poisson homogen.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi sumber Poisson independen tetap merupakan proses Poisson berlaju total Λ.</li><li>Waktu tunggu sumber ke-i dan waktu tunggu minimum berdistribusi eksponensial.</li><li>Identitas peluang: P(sumber i menang)=∫₀∞λᵢe<sup>−Λt</sup>dt=λᵢ/Λ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk i=1,…,m, misalkan Nᵢ(t), t≥0, proses Poisson homogen saling independen dengan laju konstan λᵢ&gt;0. Tetapkan Λ=∑ᵢ₌₁ᵐλᵢ. Dari suatu waktu tetap, Tᵢ adalah waktu tunggu hingga kejadian berikutnya dari sumber i; T=minᵢTᵢ, dan I indeks sumber yang mencapai minimum. Karena distribusi kontinu, peluang seri nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Independensi memberi P(I=i,T∈dt)=P(Tᵢ∈dt)∏ⱼ≠ᵢP(Tⱼ&gt;t)=λᵢe<sup>−λᵢt</sup>∏ⱼ≠ᵢe<sup>−λⱼt</sup>dt=λᵢe<sup>−Λt</sup>dt. Integrasi untuk t≥0 menghasilkan P(I=i)=λᵢ/Λ. Konsistensi: ∑ᵢP(I=i)=1; bahkan P(I=i|T=t)=λᵢ/Λ.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga sensor independen memiliki laju 2, 3, dan 5 kejadian per jam. Peluang kejadian berikutnya berasal dari sensor kedua ialah 3/(2+3+5)=0,3. Verifikasi: peluang ketiga label adalah 0,2+0,3+0,5=1. Latihan: jika laju sensor kedua menjadi 6, jawabannya 6/13≈0,4615.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai dan proses Markov kontinu ke Buku 30. Pembahasan ini tidak mencakup aktuaria atau risiko asuransi lanjut; rujuk Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Rasio ini memberi probabilitas tanda pada proses superposisi dan menghubungkan superposisi dengan penandaan serta penjarangan proses Poisson. Jika kedatangan membawa ukuran klaim acak, proses hasilnya dapat menjadi Poisson kompaun.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai λᵢ/Λ bila laju berubah terhadap waktu, sumber bergantung, atau laju tidak hingga. Rasio bukan peluang sumber i dalam sembarang interval, melainkan peluang label untuk kedatangan berikutnya; gunakan laju bersyarat yang sesuai bila asumsi homogen gagal.</p>
  </details>

  <details>
  <summary><h3>E. Independensi antara jenis sumber pemenang dan waktu antar-kedatangan berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: independensi antara jenis sumber pemenang dan waktu antar-kedatangan berikutnya.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa identitas sumber kedatangan yang menang independen dari waktu tunggu menuju kedatangan gabungan berikutnya, serta menghitung peluang terkait.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi sumber Poisson homogen independen tetap merupakan proses Poisson.</li><li>Laju total adalah jumlah laju sumber; peluang pemenang ditentukan proporsinya.</li><li>Distribusi waktu tunggu berikutnya tidak bergantung pada sumber pemenang.</li><li>Faktorisasi peluang bersama membuktikan independensi, bukan sekadar kesamaan distribusi.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett dan Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan \(N_i(t)\), \(i=1,\ldots,m\), proses Poisson homogen saling independen dengan laju \(0<\lambda_i<\infty\). Definisikan \(\Lambda=\sum_i\lambda_i\). Setelah waktu tetap \(t\), tulis \(W\) untuk waktu hingga kejadian gabungan berikutnya dan \(J\) untuk indeks sumber kejadian itu. Asumsi independensi proses memastikan tidak ada ikatan waktu dengan peluang positif.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk \(s\ge0\), \(\Pr(W>s)=\prod_i e^{-\lambda_i s}=e^{-\Lambda s}\), sehingga \(W\sim\mathrm{Exp}(\Lambda)\). Peluang kejadian sumber \(i\) terjadi pada \((t,t+dt]\), sementara semua sumber belum datang sebelumnya, memberi \(\Pr(J=i,W\in ds)=\lambda_i e^{-\Lambda s}ds\). Karena ini sama dengan \((\lambda_i/\Lambda)\Lambda e^{-\Lambda s}ds\), maka \(\Pr(J=i)=\lambda_i/\Lambda\) dan \(J\) independen dari \(W\).</p>
<h4>Contoh &amp; latihan</h4><p>Tiga sumber memiliki laju 2, 3, dan 5 per jam. Maka \(\Lambda=10\) per jam. Peluang sumber kedua menang dan waktu tunggu melebihi 12 menit (\(0{,}2\) jam) ialah \((3/10)e^{-10(0{,}2)}=0{,}3e^{-2}\approx0{,}0406\). Nilai ini sama dengan hasil kali peluang sumber kedua menang dan peluang tunggu melebihi 12 menit.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai dan proses Markov waktu kontinu ke Buku 30; aplikasi aktuaria serta risiko asuransi lanjut ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini mendasari penandaan (marking) dan penipisan (thinning) proses Poisson, serta pemodelan arus kedatangan dengan beberapa sumber.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan laju total dengan peluang sumber. Peluang sumber \(i\) adalah \(\lambda_i/\Lambda\), sedangkan waktu tunggu berparameter \(\Lambda\). Independensi berlaku di bawah asumsi sumber independen dan laju konstan, bukan untuk laju yang berubah sembarang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Superposisi Proses Poisson Nonhomogen dan Kompaun</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang superposisi proses poisson nonhomogen dan kompaun beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Superposisi proses Poisson nonhomogen dengan fungsi laju kumulatif Λ(t) = Σ Λ_i(t)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: superposisi proses poisson nonhomogen dengan fungsi laju kumulatif λ(t) = σ λ_i(t).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa superposisi hingga proses Poisson nonhomogen independen tetap merupakan proses Poisson nonhomogen, menentukan fungsi laju kumulatifnya, dan menghubungkan kejadian gabungan dengan proses Poisson kompaun bertanda.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi proses independen dan penjumlahan ukuran intensitas pada interval.</li><li>Fungsi laju kumulatif Λ(t) serta laju sesaat λ(t), bila turunan ada.</li><li>Distribusi N(t) dan peluang jumlah kejadian pada interval (s,t].</li><li>Penandaan kejadian dan jumlah kompaun sebagai konteks lanjutan; Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk i=1,…,m, misalkan N_i(t), t≥0, proses Poisson nonhomogen independen dengan Λ_i(0)=0, Λ_i tak menurun dan kontinu kanan, serta N_i(t)~Poisson(Λ_i(t)). Definisikan N(t)=Σ_i N_i(t) dan Λ(t)=Σ_iΛ_i(t). Jika Λ_i absolut kontinu, λ_i=Λ_i′ hampir di mana-mana dan λ=Σ_iλ_i. Proses kompaun bertanda dapat ditulis S(t)=Σ_{k=1}^{N(t)}Y_k, dengan tanda iid yang independen dari N.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk 0≤s&lt;t, kenaikan N(t)−N(s)=Σ_i[N_i(t)−N_i(s)] merupakan jumlah variabel Poisson independen, sehingga berdistribusi Poisson dengan parameter Σ_i[Λ_i(t)−Λ_i(s)]=Λ(t)−Λ(s). Kenaikan pada interval saling lepas tetap independen; jadi N adalah proses Poisson nonhomogen. Akibatnya P(N(t)−N(s)=r)=e^{−ΔΛ}(ΔΛ)^r/r!, r=0,1,…, dengan ΔΛ=Λ(t)−Λ(s).</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ₁(u)=2u dan λ₂(u)=3 untuk u≥0, independen. Pada (1,2], ΔΛ₁=∫₁²2u du=3 dan ΔΛ₂=∫₁²3 du=3, jadi ΔΛ=6. Peluang tepat dua kejadian gabungan ialah e⁻⁶6²/2=18e⁻⁶≈0,04462. Periksa bahwa laju total sesaat pada u adalah 2u+3.</p>
<h4>Batas Cakupan</h4><p>Dasar distribusi Poisson dan sifat proses dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut berada di Matematika Keuangan, bukan subbab ini.</p>
<h4>Keterkaitan</h4><p>Hasil superposisi menyediakan laju total untuk model kedatangan bertanda. Jika tanda Y_k iid dan independen, S(t) menjadi proses Poisson kompaun; distribusinya diperoleh dengan mengondisikan pada N(t).</p>
<h4>Kesalahan umum</h4><p>Jangan menjumlahkan laju sesaat tanpa menjumlahkan Λ_i untuk menghitung peluang interval; jangan menganggap proses bergantung tetap memiliki kenaikan independen. Periksa independensi antarsumber, domain waktu, dan bahwa parameter peluang adalah ΔΛ, bukan λ(t).</p>
  </details>

  <details>
  <summary><h3>B. Superposisi dua proses Poisson kompaun bebas menjadi satu proses kompaun tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: superposisi dua proses poisson kompaun bebas menjadi satu proses kompaun tunggal.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan syarat ketika superposisi dua proses Poisson kompaun bebas kembali menjadi proses kompaun tunggal, serta menentukan laju dan hukum distribusi tanda (mark) gabungannya.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi hitungan Poisson: laju total adalah jumlah laju.</li><li>Hukum mark gabungan sebagai campuran berbobot laju, bukan campuran berbobot sama.</li><li>Verifikasi melalui fungsi pembangkit momen dan sifat inkremen independen.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk i=1,2, misalkan N_i(t), t≥0, proses Poisson homogen berlaju λ_i&gt;0 dan keduanya bebas. Mark X_{ij} iid berdistribusi F_i pada (E,𝔼), bebas dari hitungan dan antarkelompok. Definisikan S_i(t)=Σ_{j=1}^{N_i(t)}X_{ij}; jumlah kosong bernilai 0. Asumsikan mark bernilai hingga hampir pasti.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil N=N_1+N_2 dan S=S_1+S_2. N berinkremen independen Poisson dengan laju λ=λ_1+λ_2. Setiap kedatangan gabungan berasal dari proses i dengan peluang p_i=λ_i/λ; maka mark iid berdistribusi F=p_1F_1+p_2F_2. Jadi S(t)=Σ_{k=1}^{N(t)}Y_k adalah kompaun Poisson. Untuk M_i(θ)=E[e^{θX_i}], log E[e^{θS(t)}]=tΣ_iλ_i(M_i(θ)−1)=tλ(M_Y(θ)−1), bila momen hingga.</p>
<h4>Contoh &amp; latihan</h4><p>Proses 1 berlaju 2 per jam dengan mark tetap 2; proses 2 berlaju 3 per jam dengan mark tetap 1. Dalam 2 jam, N berparameter 10 dan mark gabungan bernilai 2 dengan peluang 2/5, atau 1 dengan peluang 3/5. E[S(2)]=10(2·2/5+1·3/5)=14. Peluang tidak ada kedatangan, sehingga S(2)=0, ialah e⁻¹⁰≈0,0000454.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Pembahasan tidak mencakup valuasi aktuaria atau risiko asuransi lanjut, yang dirujuk ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini menghubungkan superposisi, penandaan, dan proses kompaun; momen agregat diperoleh dari campuran mark dan laju total.</p>
<h4>Kesalahan umum</h4><p>Jangan merata-ratakan F_1 dan F_2 tanpa bobot laju, menganggap mark gabungan tetap satu hukum asal, atau menyimpulkan independensi hanya dari laju. Kebebasan proses dan mark merupakan asumsi penting.</p>
  </details>

  <details>
  <summary><h3>C. Distribusi ukuran campuran (mixture distribution): p_Y = (λ_1 F_1 + λ_2 F_2) / (λ_1 + λ_2)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: distribusi ukuran campuran (mixture distribution): p_y = (λ_1 f_1 + λ_2 f_2) / (λ_1 + λ_2).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan distribusi tanda (ukuran lompatan) pada superposisi dua proses Poisson, serta membedakan bobot laju konstan dan laju bergantung waktu.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju konstan, peluang sumber lompatan 1 adalah λ₁/(λ₁+λ₂), dan sumber 2 adalah λ₂/(λ₁+λ₂).</li><li>Distribusi tanda gabungan merupakan campuran berbobot laju, bukan campuran berbobot sama.</li><li>Jika laju bergantung waktu, bobot campuran pada waktu t ditentukan oleh λᵢ(t)/[λ₁(t)+λ₂(t)].</li><li>Periksa fungsi distribusi campuran, nilai harapan, dan kasus laju nol.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N₁,N₂ proses Poisson independen dengan laju konstan λ₁,λ₂&gt;0. Lompatan dari proses i memiliki tanda Yᵢ berdistribusi Fᵢ pada (S,𝒮), dan tanda-tanda saling bebas serta bebas dari proses kedatangan. Pada superposisi N=N₁+N₂, tanda Y memiliki hukum p_Y(A)=[λ₁F₁(A)+λ₂F₂(A)]/(λ₁+λ₂), A∈𝒮. Untuk tanda real, Fᵢ(y)=P(Yᵢ≤y); rumus berlaku pada setiap y.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam interval kecil Δt, peluang satu kedatangan dari i adalah λᵢΔt+o(Δt), sedangkan peluang dua atau lebih adalah o(Δt). Maka, bersyarat ada satu kedatangan, peluang sumber i menuju λᵢ/(λ₁+λ₂). Hukum total memberi p_Y=Σᵢ[λᵢ/(λ₁+λ₂)]Fᵢ. Jika λᵢ=λᵢ(t), ganti bobot dengan λᵢ(t)/λ(t), λ(t)=Σᵢλᵢ(t), untuk λ(t)&gt;0.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ₁=2, λ₂=3 per jam; F₁ memberi Y=1 pasti dan F₂ memberi Y=3 pasti. Maka P(Y=1)=2/5=0,4, P(Y=3)=3/5=0,6, dan E[Y]=(2·1+3·3)/5=11/5=2,2. Latihan: hitung P(Y≤2); jawabannya 0,4.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30; pemodelan aktuaria dan risiko asuransi lanjut ke Matematika Keuangan. Di sini fokus pada hukum tanda superposisi, bukan valuasi risiko.</p>
<h4>Keterkaitan</h4><p>Campuran ini mengikuti penandaan proses Poisson dan menjadi dasar proses Poisson kompaun, ketika jumlah tanda hingga waktu t membentuk jumlah acak. Untuk intensitas nonhomogen, peluang sumber juga berubah menurut waktu.</p>
<h4>Kesalahan umum</h4><p>Jangan merata-ratakan F₁ dan F₂ tanpa bobot laju. Jangan mencampur laju kedatangan dengan distribusi tanda. Bila λ₁(t)+λ₂(t)=0, bobot sesaat tidak terdefinisi; tidak ada kedatangan pada saat itu, sehingga hukum bersyarat tersebut tidak diperlukan.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan E[X(t)] dan Var(X(t)) pada superposisi kompaun multi-sumber</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: perhitungan e[x(t)] dan var(x(t)) pada superposisi kompaun multi-sumber.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menurunkan dan menggunakan nilai harapan serta varians agregat klaim dari superposisi hingga waktu t, dengan intensitas sumber yang dapat berubah terhadap waktu.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi sumber Poisson nonhomogen yang saling bebas.</li><li>Kontribusi momen tanda pada E[X(t)] dan Var(X(t)).</li><li>Integrasi intensitas dan penjumlahan antarsumber.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk i=1,…,n, N_i(t) ialah proses Poisson nonhomogen bebas dengan laju terukur λ_i(s)≥0, terintegrabel pada [0,t]. Pada waktu kejadian ke-k sumber i, ditambahkan tanda Y_{ik}; tanda-tanda bebas dan identik dalam sumber, bebas dari semua proses, dengan E|Y_{ik}|²&lt;∞. Definisikan X(t)=Σ_i Σ_{k=1}^{N_i(t)}Y_{ik}, m_{1i}=E[Y_{i1}], m_{2i}=E[Y_{i1}²].</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan Λ_i(t)=∫₀ᵗλ_i(s)ds. Bersyarat pada N_i(t)=r, jumlah tanda memiliki harapan r m_{1i} dan varians r(m_{2i}−m_{1i}²). Hukum harapan total memberi E[X_i(t)]=Λ_i(t)m_{1i}; hukum varians total memberi Var[X_i(t)]=Λ_i(t)m_{2i}. Karena sumber bebas, E[X(t)]=Σ_i∫₀ᵗλ_i(s)m_{1i}ds dan Var[X(t)]=Σ_i∫₀ᵗλ_i(s)m_{2i}ds. Perhatikan momen kedua, bukan varians tanda, pada rumus varians agregat.</p>
<h4>Contoh &amp; latihan</h4><p>Dua sumber bebas konstan selama 3 jam: λ₁=2, λ₂=1 per jam. Tanda sumber 1 bermomen E[Y₁]=2, Var(Y₁)=1; sumber 2 bermomen E[Y₂]=1, Var(Y₂)=1. Maka m₂₁=5 dan m₂₂=2. Hasil: E[X(3)]=3(2·2+1·1)=15; Var[X(3)]=3(2·5+1·2)=36.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Aktuaria dan risiko asuransi lanjut, termasuk premi, cadangan, serta ruin, berada di Matematika Keuangan. Di sini fokus pada momen agregat dengan tanda bermomen kedua hingga.</p>
<h4>Keterkaitan</h4><p>Hasil ini menerapkan superposisi dan penandaan proses Poisson serta menghubungkan intensitas kumulatif dengan momen jumlah acak. Ia menjadi dasar analisis agregat klaim dan pendekatan distribusi jumlah.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti m₂ dengan Var(Y): m₂=Var(Y)+(E[Y])². Jangan mengalikan laju total dengan satu distribusi tanda bila hukum tanda sumber berbeda. Penjumlahan varians juga mensyaratkan kebebasan antarsumber; intensitas harus diintegralkan, bukan selalu dikali t.</p>
  </details>

  <details>
  <summary><h3>E. Contoh aplikasi: penggabungan trafik dua kanal sensor dengan distribusi beban berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: contoh aplikasi: penggabungan trafik dua kanal sensor dengan distribusi beban berbeda.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Memodelkan trafik gabungan dua kanal sensor ketika laju kedatangan berubah terhadap waktu dan beban per kejadian berbeda, lalu menghitung momen beban total secara tepat.</p>
<h4>Poin bahasan</h4><ul><li>Untuk kanal independen, intensitas gabungan adalah λ(t)=λ₁(t)+λ₂(t), sehingga N(t) berdistribusi Poisson dengan rerata Λ(t)=∫₀ᵗλ(s)ds.</li><li>Jika beban kejadian kanal j memiliki fungsi pembangkit momen Mⱼ(θ), fungsi pembangkit momen total hingga T ialah exp{∫₀ᵀΣⱼλⱼ(t)[Mⱼ(θ)−1]dt}.</li><li>E[S(T)]=ΣⱼΛⱼ(T)E[Xⱼ] dan Var[S(T)]=ΣⱼΛⱼ(T)E[Xⱼ²]; varians memakai momen kedua, bukan varians tanda.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nⱼ(t) adalah proses Poisson nonhomogen independen dengan intensitas λⱼ(t). Waktu kedatangan ke-k kanal j membawa tanda beban Xⱼₖ, saling bebas dan berdistribusi seperti Xⱼ. Beban kumulatif S(T)=ΣⱼΣₖ₌₁ᴺʲ⁽ᵀ⁾Xⱼₖ; Λⱼ(T)=∫₀ᵀλⱼ(t)dt.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan λⱼ dan hukum Xⱼ; hitung Λⱼ(T), lalu gunakan rumus momen di atas. Untuk peluang atau distribusi S(T), gunakan transformasi pembangkit momen bila tersedia, atau konvolusi bersyarat pada jumlah kedatangan. Superposisi kedatangan tidak menghapus identitas kanal: tanda gabungan mengikuti campuran berbobot intensitas pada waktu t.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam dua jam, λ₁(t)=2t dan λ₂(t)=3 per jam. Beban kanal 1 bernilai 1 atau 3, masing-masing berpeluang 1/2; kanal 2 bernilai 3 atau 7 dengan peluang sama. Maka Λ₁=4, Λ₂=6; E[X₁]=2, E[X₁²]=5; E[X₂]=5, E[X₂²]=29. Jadi E[S]=4·2+6·5=38 dan Var(S)=4·5+6·29=194 satuan beban kuadrat.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; proses Markov kontinu ke Buku 30. Premi, solvabilitas, dan risiko asuransi lanjut berada di Matematika Keuangan. Asumsi utama di sini ialah independensi kanal dan tanda dalam tiap kanal.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan superposisi dan penandaan proses Poisson pada telemetri sensor; hasilnya menjadi dasar estimasi kapasitas, agregasi beban, dan pendekatan simulasi trafik.</p>
<h4>Kesalahan umum</h4><p>Jangan menjumlahkan laju tanpa mengintegrasikannya pada interval, menganggap tanda kedua kanal identik, atau memakai ΛVar(X) sebagai varians majemuk. Rumus varians yang benar adalah ΛE[X²].</p>
  </details>

  <details>
  <summary><h3>F. Uji kesalahan umum: menjumlahkan distribusi tanpa pembobotan laju λ_i</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F: uji kesalahan umum: menjumlahkan distribusi tanpa pembobotan laju λ_i.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab F.</p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan superposisi proses Poisson bertanda dari penjumlahan distribusi tanpa bobot, serta menghitung hukum tanda dan momen proses kompaun secara tepat.</p>
<h4>Poin bahasan</h4><ul><li>Untuk proses independen dengan laju konstan λᵢ, superposisinya berintensitas Λ=Σᵢλᵢ.</li><li>Identitas sumber kejadian bertanda memiliki peluang pᵢ=λᵢ/Λ, bukan 1/m kecuali semua laju sama.</li><li>Jika tanda bernilai Yᵢ, hukum tanda gabungan ialah P(Y∈A)=Σᵢ(λᵢ/Λ)P(Yᵢ∈A); distribusi jumlah peristiwa ditentukan campuran ini.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993), superposisi dan penandaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan Nᵢ(t) independen, Poisson berlaju λᵢ, dan setiap kedatangan proses i membawa tanda Yᵢⱼ dengan hukum Fᵢ. Definisikan N(t)=ΣᵢNᵢ(t) dan S(t)=ΣᵢΣⱼ≤Nᵢ(t)Yᵢⱼ. Maka N berlaju Λ, sedangkan tanda pada kedatangan gabungan berdistribusi F=ΣᵢpᵢFᵢ. Asumsikan tanda independen antarkedatangan dan dari proses hitung.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Λ=Σλᵢ, lalu bobot pᵢ=λᵢ/Λ; bentuk F=ΣpᵢFᵢ sebelum memakai rumus kompaun. Transformasi Laplace S(t): E[e⁻ˢS(t)]=exp{tΛ(E[e⁻ˢY]−1)}. Jika momen ada, E[S(t)]=tΣλᵢE[Yᵢ] dan Var S(t)=tΣλᵢE[Yᵢ²]. Untuk laju λᵢ(t), ganti Λt dengan A(t)=∫₀ᵗΣλᵢ(u)du dan bobot lokal λᵢ(u)/Σλⱼ(u).</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ₁=2, λ₂=3 per satuan waktu; tanda proses 1 selalu 1 dan proses 2 selalu 4. Maka Λ=5, P(Y=4)=3/5, bukan 1/2. Pada t=1, peluang tepat satu kedatangan dan tandanya 4 ialah P(N=1)·3/5=5e⁻⁵·3/5=3e⁻⁵≈0,02021. E[S(1)]=2(1)+3(4)=14. Jawaban akhir: 0,02021 dan 14.</p>
<h4>Batas Cakupan</h4><p>Dasar distribusi Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut, termasuk premi dan agregat klaim, dibatasi pada Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan superposisi, penandaan, dan proses Poisson kompaun. Pembobotan laju menentukan distribusi tanda, lalu transformasi kompaun dan momen memberi ringkasan jumlah agregat.</p>
<h4>Kesalahan umum</h4><p>Jangan merata-ratakan Fᵢ tanpa memeriksa laju: cara itu mengubah peluang jenis kejadian. Jangan pula menyamakan laju total Λ dengan laju tiap sumber. Untuk laju nonhomogen, bobot berubah terhadap waktu; bobot konstan λᵢ/Λ hanya berlaku bila semua λᵢ konstan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Penipisan (Thinning / Decomposition) Proses Poisson</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang penipisan (thinning / decomposition) proses poisson beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Mekanisme penipisan Bernoulli independen dengan peluang penerimaan p tetap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: mekanisme penipisan bernoulli independen dengan peluang penerimaan p tetap.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Menurunkan hukum penipisan Bernoulli pada proses Poisson homogen, membuktikan laju proses hasil, dan menghubungkannya dengan superposisi serta penandaan.</p>
<h4>Poin bahasan</h4><ul><li>Setiap kedatangan diterima independen dengan peluang tetap p∈[0,1]; penolakan berpeluang 1−p.</li><li>Untuk N(t)∼Poisson(λt), banyak kedatangan diterima A(t)|N(t)=n∼Binomial(n,p).</li><li>Transformasi PGF memberi A(t)∼Poisson(pλt); proses diterima dan ditolak saling independen, berlaju pλ dan (1−p)λ.</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993), pembahasan thinning dan superposition.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N={N(t):t≥0} proses Poisson homogen berlaju λ>0. Untuk waktu kedatangan Tᵢ, ambil indikator independen Iᵢ∼Bernoulli(p), juga independen dari N. Definisikan A(t)=∑_{i:Tᵢ≤t}Iᵢ dan R(t)=N(t)−A(t). A dan R masing-masing proses Poisson homogen; keduanya independen.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk s,t≥0, E[z^{A(t)}]=E[(1−p+pz)^{N(t)}]=exp{λt[pz−p]}, sehingga A(t)∼Pois(pλt). Demikian pula R(t)∼Pois((1−p)λt), dan peluang bersama faktor menjadi exp{tλp(z−1)+tλ(1−p)(w−1)}, yang membuktikan independensi. Prosedur: tandai tiap kedatangan secara independen, lalu pisahkan hitungan menurut tanda.</p>
<h4>Contoh &amp; latihan</h4><p>Kedatangan masuk berlaju 8 per jam dan diterima dengan p=0,25. Laju diterima 2 per jam. Peluang tepat 3 penerimaan dalam satu jam ialah e⁻²2³/3!=0,180447…≈0,1804; laju penolakan 6 per jam. Verifikasi bahwa jumlah kedua laju sama dengan 8.</p>
<h4>Batas Cakupan</h4><p>Distribusi dan sifat dasar Poisson dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penetapan peluang konstan dan independen menjadi asumsi, bukan model seleksi bergantung waktu atau riwayat. Aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Penipisan adalah pemisahan proses melalui penandaan; arah kebalikannya, superposisi proses Poisson independen, menghasilkan laju jumlah λ₁+λ₂. Dalam proses Poisson kompaun, tanda atau nilai klaim dapat menjadi mark, tetapi analisis agregatnya memerlukan asumsi tambahan.</p>
<h4>Kesalahan umum</h4><p>Jangan mengubah laju menjadi λ/p: penerimaan mengurangi laju menjadi pλ. Independensi hitungan diterima dan ditolak berlaku di bawah penandaan independen, bukan sekadar karena keduanya memiliki distribusi Poisson. Pastikan p tetap dan tidak bergantung pada waktu, jumlah sebelumnya, atau mark lain.</p>
  </details>

  <details>
  <summary><h3>B. Bukti bahwa N_1(t) ~ Poisson(pλt) dan N_2(t) ~ Poisson((1−p)λt) saling bebas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: bukti bahwa n_1(t) ~ poisson(pλt) dan n_2(t) ~ poisson((1−p)λt) saling bebas.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pemisahan independen setiap kedatangan proses Poisson menurut label Bernoulli menghasilkan dua proses Poisson yang saling bebas, bukan sekadar menghitung nilai harapannya.</p>
<h4>Poin bahasan</h4><ul><li>Asumsi: laju asal λ&gt;0, label tiap kejadian 1 dengan peluang p dan 2 dengan peluang 1−p, independen antarkejadian dan dari proses asal.</li><li>Untuk interval berdurasi t, gunakan N(t)~Poisson(λt) dan distribusi bersyarat (N₁,N₂)|N=(n)~Binomial(n,p) untuk N₁, dengan N₂=n−N₁.</li><li>Faktorkan fungsi pembangkit peluang gabungan menjadi dua fungsi Poisson; ulangi pada interval tak tumpang tindih untuk memperoleh kebebasan proses.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>N(t) menghitung kejadian pada [0,t]. Beri tiap kejadian label 1 atau 2 dengan peluang p dan 1−p. Nᵢ(t) menghitung kejadian berlabel i; λ adalah laju asal, sedangkan λ₁=pλ dan λ₂=(1−p)λ ialah laju hasil penipisan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk |z₁|,|z₂|≤1, fungsi pembangkit gabungan ialah G(z₁,z₂)=E[(pz₁+(1−p)z₂)<sup>N(t)</sup>]=exp{λt[pz₁+(1−p)z₂−1]}=exp{pλt(z₁−1)}exp{(1−p)λt(z₂−1)}. Faktor pertama dan kedua adalah fungsi pembangkit Poisson: N₁(t)~Poisson(pλt), N₂(t)~Poisson((1−p)λt), dan keduanya bebas. Karena inkremen proses asal dan label pada interval saling bebas, argumen yang sama pada setiap partisi waktu membuktikan kebebasan sebagai proses.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=4, p=1/4, t=2. Rerata N₁=2 dan N₂=6. Maka P(N₁=1,N₂=2)=P(N₁=1)P(N₂=2)=(2e<sup>−2</sup>)(18e<sup>−6</sup>)=36e<sup>−8</sup>≈0,0120767. Latihan: tentukan laju N₂; jawabannya 3 kejadian per satuan waktu.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penipisan homogen dan bukti kebebasan; Poisson dasar dirujuk ke Buku 26, Markov kontinu ke Buku 30, dan aplikasi aktuaria atau risiko asuransi lanjut ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini melengkapi superposisi proses Poisson: proses hasil penipisan bebas satu sama lain, sedangkan gabungannya memulihkan proses asal. Gagasan penandaan juga menjadi dasar proses Poisson kompaun.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan kebebasan hanya dari kovarians nol. Kebebasan bergantung pada asumsi label independen dan dibuktikan lewat faktorisasi fungsi pembangkit; laju kedua ialah (1−p)λ, bukan λ−p.</p>
  </details>

  <details>
  <summary><h3>C. Generalisasi penipisan multi-kategori (k kelas) dengan vektor peluang (p_1, …, p_k)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: generalisasi penipisan multi-kategori (k kelas) dengan vektor peluang (p_1, …, p_k).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan hukum penipisan Poisson ke k kategori, membuktikan independensi proses hasil, dan menghitung peluang serta laju tiap kategori.</p>
<h4>Poin bahasan</h4><ul><li>Penandaan independen: setiap kedatangan diberi label i dengan peluang p_i.</li><li>Untuk interval panjang t, hitung peluang bersama hitungan kategori melalui hukum multinomial bersyarat.</li><li>Tunjukkan N_i(t) saling bebas dan berdistribusi Poisson dengan laju λp_i.</li><li>Superposisi mengembalikan laju total λ; laju kategori dapat berbeda.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) proses Poisson homogen berlaju λ&gt;0. Setiap kedatangan diberi tanda X_j∈{1,…,k} secara independen, dengan P(X_j=i)=p_i≥0 dan Σ_i p_i=1, serta tanda bebas dari N. Definisikan N_i(t)=Σ_{j=1}^{N(t)}1{X_j=i}. Proses-proses N_i disebut proses hasil penipisan multi-kategori.</p>
<h4>Rumus &amp; prosedur</h4><p>Bersyarat N(t)=n, (N_1,…,N_k) multinomial(n;p_1,…,p_k). Maka, untuk n_i≥0, P(N_i(t)=n_i, semua i)=∏_i e^(−λp_it)(λp_it)^n_i/n_i!. Jadi N_i saling bebas, masing-masing Poisson berlaju λp_i; jumlahnya N dan lajunya Σ_iλp_i=λ. Prosedur: tetapkan p_i, tandai tiap kejadian, lalu gunakan mean λp_it dan independensi untuk peluang gabungan.</p>
<h4>Contoh &amp; latihan</h4><p>Kedatangan berlaju 12 per jam dibagi ke tiga kelas dengan p=(0,5; 0,3; 0,2). Dalam satu jam, laju kelas berturut-turut 6, 3,6, dan 2,4 per jam; peluang tidak ada kejadian kelas pertama ialah P(N_1(1)=0)=e^(−6)≈0,002479. Cek: jumlah mean 6+3,6+2,4=12.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; sifat Markov kontinu ke Buku 30. Penetapan premi, klaim agregat, dan risiko asuransi lanjut dibahas di Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Subbab ini memperluas penipisan biner dan melengkapi superposisi proses Poisson. Jika tiap tanda membawa besar dampak Y_i, jumlah dampak membentuk proses Poisson kompaun; hukum tanda dan ukuran dampak dapat dianalisis terpisah.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap hitungan kategori berkorelasi karena berasal dari proses yang sama: dengan penandaan independen, hitungannya independen. Jangan memakai laju λ untuk tiap kelas; gunakan λp_i. Peluang p_i harus berjumlah satu, dan hasil ini memerlukan tanda independen antar-kedatangan serta dari proses N.</p>
  </details>

  <details>
  <summary><h3>D. Penipisan bergantung waktu p(t) pada proses Poisson nonhomogen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: penipisan bergantung waktu p(t) pada proses poisson nonhomogen.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menurunkan hukum proses hasil penipisan ketika peluang retensi berubah menurut waktu, serta membedakannya dari penipisan dengan peluang konstan.</p><h4>Poin bahasan</h4><ul><li>Untuk NHPP berintensitas lokal λ(t), retensi independen dengan peluang p(t) menghasilkan intensitas λ₁(t)=p(t)λ(t).</li><li>Intensitas kejadian yang dibuang ialah λ₀(t)=[1−p(t)]λ(t); kedua proses hasil saling independen.</li><li>Rataan hitungan retensi pada (a,b] ialah Λ₁(a,b)=∫ₐᵇp(u)λ(u)du; N₁(a,b) berdistribusi Poisson dengan parameter tersebut.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul><h4>Definisi &amp; notasi</h4><p>Misalkan N(t) NHPP dengan intensitas λ(t) dan laju kumulatif Λ(t)=∫₀ᵗλ(u)du. Tiap kejadian pada waktu u ditandai “retensi” dengan peluang p(u), 0≤p(u)≤1, secara independen bersyarat pada waktu-waktu kejadian. N₁(t) menghitung kejadian bertanda retensi; N₀(t) menghitung sisanya.</p><h4>Rumus &amp; prosedur</h4><p>Untuk interval saling lepas, hitungan N₁ independen dan N₁(b)−N₁(a)~Pois(∫ₐᵇp(u)λ(u)du). N₀ memiliki intensitas (1−p)λ, dan N₁ serta N₀ independen. Prosedur: tentukan λ dan p, integralkan intensitas hasil pada interval, lalu gunakan hukum Poisson. Umumnya N₁ bukan proses homogen, juga bukan hasil menipiskan dengan satu peluang konstan.</p><h4>Contoh &amp; latihan</h4><p>Ambil λ(t)=2+t per jam pada 0≤t≤2 dan p(t)=t/2. Maka Λ₁(0,2)=∫₀²(t+t²/2)dt=4. Jadi peluang tepat tiga kejadian retensi ialah P{N₁(2)=3}=e⁻⁴4³/3!=0,1954 (pembulatan empat desimal). Latihan: hitung rataan kejadian terbuang pada interval itu.</p><h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; Markov kontinu ke Buku 30. Pembahasan ini tidak mencakup model aktuaria atau risiko asuransi lanjut; rujuk Matematika Keuangan.</p><h4>Keterkaitan</h4><p>Penipisan melengkapi superposisi: penggabungan NHPP independen menjumlahkan intensitas, sedangkan penandaan membagi intensitas. Ide ini menghubungkan proses Poisson dengan model kedatangan bertipe.</p><h4>Kesalahan umum</h4><p>Jangan memakai p konstan atau mengganti p(t) dengan nilai rata-ratanya tanpa pembuktian. Integralkan p(u)λ(u), bukan p(u) saja; peluang retensi bergantung waktu, tetapi penandaan tetap harus independen antarkejadian bersyarat pada waktunya.</p>
  </details>

  <details>
  <summary><h3>E. Kesetaraan struktural antara penipisan multi-kelas dan superposisi invers</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: kesetaraan struktural antara penipisan multi-kelas dan superposisi invers.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Menurunkan kesetaraan struktural antara penipisan bertanda menjadi beberapa kelas dan superposisi proses Poisson independen, serta memakai kesetaraan itu untuk menghitung distribusi cacah tanpa mencampur laju dan peluang kelas.</p>
<h4>Poin bahasan</h4><ul><li>Jika proses induk berintensitas λ dan tiap kejadian diberi label i secara independen dengan peluang pᵢ, maka cacah kelas Nᵢ(t) saling independen dan berdistribusi Poisson(λpᵢt).</li><li>Untuk proses kelas independen berintensitas λᵢ, superposisinya berintensitas λ=Σᵢλᵢ; label kejadian gabungan memiliki peluang pᵢ=λᵢ/λ.</li><li>Kedua konstruksi memiliki hukum bersama yang sama bagi lintasan cacah dan waktu kedatangan berlabel; kesetaraan bukan berarti proses kelas saling bergantung.</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil λ&gt;0, pᵢ≥0, Σᵢpᵢ=1, dan N(t) proses Poisson homogen. Penipisan multi-kelas menetapkan label Yₖ=i dengan peluang pᵢ, independen antarperistiwa dan dari N. Definisikan Nᵢ(t)=Σₖ₌₁ᴺ⁽ᵗ⁾1{Yₖ=i}. Sebaliknya, superposisi ialah N(t)=ΣᵢNᵢ(t) untuk proses Poisson independen Nᵢ berlaju λᵢ.</p>
<h4>Rumus &amp; prosedur</h4><p>Fungsi pembangkit peluang bersama penipisan ialah E[∏ᵢzᵢᴺⁱ⁽ᵗ⁾]=exp{λt(Σᵢpᵢzᵢ−1)}=∏ᵢexp{λpᵢt(zᵢ−1)}. Jadi kelas independen dengan laju λpᵢ. Untuk arah balik, jumlah PGF proses independen menghasilkan exp{tΣᵢλᵢ(z−1)}; pengondisian pada satu kedatangan memberi peluang kelas λᵢ/Σⱼλⱼ. Gunakan laju kelas, lalu hitung cacah per kelas.</p>
<h4>Contoh &amp; latihan</h4><p>Kedatangan induk 12 per jam dibagi ke kelas A dan B dengan peluang 1/4 dan 3/4. Dalam 10 menit, laju cacah rerata kelas ialah 0,5 dan 1,5; N_A,N_B independen. Maka P(N_A=2,N_B=1)=e⁻⁰·⁵(0,5)²/2! × e⁻¹·⁵(1,5)=0,1875e⁻²≈0,0254. Verifikasi melalui superposisi memberi hasil yang sama.</p>
<h4>Batas Cakupan</h4><p>Prasyarat proses Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Bab ini tidak membahas aktuaria atau risiko asuransi lanjut; rujuk topik tersebut ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Kesetaraan ini menjadi dasar simulasi kedatangan per kelas, penguraian model antrean, dan penghitungan agregat. Jika tiap kejadian membawa besar lompatan acak, penjumlahan lompatan mengarah ke proses Poisson kompaun.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan pᵢ dengan λᵢ: pᵢ=λᵢ/λ hanya pada representasi balik. Independensi label dan proses induk wajib; label bergantung dapat merusak hukum Poisson kelas. Pastikan pula interval waktu dan satuan laju konsisten.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Proses Poisson Bertanda (Marked Poisson Process)</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang proses poisson bertanda (marked poisson process) beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Definisi pasangan titik (T_n, Y_n) pada ruang hasil kali waktu dan ruang tanda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: definisi pasangan titik (t_n, y_n) pada ruang hasil kali waktu dan ruang tanda.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memodelkan kedatangan bertanda sebagai pasangan titik pada ruang waktu–tanda, menyatakan hukum hitungannya, dan menghubungkannya dengan proses Poisson kompaun serta superposisi.</p><h4>Poin bahasan</h4><ul><li>Waktu kedatangan 0&lt;T₁&lt;T₂&lt;⋯ dan tanda Yₙ pada ruang terukur (E,𝓔).</li><li>Penandaan iid berdistribusi ν, independen dari proses Poisson dasar berintensitas λ.</li><li>Ukuran hitung Ñ(B)=∑ₙ1{(Tₙ,Yₙ)∈B} dan intensitas λ dt ν(dy).</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul><h4>Definisi &amp; notasi</h4><p>Misalkan N(t) proses Poisson homogen berintensitas λ&gt;0 dengan waktu kedatangan Tₙ, dan (Yₙ) iid menurut ν, independen dari N. Proses Poisson bertanda ialah kumpulan titik {(Tₙ,Yₙ):n≥1} pada (ℝ₊×E,𝓑(ℝ₊)⊗𝓔). Untuk himpunan terukur B, Ñ(B) menghitung titik di B; pada himpunan berukuran intensitas hingga, hitungan ini Poisson dengan rerata μ̃(B)=∫B λ dt ν(dy), dan hitungan pada himpunan saling lepas independen.</p><h4>Rumus &amp; prosedur</h4><p>Untuk A⊂ℝ₊ dan C∈𝓔, Ñ(A×C)∼Poisson(λ|A|ν(C)). Bentuk proses kompaun S(t)=∑ₙ₌₁ᴺ⁽ᵗ⁾Yₙ, dengan S(0)=0. Prosedur: tentukan λ dan ν, bentuk pasangan titik, lalu jumlahkan tanda yang masuk wilayah waktu atau tanda yang ditinjau. Jika tanda membagi kelas Cᵢ yang saling lepas, proses hasil penipisan memiliki laju λν(Cᵢ); kelas-kelasnya independen.</p><h4>Contoh &amp; latihan</h4><p>Kedatangan berintensitas 2 per jam memiliki tanda Y∈{0,1}, dengan P(Y=1)=0,3. Dalam satu jam, hitungan bertanda 1 berdistribusi Poisson(0,6). Maka peluang tepat satu tanda 1 ialah 0,6e⁻⁰·⁶≈0,3293. Latihan: tentukan peluang nol; jawaban e⁻⁰·⁶≈0,5488.</p><h4>Batas Cakupan</h4><p>Teori Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Pembahasan ini tidak mencakup aktuaria atau risiko asuransi lanjut; rujuk Matematika Keuangan.</p><h4>Keterkaitan</h4><p>Penjumlahan tanda menghasilkan proses Poisson kompaun. Pemisahan tanda menjadi kelas-kelas memberi superposisi balik dari proses independen, melalui penggabungan intensitas.</p><h4>Kesalahan umum</h4><p>Jangan menganggap tanda mengubah waktu kedatangan, atau menganggap proses hasil penipisan berintensitas λ tanpa faktor ν(C). Independensi tanda dari proses dasar dan antar-tanda merupakan asumsi, bukan konsekuensi definisi pasangan titik semata.</p>
  </details>

  <details>
  <summary><h3>B. Teorema penandaan (Marking Theorem): ukuran intensitas hasil kali λ dt × F_Y(dy)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: teorema penandaan (marking theorem): ukuran intensitas hasil kali λ dt × f_y(dy).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan teorema penandaan untuk proses Poisson bertanda dan menggunakan ukuran intensitas hasil kali guna menghitung jumlah kejadian menurut kelas tanda.</p>
<h4>Poin bahasan</h4><ul><li>Jika kejadian dasar berintensitas λ&gt;0 dan tanda Y<sub>i</sub> iid berdistribusi F<sub>Y</sub>, serta bebas dari proses dasar, pasangan (T<sub>i</sub>,Y<sub>i</sub>) membentuk proses Poisson pada ruang waktu-tanda.</li><li>Ukuran intensitasnya μ(dt,dy)=λdt F<sub>Y</sub>(dy); untuk himpunan terukur A, N(A) berdistribusi Poisson dengan rerata μ(A).</li><li>Untuk A<sub>1</sub>,…,A<sub>m</sub> saling lepas, hitungan N(A<sub>j</sub>) saling bebas. Pembatasan pada kelas tanda B memiliki laju λF<sub>Y</sub>(B).</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) proses Poisson homogen berparameter λ, dengan waktu kejadian T<sub>i</sub>. Tanda Y<sub>i</sub> adalah salinan iid dari variabel Y berukuran peluang F<sub>Y</sub>, independen dari N dan waktu kejadian. Definisikan N(A)=∑<sub>i</sub>1{(T<sub>i</sub>,Y<sub>i</sub>)∈A} untuk A⊂[0,∞)×E terukur.</p>
<h4>Rumus &amp; prosedur</h4><p>Teorema penandaan menyatakan N(A)~Poisson(μ(A)), dengan μ(A)=∫<sub>A</sub>λdt F<sub>Y</sub>(dy). Untuk interval I dan kelas tanda B, N(I×B)~Poisson(λ|I|F<sub>Y</sub>(B)); kelas-kelas tanda saling lepas menghasilkan hitungan bebas. Prosedur: tentukan |I|, hitung F<sub>Y</sub>(B), lalu gunakan rerata μ=λ|I|F<sub>Y</sub>(B).</p>
<h4>Contoh &amp; latihan</h4><p>Kejadian datang dengan λ=2 per jam; tiap kejadian bertanda “cacat” dengan peluang 0,3. Dalam 3 jam, hitungan cacat berparameter μ=2×3×0,3=1,8. Maka peluang sedikitnya satu cacat ialah 1−e<sup>−1,8</sup>≈0,8347. Latihan: tentukan peluang tepat dua cacat; jawabannya e<sup>−1,8</sup>(1,8)<sup>2</sup>/2≈0,2678.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; proses Markov kontinu ke Buku 30. Aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan. Subbab ini mengasumsikan tanda iid dan independen; tanda yang bergantung pada waktu atau riwayat tidak dicakup.</p>
<h4>Keterkaitan</h4><p>Penandaan memecah proses menjadi subproses menurut kelas tanda yang saling lepas; superposisi proses Poisson independen memberi laju total berupa jumlah laju. Pada proses Poisson kompaun, jumlah tanda hingga waktu t ialah S(t)=∑<sub>Tᵢ≤t</sub>Yᵢ, dengan E[S(t)]=λtE[Y] bila E|Y|&lt;∞.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan λ dengan laju kelas tanda: lajunya λF<sub>Y</sub>(B). Kebebasan hitungan berlaku untuk himpunan saling lepas, bukan sembarang himpunan. Rumus hasil kali juga memerlukan tanda iid yang independen dari proses dasar; tanpa asumsi itu, teorema ini tidak otomatis berlaku.</p>
  </details>

  <details>
  <summary><h3>C. Keterkaitan proses Poisson bertanda dengan proses kompaun sebagai fungsional jumlah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: keterkaitan proses poisson bertanda dengan proses kompaun sebagai fungsional jumlah.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan proses Poisson kompaun sebagai jumlah tanda pada kejadian proses Poisson bertanda, serta menghubungkan superposisi laju dengan hukum distribusi jumlah agregat.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju λ dan tanda iid Y<sub>i</sub> independen dari kedatangan, S(t)=∑<sub>i=1</sub><sup>N(t)</sup>Y<sub>i</sub>.</li><li>Fungsi pembangkit momen: M<sub>S(t)</sub>(θ)=exp{λt[M<sub>Y</sub>(θ)−1]}, bila momen pembangkit tanda ada.</li><li>E[S(t)]=λtE[Y]; Var[S(t)]=λtE[Y²], bukan umumnya λt Var(Y).</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>N(t) menghitung kedatangan hingga t pada proses Poisson homogen berlaju λ. Tanda Y<sub>i</sub> adalah variabel acak iid dengan hukum F<sub>Y</sub>, saling independen dan independen dari N. Proses kompaun S(t) menjumlahkan tanda yang telah tiba; nilai tanda boleh negatif, kecuali bila dibatasi oleh model.</p>
<h4>Rumus &amp; prosedur</h4><p>Bersyarat N(t)=n, S(t) berdistribusi sebagai jumlah n tanda iid (jumlah kosong nol). Maka P(S(t)∈A)=∑<sub>n≥0</sub>e<sup>−λt</sup>(λt)<sup>n</sup>/n! · P(∑<sub>i=1</sub><sup>n</sup>Y<sub>i</sub>∈A). Untuk superposisi proses independen berlaju λ<sub>j</sub>, laju total Λ=∑λ<sub>j</sub>; tanda agregat memilih sumber j dengan peluang λ<sub>j</sub>/Λ, lalu mengikuti hukum tanda sumber itu.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2 per jam dan tanda independen dengan P(Y=2)=3/4, P(Y=5)=1/4. Pada t=3 jam, λt=6, E[Y]=11/4 dan E[Y²]=37/4. Jadi E[S(3)]=6·11/4=16,5 dan Var[S(3)]=6·37/4=55,5. Jawaban numerik akhir: (16,5; 55,5).</p>
<h4>Batas Cakupan</h4><p>Dasar distribusi dan sifat proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penetapan premi, klaim, cadangan, dan risiko asuransi lanjut berada di Matematika Keuangan, bukan dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai proses Poisson bertanda untuk membangun jumlah agregat dan memperlihatkan bahwa superposisi mempertahankan sifat Poisson, dengan komposisi tanda sebagai campuran berbobot laju.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan Var[S(t)] dengan λt Var(Y): fluktuasi banyaknya kejadian turut menyumbang, sehingga muncul E[Y²]. Jangan pula menganggap tanda agregat tetap iid dari satu sumber setelah superposisi, atau menjumlahkan laju tanpa asumsi independensi.</p>
  </details>

  <details>
  <summary><h3>D. Partisi ruang tanda menjadi himpunan saling lepas menghasilkan proses bebas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: partisi ruang tanda menjadi himpunan saling lepas menghasilkan proses bebas.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa pemartisian ruang tanda pada proses Poisson bertanda menghasilkan proses cacah yang saling bebas, serta menentukan laju dan peluangnya.</p>
<h4>Poin bahasan</h4><ul><li>Proses induk berintensitas λ; tanda tiap kedatangan dipilih independen dengan hukum mark Q.</li><li>Untuk partisi terukur saling lepas (Aᵢ), laju kelas i ialah λᵢ=λQ(Aᵢ); jumlah kelas pada interval terpisah saling bebas.</li><li>Superposisi proses kelas memulihkan proses induk; bersyarat pada total n, vektor hitungan multinomial.</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) menghitung kedatangan hingga t, dengan laju λ, dan tanda Mₖ iid berdistribusi Q, independen dari N. Untuk partisi ruang tanda menjadi A₁,…,Aᵣ, definisikan Nᵢ(t)=∑ₖ₌₁ᴺ⁽ᵗ⁾1{Mₖ∈Aᵢ}, pᵢ=Q(Aᵢ). Partisi berarti gabungannya seluruh ruang tanda dan Aᵢ∩Aⱼ=∅ jika i≠j.</p>
<h4>Rumus &amp; prosedur</h4><p>Penipisan memberi Nᵢ(t)~Pois(λpᵢt), dan proses N₁,…,Nᵣ saling bebas. Untuk interval (s,t], kenaikan tiap kelas berdistribusi Pois(λpᵢ(t−s)); kenaikan antarkelas dan antarinterval saling bebas. Periksa dahulu bahwa tanda independen dan partisi lengkap; lalu hitung pᵢ dan gunakan peluang Poisson. Jumlah laju kelas sama dengan λ.</p>
<h4>Contoh &amp; latihan</h4><p>Kedatangan berintensitas 4 per jam memiliki tanda A dengan peluang 0,25 dan B dengan peluang 0,75. Dalam 2 jam, laju rerata hitungan A dan B masing-masing 2 dan 6. Peluang tepat 1 A dan 3 B ialah (e⁻²2¹/1!)(e⁻⁶6³/3!)=72e⁻⁸≈0,02416. Kemandirian membenarkan perkalian kedua peluang.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Aktuaria dan risiko asuransi lanjut dibahas di Matematika Keuangan. Subbab ini membatasi diri pada partisi tanda, penipisan, dan superposisi.</p>
<h4>Keterkaitan</h4><p>Hasil ini menjadi dasar proses Poisson kompaun: tanda dapat berupa besar klaim, sehingga agregatnya S(t)=∑ₖ₌₁ᴺ⁽ᵗ⁾Mₖ. Pemisahan kategori memudahkan analisis hitungan per jenis dan rekombinasinya.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan kebebasan antarproses dengan sekadar ketakberirisan tanda; diperlukan asumsi penandaan independen. Partisi yang tidak lengkap meninggalkan kedatangan di luar kelas, dan partisi yang bertumpang tindih menggandakan hitungan. Jangan pula menganggap laju kelas sama tanpa pᵢ yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Pemodelan tanda kontinu (energi, amplitudo, jarak) dan aplikasi penampungan sinyal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: pemodelan tanda kontinu (energi, amplitudo, jarak) dan aplikasi penampungan sinyal.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memodelkan kejadian Poisson dengan tanda kontinu, menghitung distribusi dan momen total kontribusi, serta menilai peluang sinyal tertampung melalui penjarangan.</p>
<h4>Poin bahasan</h4><ul><li>Titik kejadian \(T_i\) mengikuti proses Poisson homogen berintensitas \(\lambda\); tanda \(Y_i\) kontinu, saling bebas, dan bebas dari proses kejadian.</li><li>Proses kompaun \(S(t)=\sum_{i=1}^{N(t)}Y_i\) memiliki \(\mathbb E[S(t)]=\lambda t\,\mathbb E[Y]\) dan \(\operatorname{Var}S(t)=\lambda t\,\mathbb E[Y^2]\).</li><li>Untuk tanda energi/amplitudo dan faktor tangkap \(q(y)\), intensitas sinyal tertampung ialah \(\lambda_c=\lambda\int q(y)F_Y(dy)\); peluang nihil tangkapan selama \(t\) ialah \(e^{-\lambda_ct}\).</li><li>Superposisi proses independen memberi intensitas jumlah; penjarangan bergantung tanda menghasilkan proses Poisson dengan intensitas terintegrasi tersebut.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993), penandaan, superposisi, penjarangan, dan teorema Campbell.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan \(N(t)\sim\mathrm{Pois}(\lambda t)\), dan \(Y_i\overset{iid}{\sim}F_Y\) pada \([0,\infty)\). Proses bertanda ialah \(\{(T_i,Y_i)\}\); \(Y_i\) dapat menyatakan energi, amplitudo, atau jarak. Tangkapan pada kejadian ke-\(i\) terjadi dengan peluang \(q(Y_i)\in[0,1]\), independen bersyarat pada tandanya.</p>
<h4>Rumus &amp; prosedur</h4><p>Fungsi pembangkit momen \(S(t)\) ialah \(\exp\{\lambda t(\mathbb E[e^{uY}]-1)\}\), bila terhingga. Untuk menyelesaikan soal: tentukan \(\lambda,F_Y,q\); hitung \(\lambda_c=\lambda\mathbb E[q(Y)]\); lalu gunakan \(N_c(t)\sim\mathrm{Pois}(\lambda_ct)\). Bagi superposisi independen, jumlahkan intensitas tiap aliran.</p>
<h4>Contoh &amp; latihan</h4><p>Sinyal datang dengan laju \(\lambda=3\) per menit; amplitudo \(Y\sim\mathrm{Eksponensial}\) bermakna 2, dan tertangkap bila \(Y&gt;1\). Maka \(q(y)=\mathbf1_{\{y&gt;1\}}\), \(P(Y&gt;1)=e^{-1/2}\), dan \(\lambda_c=3e^{-1/2}\). Peluang tidak ada sinyal tertangkap dalam satu menit ialah \(e^{-3e^{-1/2}}\approx0{,}1923\). Verifikasi: \(3e^{-1/2}\approx1{,}8196\), sehingga \(e^{-1{,}8196}\approx0{,}1621\); nilai akhir yang benar adalah \(0{,}1621\).</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Pembahasan dibatasi pada tanda bebas dan penampungan probabilistik, bukan dinamika ketergantungan atau deteksi fisik rinci. Aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menggabungkan distribusi Poisson, variabel acak kontinu, nilai harapan, dan penjarangan. Modelnya relevan untuk agregasi klaim, paket energi, serta sensor yang hanya menangkap sinyal melewati ambang.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan \(\mathbb E[Y^2]\) dengan \(\operatorname{Var}(Y)\) pada varians total; jangan memakai \(\lambda\) sebagai laju tertangkap tanpa mengalikan \(\mathbb E[q(Y)]\). Periksa pula satuan waktu, asumsi kebebasan tanda, dan evaluasi numerik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Teorema Campbell untuk Jumlah dan Momen Acak</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang teorema campbell untuk jumlah dan momen acak beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Pernyataan Teorema Campbell untuk jumlah Σ f(T_n, Y_n) pada proses bertanda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: pernyataan teorema campbell untuk jumlah σ f(t_n, y_n) pada proses bertanda.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Merumuskan Teorema Campbell bagi proses Poisson bertanda, menentukan momen jumlah acak, dan mengenali syarat integrabilitas serta batas penerapannya.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju λ dan tanda Y independen, nilai harapan jumlah diperoleh dengan mengintegralkan rata-rata bersyarat atas tanda.</li><li>Varians jumlah Poisson kompaun melibatkan momen kedua tanda, bukan hanya variansnya.</li><li>Superposisi proses Poisson independen menjumlahkan laju; penandaan mempertahankan struktur Poisson.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993), *Poisson Processes*.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan {Tₙ} waktu kejadian proses Poisson homogen berlaju λ pada [0,∞), dan Yₙ tanda iid berdistribusi μ, independen dari proses. Untuk fungsi terukur f, definisikan S=Σₙ f(Tₙ,Yₙ). Jumlah dipahami sebagai jumlah atas kejadian; syarat yang sesuai diperlukan agar momen ada.</p>
<h4>Rumus &amp; prosedur</h4><p>Teorema Campbell menyatakan E[S]=λ∫₀∞ E[f(t,Y)]dt bila integral nilai mutlak hingga. Jika ∫₀∞E[f(t,Y)²]dt&lt;∞, maka Var(S)=λ∫₀∞E[f(t,Y)²]dt. Prosedur: tentukan jendela waktu, hitung momen terhadap μ pada t tetap, lalu integralkan dan kalikan λ. Untuk superposisi independen, terapkan rumus pada tiap laju atau gunakan laju total.</p>
<h4>Contoh &amp; latihan</h4><p>Pada [0,2], λ=3 dan f(t,Y)=Y; tanda bernilai 2 dengan peluang 1/4, selainnya 0. Maka E[Y]=0,5 dan E[Y²]=1. Jadi E[S]=3·2·0,5=3, sedangkan Var(S)=3·2·1=6. Jawaban akhir: rata-rata 3, varians 6.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Risiko asuransi dan aktuaria lanjut, termasuk model klaim serta premi, dibahas di Matematika Keuangan. Tidak dibahas di sini proses bertanda umum dengan ketergantungan antar-tanda.</p>
<h4>Keterkaitan</h4><p>Hasil ini menghubungkan proses Poisson, peubah Poisson kompaun, superposisi, dan ukuran acak. Rumus Campbell menjadi dasar penghitungan ekspektasi agregat tanpa mengondisikan terlebih dahulu pada banyaknya kejadian.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti E[Y²] dengan Var(Y) dalam rumus varians; Var(S)=λ∫E[f²], bukan λ∫Var(f). Pastikan batas integrasi sesuai jendela, tanda independen, dan integral momen berhingga. Untuk tanda negatif, syarat integrabilitas mutlak penting.</p>
  </details>

  <details>
  <summary><h3>B. Rumus ekspektasi E[Σ f(T_n, Y_n)] = ∫∫ f(t, y) λ dt F_Y(dy)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: rumus ekspektasi e[σ f(t_n, y_n)] = ∫∫ f(t, y) λ dt f_y(dy).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan dan menerapkan rumus Campbell untuk menghitung ekspektasi jumlah berbobot tanda pada proses Poisson bertanda, serta menjelaskan kaitannya dengan superposisi proses.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju konstan λ dan tanda iid Y_n yang independen dari waktu kedatangan, ukuran intensitas bersama ialah λ dt F_Y(dy).</li><li>Jika f terukur dan ∫₀∞∫|f(t,y)|F_Y(dy)dt&lt;∞, maka E[Σₙ f(Tₙ,Yₙ)]=λ∫₀∞∫f(t,y)F_Y(dy)dt.</li><li>Untuk f(t,y)=y1_{[0,u]}(t), jumlah bertanda hingga u memiliki ekspektasi λuE[Y], bila E|Y|&lt;∞.</li><li>Superposisi proses Poisson independen berlaju λᵢ adalah proses Poisson berlaju Σᵢλᵢ; sumber tanda pada tiap kedatangan terpilih dengan peluang λᵢ/Σⱼλⱼ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan 0&lt;T₁&lt;T₂&lt;… adalah waktu kejadian proses Poisson homogen berlaju λ&gt;0. Tanda Yₙ saling bebas, bersebaran F_Y, dan independen dari proses. Jumlah acak berbobot pada jendela [0,u] ialah S_f(u)=Σ_{n:Tₙ≤u}f(Tₙ,Yₙ). Jumlah suku hampir pasti berhingga untuk u&lt;∞.</p>
<h4>Rumus &amp; prosedur</h4><p>Teorema Campbell memberi E[S_f(u)]=λ∫₀ᵘ∫f(t,y)F_Y(dy)dt. Pertama, hitung m_f(t)=∫f(t,y)F_Y(dy); lalu integralkan λm_f(t) terhadap waktu. Untuk fungsi bertanda, cukup integrabilitas mutlak di atas agar pertukaran ekspektasi dan integral sah. Jika f tidak negatif, rumus tetap berlaku dengan nilai tak berhingga.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2 per jam, u=3 jam, dan P(Y=1)=P(Y=2)=1/2. Untuk f(t,y)=y1_{[0,3]}(t), E[Y]=1,5, sehingga E[S_f(3)]=2×3×1,5=9. Jadi jawaban numerik akhirnya 9 unit tanda. Latihan: jika f(t,y)=y²1_{[0,3]}(t), E[Y²]=2,5 dan ekspektasinya 2×3×2,5=15.</p>
<h4>Batas Cakupan</h4><p>Uraian mengasumsikan proses homogen dan tanda iid independen; proses tak homogen memerlukan ukuran intensitas umum. Dasar proses Poisson dirujuk ke Buku 26, rantai Markov kontinu ke Buku 30, sedangkan aktuaria dan risiko asuransi lanjut ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini adalah alat untuk memperoleh rerata proses Poisson kompaun dan agregat kerugian, tanpa menentukan seluruh distribusinya. Superposisi memungkinkan beberapa aliran kejadian digabung sebelum ekspektasi dihitung.</p>
<h4>Kesalahan umum</h4><p>Jangan menghilangkan faktor λ atau batas waktu u; jangan mengganti E[Y] dengan E[Y²] kecuali f memuat y². Tanda harus independen dan bersebaran sesuai asumsi. Rumus ekspektasi ini sendiri bukan rumus varians, dan superposisi mensyaratkan proses asal independen.</p>
  </details>

  <details>
  <summary><h3>C. Rumus variansi dan transformasi Laplace eksponensial pada Teorema Campbell</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: rumus variansi dan transformasi laplace eksponensial pada teorema campbell.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan momen dan transformasi Laplace jumlah bertanda dari proses Poisson, serta membedakan peran intensitas kejadian dan distribusi tanda. Mahasiswa mampu menerapkan rumus Campbell dengan asumsi yang dinyatakan secara eksplisit.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju λ dan tanda Y berhingga momen kedua, E[S(t)]=λtE[Y] dan Var[S(t)]=λtE[Y²], bukan λtVar(Y).</li><li>Jika N(t)~Poisson(λt), S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ dan E[e⁻ˢˢ⁽ᵗ⁾]=exp{λt(E[e⁻ˢʸ]−1)}, s≥0.</li><li>Superposisi proses Poisson independen berlaju λⱼ menghasilkan laju Σⱼλⱼ; tanda dapat mempertahankan label sumber.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993), Campbell, superposisi, penandaan, dan penipisan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) proses Poisson homogen berlaju λ&gt;0, dan Y₁,Y₂,… saling bebas, identik, serta independen dari N. Definisikan S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, dengan jumlah nol bila N(t)=0. Tanda boleh taknegatif untuk interpretasi transformasi Laplace; rumus momen berlaku jika momen terkait ada.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan pengondisian pada N(t), E[S(t)]=λtE[Y]. Hukum variansi total memberi Var(S(t))=E[N]Var(Y)+Var(N)(E[Y])²=λtE[Y²]. Untuk ukuran Poisson bertanda dengan ukuran intensitas ν, log E[e⁻ˢ∫f dN]=−∫(1−e⁻ˢᶠ) dν; Var(∫f dN)=∫f²dν, jika integralnya berhingga. Prosedur: cek independensi, hitung momen tanda, lalu substitusikan laju dan durasi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2 per satuan waktu, t=3, dan Y eksponensial dengan rataan 2. Maka E[Y²]=8, sehingga E[S(3)]=12 dan Var[S(3)]=2·3·8=48. Karena E[e⁻ʸ]=1/3, transformasi pada s=1 ialah exp{6(1/3−1)}=e⁻⁴≈0,018316. Latihan: hitung Var bila tanda diganti Bernoulli(1/2); jawaban: 6·(1/2)=3.</p>
<h4>Batas Cakupan</h4><p>Prasyarat dan distribusi Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Pembahasan tidak mencakup penetapan harga, cadangan, atau teori risiko asuransi lanjut; rujuk Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan Teorema Campbell pada jumlah acak dan menjadi jembatan dari momen proses titik ke eksponen transformasi. Superposisi menggabungkan sumber kejadian independen tanpa mengubah bentuk Poisson.</p>
<h4>Kesalahan umum</h4><p>Mengganti E[Y²] dengan Var(Y) menghilangkan variasi akibat banyaknya kejadian. Jangan menganggap jumlah bertanda Poisson; yang Poisson ialah N(t). Pastikan tanda independen dan laju dijumlahkan hanya untuk proses yang independen.</p>
  </details>

  <details>
  <summary><h3>D. Aplikasi klasik: shot noise terfilter eksponensial h(u) = e^{−αu}</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: aplikasi klasik: shot noise terfilter eksponensial h(u) = e^{−αu}.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menurunkan distribusi, rataan, dan varians shot noise dari proses Poisson bertanda melalui superposisi dan teorema Campbell; menafsirkan pengaruh peluruhan eksponensial terhadap kontribusi kejadian lampau.</p>
<h4>Poin bahasan</h4><ul><li>Proses Poisson bertanda: laju kedatangan λ dan amplitudo iid Y, independen dari waktu kedatangan.</li><li>Superposisi proses Poisson independen berlaju λᵢ menghasilkan proses Poisson berlaju Σλᵢ.</li><li>Campbell: E[Σf(Tᵢ,Yᵢ)]=λ∫E[f(t,Y)]dt; untuk Poisson, Var[Σf]=λ∫E[f²]dt.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk α&gt;0, definisikan X(t)=Σ_{Tᵢ≤t}Yᵢe^{−α(t−Tᵢ)}. Pada keadaan tunak, kedatangan berlangsung di seluruh masa lampau (−∞,t]; λ adalah laju per satuan waktu dan E[Y²]&lt;∞. Y boleh bernilai negatif, kecuali bila amplitudo fisik disyaratkan nonnegatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan Campbell dan perubahan variabel u=t−s, E[X(t)]=λE[Y]∫₀∞e^{−αu}du=λE[Y]/α. Variansnya λE[Y²]∫₀∞e^{−2αu}du=λE[Y²]/(2α), bukan λVar(Y)/(2α). Maka E[X²]=Var(X)+(E[X])². Untuk superposisi sumber independen, jumlahkan laju berbobot momen mark masing-masing. Prosedur: tetapkan jendela waktu, tulis kontribusi tiap kejadian, lalu integralkan kernel dan kuadratnya.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2, α=4, dan mark dengan E[Y]=3 serta E[Y²]=11. Untuk shot noise tunak, E[X]=2·3/4=1,5 dan Var(X)=2·11/(2·4)=2,75; jadi E[X²]=2,75+1,5²=5. Latihan: verifikasi bahwa penggandaan α membagi rataan dan varians menjadi dua.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Klaim asuransi, premi, dan risiko aktuaria lanjut dibahas di Matematika Keuangan, bukan diturunkan di sini. Model mengandaikan laju konstan dan mark independen; laju bergantung waktu memerlukan integral berbobot laju.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan Campbell pada jumlah acak dan menghubungkan superposisi dengan model impuls terfilter. Peluruhan eksponensial memberi memori efektif berskala 1/α; rumus momen menjadi tolok ukur untuk simulasi maupun pendekatan model antrian.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti E[Y²] dengan Var(Y) pada varians jumlah Poisson: fluktuasi banyaknya kejadian juga berkontribusi. Jangan menghilangkan batas masa lampau saat memakai hasil tunak, mencampur laju dengan jumlah kejadian, atau memakai α≤0 sehingga integral divergen.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi batas asimtotik shot noise saat laju λ membesar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: verifikasi batas asimtotik shot noise saat laju λ membesar.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Memverifikasi perilaku asimtotik shot noise ketika laju Poisson λ membesar, dengan membedakan pertumbuhan nilai harapan, fluktuasi berpusat, dan limit distribusinya. Penekanan ada pada syarat integrabilitas serta penggunaan rumus Campbell untuk menghitung momen secara tepat sebelum mengambil limit.</p>
<h4>Poin bahasan</h4><ul><li>Untuk proses Poisson bertanda dengan intensitas λdt dan tanda iid X, shot noise pada horizon T ialah S<sub>λ</sub>=∑<sub>Tᵢ≤T</sub>Xᵢg(Tᵢ).</li><li>Jika integral |g|E|X| dan g²E[X²] berhingga, E[S<sub>λ</sub>]=λE[X]∫₀ᵀg(t)dt dan Var(S<sub>λ</sub>)=λE[X²]∫₀ᵀg²(t)dt.</li><li>Untuk v=E[X²]∫₀ᵀg²(t)dt&gt;0, (S<sub>λ</sub>−λm)/√λ konvergen dalam distribusi ke N(0,v), dengan m=E[X]∫₀ᵀg(t)dt.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik Tᵢ adalah kedatangan proses Poisson homogen berlaju λ pada [0,T], dan Xᵢ tanda acak independen yang independen pula dari proses. Fungsi terukur g menyatakan respons pulsa; m dan v masing-masing adalah koefisien rerata dan varians per satuan laju. Asumsi momen kedua hingga menjamin rumus varians.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan teorema Campbell pada h(t,x)=xg(t): E∑h=λ∫E[h(t,X)]dt dan Var∑h=λ∫E[h(t,X)²]dt. Untuk limit, tulis fungsi karakteristik variabel berpusat sebagai exp{λ∫E[e<sup>iuXg/√λ</sup>−1−iuXg/√λ]dt}; ekspansi orde dua memberi exp(−u²v/2). Jadi simpangan baku tumbuh √λ, bukan λ.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil T=2, g(t)=1, X=3 pasti, dan λ=25. Banyak kedatangan N berdistribusi Poisson(50), sehingga S=3N, E[S]=3·50=150 dan Var(S)=9·50=450. Maka Var((S−150)/√25)=450/25=<strong>18</strong>; saat λ membesar, limit normalnya N(0,18). Jawaban numerik 18 terverifikasi langsung dari rumus Campbell.</p>
<h4>Batas Cakupan</h4><p>Definisi dan sifat Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu dibahas di Buku 30. Aplikasi aktuaria dan risiko asuransi lanjut berada di Matematika Keuangan. Di sini tidak dibahas limit dengan tanda berekor berat atau laju tak homogen tanpa syarat tambahan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan superposisi proses Poisson dan penandaan dengan teorema Campbell, lalu memakai ekspansi karakteristik untuk limit normal. Hasilnya menjadi dasar pendekatan Gaussian bagi agregat pulsa pada laju tinggi.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai E[X]² dalam rumus varians: yang benar E[X²]. Jangan menyamakan rerata dengan varians, mengabaikan faktor λ, atau menyebut limit normal tanpa pemusatan dan skala √λ. Jika v=0, limit degenerat, bukan normal nondegenerat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Proses Poisson Kompaun Majemuk dan Campuran Laju (Mixed Poisson)</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang proses poisson kompaun majemuk dan campuran laju (mixed poisson) beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Pengantar laju acak Λ yang menimbulkan overdispersi Var(N(t)) > E[N(t)]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: pengantar laju acak λ yang menimbulkan overdispersi var(n(t)) > e[n(t)].</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Menurunkan mekanisme laju acak yang menghasilkan hitungan overdispersi, serta membedakan pencampuran laju dari proses Poisson berlaju tetap melalui momen bersyarat dan tak bersyarat.</p>
<h4>Poin bahasan</h4><ul><li>Laju acak Λ≥0 dipilih sekali dan tetap sepanjang pengamatan; dengan syarat Λ=λ, N(t) berdistribusi Poisson(tλ).</li><li>Hukum ekspektasi memberi E[N(t)]=tE[Λ], sedangkan hukum varians total memberi Var(N(t))=tE[Λ]+t²Var(Λ).</li><li>Jika 0&lt;Var(Λ)&lt;∞ dan t&gt;0, maka Var(N(t))−E[N(t)]=t²Var(Λ)&gt;0; kesamaan terjadi bila laju konstan hampir pasti.</li><li>Untuk selang tak beririsan, hitungan saling bebas bersyarat pada Λ, tetapi umumnya berkorelasi tak bersyarat: Cov(N(s),N(t))=st Var(Λ), s≤t.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Proses Poisson campuran (mixed Poisson) dibentuk dengan Λ variabel acak taknegatif, E[Λ]&lt;∞, lalu N(t)|Λ=λ∼Poisson(λt). Λ merupakan laju laten bersama, bukan laju yang diundi ulang pada setiap kejadian atau selang waktu. Bila Var(Λ)&lt;∞, seluruh momen hitungan berikut terdefinisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan E[N]=E(E[N|Λ])=tE[Λ]. Selanjutnya, Var(N)=E(Var(N|Λ))+Var(E[N|Λ])=tE[Λ]+t²Var(Λ). Prosedur: tetapkan distribusi Λ, hitung dua momen Λ, lalu substitusikan; indeks dispersi Var(N)/E[N]=1+tVar(Λ)/E[Λ] untuk E[Λ]&gt;0.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan Λ bernilai 1 atau 3, masing-masing dengan peluang 1/2, per satuan waktu; amati t=2. E[Λ]=2 dan Var(Λ)=1, sehingga E[N(2)]=4 dan Var(N(2))=2·2+2²·1=8. Jadi varians melebihi rataan sebesar 4 dan indeks dispersi tepat 2.</p>
<h4>Batas Cakupan</h4><p>Distribusi dan sifat proses Poisson berlaju tetap dirujuk ke Buku 26; teori umum rantai/proses Markov waktu kontinu ke Buku 30. Penetapan premi, klaim agregat, solvabilitas, dan risiko asuransi lanjut berada di Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Pencampuran laju menjelaskan heterogenitas populasi dan overdispersi hitungan. Superposisi proses Poisson berlaju tetap menghasilkan laju jumlah tetap; bila laju komponen acak, pengondisian pada seluruh laju menjernihkan hubungan tersebut. Ini menjadi landasan proses Poisson kompaun.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan Var(N) dengan E[N] setelah merata-ratakan Λ; persamaan itu hanya berlaku bersyarat. Jangan pula memakai t²Var(Λ) sebagai seluruh varians: komponen Poisson tE[Λ] tetap ada. Satuan Λ ialah waktu⁻¹, sehingga kedua suku varians berdimensi hitungan².</p>
  </details>

  <details>
  <summary><h3>B. Contoh campuran Gamma–Poisson yang menghasilkan proses Binomial Negatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: contoh campuran gamma–poisson yang menghasilkan proses binomial negatif.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan distribusi jumlah kejadian saat laju Poisson konstan secara kondisional, tetapi acak, serta menafsirkan campuran Gamma–Poisson sebagai proses dengan hitungan Binomial Negatif.</p>
<h4>Poin bahasan</h4><ul><li>Laju laten Λ~Gamma(α,β), dengan β parameter laju.</li><li>N(t)|Λ=λ~Poisson(λt); campuran atas Λ menghasilkan hukum marginal N(t).</li><li>Hitungan pada interval tak tumpang tindih independen jika dikondisikan pada Λ, tetapi umumnya bergantung setelah Λ diintegralkan.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gunakan parameterisasi f<sub>Λ</sub>(λ)=β<sup>α</sup>λ<sup>α−1</sup>e<sup>−βλ</sup>/Γ(α), λ&gt;0, dengan α,β&gt;0. Proses bersyarat pada Λ adalah Poisson homogen berlaju Λ. Untuk k=0,1,…, N(t) marginal berdistribusi Binomial Negatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Integrasikan peluang kondisional: P(N(t)=k)=∫e<sup>−λt</sup>(λt)<sup>k</sup>/k! f<sub>Λ</sub>(λ)dλ = Γ(k+α)/(Γ(α)k!) [β/(β+t)]<sup>α</sup>[t/(β+t)]<sup>k</sup>. Jadi p=β/(β+t). E[N(t)]=αt/β dan Var[N(t)]=αt/β+αt²/β². Langkahnya: tulis massa Poisson, kalikan densitas Gamma, lalu evaluasi integral Gamma.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil α=2, β=3, t=2. Maka p=3/5 dan P(N(2)=2)=Γ(4)/(Γ(2)2!)(3/5)²(2/5)²=108/625=0,1728. Cek: E[N(2)]=4/3 dan Var[N(2)]=20/9. Latihan: hitung P(N(2)=0); jawabannya p²=9/25=0,36.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penetapan premi, agregat klaim, dan risiko asuransi lanjut dibahas di Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Campuran ini memperluas proses Poisson dengan heterogenitas laju tak teramati. Kovarians hitungan pada interval terpisah muncul dari laju bersama: untuk panjang interval s dan t, kovariansnya st Var(Λ)=stα/β².</p>
<h4>Kesalahan umum</h4><p>Jangan menukar parameter laju β dengan parameter skala 1/β. Jangan menyebut hitungan interval independen secara marginal: ketergantungan muncul melalui Λ. Varians juga bukan sekadar rataan; suku tambahannya αt²/β² berasal dari variasi laju.</p>
  </details>

  <details>
  <summary><h3>C. Perhitungan momen pertama dan kedua proses kompaun dengan laju acak Λ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: perhitungan momen pertama dan kedua proses kompaun dengan laju acak λ.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menurunkan momen pertama dan kedua jumlah klaim kompaun ketika laju Poisson merupakan peubah acak, serta membedakan variasi akibat lompatan dan variasi akibat pencampuran laju.</p>
<h4>Poin bahasan</h4><ul><li>Dengan Λ≥0, bersyarat Λ, N(t)|Λ~Poisson(Λt); tandai lompatan iid Xᵢ, independen dari N dan Λ.</li><li>Untuk S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ, E[S(t)|Λ]=Λtμ dan Var(S(t)|Λ)=Λt m₂, dengan μ=E[X], m₂=E[X²].</li><li>Hukum ekspektasi dan varians memberi E[S(t)]=tE[Λ]μ serta Var(S(t))=tE[Λ]m₂+t²Var(Λ)μ².</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Λ adalah satu laju acak nonnegatif yang tetap sepanjang lintasan; bersyarat Λ, N merupakan proses Poisson homogen. Asumsikan E[Λ²]&lt;∞, E[X²]&lt;∞, dan independensi yang dinyatakan di atas. m₂=Var(X)+μ²; S(t) adalah jumlah bertanda hingga waktu t, dengan jumlah kosong nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan E[S²]=Var(S)+(E[S])², sehingga E[S(t)²]=tE[Λ]m₂+t²E[Λ²]μ². Prosedur: hitung μ,m₂,E[Λ],Var(Λ); ambil momen bersyarat; terapkan hukum ekspektasi total dan Var(S)=E[Var(S|Λ)]+Var(E[S|Λ]). Suku t² menunjukkan ketergantungan tambahan akibat Λ bersama, bukan lompatan baru.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan t=2, E[Λ]=2, Var(Λ)=3; lompatan memiliki μ=4 dan Var(X)=5, jadi m₂=21. Maka E[S]=2·2·4=16, Var(S)=2·2·21+2²·3·4²=276, dan E[S²]=276+16²=532. Latihan: verifikasi hasil dengan momen bersyarat.</p>
<h4>Batas Cakupan</h4><p>Proses Poisson dasar dirujuk ke Buku 26; rantai dan proses Markov kontinu ke Buku 30. Penetapan premi, agregasi klaim aktuaria, dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan diturunkan di sini.</p>
<h4>Keterkaitan</h4><p>Hasil ini memperluas proses Poisson kompaun berlaju tetap: bila Var(Λ)=0, suku t² hilang. Campuran laju juga menghubungkan superposisi dan penandaan dengan overdispersi; untuk t&gt;0, ragam dapat melampaui nilai model berlaju tetap.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti m₂ dengan Var(X) pada suku tE[Λ]m₂; jangan mengabaikan t²Var(Λ)μ²; dan jangan menyamakan E[Λ²] dengan E[Λ]². Rumus mengandaikan Λ tetap bersama sepanjang interval dan lompatan independen; laju yang berubah terhadap waktu memerlukan formulasi lain.</p>
  </details>

  <details>
  <summary><h3>D. Hilangnya sifat inkrement bebas akibat ketergantungan global pada Λ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: hilangnya sifat inkrement bebas akibat ketergantungan global pada λ.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa pencampuran laju acak bersama Λ mempertahankan sifat Poisson secara kondisional, tetapi umumnya menghilangkan kebebasan inkremen secara tak bersyarat; mahasiswa mampu menghitung kovarians antarincrement dan menafsirkan ketergantungan itu.</p>
<h4>Poin bahasan</h4><ul><li>Dengan Λ tetap, N(t) bersifat Poisson berlaju Λ; untuk interval saling lepas, inkremennya independen kondisional pada Λ.</li><li>Jika EΛ&lt;∞ dan Var(Λ)&lt;∞, maka E[N(I)]=|I|EΛ dan Var[N(I)]=|I|EΛ+|I|²Var(Λ).</li><li>Untuk interval I,J saling lepas, Cov(N(I),N(J))=|I||J|Var(Λ); ketergantungan berasal dari laju laten bersama.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil Λ≥0 sebagai peubah acak hingga, lalu, dengan syarat Λ=λ, N(t) adalah proses Poisson homogen berlaju λ. Untuk inkremen X_i=N(b_i)−N(a_i) pada interval saling lepas I_i=(a_i,b_i], panjang |I_i|=b_i−a_i, berlaku X_i|Λ ~ Poisson(Λ|I_i), saling bebas secara kondisional. Secara marginal, semua inkremen memakai peubah Λ yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan hukum kovarians total: Cov(X_i,X_j)=E[Cov(X_i,X_j|Λ)]+Cov(E[X_i|Λ],E[X_j|Λ])=|I_i||I_j|Var(Λ), untuk i≠j. Maka jika Var(Λ)&gt;0 dan panjang interval positif, inkremen tidak bebas. Periksa pula E[X_i]=|I_i|EΛ; bandingkan kovarians dengan nol, bukan hanya distribusi marginal. Jika Λ konstan, suku kovarians hilang dan kebebasan pulih.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan Λ=1 atau 3, masing-masing berpeluang 1/2, dan I₁,I₂ masing-masing berdurasi 1. EΛ=2, Var(Λ)=1, sehingga E[X₁]=E[X₂]=2 dan Cov(X₁,X₂)=1; jadi keduanya tidak bebas. Verifikasi: P(X₁=X₂=0)=(e⁻²+e⁻⁶)/2≈0,06891, sedangkan P(X₁=0)P(X₂=0)=[(e⁻¹+e⁻³)/2]²≈0,04361. Nilai berbeda, sesuai kesimpulan.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dan pembuktian kebebasan inkremen dirujuk ke Buku 26. Bab ini membatasi diri pada ketergantungan akibat laju global acak; teori proses Markov kontinu dibahas di Buku 30. Penilaian aktuaria dan risiko asuransi lanjut berada di Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil ini melengkapi proses Poisson kompaun: pencampuran laju mengubah struktur hitungan sebelum ukuran lompatan diperhitungkan. Ia juga memberi kontras dengan superposisi proses Poisson independen berlaju tetap, yang tetap memiliki inkremen bebas.</p>
<h4>Kesalahan umum</h4><p>Menganggap kebebasan kondisional pada Λ otomatis berarti kebebasan marginal; mengabaikan kovarians akibat Λ bersama; atau menyamakan proses campuran dengan proses Poisson berlaju EΛ. Pemeriksaan Var(Λ)=0 mencegah klaim ketergantungan yang keliru pada kasus laju tetap.</p>
  </details>

  <details>
  <summary><h3>E. Batas perbedaan dari model aktuaria kredibilitas pada cabang Matematika Keuangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: batas perbedaan dari model aktuaria kredibilitas pada cabang matematika keuangan.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Memodelkan akumulasi kejadian bertanda, menurunkan momen proses Poisson kompaun, serta membedakan laju tetap dan laju acak tanpa menyamakan model probabilitas dengan kredibilitas aktuaria.</p>
<h4>Poin bahasan</h4><ul><li>Jika N(t) berproses Poisson berlaju λ dan Yᵢ iid, independen dari N, maka S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ.</li><li>E[S(t)]=λtE[Y]; Var(S(t))=λtE[Y²], bukan λt Var(Y).</li><li>Superposisi proses Poisson independen berlaju λⱼ menghasilkan proses berlaju ∑ⱼλⱼ; penandaan independen memberi pemisahan menurut probabilitas tanda.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk laju acak Λ≥0, N(t)|Λ∼Poisson(Λt) disebut Poisson campuran. Dengan tanda Yᵢ, S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ. Maka E[S(t)]=tE[Λ]E[Y] dan Var(S(t))=tE[Λ]E[Y²]+t²Var(Λ)(E[Y])². Laju acak bersama menimbulkan ketergantungan tak bersyarat pada hitungan selang waktu terpisah.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan dahulu apakah laju tetap atau Λ acak; kondisikan pada Λ, gunakan rumus Poisson, lalu ambil ekspektasi total dan varians total. Untuk superposisi, jumlahkan laju hanya bila proses komponennya independen. Bandingkan momen bersyarat dan tak bersyarat sebelum menyimpulkan independensi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil t=1, E[Y]=3, Var(Y)=4, dan E[Λ]=2. Pada laju tetap 2, E[S]=6 dan Var(S)=2(4+9)=26. Jika Var(Λ)=0,5, E[S] tetap 6, tetapi Var(S)=2·13+0,5·9=30,5. Jadi campuran menambah varians sebesar 4,5.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penetapan premi, kredibilitas, solvabilitas, dan risiko asuransi lanjut termasuk Matematika Keuangan, bukan keluaran langsung model ini.</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan proses Poisson bertanda, superposisi, dan model laju campuran. Varians tambahan akibat heterogenitas Λ menjelaskan mengapa campuran tidak setara dengan proses berlaju rata-rata.</p>
<h4>Kesalahan umum</h4><p>Mengganti Λ dengan E[Λ] menghilangkan komponen t²Var(Λ)(E[Y])². Jangan menyamakan superposisi proses independen dengan pencampuran laju bersama, atau menganggap hasil momen sebagai prinsip kredibilitas aktuaria.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Aproksimasi Normal dan Teorema Limit Pusat untuk Proses Kompaun</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang aproksimasi normal dan teorema limit pusat untuk proses kompaun beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Standarisasi Z(t) = (X(t) − λt E[Y]) / √(λt E[Y²]) saat t atau λ membesar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: standarisasi z(t) = (x(t) − λt e[y]) / √(λt e[y²]) saat t atau λ membesar.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Menurunkan standardisasi proses Poisson kompaun dan menafsirkan pendekatan normal ketika jumlah kejadian meningkat, dengan memeriksa asumsi momen dan skala waktu.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju λ, N(t) berdistribusi Poisson(λt); X(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, dengan Yᵢ iid dan bebas dari N.</li><li>E[X(t)]=λtE[Y] dan Var[X(t)]=λtE[Y²], bukan λt Var(Y).</li><li>Jika λt→∞ dan E[Y²]&lt;∞, Z(t) konvergen dalam distribusi ke N(0,1); nilai Y boleh negatif.</li><li>Superposisi proses independen berlaju λⱼ tetap Poisson berlaju ∑ⱼλⱼ; tandai sumber kejadian untuk mempertahankan jenis Y.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil N(t) sebagai proses Poisson homogen berlaju λ&gt;0 dan Yᵢ sebagai besaran kejadian independen, sebaran bersama F dengan m₁=E[Y] dan m₂=E[Y²]&lt;∞. Untuk λ tetap, t membesar; untuk t tetap, λ membesar. Keduanya membuat λt→∞.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan X(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, tetapkan Z(t)=(X(t)−λt m₁)/√(λt m₂). Teorema limit pusat Poisson kompaun memberi Z(t)⇒N(0,1). Untuk pendekatan peluang, hitung μ=λt m₁ dan σ=√(λt m₂), lalu gunakan (X−μ)/σ; untuk X diskret, koreksi kontinuitas bila sesuai. Bila m₂=0, X identik nol dan standardisasi tak terdefinisi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=4 per jam, t=25 jam, dan P(Y=1)=P(Y=3)=1/2. Maka m₁=2, m₂=5, μ=200, σ=√500≈22,361. Pada X=230, Z=30/√500≈1,342; pendekatan normal memberi P(X≤230)≈Φ(1,342)≈0,910.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30; penerapan aktuaria dan risiko asuransi lanjut ke Matematika Keuangan. Di sini fokus pada momen, superposisi, dan limit normal.</p>
<h4>Keterkaitan</h4><p>Subbab menghubungkan penjumlahan acak dengan teorema limit pusat dan menjadi landasan pendekatan peluang agregat pada bab ini. Superposisi menjelaskan penggabungan arus kejadian independen.</p>
<h4>Kesalahan umum</h4><p>Mengganti m₂ dengan Var(Y), menganggap λt besar tanpa momen kedua hingga, atau menyamakan konvergensi distribusi dengan kesetaraan tepat pada sampel terbatas. Periksa pula satuan λt dan bahwa σ&gt;0.</p>
  </details>

  <details>
  <summary><h3>B. Bukti konvergensi ke N(0, 1) melalui ekspansi fungsi karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: bukti konvergensi ke n(0, 1) melalui ekspansi fungsi karakteristik.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan konvergensi normal bagi proses Poisson kompaun dengan ekspansi fungsi karakteristik, serta menjelaskan peran momen lompatan dan superposisi.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju λ dan lompatan X, fungsi karakteristik S(t) ialah exp{λt(φX(u)−1)}.</li><li>Rataan dan varians S(t): λtμ dan λtE[X²], dengan μ=E[X]; varians memakai momen kedua, bukan Var(X) saja.</li><li>Ekspansi φX di sekitar nol menghasilkan fungsi karakteristik limit e^(−u²/2) bagi peubah terstandar.</li><li>Superposisi proses independen menambah laju; distribusi lompatan gabungan merupakan campuran berbobot laju.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil N(t)~Poisson(λt), dan lompatan iid X₁,X₂,… yang independen dari N. Definisikan S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ, φX(u)=E[e^(iuX)], μ=E[X], serta m₂=E[X²]∈(0,∞). Maka E[S(t)]=λtμ dan Var(S(t))=λtm₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk t→∞, tetapkan Zₜ=(S(t)−λtμ)/√(λtm₂). Log fungsi karakteristiknya ialah λt{φX(u/√(λtm₂))−1−iuμ/√(λtm₂)}. Dengan φX(v)=1+iμv−m₂v²/2+o(v²), ekspresi ini menuju −u²/2. Teorema kontinuitas Lévy memberi Zₜ⇒N(0,1). Untuk superposisi independen, jumlahkan eksponen fungsi karakteristik; laju total ialah jumlah laju.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan λ=1, t=100, dan X=1 atau 3 dengan peluang sama. Maka μ=2, m₂=5, E[S]=200, Var(S)=500. Aproksimasi P(S≤230)=Φ(30/√500)=Φ(1,3416)≈0,9102. Latihan: hitung parameter normal untuk t=400; jawabannya rataan 800 dan varians 2000.</p>
<h4>Batas Cakupan</h4><p>Distribusi Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Pembahasan ini tidak mencakup penetapan harga, solvabilitas, atau aktuaria dan risiko asuransi lanjut; rujuk Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Hasil menghubungkan teorema limit pusat dengan fungsi karakteristik dan teorema superposisi. Jika proses independen memiliki laju λⱼ dan lompatan Xⱼ, eksponen gabungan ialah Σⱼλⱼt(φXⱼ(u)−1).</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti m₂ dengan Var(X), menganggap lompatan wajib positif, atau memakai pendekatan normal tanpa skala dan pemusatan yang benar. Ekspansi berlaku saat argumen menuju nol; konvergensi distribusi juga tidak menjamin pendekatan akurat pada t kecil.</p>
  </details>

  <details>
  <summary><h3>C. Ukuran kecondongan (skewness) γ_1 = E[Y³] / (√(λt) · (E[Y²])^{3/2}) sebagai indeks akurasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: ukuran kecondongan (skewness) γ_1 = e[y³] / (√(λt) · (e[y²])^{3/2}) sebagai indeks akurasi.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kecondongan terstandar proses Poisson kompaun mengukur penyimpangan dari pendekatan normal, serta bagaimana superposisi memengaruhi ukuran tersebut.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju λ dan horizon t, N(t) berdistribusi Poisson(λt); lompatan Y_i saling bebas, identik, dan bebas dari N(t).</li><li>Jika S(t)=∑_{i=1}^{N(t)}Y_i, maka κ₂(S)=λtE[Y²] dan κ₃(S)=λtE[Y³]; keduanya memakai momen mentah lompatan.</li><li>Kecondongan γ₁=κ₃/κ₂^{3/2}; untuk lompatan nonnegatif, nilai kecil mendukung pendekatan normal yang lebih baik, tetapi bukan jaminan galat tertentu.</li><li>Untuk proses independen, superposisi menjumlahkan laju dan kumulan; kecondongan gabungan dihitung dari kumulan total, bukan dengan merata-ratakan γ₁.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anggap E[|Y|³]&lt;∞ dan E[Y²]&gt;0. Dengan μ=λt, S(t) adalah jumlah bertanda lompatan hingga waktu t. Karena fungsi pembangkit kumulan S ialah μ(E[e^{uY}]−1), kumulan ke-r adalah μE[Y^r] bila momen terkait ada. Maka γ₁=E[Y³]/(√(λt)·(E[Y²])^{3/2}), sesuai definisi skewness κ₃/κ₂^{3/2}. Untuk lompatan bertanda, γ₁ dapat negatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung m₂=E[Y²], m₃=E[Y³], lalu κ₂=λt m₂ dan κ₃=λt m₃; akhirnya γ₁=κ₃/κ₂^{3/2}. Pada superposisi proses independen j dengan laju λ_j dan hukum lompatan Y_j, gunakan κ₂= t∑_jλ_jE[Y_j²] dan κ₃=t∑_jλ_jE[Y_j³], kemudian ambil rasionya. γ₁ mengecil seperti (λt)^{-1/2} jika momen tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λt=9 dan P(Y=1)=P(Y=2)=1/2. Maka E[Y²]=(1+4)/2=2,5 dan E[Y³]=(1+8)/2=4,5. Jadi γ₁=4,5/(3·2,5^{3/2})≈0,3795. Jawaban numerik akhir: 0,3795. Latihan: periksa bahwa E[S]=13,5 dan Var(S)=22,5.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penetapan harga, cadangan, dan risiko asuransi lanjut berada di Matematika Keuangan. Pembahasan ini tidak menetapkan ambang universal untuk kelayakan aproksimasi normal.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan teorema limit pusat pada jumlah acak dan melengkapi pembahasan superposisi, penandaan, serta penipisan proses Poisson. Ukuran γ₁ membantu membandingkan distribusi kompaun dengan normal sebelum galat aproksimasi ditelaah lebih lanjut.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti E[Y²] dengan Var(Y): varians S(t)=λtE[Y²], bukan λtVar(Y). Jangan memakai momen terpusat lompatan untuk E[Y³] dalam rumus ini. Pastikan λt&gt;0 dan momen hingga; untuk lompatan bertanda, jangan menyimpulkan arah atau besar galat normal hanya dari γ₁.</p>
  </details>

  <details>
  <summary><h3>D. Koreksi kecondongan sederhana (normal-power approximation tingkat pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: koreksi kecondongan sederhana (normal-power approximation tingkat pengantar).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membangun aproksimasi normal bagi proses Poisson kompaun, lalu memperbaiki kuantilnya dengan koreksi kecondongan orde pertama; asumsi, parameter, dan keterbatasannya dinyatakan secara eksplisit.</p>
<h4>Poin bahasan</h4><ul><li>Superposisi proses Poisson independen berintensitas λᵢ menghasilkan proses Poisson berintensitas λ=Σλᵢ.</li><li>Untuk S(t)=Σⱼ₌₁ᴺ⁽ᵗ⁾Xⱼ, dengan N(t)~Poisson(λt) dan lompatan iid independen, κᵣ(S)=λt E[Xʳ], bila momen terkait ada.</li><li>μ=λt E[X], σ²=λt E[X²], dan γ₁=E[X³]/(√(λt)[E[X²]]³ᐟ²); ini kecondongan terstandar S.</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil λ,t&gt;0 dan lompatan Xⱼ yang saling bebas serta bebas dari N(t). Jika E[X²]&gt;0, standardisasi Z=(S−μ)/σ mempunyai varians satu. Untuk λt besar dan momen ketiga hingga, Z mendekati normal baku; γ₁ mengukur koreksi asimetri. Lompatan boleh bernilai negatif, tetapi interpretasi sebagai klaim positif memerlukan Xⱼ≥0.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kuantil peluang p, tetapkan zₚ=Φ⁻¹(p). Koreksi Cornish–Fisher orde pertama memberi qₚ≈μ+σ[zₚ+(γ₁/6)(zₚ²−1)]. Hitung momen lompatan, lalu μ, σ, γ₁, dan akhirnya qₚ. Ini pendekatan asimtotik, bukan identitas; untuk S bernilai bulat, bulatkan kuantil sesuai definisi kuantil diskret dan periksa galat bila memungkinkan.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan λt=4 dan Xⱼ=1. Maka S=N(4), μ=4, σ=2, γ₁=1/√4=0,5. Untuk p=0,95, zₚ≈1,64485; rumus memberi q₀,₉₅≈4+2[1,64485+(0,5/6)(1,64485²−1)]≈7,57. Karena S bulat, prediksi kuantilnya 8. Verifikasi eksak: P(S≤7)=0,9489&lt;0,95 dan P(S≤8)=0,9786≥0,95; jadi kuantil eksak juga 8.</p>
<h4>Batas Cakupan</h4><p>Distribusi Poisson dasar dirujuk ke Buku 26; Markov kontinu ke Buku 30. Pembahasan tidak mencakup model aktuaria atau risiko asuransi lanjut; rujuk Matematika Keuangan. Koreksi ini tidak menjamin akurasi untuk λt kecil, ekor ekstrem, atau lompatan berekor berat.</p>
<h4>Keterkaitan</h4><p>Superposisi menjelaskan penjumlahan intensitas, sedangkan penandaan memberi lompatan dengan hukum campuran. Kumulannya menghubungkan struktur proses dengan teorema limit pusat; koreksi kecondongan menambahkan informasi momen ketiga yang hilang pada pendekatan normal biasa.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai Var(S)=λt Var(X): varians yang benar ialah λt E[X²], sebab jumlah lompatan acak. Jangan memakai momen pusat ketiga X sebagai pengganti E[X³] dalam γ₁. Koreksi bertanda negatif untuk zₚ²&lt;1; hasil di luar dukungan atau kuantil yang tak monoton menandakan aproksimasi tidak layak.</p>
  </details>

  <details>
  <summary><h3>E. Kapan aproksimasi Normal gagal: nilai λt kecil atau distribusi Y berekor berat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: kapan aproksimasi normal gagal: nilai λt kecil atau distribusi y berekor berat.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Menilai kelayakan aproksimasi Normal bagi proses Poisson kompaun, mengidentifikasi kegagalannya saat intensitas kecil atau lompatan berekor berat, serta memilih pemeriksaan atau pendekatan alternatif secara tepat.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju λ dan waktu t, banyak kejadian N(t) berdistribusi Poisson(λt); total S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ.</li><li>Jika E[Y]=μ dan E[Y²]&lt;∞, E[S(t)]=λtμ dan Var(S(t))=λtE[Y²]; simpangan baku relatif terhadap rerata membantu menilai efek lompatan.</li><li>λt kecil menyisakan massa besar di nol; ekor berat, khususnya E[Y²]=∞, menggagalkan CLT Normal biasa.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anggap Yᵢ saling bebas, identik, dan bebas dari N(t). λ&gt;0 ialah laju kejadian, t≥0, dan m=λt intensitas kumulatif. Aproksimasi Normal standar untuk S(t) memakai rerata mμ dan varians mE[Y²], bukan mVar(Y) saja. Keberlakuannya memerlukan kondisi momen dan rezim limit yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4><p>Fungsi pembangkit momen, bila ada, ialah Mₛ(θ)=exp{m(Mᵧ(θ)−1)}. Periksa m, momen Y, kecondongan, dan dominasi lompatan; lalu bandingkan peluang/kuantil Normal dengan distribusi eksak atau simulasi. Bila m kecil, hitung P(N=k)=e⁻ᵐmᵏ/k! dan campurkan distribusi jumlah k lompatan. Ekor berat memerlukan metode yang sesuai, bukan klaim CLT tanpa syarat.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil m=0,4 dan Y=2 pasti. Maka S=2N, P(S=0)=e⁻⁰·⁴≈0,6703. Normal bermomen sama memiliki rerata 0,8 dan varians 1,6. Dengan koreksi kontinuitas, P(S=0) diperkirakan P(X&lt;1)=Φ((1−0,8)/√1,6)=Φ(0,1581)≈0,5628; galatnya sekitar 0,1075. Latihan: hitung P(S=0) untuk m=2; jawabannya e⁻²≈0,1353.</p>
<h4>Batas Cakupan</h4><p>Uraian dibatasi pada diagnosis probabilistik dan aproksimasi jumlah lompatan. Distribusi Poisson dasar dirujuk ke Buku 26, Markov kontinu ke Buku 30, sedangkan aktuaria dan risiko asuransi lanjut ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Superposisi proses Poisson independen menjumlahkan laju; penandaan memberi struktur lompatan kompaun. Gagasan ini menghubungkan teorema limit pusat, fungsi pembangkit, dan pemodelan agregat.</p>
<h4>Kesalahan umum</h4><p>Menganggap m besar saja menjamin Normal, memakai varians mVar(Y), atau mengabaikan ekor berat dan atom di nol. Periksa momen, skala lompatan, serta ketelitian yang dibutuhkan sebelum memakai pendekatan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Ketidaksamaan Ekor, Batas Chernoff, dan Ekspektasi Terpotong</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang ketidaksamaan ekor, batas chernoff, dan ekspektasi terpotong beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Batas Markov dan Chebyshev untuk P(X(t) ≥ a) berbasis E[X(t)] dan Var(X(t))</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: batas markov dan chebyshev untuk p(x(t) ≥ a) berbasis e[x(t)] dan var(x(t)).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Menurunkan batas atas peluang ekor proses Poisson kompaun dari momen pertama dan kedua, serta menjelaskan bagaimana superposisi proses mengubah parameter yang diperlukan untuk menghitung batas tersebut.</p>
<h4>Poin bahasan</h4><ul><li>Jika laju kedatangan λ dan besar tanda iid Y≥0, maka X(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, dengan N(t)~Poisson(λt).</li><li>E[X(t)]=λt E[Y] dan Var(X(t))=λt E[Y²], bukan λt Var(Y).</li><li>Untuk a>0, Markov memberi P(X(t)≥a)≤E[X(t)]/a; untuk a>E[X(t)], Chebyshev memberi P(X(t)≥a)≤Var(X(t))/(a−E[X(t)])².</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil N(t) proses Poisson homogen berlaju λ, bebas dari tanda iid Y₁,Y₂,… dengan E[Y²]&lt;∞. X(t) adalah total tanda hingga waktu t. Untuk proses independen, superposisi kedatangan berlaju λ₁,…,λₖ kembali Poisson, berlaju λΣ=∑ⱼλⱼ; bila tanda berasal dari sumber berbeda, momen tanda campuran harus dihitung menurut proporsi λⱼ/λΣ.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung m₁=E[Y], m₂=E[Y²], lalu μ=λt m₁ dan σ²=λt m₂. Untuk ambang a>μ, gunakan min{μ/a, σ²/(a−μ)²} sebagai batas yang sah; untuk a≤μ, Chebyshev satu sisi tersebut tidak berlaku. Potong batas peluang pada 1. Pada superposisi, ganti λ dengan λΣ dan gunakan momen tanda gabungan yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan λ=2 per satuan waktu, t=2, dan P(Y=1)=P(Y=2)=1/2. Maka m₁=1,5, m₂=2,5, μ=6, σ²=10. Untuk a=12, Markov memberi P(X(2)≥12)≤6/12=0,5; Chebyshev memberi ≤10/(12−6)²=10/36=5/18≈0,278. Batas gabungan adalah 5/18.</p>
<h4>Batas Cakupan</h4><p>Distribusi Poisson dasar dirujuk ke Buku 26; proses dan Markov kontinu ke Buku 30. Pembahasan ini tidak mencakup penaksiran parameter, tanda bertanda negatif, ataupun aktuaria dan risiko asuransi lanjut, yang dirujuk ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai momen proses Poisson kompaun dan superposisi untuk menyiapkan batas Chernoff serta ekspektasi terpotong pada bagian berikutnya. Batas momen mudah dihitung, tetapi sering konservatif.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan E[Y²] dengan Var(Y): Var(X(t))=λt E[Y²]. Pastikan Y≥0 sebelum memakai Markov untuk X(t), a>μ sebelum memakai bentuk Chebyshev ekor atas, dan jangan menjumlahkan laju tanpa memastikan proses independen.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan batas atas Chernoff menggunakan MGF kompaun: exp(λt(M_Y(u)−1) − ua)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: penurunan batas atas chernoff menggunakan mgf kompaun: exp(λt(m_y(u)−1) − ua).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Menurunkan batas Chernoff bagi jumlah klaim kompaun dan menjelaskan bagaimana superposisi proses Poisson mempertahankan bentuk kompaun dengan laju serta distribusi tanda yang sesuai.</p>
<h4>Poin bahasan</h4><ul><li>Untuk proses bertanda, jumlah kejadian hingga waktu t ialah S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ, dengan N(t)~Poisson(λt) dan tanda iid, bebas dari N(t).</li><li>MGF jumlah: M_S(u)=E[eᵘˢ⁽ᵗ⁾]=exp{λt(M_Y(u)−1)}, selama M_Y(u) berhingga.</li><li>Untuk a> E[S(t)], Markov pada eᵘˢ memberi P(S(t)≥a)≤exp{λt(M_Y(u)−1)−ua}, u>0.</li><li>Proses bebas berlaju λⱼ dengan hukum tanda Fⱼ bersuperposisi menjadi proses berlaju Λ=Σⱼλⱼ; tanda gabungan berdistribusi campuran dengan bobot λⱼ/Λ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Y menyatakan ukuran satu tanda, M_Y(u)=E[eᵘʸ], dan N(t) jumlah kejadian pada [0,t]. Jika M_Y(u) ada, pengondisian terhadap N(t)=n memberi M_S(u)=exp{λt(M_Y(u)−1)}. Tanda dapat bernilai negatif, tetapi batas untuk ekor atas tetap memerlukan u>0.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap u>0 dalam domain M_Y, batasnya ialah exp{λt(M_Y(u)−1)−ua}; ambil infimum atas u>0. Jika minimum interior tercapai, u* memenuhi λtM′_Y(u*)=a. Untuk superposisi, ganti M_Y(u) dengan Σⱼ(λⱼ/Λ)M_{Yⱼ}(u); eksponen menjadi tΣⱼλⱼ(M_{Yⱼ}(u)−1)−ua. Jika tak ada akar, gunakan infimum pada domain yang tersedia.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λt=2 dan Y=1 pasti, sehingga S~Poisson(2) dan M_Y(u)=eᵘ. Untuk a=4, minimisasi 2(eᵘ−1)−4u memberi u*=ln 2. Maka P(S≥4)≤exp(2−4ln2)=0,461; nilai eksak 1−e⁻²(1+2+2+4/3)=0,143, jadi batasnya terverifikasi dan tidak melampaui peluang sebenarnya.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; ketaksamaan Markov kontinu ke Buku 30. Penetapan premi, cadangan, dan model risiko asuransi lanjut dibahas di Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>MGF mengubah penjumlahan tanda menjadi eksponen, sedangkan superposisi menggabungkan laju dan hukum tanda. Optimasi parameter menghubungkan model proses dengan batas ekor eksponensial.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai rumus MGF tanpa independensi tanda dan proses, atau di luar domain keberadaan M_Y. Tanda −ua wajib dipertahankan; batas berlaku untuk tiap u>0, bukan hanya u*. Jangan menyamakan distribusi tanda gabungan dengan campuran berbobot sama kecuali semua lajunya sama.</p>
  </details>

  <details>
  <summary><h3>C. Optimasi parameter u* pada kasus lonjakan eksponensial dan Bernoulli</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: optimasi parameter u* pada kasus lonjakan eksponensial dan bernoulli.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Mahasiswa mengoptimalkan parameter Chernoff untuk jumlah lonjakan pada proses Poisson kompaun, membedakan lonjakan eksponensial dan Bernoulli, serta menjelaskan hubungan superposisi dengan penipisan.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju kedatangan λ dan waktu t, N(t)~Poisson(λt); jumlah S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ memiliki fungsi pembangkit momen M_S(u)=exp{λt(M_X(u)−1)}.</li><li>Batas Chernoff: P(S≥x)≤exp{−ux+λt(M_X(u)−1)}, u≥0; titik stasioner memenuhi λtM′_X(u)=x.</li><li>Jika X~Eksponensial(β), u*=β−√(λtβ/x) untuk x>λt/β; jika tidak, minimum pada batas u=0.</li><li>Jika X~Bernoulli(p), S berdistribusi Poisson(λtp); untuk x>λtp, u*=ln[x/(λtp)] dan batasnya exp{−x ln[x/(λtp)]+x−λtp}.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anggap Xᵢ saling bebas, identik, tak negatif, dan bebas dari N(t). M_X(u)=E(e^{uX}) pada daerah keberadaannya. Untuk superposisi proses Poisson independen berlaju λⱼ, laju totalnya Σⱼλⱼ; penandaan Bernoulli dengan peluang p menghasilkan laju λp.</p>
<h4>Rumus &amp; prosedur</h4><p>Minimalkan ψ(u)=−ux+λt[M_X(u)−1] pada u≥0 dan daerah M_X terhingga. Periksa u=0 serta solusi λtM′_X(u)=x; pilih minimum yang sah. Untuk eksponensial, M_X(u)=β/(β−u), 0≤u&lt;β. Untuk Bernoulli, M_X(u)=1−p+peᵘ. Batas berlaku untuk x riil positif; pada kasus Bernoulli, x dapat diganti ambang bilangan bulat yang relevan.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λt=2, X~Eksponensial(β=3), dan x=2. Maka u*=3−√3≈1,268 (satuan kebalikan lonjakan), dan ψ(u*)=−2u*+2[3/(3−u*)−1]≈−1,072; jadi P(S≥2)≤e⁻¹·⁰⁷²≈0,342. Verifikasi: 3/(3−u*)=√3. Latihan: λt=4, p=0,5, x=4; u*=ln2 dan batas Chernoff=e⁻⁰·⁶¹⁴≈0,541.</p>
<h4>Batas Cakupan</h4><p>Distribusi Poisson dasar dirujuk ke Buku 26; proses Markov kontinu ke Buku 30. Penetapan premi, agregasi klaim, dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Superposisi menjumlahkan laju proses independen, sedangkan penipisan memilih kedatangan melalui penandaan. Keduanya mengubah parameter Poisson dan karena itu mengubah eksponen Chernoff; hasil ini menyiapkan pembahasan konsentrasi dan ekspektasi terpotong.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai M_X(u) di luar daerah konvergensinya atau mengabaikan batas u≥0. Persamaan stasioner belum menjamin minimum interior; bandingkan dengan u=0. Pada Bernoulli, jangan menyamakan peluang p dengan laju λp tanpa faktor waktu t.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan ekspektasi selisih berlebih E[(X(t) − d)_+] melalui integrasi ekor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: perhitungan ekspektasi selisih berlebih e[(x(t) − d)_+] melalui integrasi ekor.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menurunkan ekspektasi selisih berlebih proses Poisson kompaun dengan mengintegrasikan peluang ekor, lalu menghubungkannya dengan superposisi proses.</p>
<h4>Poin bahasan</h4><ul><li>Untuk peubah acak taknegatif, identitas ekor memberi E[(X−d)<sub>+</sub>]=∫<sub>d</sub><sup>∞</sup>P(X&gt;x)dx, d≥0.</li><li>Jika X(t)=∑<sub>i=1</sub><sup>N(t)</sup>Y<sub>i</sub>, N(t)~Pois(λt), maka P(X(t)&gt;x)=∑<sub>n=0</sub><sup>∞</sup>e<sup>−λt</sup>(λt)<sup>n</sup>/n! P(∑<sub>i=1</sub><sup>n</sup>Y<sub>i</sub>&gt;x).</li><li>Untuk proses independen, laju superposisi ialah λ=∑<sub>j</sub>λ<sub>j</sub>; jika tanda sumber dipertahankan, campuran ukuran lompatan berbobot λ<sub>j</sub>/λ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993), superposisi, penandaan, penipisan, dan teorema Campbell.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil d≥0 dan z<sub>+</sub>=max(z,0). N(t) menghitung kedatangan hingga t; Y<sub>i</sub> adalah ukuran lompatan iid taknegatif, independen dari N(t). X(t) menyatakan jumlah lompatan. Diasumsikan ekspektasi yang dihitung ada; identitas integral tetap berlaku dalam nilai takhingga.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Tonelli: (X−d)<sub>+</sub>=∫<sub>d</sub><sup>∞</sup>1{X&gt;x}dx, sehingga E[(X−d)<sub>+</sub>]=∫<sub>d</sub><sup>∞</sup>P(X&gt;x)dx. Prosedur: tentukan ekor X, substitusikan ke integral, lalu evaluasi atau batasi integral. Untuk batas Chernoff, bila M<sub>X</sub>(θ)=E[e<sup>θX</sup>] ada, P(X&gt;x)≤e<sup>−θx</sup>M<sub>X</sub>(θ), θ&gt;0; integrasikan batas hanya pada daerah berlakunya.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan N(1)~Pois(2), setiap Y<sub>i</sub>=1, jadi X(1)=N(1). Untuk d=1, E[(N−1)<sub>+</sub>]=∫<sub>1</sub><sup>∞</sup>P(N&gt;x)dx=∑<sub>k=2</sub><sup>∞</sup>P(N≥k)=E[N]−P(N≥1)=2−(1−e<sup>−2</sup>)=1+e<sup>−2</sup>≈1,1353. Latihan: tuliskan integral untuk d=2.</p>
<h4>Batas Cakupan</h4><p>Distribusi Poisson dasar dirujuk ke Buku 26; proses Markov kontinu ke Buku 30. Penetapan premi, cadangan, dan risiko asuransi lanjut dibahas di Matematika Keuangan; di sini fokus pada identitas ekor dan model probabilitas.</p>
<h4>Keterkaitan</h4><p>Superposisi menjumlahkan laju kedatangan independen, sedangkan penandaan memilih jenis lompatan. Keduanya membantu membentuk hukum X(t), yang ekornya menjadi masukan langsung bagi ekspektasi terpotong.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti P(X&gt;x) dengan P(X≥x) tanpa memeriksa atom; pada integral kontinu, perbedaan di titik tunggal tidak mengubah nilai. Jangan menganggap X(t) Poisson bila ukuran lompatan bukan selalu satu, atau mengintegralkan batas Chernoff di luar syarat keberadaan M<sub>X</sub>(θ).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan ketajaman batas Chebyshev versus Chernoff pada contoh numerik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: perbandingan ketajaman batas chebyshev versus chernoff pada contoh numerik.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Membandingkan ketajaman batas Chebyshev dan Chernoff untuk ekor atas proses Poisson kompaun, serta menjelaskan peran fungsi pembangkit momen dan superposisi dalam perhitungan.</p>
<h4>Poin bahasan</h4><ul><li>Untuk N(t)~Pois(λt) dan tanda iid Yᵢ bebas dari N, S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ memiliki E[S]=λtE[Y] dan Var(S)=λtE[Y²], bila momen terkait berhingga.</li><li>Batas Chebyshev memakai momen dua; batas Chernoff mengoptimalkan e^(−θx)E[e^(θS)] atas θ&gt;0.</li><li>MGF kompaun M_S(θ)=exp{λt(M_Y(θ)−1)}; superposisi proses Poisson independen menjumlahkan laju.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil t tetap, λ&gt;0, N~Pois(λt), dan S=Σᵢ₌₁ᴺYᵢ, dengan S=0 jika N=0. Misalkan m=E[S], v=Var(S), dan x&gt;m. Ekor yang dibandingkan ialah P(S≥x). Untuk θ&gt;0, M_S(θ) harus berhingga agar batas Chernoff berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Chebyshev memberi P(S≥x)≤v/[v+(x−m)²] melalui bentuk satu sisi Cantelli; bentuk dua sisi yang lebih longgar ialah v/(x−m)². Chernoff memberi P(S≥x)≤inf_{θ&gt;0}exp{−θx+λt(M_Y(θ)−1)}. Turunkan eksponen, cari titik minimum positif, lalu bandingkan batas—bukan menganggapnya sebagai peluang tepat.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan λt=10 dan setiap tanda Yᵢ=2 pasti. Maka S=2N, m=20, v=40. Untuk x=40, Chebyshev dua sisi memberi 40/20²=0,1 (Cantelli: 40/(40+400)=0,0909). Karena M_S(θ)=exp[10(e^(2θ)−1)], optimasi memberi θ=½ln2 dan batas Chernoff exp[−10(2ln2−1)]≈0,0209. Jadi Chernoff lebih tajam. Latihan: ulangi pada x=30; gunakan θ* dari turunan eksponen.</p>
<h4>Batas Cakupan</h4><p>Uraian dibatasi pada batas ekor dan contoh kompaun sederhana; teori Poisson dasar dirujuk ke Buku 26, Markov kontinu ke Buku 30, sedangkan aktuaria dan risiko asuransi lanjut ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>MGF kompaun menghubungkan penjumlahan acak tanda dengan Chernoff. Superposisi Poisson independen menghasilkan laju total λ=Σⱼλⱼ; jika distribusi tanda berbeda, tanda gabungan mengikuti campuran berbobot laju. Ini mendukung analisis agregat tanpa mengubah syarat keberhinggaan MGF.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan Var(S) dengan λtVar(Y); komponen variasi jumlah tanda juga berkontribusi, sehingga Var(S)=λtE[Y²]. Jangan memakai MGF di luar domain keberhinggaannya, mengabaikan syarat θ&gt;0, atau menyebut batas sebagai nilai peluang. Superposisi mensyaratkan proses yang dijumlahkan independen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Simulasi Monte Carlo Proses Poisson Kompaun dan Superposisi</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang simulasi monte carlo proses poisson kompaun dan superposisi beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Algoritma pembangkitan langsung: sampel N ~ Poisson(λt), lalu jumlahkan N sampel Y_i</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: algoritma pembangkitan langsung: sampel n ~ poisson(λt), lalu jumlahkan n sampel y_i.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Merancang simulasi langsung proses Poisson kompaun dan memahami superposisi melalui pembangkitan banyaknya kejadian, penjumlahan tanda, serta pemeriksaan momen teoretis.</p>
<h4>Poin bahasan</h4><ul><li>Jumlah kejadian pada interval panjang t: N∼Poisson(λt).</li><li>Tanda Yᵢ saling bebas, berdistribusi identik, dan bebas dari N; S(t)=∑ᵢ₌₁ᴺYᵢ.</li><li>Jika m₁=E[Y] dan m₂=E[Y²], maka E[S(t)]=λtm₁ dan Var(S(t))=λtm₂.</li><li>Superposisi proses Poisson independen berintensitas λⱼ adalah Poisson berintensitas ∑ⱼλⱼ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Proses kompaun S(t) menyatakan total akumulasi tanda hingga waktu t. Intensitas kejadian λ&gt;0, tanda Yᵢ mempunyai distribusi F dan momen yang diperlukan, sedangkan N menghitung kejadian pada [0,t]. Untuk N=0, jumlah kosong ditetapkan S(t)=0.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil N∼Poisson(λt), bangkitkan N tanda bebas Y₁,…,Yᴺ∼F, lalu hitung S=∑Yᵢ. Ulangi untuk replikasi berikutnya. Identitas Var(S)=λtE[Y²] mengikuti hukum varians total. Untuk proses independen j, bangkitkan tiap Sⱼ tersendiri dan jumlahkan; intensitas gabungan ialah Λ=∑λⱼ.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan λ=3 per satuan waktu, t=2, dan Y bernilai 1 atau 3 dengan peluang sama. Maka N∼Poisson(6), E[Y]=2, E[Y²]=5; hasil teoretis E[S]=12 dan Var(S)=30. Pada satu realisasi, jika N=3 dan tanda yang terambil 1, 2, 4, maka S=7. Latihan: hitung peluang N=0; jawaban e⁻⁶≈0,00248.</p>
<h4>Batas Cakupan</h4><p>Distribusi Poisson dasar dirujuk ke Buku 26. Teori proses Markov kontinu dirujuk ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan simulasi Monte Carlo untuk estimasi distribusi total klaim atau akumulasi bertanda. Superposisi menghubungkan sumber kejadian independen; hasil simulasi dapat dibandingkan dengan momen analitis sebagai pemeriksaan.</p>
<h4>Kesalahan umum</h4><p>Jangan mengambil N dari Poisson(λ) tanpa faktor t, menganggap Var(S)=λtVar(Y), atau membangkitkan tanda yang bergantung pada N tanpa model khusus. Pastikan juga laju pada superposisi dijumlahkan hanya untuk proses independen.</p>
  </details>

  <details>
  <summary><h3>B. Algoritma berbasis waktu antar-kedatangan eksponensial untuk melacak lintasan penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: algoritma berbasis waktu antar-kedatangan eksponensial untuk melacak lintasan penuh.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Merancang simulasi lintasan penuh proses Poisson kompaun melalui waktu antar-kedatangan eksponensial, lalu menggabungkan beberapa proses independen tanpa kehilangan waktu maupun penanda kejadian.</p>
<h4>Poin bahasan</h4><ul><li>Antar-kedatangan \(E_i\sim\mathrm{Eksponensial}(\lambda)\) independen menghasilkan waktu \(T_n=\sum_{i=1}^nE_i\).</li><li>Untuk tanda \(Y_i\) iid dan independen dari kedatangan, lintasan \(S(t)=\sum_{i:T_i\le t}Y_i\); jumlah kejadian \(N(t)\sim\mathrm{Poisson}(\lambda t)\).</li><li>Superposisi proses berintensitas \(\lambda_j\) memberi laju \(\Lambda=\sum_j\lambda_j\); label kejadian bertipe \(j\) dengan peluang \(\lambda_j/\Lambda\).</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil horizon \(H&gt;0\), laju \(\lambda&gt;0\), dan tanda iid \(Y_i\) dengan distribusi \(F_Y\), independen dari \(N\). Proses kompaun \(S(t)\) berawal dari nol; lintasannya konstan di antara \(T_i\) dan meloncat sebesar \(Y_i\) pada \(T_i\). Untuk beberapa sumber independen, tiap kedatangan membawa label sumber.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap \(i\), bangkitkan \(U_i\sim\mathrm{Seragam}(0,1)\), tetapkan \(E_i=-\ln U_i/\lambda\), lalu perbarui \(T_i=T_{i-1}+E_i\), dengan \(T_0=0\). Selama \(T_i\le H\), bangkitkan \(Y_i\sim F_Y\) dan catat \((T_i,Y_i,S(T_i))\), dengan \(S(T_i)=S(T_{i-1})+Y_i\). Hentikan saat \(T_i&gt;H\). Pada superposisi, gunakan \(\Lambda\) untuk waktu tunggu dan pilih label \(j\) dengan peluang \(\lambda_j/\Lambda\); bangkitkan tanda sesuai sumber terpilih.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil \(\lambda=2\), \(H=1\), dan \(U_1=e^{-0,4}\), \(U_2=e^{-0,8}\), \(U_3=e^{-1,2}\). Waktu tunggu berturut-turut \(0,2;0,4;0,6\), sehingga \(T_1=0,2\), \(T_2=0,6\), \(T_3=1,2&gt;H\). Jika tanda pada dua kejadian pertama \(3\) dan \(-1\), lintasan akhir \(S(1)=3-1=\mathbf{2}\), dengan \(N(1)=2\).</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penilaian aktuaria dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Simulasi menghubungkan distribusi eksponensial, jumlah Poisson, tanda acak, dan superposisi. Lintasan yang direkam mendukung estimasi Monte Carlo atas \(E[S(t)]\), peluang ambang, serta pemeriksaan terhadap \(E[S(t)]=\lambda tE[Y]\) bila \(E|Y|&lt;\infty\).</p>
<h4>Kesalahan umum</h4><p>Jangan memakai \(U_i\) langsung sebagai waktu tunggu, memasukkan kejadian pertama sesudah \(H\), atau menganggap tanda bergantung pada waktu tanpa model. Pada superposisi, laju total adalah jumlah laju, bukan rata-ratanya; label juga harus dipilih dengan peluang proporsional terhadap laju sumber.</p>
  </details>

  <details>
  <summary><h3>C. Simulasi superposisi dengan kompetisi waktu kedatangan minimum atau laju gabungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: simulasi superposisi dengan kompetisi waktu kedatangan minimum atau laju gabungan.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Subbab ini membangun simulasi superposisi proses Poisson independen dengan dua cara yang ekuivalen: memilih waktu kedatangan minimum atau membangkitkan laju gabungan. Mahasiswa dapat membuktikan distribusi waktu dan sumber kejadian, lalu memeriksa simulasi melalui nilai teoretis.</p>
<h4>Poin bahasan</h4><ul><li>Untuk proses independen ber-laju λᵢ, waktu tunggu berikutnya Xᵢ berdistribusi Eksponensial(λᵢ); minimum X=minᵢXᵢ berparameter Λ=Σᵢλᵢ.</li><li>Peluang sumber p terpilih adalah P(Xₚ=X)=λₚ/Λ; label kejadian independen dari X.</li><li>Superposisi adalah Poisson berlaju Λ; bersyarat pada N(T)=n, label sumber tiap kejadian independen dengan peluang λᵢ/Λ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993), superposisi dan penandaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan Nᵢ(t), i=1,…,m, proses Poisson homogen saling independen dengan laju λᵢ&gt;0. Proses superposisi N(t)=ΣᵢNᵢ(t) menghitung seluruh kejadian hingga t. Λ=Σᵢλᵢ menyatakan laju gabungan; J menandai sumber kejadian berikutnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk waktu tunggu independen Xᵢ~Exp(λᵢ), P(X&gt;t)=∏ᵢe⁻λᵢᵗ=e⁻Λᵗ, sehingga X~Exp(Λ), dan P(J=j)=λⱼ/Λ. Simulasi: (1) bangkitkan U~Unif(0,1), tetapkan X=−ln(U)/Λ; (2) pilih J dengan peluang λⱼ/Λ; (3) majukan waktu sebesar X dan ulangi sampai horizon T. Alternatifnya, simulasikan tiap proses lalu gabungkan waktu dan urutkan. Nilai seri waktu kontinu berpeluang nol.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ₁=2 dan λ₂=3 per jam, horizon T=1 jam. Maka Λ=5, E[N(1)]=5, P(N(1)=0)=e⁻⁵≈0,006738, dan peluang kejadian pertama berasal dari proses 1 adalah 2/5=0,4. Latihan: hitung peluang label pertama 2; jawabannya 3/5=0,6.</p>
<h4>Batas Cakupan</h4><p>Distribusi dan sifat dasar proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Pembahasan tidak mencakup aktuaria atau risiko asuransi lanjut, yang ditempatkan dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Superposisi menjadi dasar simulasi proses Poisson kompaun: setelah memilih sumber kejadian, besar lompatan dapat dibangkitkan dari distribusi tanda sumber tersebut. Penandaan juga terkait dengan thinning dan simulasi sistem kedatangan multikelas.</p>
<h4>Kesalahan umum</h4><p>Jangan menjumlahkan waktu tunggu, bukan laju; minimum waktu tunggu berparameter Σλᵢ. Jangan memilih sumber seragam kecuali semua λᵢ sama. Menggabungkan proses independen tidak mengharuskan laju sama, tetapi ketergantungan antarsumber membatalkan rumus standar. Bedakan jumlah kejadian total dari jumlah per sumber, dan gunakan satuan waktu yang konsisten.</p>
  </details>

  <details>
  <summary><h3>D. Simulasi penipisan (thinning) dan validasi empiris independensi antar-kanal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: simulasi penipisan (thinning) dan validasi empiris independensi antar-kanal.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Merancang simulasi penipisan proses Poisson bertanda, lalu memeriksa secara empiris apakah kanal hasil pemisahan saling independen. Mahasiswa menghubungkan konstruksi probabilistik, algoritme, dan diagnostik statistik.</p>
<h4>Poin bahasan</h4><ul><li>Penandaan independen dengan peluang kanal tetap menguraikan proses Poisson menjadi proses Poisson independen.</li><li>Untuk laju induk λ dan peluang pⱼ, laju kanal j ialah λⱼ=λpⱼ; peluang sisa 1−Σpⱼ membentuk kanal tak terpilih.</li><li>Simulasikan waktu antarkedatangan eksponensial, beri tanda kategoris, lalu hitung Nⱼ(T).</li><li>Validasi melalui rerata, varians, kovarians, dan korelasi antarkanal pada banyak replikasi.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>N(t) ialah proses Poisson homogen berlaju λ. Setiap kedatangan diberi tepat satu tanda j dengan peluang pⱼ, secara independen dari waktu dan tanda lain, dengan Σⱼpⱼ≤1. Nⱼ(t) menghitung kedatangan bertanda j hingga t. Secara teori, Nⱼ adalah Poisson berlaju λpⱼ dan proses-proses kanal berbeda saling independen.</p>
<h4>Rumus &amp; prosedur</h4><p>Bangkitkan Δᵢ∼Eksponensial(λ), tetapkan Tᵢ=Σₖ≤ᵢΔₖ, dan berhenti saat Tᵢ&gt;T. Ambil tanda Zᵢ dari kategori dengan peluang pⱼ, lalu tambah hitungan kanal Zᵢ. Maka Nⱼ(T)∼Poisson(λpⱼT), E[Nⱼ]=Var(Nⱼ)=λpⱼT, dan Cov(Nⱼ,Nₖ)=0 untuk j≠k. Ulangi R kali; taksiran kovarians mendekati nol, tetapi bukan bukti independensi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=10 per jam, T=2 jam, p₁=0,3 dan p₂=0,2. Laju kanal ialah 3 dan 2 per jam; E[N₁]=6, Var(N₁)=6, E[N₂]=4, Var(N₂)=4, dan Cov(N₁,N₂)=0. Dengan R=10.000, rerata sampel diharapkan dekat 6 dan 4. Latihan: hitung peluang kanal 1 kosong; jawabannya e⁻⁶≈0,00248.</p>
<h4>Batas Cakupan</h4><p>Dasar distribusi dan proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Risiko agregat aktuaria dan aplikasi asuransi lanjut dibahas di Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan superposisi, penandaan, dan proses Poisson kompaun melalui simulasi. Jumlah agregat bertanda dapat ditulis S(T)=ΣⱼΣᵢ≤Nⱼ(T)Xᵢⱼ; analisisnya menjadi dasar simulasi kerugian agregat.</p>
<h4>Kesalahan umum</h4><p>Jangan memberi satu kedatangan ke beberapa kanal sekaligus atau memakai tanda yang bergantung pada waktu tanpa mengubah model. Kovarians sampel yang kecil tidak membuktikan independensi; korelasi nol saja juga tidak cukup secara umum. Pastikan satuan λ dan T konsisten.</p>
  </details>

  <details>
  <summary><h3>E. Diagnostik konvergensi rata-rata dan variansi sampel terhadap nilai teoretis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: diagnostik konvergensi rata-rata dan variansi sampel terhadap nilai teoretis.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mendiagnosis konvergensi rata-rata dan variansi sampel simulasi proses Poisson kompaun menuju nilai teoretis, serta membedakan galat Monte Carlo dari ketidakcocokan model.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju λ dan horizon t, E[N(t)]=Var[N(t)]=λt.</li><li>Jika loncatan iid Y, independen dari N, maka E[X(t)]=λtμ dan Var[X(t)]=λtE[Y²]=λt(σ²+μ²).</li><li>Rata-rata sampel konsisten; galat bakunya berorde R<sup>−1/2</sup>. Variansi sampel juga konsisten bila momen keempat hingga.</li><li>Superposisi proses Poisson independen berlaju λ<sub>j</sub> memiliki laju total Σλ<sub>j</sub>; tandai asal setiap kejadian untuk memeriksa simulasi.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tetapkan X(t)=Σ<sub>i=1</sub><sup>N(t)</sup>Y<sub>i</sub>, dengan X(t)=0 jika N(t)=0. Misalkan E[Y]=μ dan Var(Y)=σ²&lt;∞. Dari R replikasi independen, tulis X<sub>r</sub>=X<sub>r</sub>(t), rata-rata X̄<sub>R</sub>, dan variansi sampel S²<sub>R</sub> dengan penyebut R−1.</p>
<h4>Rumus &amp; prosedur</h4><p>Nilai acuan adalah m=λtμ dan v=λt(σ²+μ²). Simulasikan N<sub>r</sub>~Poisson(λt), lalu bangkitkan N<sub>r</sub> loncatan iid dan jumlahkan. Hitung X̄<sub>R</sub>=ΣX<sub>r</sub>/R serta S²<sub>R</sub>=Σ(X<sub>r</sub>−X̄<sub>R</sub>)²/(R−1). Ulangi pada R yang meningkat; laporkan selisih relatif terhadap m dan v, dan bandingkan galat rata-rata dengan √(v/R). Konvergensi tidak menuntut setiap replikasi mendekati acuan.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2, t=3, dan P(Y=1)=P(Y=3)=1/2. Maka μ=2, σ²=1, E[Y²]=5; jadi E[X(3)]=2·3·2=12 dan Var[X(3)]=2·3·5=30. Jawaban numerik teoretis: rata-rata 12 dan variansi 30. Dalam simulasi, periksa apakah X̄<sub>R</sub> dan S²<sub>R</sub> mendekati kedua nilai itu saat R membesar.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Pembahasan tidak mencakup aktuaria atau risiko asuransi lanjut; rujuk Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan hukum bilangan besar, variansi total, simulasi Monte Carlo, dan superposisi. Diagnostik momen dapat mendeteksi kesalahan pembangkitan hitungan, loncatan, atau penggabungan aliran.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai λtσ² sebagai variansi: kontribusi variasi jumlah kejadian menambahkan λtμ². Jangan membagi variansi sampel dengan R jika mengklaim penduga tak bias. Fluktuasi pada R kecil bukan bukti kegagalan konvergensi; periksa pula independensi replikasi dan kesesuaian parameter.</p>
  </details>

  <details>
  <summary><h3>F. Estimasi interval kepercayaan Monte Carlo untuk peluang ekor P(X(t) > c)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F: estimasi interval kepercayaan monte carlo untuk peluang ekor p(x(t) > c).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab F.</p>
  <h4>Tujuan</h4><p>Merancang estimasi Monte Carlo dan interval kepercayaan (IK) bagi peluang ekor proses Poisson kompaun, serta menafsirkan galat sampling tanpa menyamakan estimasi dengan nilai peluang sebenarnya.</p>
<h4>Poin bahasan</h4><ul><li>Model: \(X(t)=\sum_{i=1}^{N(t)}Y_i\), dengan \(N(t)\sim\mathrm{Poisson}(\lambda t)\) dan lompatan i.i.d. \(Y_i\), bebas dari \(N(t)\).</li><li>Untuk replikasi independen, definisikan \(I_j=\mathbf1\{X_j(t)>c\}\); maka \(I_j\sim\mathrm{Bernoulli}(p)\), \(p=P(X(t)>c)\).</li><li>Estimator \(\hat p=M^{-1}\sum I_j\); galat baku taksiran \(s=\sqrt{\hat p(1-\hat p)/M}\), dengan pendekatan normal bila ukuran sampel memadai.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil \(M\) simulasi proses yang saling bebas dengan parameter sama. Peluang sasaran ialah \(p=P(X(t)>c)\), sedangkan \(\hat p\) adalah proporsi replikasi yang melampaui \(c\). IK mengukur ketidakpastian akibat simulasi, bukan ketidakpastian parameter model.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tingkat kepercayaan \(1-\alpha\), IK Wald ialah \(\hat p\pm z_{1-\alpha/2}\sqrt{\hat p(1-\hat p)/M}\), dipotong ke \([0,1]\) bila perlu. Simulasikan \(N_j\), bangkitkan \(Y_{ji}\), hitung \(X_j\) dan \(I_j\), lalu laporkan \(M,\hat p\), IK, serta metode. Jika kejadian langka atau hitungan sukses kecil, gunakan IK Wilson atau binomial eksak; Wald dapat buruk.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil \(\lambda t=1\), \(Y_i=1\), \(c=2\), sehingga \(X(t)=N(t)\) dan \(p=P(N>2)=1-e^{-1}(1+1+1/2)=0{,}08030\). Dalam \(M=10.000\) replikasi, misalkan 803 sukses: \(\hat p=0{,}0803\), \(s=0{,}002718\). IK Wald 95% ialah \(0{,}0803\pm1{,}96(0{,}002718)=[0{,}07497;0{,}08563]\). Nilai teoretis berada dalam IK ini.</p>
<h4>Batas Cakupan</h4><p>Distribusi Poisson dasar dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Aktuaria dan risiko asuransi lanjut dibahas di Matematika Keuangan. Di sini fokus pada estimasi peluang ekor, bukan kalibrasi model atau penetapan tarif.</p>
<h4>Keterkaitan</h4><p>Superposisi proses Poisson dapat membentuk masukan simulasi, sedangkan penandaan menentukan kelas lompatan. Struktur ini menghubungkan distribusi \(X(t)\), indikator kejadian, dan inferensi binomial Monte Carlo.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai \(N(t)\) sebagai \(X(t)\) kecuali lompatan selalu satu. Jangan menganggap replikasi dalam satu lintasan sebagai independen, mengabaikan kesalahan Monte Carlo, atau menyebut IK sebagai kepastian bahwa \(p\) berada di dalamnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi Pemodelan Dasar (Di Luar Aktuaria Lanjut)</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang aplikasi pemodelan dasar (di luar aktuaria lanjut) beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Model total beban paket data pada router jaringan komunikasi sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: model total beban paket data pada router jaringan komunikasi sederhana.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Memodelkan akumulasi paket data yang tiba acak pada router dengan proses Poisson kompaun, serta menjelaskan bagaimana superposisi aliran independen menghasilkan model total yang sederhana. Mahasiswa mampu menghitung momen total beban dan menafsirkan asumsi model.</p>
<h4>Poin bahasan</h4><ul><li>Kedatangan paket berintensitas λ: N(t) berdistribusi Poisson(λt).</li><li>Ukuran paket Xᵢ i.i.d., bernilai tak-negatif dan independen dari N; total S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ.</li><li>E[S(t)]=λtE[X] dan Var[S(t)]=λtE[X²]; varians memakai momen kedua, bukan Var(X) saja.</li><li>Superposisi proses Poisson independen berintensitas λⱼ menghasilkan proses Poisson berintensitas ∑ⱼλⱼ; Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>N(t) menghitung kedatangan hingga waktu t, dengan N(0)=0 dan laju konstan λ. Xᵢ menyatakan ukuran paket ke-i. Proses S(t) adalah beban kumulatif; kenaikannya independen pada selang waktu tak tumpang tindih. Asumsikan E[X²]&lt;∞. Jika beberapa sumber independen memiliki laju λⱼ dan distribusi ukuran Fⱼ, laju totalnya λ=∑λⱼ; penanda sumber paket mengikuti peluang λⱼ/λ.</p>
<h4>Rumus &amp; prosedur</h4><p>Fungsi pembangkit momen total ialah Mₛ(u)=exp{λt(Mₓ(u)−1)} bila Mₓ ada. Untuk analisis, tentukan interval t, jumlahkan laju sumber independen, lalu identifikasi distribusi ukuran dan hitung E[X], E[X²]. Gunakan E[S] dan Var(S) di atas. Untuk peluang tertentu, kondisikan pada N(t)=n: S(t) adalah jumlah n ukuran paket; jumlahkan atas n dengan bobot Poisson.</p>
<h4>Contoh &amp; latihan</h4><p>Dua aliran independen masing-masing tiba dengan laju 1,2 dan 0,8 paket/detik. Ukuran tiap paket, independen, 100 atau 200 KB dengan peluang sama. Selama t=3 detik, λ=2, E[X]=150 KB, E[X²]=25.000 KB². Maka E[S]=2·3·150=900 KB dan Var(S)=2·3·25.000=150.000 KB²; simpangan baku=√150.000≈387,30 KB. Jawaban numerik terverifikasi: beban harapan 900 KB.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dan distribusi N(t) dirujuk ke Buku 26. Model ini memakai laju konstan serta ukuran paket i.i.d.; dinamika keadaan Markov kontinu dirujuk ke Buku 30. Pembahasan tidak mencakup aktuaria atau risiko asuransi lanjut; topik itu berada dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Superposisi menghubungkan trafik dari beberapa sumber, sedangkan penandaan dapat membedakan kelas paket. Model ini menjadi dasar estimasi beban rata-rata dan variasinya, sebelum analisis antrean atau kapasitas router yang lebih lanjut.</p>
<h4>Kesalahan umum</h4><p>Menganggap laju superposisi sebagai rata-rata laju, bukan jumlahnya; menganggap ukuran paket tetap tanpa dasar; atau memakai λtVar(X) sebagai varians total. Periksa pula satuan waktu, independensi aliran, dan bahwa Var(S)=λtE[X²]=λt(Var(X)+E[X]²).</p>
  </details>

  <details>
  <summary><h3>B. Model akumulasi curah hujan harian dari kejadian badai terpisah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: model akumulasi curah hujan harian dari kejadian badai terpisah.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Memodelkan curah hujan harian sebagai jumlah kontribusi badai yang waktunya acak, menghitung momen akumulasi, dan memahami superposisi beberapa sumber badai.</p>
<h4>Poin bahasan</h4><ul><li>Proses Poisson badai berintensitas λ per hari dan jumlah kejadian N(t).</li><li>Penandaan kejadian dengan kedalaman hujan Xᵢ; akumulasi S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ.</li><li>Transformasi Laplace, E[S(t)]=λtE[X], Var(S(t))=λtE[X²]; superposisi laju λ₁,…,λₖ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk t≥0, N(t)~Poisson(λt), dengan λ&gt;0. Anggap X₁,X₂,… saling bebas, identik sebaran, bernilai nonnegatif, dan bebas dari N. Xᵢ menyatakan hujan dari badai ke-i; S(t)=0 bila N(t)=0. Untuk dua sumber badai independen, laju gabungannya λ=λ₁+λ₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Fungsi pembangkit momen S(t) adalah M<sub>S</sub>(θ)=exp{λt(M<sub>X</sub>(θ)−1)}, selama M<sub>X</sub>(θ) ada. Maka E[S(t)]=λtμ dan Var(S(t))=λt(σ²+μ²). Untuk superposisi independen, gunakan laju total; jika jenis sumber dibedakan, peluang label sumber j adalah λⱼ/∑λᵢ. Prosedur: tetapkan interval, estimasi laju dan sebaran X, lalu hitung distribusi atau momen S.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam satu hari, N~Poisson(2). Tiap badai menghasilkan hujan eksponensial dengan rerata 3 mm, sehingga E[X]=3 dan E[X²]=2·3²=18 mm². Akumulasi S memenuhi E[S]=2·3=6 mm dan Var(S)=2·18=36 mm². Peluang tidak turun hujan dari badai mana pun ialah P(S=0)=P(N=0)=e⁻²≈0,1353. Jawaban akhir: rerata 6 mm, varians 36 mm², peluang nol 0,1353.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; proses Markov kontinu ke Buku 30. Pembahasan ini tidak mencakup aktuaria atau risiko asuransi lanjut; rujuk Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Model menghubungkan proses titik Poisson dengan penjumlahan peubah acak bertanda. Superposisi berguna saat badai berasal dari beberapa mekanisme yang independen; penaksiran parameter dan kecocokan model mengaitkannya dengan statistika.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan Var(S)=λtVar(X) dengan rumus yang benar, λtE[X²]; variasi jumlah kejadian turut berpengaruh. Pastikan satuan λ per hari dan t dalam hari, serta asumsi independensi dan keseragaman tanda dinyatakan. Superposisi tidak berarti kedalaman hujan setiap sumber dijumlahkan tanpa menghitung kejadiannya.</p>
  </details>

  <details>
  <summary><h3>C. Model jumlah kerusakan total komponen akibat guncangan acak (shock model)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: model jumlah kerusakan total komponen akibat guncangan acak (shock model).</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memodelkan akumulasi kerusakan akibat guncangan acak dengan proses Poisson kompaun, menggabungkan sumber guncangan independen, serta menghitung momen jumlah kerusakan.</p><h4>Poin bahasan</h4><ul><li>Kedatangan guncangan: N(t) berdistribusi Poisson(λt), dengan λ laju konstan.</li><li>Kerusakan bertanda: S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ; tanda Xᵢ iid dan independen dari N.</li><li>Superposisi: proses Poisson independen berlaju λⱼ menghasilkan laju total ∑ⱼλⱼ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul><h4>Definisi &amp; notasi</h4><p>Misalkan N(t) menghitung guncangan hingga waktu t dan Xᵢ≥0 menyatakan kerusakan guncangan ke-i. Proses S(t)=∑ᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ disebut proses Poisson kompaun; jumlah kosong bernilai nol. Dengan Gₓ(z)=E[zˣ], fungsi pembangkit peluangnya ialah E[z^S(t)]=exp{λt(Gₓ(z)−1)}.</p><h4>Rumus &amp; prosedur</h4><p>Untuk E[X] dan E[X²] berhingga, E[S(t)]=λtE[X] dan Var(S(t))=λtE[X²], bukan λtVar(X). Untuk sumber independen j dengan tanda Xⱼ, kalikan fungsi pembangkit: E[z^S]=exp{t∑ⱼλⱼ(Gⱼ(z)−1)}. Prosedur: tetapkan laju dan hukum tanda, gabungkan laju bila sesuai, lalu hitung distribusi atau momen.</p><h4>Contoh &amp; latihan</h4><p>Dalam 3 jam, guncangan tiba dengan λ=2 per jam; tiap guncangan merusak 1 atau 2 unit, masing-masing berpeluang 1/2. Maka E[X]=1,5 dan E[X²]=2,5. Jadi E[S(3)]=6×1,5=9 unit dan Var(S(3))=6×2,5=15 unit². Latihan: hitung peluang S(3)=0; jawaban: P(N(3)=0)=e⁻⁶≈0,00248.</p><h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; Markov kontinu ke Buku 30; aktuaria dan risiko asuransi lanjut ke Matematika Keuangan. Tidak dibahas ketergantungan tanda, laju berubah waktu, atau estimasi parameter.</p><h4>Keterkaitan</h4><p>Topik ini menghubungkan proses Poisson, variabel acak bertanda, fungsi pembangkit, dan superposisi; modelnya dapat mewakili akumulasi kerusakan komponen yang menerima guncangan dari beberapa sumber.</p><h4>Kesalahan umum</h4><p>Jangan menyamakan Var(S(t)) dengan λtVar(X), menganggap kerusakan selalu satu unit, atau menjumlahkan laju tanpa memeriksa independensi. Pastikan satuan waktu λ konsisten dengan t dan tanda independen dari proses kedatangan.</p>
  </details>

  <details>
  <summary><h3>D. Model permintaan persediaan diskret dengan ukuran pesanan pelanggan acak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: model permintaan persediaan diskret dengan ukuran pesanan pelanggan acak.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memodelkan kedatangan pesanan pelanggan sebagai proses Poisson bertanda, menghitung distribusi permintaan agregat, serta menggabungkan arus permintaan independen untuk mendukung analisis persediaan diskret.</p>
<h4>Poin bahasan</h4><ul><li>Jika kedatangan berintensitas λ dan ukuran pesanan iid Xᵢ, permintaan kumulatif D(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ.</li><li>Fungsi pembangkit peluang: G_D(z)=exp{λt[G_X(z)−1]}; E[D(t)]=λtE[X] dan Var[D(t)]=λtE[X²].</li><li>Superposisi proses Poisson independen berintensitas λⱼ menghasilkan laju Σⱼλⱼ; distribusi tanda gabungan berbobot λⱼ/Σₖλₖ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>N(t) menyatakan banyaknya pesanan hingga waktu t, dengan N(t)~Poisson(λt). Variabel Xᵢ menyatakan ukuran pesanan ke-i; asumsi dasar: Xᵢ iid, bernilai bulat taknegatif, dan independen dari N. D(t) adalah total permintaan, bukan jumlah kedatangan. Untuk beberapa kanal independen, laju kanal ke-j ialah λⱼ.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk momen hingga, E[D(t)]=λtμ₁ dan Var[D(t)]=λtμ₂, dengan μᵣ=E[Xʳ]. Peluangnya dapat dihitung dengan mengondisikan banyak pesanan: P(D(t)=k)=Σₙ₌₀∞e⁻ˡᵃᵐᵇᵈᵃᵗ(λt)ⁿ/n!·P(Σᵢ₌₁ⁿXᵢ=k). Prosedur: tetapkan horizon dan laju, spesifikasikan hukum ukuran pesanan, lalu konvolusikan atau gunakan G_D; untuk superposisi, jumlahkan laju dan campurkan hukum tanda menurut bobot lajunya.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam satu hari, λ=2 pesanan; tiap pesanan berukuran 1 atau 3 unit dengan peluang masing-masing 1/2. Maka G_X(z)=(z+z³)/2 dan G_D(z)=exp(z+z³−2). Permintaan nol hanya terjadi bila tidak ada kedatangan, sehingga P(D(1)=0)=e⁻²≈0,1353. E[D(1)]=4 unit dan Var[D(1)]=10 unit². Jawaban numerik akhir: peluang permintaan nol 0,1353.</p>
<h4>Batas Cakupan</h4><p>Proses Poisson dasar dan sifat hitungannya dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Pembahasan ini bukan aktuaria atau risiko asuransi lanjut, yang ditempatkan pada Matematika Keuangan. Asumsi kedatangan Poisson dan ukuran pesanan independen perlu diuji sebelum penerapan empiris.</p>
<h4>Keterkaitan</h4><p>Model menghubungkan proses Poisson bertanda, fungsi pembangkit, konvolusi distribusi, dan kebijakan stok. Untuk kanal yang ditipiskan menurut kelas pelanggan, laju tiap kelas diperoleh dari peluang penandaan dikali laju total.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan λ sebagai laju unit barang: λ menghitung pesanan, sedangkan λE[X] menghitung laju unit. Varians total memakai E[X²], bukan Var(X) saja. Superposisi memerlukan proses independen; tanda gabungan tidak selalu seragam, melainkan berbobot laju. Pastikan satuan waktu λ dan t konsisten.</p>
  </details>

  <details>
  <summary><h3>E. Validasi asumsi model: uji independensi waktu kedatangan dan homogenitas laju</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: validasi asumsi model: uji independensi waktu kedatangan dan homogenitas laju.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memvalidasi asumsi proses Poisson sebelum memakai model kompaun atau superposisi: kedatangan harus independen pada interval tak beririsan dan memiliki laju konstan. Validasi mencakup pemeriksaan data, bukan pembuktian bahwa model benar.</p>
<h4>Poin bahasan</h4><ul><li>Untuk hitungan interval tak beririsan, uji independensi; korelasi atau pola berkelompok mengindikasikan ketergantungan waktu.</li><li>Di bawah laju konstan λ, waktu antarkedatangan bersifat iid Eksponensial(λ), sedangkan N(t) berdistribusi Poisson(λt).</li><li>Bandingkan hitungan menurut interval waktu dengan ekspektasi λΔt; tren sistematis menandakan kemungkinan laju tak homogen.</li><li>Superposisi proses independen berlaju λᵢ memiliki laju Σλᵢ; penandaan tipe bersifat iid dengan peluang λᵢ/Σλᵢ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Proses Poisson homogen berlaju λ&gt;0 memenuhi N(0)=0, kenaikan independen, dan N(t+s)−N(s)~Poisson(λt). Waktu antarkedatangan Tᵢ iid Eksponensial(λ). Proses kompaun S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ, dengan Xᵢ iid, saling bebas dan bebas dari N. Asumsi ini perlu diperiksa pada rentang observasi yang relevan.</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi laju homogen: λ̂=N(T)/T. Bagi rentang menjadi m interval sama panjang Δ; hitungan Cⱼ di bawah model bermean λΔ dan varians λΔ. Periksa grafik Cⱼ terhadap waktu, autokorelasi hitungan, serta kecocokan Poisson (uji χ² dengan kelas berfrekuensi harapan memadai). Periksa pula waktu antarkedatangan terhadap eksponensial, misalnya melalui plot kuantil. Untuk S, E[S(t)]=λtE[X] dan Var[S(t)]=λtE[X²], bila momen kedua hingga. Uji statistik tidak menggantikan penilaian mekanisme pengumpulan data.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam satu jam, N~Poisson(2); tiap kedatangan memberi X=1 dengan peluang 0,75 atau X=3 dengan peluang 0,25, secara independen. Maka E[X]=1,5 dan E[X²]=3. Karena itu E[S(1)]=2×1,5=3 dan Var[S(1)]=2×3=6. Jawaban akhir: rerata 3, varians 6. Latihan: jelaskan pemeriksaan laju jika hitungan per jam meningkat sepanjang hari.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penetapan premi, cadangan, dan risiko asuransi lanjut berada di Matematika Keuangan. Subbab ini tidak mengajarkan uji inferensial lanjutan atau penanganan data tersensor.</p>
<h4>Keterkaitan</h4><p>Validasi mendahului penggunaan distribusi kompaun dan superposisi. Jika laju berubah, model Poisson tak homogen dapat dipertimbangkan; jika kedatangan bergantung, struktur proses perlu dirumuskan ulang.</p>
<h4>Kesalahan umum</h4><p>Menganggap rerata hitungan yang sesuai sudah membuktikan homogenitas; menguji independensi tanpa mempertimbangkan tren; menyamakan proses yang tidak berkorelasi dengan proses independen; atau menerapkan rumus superposisi saat sumber saling bergantung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Teori, Daftar Periksa Bukti, dan Latihan Terpadu</h2></summary>
<p><strong>Catatan:</strong> Pembahasan formal S1 tentang sintesis teori, daftar periksa bukti, dan latihan terpadu beserta asumsi, pembuktian ringkas, contoh terhitung, dan batas cakupan.</p>

  <details>
  <summary><h3>A. Peta perbandingan: Poisson dasar, Poisson kompaun, superposisi, penipisan, dan bertanda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A: peta perbandingan: poisson dasar, poisson kompaun, superposisi, penipisan, dan bertanda.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab A.</p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan proses Poisson dasar, Poisson kompaun, superposisi, penipisan, dan proses bertanda; menurunkan hukum hitungannya serta memeriksa asumsi dan momen secara tepat.</p>
<h4>Poin bahasan</h4><ul><li>Poisson dasar: N(t) berinkremen bebas dan stasioner, dengan N(t)~Pois(λt).</li><li>Poisson kompaun: S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ; untuk tanda iid bebas dari N, E[S(t)]=λtE[X] dan Var[S(t)]=λtE[X²].</li><li>Superposisi proses bebas berintensitas λⱼ menghasilkan proses Poisson berintensitas Σλⱼ; penipisan dengan peluang p menghasilkan intensitas pλ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan N(t) proses Poisson berintensitas λ&gt;0 dan X₁,X₂,… peubah acak iid, saling bebas serta bebas dari N. Proses kompaun S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ, dengan jumlah kosong nol, merepresentasikan akumulasi tanda. Pada proses bertanda, setiap kedatangan juga membawa label; label dapat dipakai untuk membentuk subproses.</p>
<h4>Rumus &amp; prosedur</h4><p>Fungsi pembangkit momen S(t), bila ada, ialah Mₛ(u)=exp{λt(Mₓ(u)−1)}. Untuk superposisi independen, jumlah laju; peluang sumber kedatangan adalah λⱼ/Σλⱼ. Dalam penipisan independen, tiap titik dipertahankan dengan peluang p, sehingga laju hasil pλ dan laju sisanya (1−p)λ. Verifikasi: cek kebebasan, homogenitas, dan mekanisme penandaan.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2 per jam dan tanda bebas X=1 atau 2, masing-masing berpeluang 1/2. Maka E[X]=1,5 dan E[X²]=2,5; dalam satu jam E[S]=3 dan Var(S)=5. Karena semua tanda positif, S=0 tepat ketika N=0. Jadi P(S=0)=e⁻²≈0,1353; jawaban numerik terverifikasi.</p>
<h4>Batas Cakupan</h4><p>Hukum Poisson dasar dirujuk ke Buku 26; rantai Markov waktu kontinu dan generator ke Buku 30. Penilaian kewajiban, premi, dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan diturunkan di sini.</p>
<h4>Keterkaitan</h4><p>Subbab ini menyatukan hukum kedatangan, penjumlahan tanda, dan operasi pada proses Poisson. Identitas transformasi menjadi alat untuk membandingkan model dan menyiapkan latihan sintesis serta pemeriksaan bukti pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan S(t) dengan N(t), sebab tanda dapat bernilai selain satu. Rumus varians memakai E[X²], bukan Var(X) saja. Superposisi mensyaratkan proses bebas, sedangkan penipisan mensyaratkan keputusan label independen pada tiap kedatangan; tanpa asumsi itu, kesimpulan laju Poisson belum terjamin.</p>
  </details>

  <details>
  <summary><h3>B. Daftar periksa syarat matematis untuk setiap teorema kunci pada Buku 32</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B: daftar periksa syarat matematis untuk setiap teorema kunci pada buku 32.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab B.</p>
  <h4>Tujuan</h4><p>Memeriksa syarat teorema proses Poisson kompaun dan superposisi, serta membedakan kesimpulan yang sah dari yang memerlukan asumsi tambahan.</p>
<h4>Poin bahasan</h4><ul><li>Jika N(t) berintensitas λ dan loncatan Xᵢ i.i.d., saling bebas dan bebas dari N, maka S(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Xᵢ memenuhi E[S(t)]=λtE[X] dan Var S(t)=λtE[X²].</li><li>Untuk fungsi pembangkit momen loncatan M_X(θ) yang berhingga, M_S(θ)=exp{λt[M_X(θ)−1]} pada daerah keberhinggaannya.</li><li>Superposisi proses Poisson independen berintensitas λⱼ adalah Poisson berintensitas Σλⱼ; label sumber suatu kejadian berpeluang λⱼ/Σλⱼ.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett dan Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>N(t) menghitung kejadian hingga t; S(t) adalah jumlah tandanya. Loncatan Xᵢ dapat bernilai real, termasuk negatif, dengan momen yang disebutkan harus ada. Proses superposisi menggabungkan hitungan dari beberapa sumber.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan dulu independensi, intensitas konstan, dan hukum tanda. Gunakan E[S]=E[N]E[X] serta Var(S)=E[N]Var(X)+Var(N)(E[X])². Untuk superposisi, jumlahkan intensitas; independensi sumber diperlukan. Periksa pula interval tak tumpang tindih dan inkremen stasioner bila mengklaim proses Poisson.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil N(3)~Poisson(3), dengan Xᵢ=2 hampir pasti. Maka S(3)=2N(3), E[S(3)]=6, Var S(3)=12, dan P(S(3)=0)=e⁻³≈0,0498. Latihan: superposisikan dua proses independen berintensitas 1,2 dan 0,8 per satuan waktu. Dalam 3 satuan, parameter hitungan total 6; peluang nol kejadian=e⁻⁶≈0,002479.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov kontinu ke Buku 30. Penetapan premi, solvabilitas, dan risiko asuransi lanjut dibahas dalam Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Superposisi dan penandaan menghubungkan hitungan kejadian dengan model klaim; teorema Campbell memperluas perhitungan ekspektasi jumlah kontribusi.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan Var(S) dengan λtVar(X), sebab variasi jumlah kejadian turut berkontribusi. Jangan menganggap superposisi tetap Poisson bila sumber bergantung atau intensitas berubah tanpa syarat. Rumus momen memerlukan momen tanda yang berhingga.</p>
  </details>

  <details>
  <summary><h3>C. Latihan integrasi 1: gabungan dua sumber kompaun diikuti penipisan ambang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C: latihan integrasi 1: gabungan dua sumber kompaun diikuti penipisan ambang.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab C.</p>
  <h4>Tujuan</h4><p>Menganalisis superposisi dua proses Poisson kompaun independen, lalu menipiskan kejadian menurut ambang tanda; menentukan laju hasil, hukum tanda, dan besaran agregatnya.</p>
<h4>Poin bahasan</h4><ul><li>Jika laju sumber λ₁, λ₂, laju gabungan λ=λ₁+λ₂.</li><li>Tanda gabungan berdistribusi campuran: sumber i dipilih dengan peluang λᵢ/λ.</li><li>Ambang x mempertahankan tanda Y>x; peluang lolos q=P(Y>x), sehingga laju lolos λq.</li><li>Sumber: Ross (2019), Bab 5.4.2; Resnick (2005), Bab 4; Grimmett–Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk i=1,2, Nᵢ(t)~Pois(λᵢt) independen dan tanda kejadian sumber i berdistribusi Fᵢ, independen antarkejadian. Agregat S(t)=Σⱼ≤N(t)Yⱼ, dengan N=N₁+N₂. Tanda gabungan Y memiliki hukum F=(λ₁F₁+λ₂F₂)/λ. Penipisan ambang menyimpan kejadian bila Y>x.</p>
<h4>Rumus &amp; prosedur</h4><p>Superposisi memberi N(t)~Pois(λt). Peluang lolos q=Σᵢ(λᵢ/λ)P(Yᵢ>x), maka Nₓ(t)~Pois(λqt), dan tanda tersimpan berdistribusi F(·|Y>x). Agregat tersaring Sₓ(t) memiliki E[Sₓ(t)]=tΣᵢλᵢE[Yᵢ1{Yᵢ>x}], bila momen hingga. Prosedur: gabungkan laju, bentuk campuran tanda, hitung q, lalu terapkan penipisan.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ₁=2, λ₂=1 per jam; setiap kejadian sumber 1 bernilai 2, sumber 2 bernilai 5. Ambang x=3 mempertahankan hanya sumber 2. Dalam t=2 jam, Nₓ~Pois(2), sehingga P(Nₓ=0)=e⁻²≈0,1353; peluang setidaknya satu lolos ≈0,8647. Agregat tersaring bernilai 5Nₓ, dengan harapan 10. Verifikasi: laju lolos 3×(1/3)=1 per jam.</p>
<h4>Batas Cakupan</h4><p>Poisson dasar dirujuk ke Buku 26; proses Markov kontinu ke Buku 30. Pembahasan tidak mencakup aktuaria atau risiko asuransi lanjut, yang dirujuk ke Matematika Keuangan.</p>
<h4>Keterkaitan</h4><p>Latihan ini menyatukan penjumlahan proses independen, penandaan, dan penipisan; hasilnya menjadi dasar model kedatangan bertanda dan agregat klaim sederhana.</p>
<h4>Kesalahan umum</h4><p>Jangan menjumlahkan tanda tanpa memperhitungkan bobot λᵢ/λ. Ambang diterapkan pada tanda tiap kejadian, bukan pada S(t); laju tersaring bukan λ, melainkan λq. Periksa pula independensi dan keterhinggaan momen sebelum memakai rumus harapan.</p>
  </details>

  <details>
  <summary><h3>D. Latihan integrasi 2: perbandingan eksak, aproksimasi Normal, dan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D: latihan integrasi 2: perbandingan eksak, aproksimasi normal, dan simulasi.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab D.</p>
  <h4>Tujuan</h4><p>Menganalisis jumlah kejadian dari proses Poisson kompaun dan superposisi, lalu membandingkan peluang eksak, aproksimasi Normal, serta estimasi simulasi dengan asumsi yang dinyatakan jelas.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju kejadian λ dan besar lompatan iid X<sub>i</sub>, jumlah S(t)=∑<sub>i=1</sub><sup>N(t)</sup>X<sub>i</sub> memiliki E[S(t)]=λtE[X] dan Var(S(t))=λtE[X²].</li><li>Fungsi pembangkit momen: M<sub>S(t)</sub>(u)=exp{λt(M<sub>X</sub>(u)−1)}, bila M<sub>X</sub> ada.</li><li>Superposisi proses Poisson independen berlaju λ<sub>j</sub> adalah Poisson berlaju ∑λ<sub>j</sub>; tanda sumber kejadian berpeluang λ<sub>j</sub>/∑λ<sub>j</sub>.</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>N(t) menyatakan banyak kejadian sampai waktu t. Dalam proses kompaun, X<sub>i</sub> adalah tanda atau besaran dampak kejadian ke-i, saling bebas dan berdistribusi sama, serta bebas dari N(t). Superposisi menggabungkan proses independen pada garis waktu yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika X diskret, P(S(t)=s)=∑<sub>n≥0</sub>e<sup>−λt</sup>(λt)<sup>n</sup>/n! · P(∑<sub>i=1</sub><sup>n</sup>X<sub>i</sub>=s). Untuk aproksimasi Normal, gunakan μ=λtE[X], σ²=λtE[X²], lalu koreksi kontinuitas sesuai kisi nilai S. Simulasikan N∼Poisson(λt), bangkitkan N lompatan, jumlahkan, dan ulangi; bandingkan frekuensi relatif dengan nilai eksak.</p>
<h4>Contoh &amp; latihan</h4><p>Dua proses hitung independen berlaju 2 dan 3 per satuan waktu. Pada t=1, total N∼Poisson(5), sehingga P(N=5)=e<sup>−5</sup>5⁵/5!≈0,175467. Aproksimasi Normal N(5,5) dengan koreksi kontinuitas memberi P(4,5&lt;Y&lt;5,5)=Φ(0,2236)−Φ(−0,2236)≈0,17694. Jadi selisihnya ≈0,00147. Latihan: estimasikan peluang itu dengan 100.000 replikasi dan bandingkan hasilnya.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; Markov kontinu ke Buku 30. Penetapan premi, cadangan, dan risiko asuransi lanjut dibahas dalam Matematika Keuangan, bukan di sini.</p>
<h4>Keterkaitan</h4><p>Subbab menyatukan hukum Poisson, variabel acak, momen, limit Normal, dan Monte Carlo. Penandaan menghubungkan superposisi dengan pemilihan sumber kejadian; penjarangan memberi arah sebaliknya.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai λtE[X²] sebagai varians lompatan tunggal; itu varians jumlah kompaun. Jangan menjumlahkan laju tanpa independensi, mengabaikan koreksi kontinuitas untuk hitungan, atau menganggap simulasi berhingga sama dengan peluang eksak.</p>
  </details>

  <details>
  <summary><h3>E. Jembatan ke buku selanjutnya: Buku 33 (Proses Stasioner) dan cabang Matematika Keuangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E: jembatan ke buku selanjutnya: buku 33 (proses stasioner) dan cabang matematika keuangan.</p>
  <p><strong>Brief:</strong> Uraian terstruktur tujuan, notasi, penurunan, latihan terhitung, dan keterkaitan untuk subbab E.</p>
  <h4>Tujuan</h4><p>Merumuskan hukum dan momen proses Poisson kompaun, membuktikan perilaku superposisi, serta menghubungkannya dengan proses stasioner dan model arus kas acak tanpa mengaburkan asumsi independensi.</p>
<h4>Poin bahasan</h4><ul><li>Untuk laju λ dan lompatan iid Yᵢ yang independen dari N(t), X(t)=Σᵢ₌₁ᴺ⁽ᵗ⁾Yᵢ memiliki fungsi pembangkit momen exp{λt(Mᵧ(θ)−1)}, bila Mᵧ ada.</li><li>E[X(t)]=λtE[Y], Var[X(t)]=λtE[Y²]; varians memakai momen kedua, bukan hanya Var(Y).</li><li>Superposisi proses Poisson independen berlaju λⱼ adalah Poisson berlaju Σλⱼ; label sumber kejadian memiliki peluang λⱼ/Σλⱼ.</li><li>Sumber: Ross (2019), §5.4.2; Resnick (2005), Bab 4; Grimmett &amp; Stirzaker (2020), Bab 5–6; Kingman (1993).</li></ul>
<h4>Definisi &amp; notasi</h4><p>N(t) menghitung kejadian hingga t; X(t) adalah jumlah bertanda Yᵢ pada kejadian tersebut, dengan X(0)=0. Asumsikan laju konstan λ&gt;0, kenaikan N independen dan stasioner, serta Yᵢ iid dan saling bebas dari N. Untuk proses Poisson independen Nⱼ, superposisi S(t)=ΣⱼNⱼ(t).</p>
<h4>Rumus &amp; prosedur</h4><p>Karena N(t)~Pois(λt), E[e^{θX(t)}]=Σₙe^{−λt}(λt)ⁿMᵧ(θ)ⁿ/n!=exp{λt(Mᵧ(θ)−1)}. Turunan di θ=0 memberi momen di atas. Untuk superposisi, kalikan fungsi pembangkit: exp{tΣⱼλⱼ(z−1)}. Tandai sumber dengan peluang λⱼ/Σλⱼ; proses bertanda tetap independen.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil λ=2 per jam, t=3 jam, dan lompatan iid dengan E[Y]=4 serta Var(Y)=9. Maka E[X(3)]=6·4=24 dan Var[X(3)]=6(9+4²)=150. Peluang tak ada lompatan ialah P(N(3)=0)=e⁻⁶≈0,002479. Periksa bahwa E[Y²]=25.</p>
<h4>Batas Cakupan</h4><p>Dasar proses Poisson dirujuk ke Buku 26; rantai Markov waktu kontinu ke Buku 30. Penilaian aktuaria, cadangan, dan risiko asuransi lanjut dibatasi dan diteruskan ke Matematika Keuangan; di sini fokus pada struktur probabilistik dan momen.</p>
<h4>Keterkaitan</h4><p>Superposisi mengantar ke Buku 33: proses stasioner, dengan kenaikan stasioner sebagai sifat penting Poisson. Dalam Matematika Keuangan, lompatan dapat mewakili klaim atau arus kas; model ini menyediakan kerangka, bukan penilaian finansial lengkap.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan Var(X) dengan λtVar(Y), menganggap laju superposisi tetap sama dengan salah satu laju, atau memakai peluang label λⱼ/Σλⱼ tanpa independensi dan laju konstan. MGF hanya digunakan bila ada pada lingkungan nol.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Ross, S. M. (2019). <em>Introduction to Probability Models</em> (12th ed., Chapter 5: The Exponential Distribution and the Poisson Process, Section 5.4.2 Compound Poisson Process). Elsevier / Academic Press.</li>
  <li>Resnick, S. I. (2005). <em>Adventures in Stochastic Processes</em> (Chapter 4: Poisson Processes — Transforming, Thinning, and Superposition). Birkhäuser.</li>
  <li>Grimmett, G. R., &amp; Stirzaker, D. R. (2020). <em>Probability and Random Processes</em> (4th ed., Chapters 5–6). Oxford University Press.</li>
  <li>Kingman, J. F. C. (1993). <em>Poisson Processes</em> (Superposition, Marking, Thinning, and Campbell's Theorem). Oxford University Press.</li>
</ul>
