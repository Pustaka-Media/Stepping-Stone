<h1>Keberadaan dan Keunikan Solusi: Picard, Lipschitz, dan Dependensi Parametrik</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Buku 02 membahas keberadaan, keunikan, serta dependensi parametrik solusi masalah nilai awal — Picard–Lindelöf, kondisi Lipschitz, Teorema Peano, selang maksimal, ledakan waktu berhingga, dan sensitivitas terhadap data; metode khusus solusi eksak menjadi milik Buku 01, klasifikasi titik seimbang serta garis fase menjadi milik Buku 03, dan penyelesaian numeriknya menjadi milik cabang Ilmu Komputer.</p>

<details>
<summary><h2>Bab 1: Gagasan Masalah Nilai Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan masalah nilai awal orde satu, makna geometris dan pertanyaan dasar yang mengarah pada teori keberadaan, keunikan, serta dependensi solusi. Pembahasan dibatasi pada kerangka dasar dan persiapan notasi; pembuktian teorema umum serta teknik penyelesaian eksak dibahas pada bagian lain.</p>

  <details>
  <summary><h3>A. Definisi masalah nilai awal (MNA) orde satu y′ = f(t,y), y(t₀) = y₀</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan bentuk masalah nilai awal dan menjelaskan arti setiap komponennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa masalah nilai awal (MNA) menggabungkan persamaan diferensial dengan nilai fungsi yang ditentukan pada satu titik, sehingga pertanyaan tentang solusi selalu merujuk pada kedua data tersebut secara bersamaan.</p>
  <h4>Poin bahasan</h4><p>MNA skalar orde satu ditulis y′ = f(t,y), y(t₀) = y₀. Fungsi tak diketahui y bergantung pada variabel bebas t; f menentukan kemiringan yang harus dipenuhi solusi; t₀ adalah waktu atau titik awal; dan y₀ adalah nilai yang diwajibkan pada titik awal (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan (t₀,y₀) disebut data awal. Suatu fungsi y pada selang I yang memuat t₀ merupakan solusi klasik MNA jika y ∈ C¹(I) pada pengertian yang sesuai di ujung selang, (t,y(t)) berada dalam domain f, y′(t) = f(t,y(t)) untuk setiap t di I, dan y(t₀) = y₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk integral yang setara, untuk solusi klasik pada selang yang sesuai, ialah y(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,y(s)) ds. Persamaan integral ini merangkum kondisi awal dan laju perubahan sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = 2t, y(1) = 3, fungsi y(t) = t² + 2 memenuhi y′(t) = 2t dan y(1) = 3, sehingga merupakan solusi pada seluruh ℝ. Dalam bentuk integral, y(t) = 3 + ∫<sub>1</sub><sup>t</sup> 2s ds = 3 + (t² − 1) = t² + 2. Latihan terarah: tentukan solusi MNA y′ = 3, y(0) = −2 dengan mengintegralkan ruas kanan, lalu verifikasi persamaan dan kondisi awal.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas cara umum memperoleh solusi eksplisit, pemisahan variabel, faktor integrasi, ataupun metode solusi eksak lainnya.</p>
  <h4>Keterkaitan</h4><p>Bentuk MNA menjadi landasan bagi pembahasan kurva integral, keberadaan solusi, dan keunikan solusi pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan yang kerap muncul ialah memeriksa y′ = f(t,y) tetapi mengabaikan y(t₀) = y₀, atau menganggap satu rumus solusi berlaku di luar domainnya.</p>
  </details>

  <details>
  <summary><h3>B. Arti geometri kurva integral yang melalui titik awal (t₀, y₀)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan solusi sebagai kurva pada bidang (t,y) dengan kemiringan yang ditentukan oleh f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan persamaan diferensial dengan geometri kurva solusi agar kondisi awal dapat dibaca sebagai syarat bahwa kurva melewati titik tertentu.</p>
  <h4>Poin bahasan</h4><p>Setiap solusi y(t) membentuk grafik berupa kurva (t,y(t)) pada bidang. Di setiap titik (t,y) tempat persamaan berlaku, nilai f(t,y) menyatakan kemiringan garis singgung kurva solusi yang melalui titik itu. Karena y(t₀) = y₀, grafik solusi harus melalui (t₀,y₀) (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva integral dari medan arah y′ = f(t,y) adalah grafik fungsi y yang memenuhi kemiringan yang ditetapkan persamaan. Pada titik (t,y), kemiringan grafik ialah dy/dt = f(t,y). Kurva integral yang sesuai dengan data awal harus melewati (t₀,y₀).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa tafsir geometris, pertama tetapkan titik awal (t₀,y₀), lalu hitung f(t₀,y₀) sebagai kemiringan awal. Pada titik lain (t,y(t)), kemiringannya adalah f(t,y(t)). Kurva solusi secara lokal harus konsisten dengan kemiringan ini di sepanjang grafiknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = y dengan y(0) = 1, kemiringan awal adalah f(0,1) = 1. Fungsi y(t) = e<sup>t</sup> memenuhi y′ = e<sup>t</sup> = y dan melewati (0,1); garis singgungnya di titik awal memiliki kemiringan 1. Contoh ini menunjukkan kecocokan geometris, bukan dengan sendirinya pembuktian umum bahwa solusi selalu ada dan tunggal.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi medan arah di sini bersifat kualitatif. Analisis garis fase, perilaku persamaan autonom, dan klasifikasi kestabilan kesetimbangan tidak dibahas dalam bab ini.</p>
  <h4>Keterkaitan</h4><p>Gambaran kurva yang melalui satu titik menjelaskan mengapa keberadaan dan keunikan merupakan pertanyaan berbeda: keberadaan menanyakan apakah kurva semacam itu ada, sedangkan keunikan menanyakan apakah hanya ada satu.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan kemiringan awal dengan seluruh solusi.</p>
  </details>

  <details>
  <summary><h3>C. Tiga pertanyaan pokok teori MNA: keberadaan, keunikan, dan kestabilan data</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan tiga persoalan teori yang menyangkut apakah solusi ada, apakah solusi itu tunggal, dan bagaimana solusi berubah saat data berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pertanyaan dasar yang harus dijawab sebelum hasil perhitungan solusi dapat ditafsirkan secara matematis.</p>
  <h4>Poin bahasan</h4><p>Pertanyaan keberadaan ialah apakah ada fungsi yang memenuhi persamaan dan data awal pada suatu selang. Pertanyaan keunikan ialah apakah ada paling banyak satu solusi pada selang yang sama, atau apakah dua solusi dengan data awal identik harus berimpit (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Secara ringkas, keberadaan menuntut setidaknya satu solusi; keunikan menuntut paling banyak satu solusi yang memenuhi MNA; keduanya bersama-sama memberikan tepat satu solusi pada domain yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menilai pernyataan tentang MNA, identifikasi dahulu data dan domain, lalu pisahkan tiga pertanyaan: (1) apakah setidaknya satu solusi terbentuk; (2) apakah dua solusi dengan data identik mesti sama; dan (3) apakah solusi untuk data yang berdekatan tetap berdekatan pada rentang yang ditinjau.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada MNA y′ = √|y|, y(0) = 0, fungsi y₁(t) = 0 dan y₂(t) = t²/4 untuk t ≥ 0 keduanya memenuhi persamaan: y₂′ = t/2 dan √|y₂| = √(t²/4) = t/2. Keduanya memiliki data awal sama tetapi berbeda untuk t &gt; 0, sehingga keunikan gagal pada arah waktu tersebut. Contoh ini tetap memiliki solusi, jadi kegagalan keunikan tidak sama dengan kegagalan keberadaan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memperkenalkan pertanyaan dan perbedaan konsep, bukan menyajikan seluruh teorema atau estimasi kuantitatif dependensi.</p>
  <h4>Keterkaitan</h4><p>Pemisahan tiga pertanyaan memandu urutan materi selanjutnya: kondisi yang menjamin keberadaan dan keunikan, perilaku solusi pada selang maksimal, serta pengaruh perubahan data awal dan parameter terhadap solusi.</p>
  <h4>Kesalahan umum</h4><p>Keberadaan tidak membuktikan keunikan; keunikan tidak membuktikan bahwa solusi berlaku untuk semua waktu; dan keunikan tidak sendirinya menjamin dependensi kontinu.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan solusi klasik C¹ dengan solusi lokal vs global</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan keteraturan fungsi solusi dari luas selang tempat solusi terdefinisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami dua klasifikasi yang menjawab pertanyaan berbeda: apakah suatu fungsi merupakan solusi klasik, dan seberapa luas selang keberlakuannya.</p>
  <h4>Poin bahasan</h4><p>Solusi klasik mensyaratkan diferensiabilitas kontinu, biasanya ditulis y ∈ C¹(I), serta pemenuhan persamaan pada selang I dan kondisi awal. Kata lokal atau global menerangkan cakupan selang, bukan tingkat kehalusan fungsi. Solusi lokal berlaku pada suatu selang yang memuat t₀, sering kali di sekitar titik awal (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi C¹(I) berarti fungsi dan turunan pertamanya kontinu pada I. Secara konvensional, apabila I memiliki ujung yang termasuk dalam domain, kesesuaian di ujung ditafsirkan melalui turunan satu sisi atau perluasan yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji calon solusi, periksa berurutan: (1) apakah fungsi terdefinisi pada selang I; (2) apakah y ∈ C¹(I); (3) apakah (t,y(t)) berada dalam domain f; (4) apakah y′(t) = f(t,y(t)) pada I; dan (5) apakah y(t₀) = y₀. Setelah itu, nyatakan dengan tepat selang tempat semua syarat tersebut berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = y², y(0) = 1, fungsi y(t) = 1/(1 − t) memenuhi y′(t) = 1/(1 − t)² = y(t)² dan y(0) = 1. Fungsi ini merupakan solusi klasik pada selang (−∞,1), yang memuat 0, tetapi tidak memberikan solusi global pada ℝ karena tidak terdefinisi di t = 1.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini memperlihatkan perbedaan cakupan selang, tetapi pembuktian teorema perpanjangan solusi dan analisis lengkap selang maksimal dibahas secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Pembedaan lokal dan global diperlukan ketika membaca teorema keberadaan: jaminan awal biasanya memberikan solusi di sekitar t₀, bukan otomatis untuk seluruh garis waktu.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap “solusi klasik” berarti “solusi global”.</p>
  </details>

  <details>
  <summary><h3>E. Domain persegi panjang tertutup R = {(t,y) : |t−t₀| ≤ a, |y−y₀| ≤ b}</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan daerah persegi panjang di sekitar data awal sebagai kerangka untuk menyatakan asumsi lokal pada fungsi f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran daerah tertutup di sekitar (t₀,y₀) dalam membatasi tempat keteraturan f diperiksa dan dalam memilih lingkungan tempat solusi lokal dapat dikaji.</p>
  <h4>Poin bahasan</h4><p>Untuk a &gt; 0 dan b &gt; 0, definisikan R = {(t,y) : |t − t₀| ≤ a, |y − y₀| ≤ b}. Daerah ini memuat data awal di pusatnya dan membatasi dua koordinat sekaligus. Dalam teorema lokal, f biasanya diasumsikan terdefinisi dan kontinu pada R; untuk keunikan, kondisi Lipschitz terhadap y juga dapat diminta di daerah tersebut (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar setengah persegi panjang pada arah t adalah a, sedangkan pada arah y adalah b. Titik pusatnya (t₀,y₀). Besaran M dapat dipilih sebagai batas atas |f(t,y)| di R, apabila f kontinu pada R, sehingga |f(t,y)| ≤ M untuk semua (t,y) ∈ R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan solusi berawal dari y(t₀) = y₀ dan tetap berada di R. Dari bentuk integral, |y(t) − y₀| ≤ ∫<sub>t₀</sub><sup>t</sup> |f(s,y(s))| ds ≤ M|t − t₀|. Maka syarat M|t − t₀| ≤ b cukup untuk memastikan bahwa batas perubahan y tidak melampaui tinggi b selama estimasi tersebut berlaku. Karena waktu juga harus tetap dalam R, perlu |t − t₀| ≤ a.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil MNA y′ = t + y, y(0) = 1 dan R = {(t,y): |t| ≤ 1, |y − 1| ≤ 2}. Pada R berlaku |t + y| ≤ |t| + |y| ≤ 1 + 3 = 4, sehingga M = 4 merupakan batas atas yang sah. Jika suatu solusi tetap berada di R dan |t| ≤ 1/2, estimasi integral memberi |y(t) − 1| ≤ 4|t| ≤ 2, sesuai batas vertikal R.</p>
  <h4>Batas Cakupan</h4><p>Estimasi persegi panjang menjelaskan pengendalian lokal secara dasar.</p>
  <h4>Keterkaitan</h4><p>Daerah R menjadi panggung bagi syarat kontinuitas dan Lipschitz pada teorema keberadaan dan keunikan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa kontinuitas f saja memberi keunikan, atau bahwa batas |f| otomatis menjaga solusi di R untuk semua waktu.</p>
  </details>

  <details>
  <summary><h3>F. Pengantar pergeseran koordinat agar titik awal berada di titik asal (0,0)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara menerjemahkan variabel agar kondisi awal berpindah ke titik asal tanpa mengubah struktur dasar MNA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai perubahan koordinat sederhana yang menempatkan data awal di asal sehingga pernyataan dan estimasi lokal dapat ditulis lebih ringkas.</p>
  <h4>Poin bahasan</h4><p>Untuk MNA y′ = f(t,y), y(t₀) = y₀, tetapkan τ = t − t₀ dan u(τ) = y(t₀ + τ) − y₀. Dengan demikian, saat τ = 0, berlaku u(0) = 0. Aturan rantai mengubah persamaan menjadi u′(τ) = f(t₀ + τ, y₀ + u(τ)) (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel τ adalah waktu relatif terhadap t₀, sedangkan u adalah simpangan nilai solusi dari y₀. Transformasi baliknya t = t₀ + τ dan y(t) = y₀ + u(t − t₀).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah transformasi: (1) tetapkan τ = t − t₀; (2) definisikan u(τ) = y(t₀ + τ) − y₀; (3) hitung u′(τ) = y′(t₀ + τ); (4) substitusikan persamaan asal sehingga u′ = F(τ,u), dengan F(τ,u) = f(t₀ + τ,y₀ + u); dan (5) ubah kondisi awal menjadi u(0) = 0. Setelah analisis di koordinat baru selesai, pulihkan y melalui rumus transformasi balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = t + y, y(2) = 3, gunakan τ = t − 2 dan u(τ) = y(τ + 2) − 3. Persamaan berubah menjadi u′(τ) = (τ + 2) + (u + 3) = τ + u + 5, dengan u(0) = 0. Transformasi baliknya adalah y(t) = u(t − 2) + 3. Pemeriksaan kondisi awal memberi y(2) = u(0) + 3 = 3.</p>
  <h4>Batas Cakupan</h4><p>Pergeseran koordinat ini hanya translasi, bukan metode penyelesaian persamaan.</p>
  <h4>Keterkaitan</h4><p>Dengan titik awal di asal, daerah lokal menjadi persegi panjang sederhana |τ| ≤ a, |u| ≤ b.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan tanda sering muncul saat menerjemahkan variabel: dari τ = t − t₀ diperoleh t = τ + t₀, bukan τ − t₀.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Rumusan Integral Masalah Nilai Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan masalah nilai awal sebagai persamaan integral Volterra dan menjelaskan fungsi rumusan tersebut dalam teori keberadaan serta keunikan solusi. Pembahasan dibatasi pada persamaan diferensial biasa orde satu, operator integral Picard, dan contoh perubahan bentuk; teknik khusus untuk memperoleh solusi eksak dibahas di luar cakupan bab ini.</p>
  <details>
  <summary><h3>A. Ekuivalensi MNA dengan Persamaan Integral Volterra</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan hubungan antara masalah nilai awal dan persamaan integral pada suatu selang yang memuat titik awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa masalah nilai awal (MNA) y′ = f(t,y), y(t₀) = y₀ dapat dinyatakan secara ekuivalen sebagai y(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,y(s)) ds, dengan syarat keteraturan yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Misalkan I adalah selang yang memuat t₀ dan f terdefinisi pada wilayah yang mencakup pasangan (t,y(t)). Jika y merupakan solusi klasik MNA pada I, maka y terdiferensialkan dan y′(s) = f(s,y(s)). Integrasi dari t₀ sampai t memberi y(t) − y(t₀) = ∫<sub>t₀</sub><sup>t</sup> f(s,y(s)) ds. Karena y(t₀) = y₀, diperoleh bentuk integral Volterra (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>MNA adalah pasangan persamaan diferensial dan syarat awal, yaitu y′(t) = f(t,y(t)), y(t₀) = y₀. Bentuk integralnya disebut persamaan integral Volterra: y(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,y(s)) ds.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arah dari diferensial ke integral, integrasikan persamaan y′(s) = f(s,y(s)) pada [t₀,t], lalu gunakan teorema dasar kalkulus dan syarat y(t₀) = y₀. Untuk arah sebaliknya, mulai dari persamaan integral, pastikan s ↦ f(s,y(s)) kontinu, diferensiasikan terhadap t, kemudian evaluasi persamaan integral di t = t₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk MNA y′ = t + y, y(0) = 1 pada suatu selang, bentuk integralnya adalah y(t) = 1 + ∫<sub>0</sub><sup>t</sup> [s + y(s)] ds. Jika suatu fungsi kontinu memenuhi persamaan ini, integrannya kontinu, sehingga diferensiasi memberi y′(t) = t + y(t); evaluasi pada t = 0 memberi y(0) = 1. Latihan terarah: ubah y′ = 2t − y, y(1) = 3 menjadi bentuk integral dan periksa nilai awalnya.</p>
  <h4>Batas Cakupan</h4><p>Ekuivalensi ini memerlukan keteraturan yang menjamin integrasi dan diferensiasi dapat dilakukan; bentuk integral saja tidak membenarkan diferensiasi bila integrannya tidak memenuhi syarat kesinambungan.</p>
  <h4>Keterkaitan</h4><p>Persamaan integral menjadi titik awal untuk membangun operator Picard pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum dalam praktik ialah menghilangkan konstanta y₀, mengganti batas bawah t₀ dengan nol tanpa alasan, atau menulis integral dengan tanda yang keliru ketika t &lt; t₀.</p>
  </details>
  <details>
  <summary><h3>B. Peran Teorema Dasar Kalkulus dalam Bukti Dua Arah Ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merinci penggunaan teorema dasar kalkulus untuk membuktikan kedua arah ekuivalensi secara sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa integrasi persamaan diferensial menghasilkan persamaan integral dan mengapa persamaan integral dapat dikembalikan menjadi persamaan diferensial.</p>
  <h4>Poin bahasan</h4><p>Untuk arah pertama, andaikan y ∈ C¹(I) memenuhi y′(t) = f(t,y(t)) dan f(t,y(t)) kontinu. Teorema dasar kalkulus menyatakan bahwa integral turunan pada [t₀,t] sama dengan selisih nilai ujung, sehingga y(t) − y(t₀) = ∫<sub>t₀</sub><sup>t</sup> f(s,y(s)) ds.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema dasar kalkulus menghubungkan turunan dan integral: jika g kontinu, maka G(t) = ∫<sub>a</sub><sup>t</sup> g(s) ds memenuhi G′(t) = g(t); jika y ∈ C¹, maka ∫<sub>a</sub><sup>t</sup> y′(s) ds = y(t) − y(a).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti maju: tulis y′(s) = f(s,y(s)), integrasikan terhadap s dari t₀ ke t, lalu ganti ∫<sub>t₀</sub><sup>t</sup> y′(s) ds dengan y(t) − y(t₀) dan gunakan y(t₀) = y₀. Bukti balik: tetapkan g(s) = f(s,y(s)), gunakan kontinuitas g untuk mendiferensiasikan integral, lalu substitusikan t = t₀ untuk memeriksa syarat awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan y(t) = 2 + ∫<sub>0</sub><sup>t</sup> (3s² + 1) ds. Karena integrand kontinu, teorema dasar kalkulus memberi y′(t) = 3t² + 1. Selain itu, y(0) = 2. Sebaliknya, jika y′(t) = 3t² + 1 dan y(0) = 2, integrasi memberi persamaan integral yang sama. Latihan terarah: untuk y(t) = −1 + ∫<sub>2</sub><sup>t</sup> cos(s) ds, tentukan MNA yang dipenuhi.</p>
  <h4>Batas Cakupan</h4><p>Argumen balik tidak berlaku hanya dari keterintegralan integrand dalam bentuk paling umum apabila yang dituntut adalah solusi klasik; kontinuitas integrand merupakan syarat yang cukup untuk menggunakan teorema dasar kalkulus dalam bentuk elementer.</p>
  <h4>Keterkaitan</h4><p>Ketelitian pada hipotesis kalkulus membedakan ekuivalensi matematis dari manipulasi simbolis semata.</p>
  <h4>Kesalahan umum</h4><p>Jangan menurunkan integral jika fungsi di dalamnya belum diketahui kontinu, jangan menyamakan turunan y dengan f tanpa mengembalikan argumen t, dan jangan lupa bahwa integral dengan batas atas t bernilai nol saat t = t₀. (Boyce et al., 2017)</p>
  </details>
  <details>
  <summary><h3>C. Operator Integral Picard T(φ)(t) pada Ruang Fungsi Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan operator Picard dan menjelaskan syarat dasar agar operator tersebut terdefinisi pada himpunan fungsi yang dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami persamaan integral sebagai masalah titik tetap dan mengenali bagaimana operator Picard membangun pendekatan berulang terhadap solusi MNA.</p>
  <h4>Poin bahasan</h4><p>Pilih selang kompak I = [t₀ − a, t₀ + a] dan ruang C(I) yang terdiri atas fungsi kontinu pada I. Untuk φ ∈ C(I), definisikan T(φ)(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,φ(s)) ds, selama pasangan (s,φ(s)) berada dalam wilayah tempat f terdefinisi dan integrannya kontinu. Dengan demikian T(φ) kontinu (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator Picard adalah pemetaan integral T yang mengirim fungsi coba φ ke fungsi baru T(φ). Iterasi Picard ditulis φ<sub>n+1</sub> = T(φ<sub>n</sub>), dengan tebakan awal yang lazim φ<sub>0</sub>(t) = y₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah T memetakan bola B = {φ ∈ C(I): ‖φ − y₀‖<sub>∞</sub> ≤ b} ke dirinya, misalkan |f(t,y)| ≤ M pada persegi panjang yang mencakup I × [y₀ − b,y₀ + b]. Maka |T(φ)(t) − y₀| ≤ M|t − t₀| ≤ Ma. Jadi Ma ≤ b menjamin T(φ) ∈ B. Jika f Lipschitz terhadap y dengan konstanta L pada wilayah itu, maka ‖T(φ) − T(ψ)‖<sub>∞</sub> ≤ La‖φ − ψ‖<sub>∞</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = y, y(0) = 1, operatornya adalah T(φ)(t) = 1 + ∫<sub>0</sub><sup>t</sup> φ(s) ds. Dengan φ₀(t) = 1, diperoleh φ₁(t) = 1 + t, lalu φ₂(t) = 1 + ∫<sub>0</sub><sup>t</sup>(1+s) ds = 1 + t + t²/2. Iterasi ini merupakan pendekatan, bukan klaim bahwa φ₂ adalah solusi tepat. Latihan terarah: tulis T dan hitung φ₁ untuk y′ = t + y, y(0) = 0, dengan φ₀(t) = 0.</p>
  <h4>Batas Cakupan</h4><p>Definisi T saja tidak membuktikan keberadaan atau keunikan titik tetap.</p>
  <h4>Keterkaitan</h4><p>Estimasi norma terhadap selisih dua fungsi pada rumus operator menjadi dasar bagi konvergensi iterasi dan keunikan lokal.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum meliputi menganggap T terdefinisi pada semua fungsi kontinu meski f tidak terdefinisi pada nilai yang dicapai φ, menyamakan iterasi awal dengan solusi, atau memakai syarat La &lt; 1 tanpa memeriksa bahwa T memetakan bola ke dirinya. (Simmons, 2017)</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan Bentuk Integral untuk Estimasi Batas Atas dan Kekonvergenan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara bentuk integral menghasilkan estimasi solusi dan galat iterasi yang digunakan dalam argumen konvergensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali manfaat persamaan integral dalam membatasi perubahan solusi, membandingkan dua fungsi, dan mengendalikan pendekatan Picard.</p>
  <h4>Poin bahasan</h4><p>Jika |f(t,y)| ≤ M pada wilayah yang memuat grafik solusi, bentuk integral langsung memberi |y(t) − y₀| ≤ M|t − t₀|. Jika f Lipschitz terhadap y dengan konstanta L, selisih operator untuk dua fungsi dibatasi oleh panjang integral dikalikan L dan norma selisih fungsi (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Besaran M adalah batas atas bagi |f| pada wilayah yang digunakan; L adalah konstanta Lipschitz terhadap variabel y. Norma supremum mengukur galat maksimum pada selang I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memperoleh batas perubahan solusi, ambil nilai mutlak pada persamaan integral dan gunakan |∫g| ≤ ∫|g|. Untuk dua fungsi φ dan ψ, gunakan |f(s,φ(s)) − f(s,ψ(s))| ≤ L|φ(s) − ψ(s)| sebelum mengambil norma supremum.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika |f(t,y)| ≤ 4 pada wilayah yang memuat solusi dan |t − t₀| ≤ 0,2, maka persamaan integral memberi |y(t) − y₀| ≤ 4(0,2) = 0,8. Untuk persamaan y′ = y pada [0,0,2], f Lipschitz terhadap y dengan L = 1, sehingga faktor kontraksi operator pada norma supremum paling besar 0,2.</p>
  <h4>Batas Cakupan</h4><p>Batas |f| hanya berlaku di wilayah tempat batas tersebut diketahui, sehingga tidak boleh digunakan setelah solusi meninggalkan wilayah itu.</p>
  <h4>Keterkaitan</h4><p>Estimasi integral melengkapi operator Picard pada Subbab C dan menjelaskan mengapa pembatasan panjang selang dapat membantu konvergensi lokal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan nilai mutlak pada batas integral, menggunakan konstanta Lipschitz di luar wilayah berlakunya, atau menyimpulkan bahwa batas lokal menjamin solusi global.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Transformasi MNA Linear dan Taklinear ke Bentuk Integral</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan transformasi ke bentuk integral pada satu MNA linear dan satu MNA taklinear, dengan pemeriksaan nilai awal serta satu latihan terarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penulisan persamaan integral Volterra secara tepat untuk ruas kanan yang bergantung linear maupun taklinear pada y.</p>
  <h4>Poin bahasan</h4><p>Untuk MNA y′ = a(t)y + g(t), y(t₀) = y₀, integrasi langsung memberi y(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup>[a(s)y(s) + g(s)] ds. Untuk MNA taklinear y′ = f(t,y), bentuk integralnya tetap memakai aturan yang sama; yang berubah adalah bentuk f(s,y(s)), bukan prinsip transformasinya (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi a dan g bergantung pada waktu, sedangkan y(s) adalah fungsi tak diketahui yang dievaluasi pada variabel integrasi s. Pada contoh taklinear, pangkat atau fungsi nonlinier diterapkan pada nilai y(s), misalnya y(s)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah transformasi: salin persamaan y′(s) = f(s,y(s)); integrasikan kedua ruas dari t₀ sampai t; gunakan ∫<sub>t₀</sub><sup>t</sup> y′(s) ds = y(t) − y(t₀); lalu substitusikan y(t₀) = y₀. Untuk memeriksa hasil, masukkan t = t₀ dan pastikan integral menjadi nol. Bila integrand kontinu, diferensiasi kembali harus menghasilkan ruas kanan persamaan diferensial semula.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh linear: untuk y′ = 2y + t, y(1) = 0, integrasi memberi y(t) = ∫<sub>1</sub><sup>t</sup>[2y(s) + s] ds. Substitusi t = 1 menghasilkan y(1) = 0; jika y kontinu, integrand kontinu dan diferensiasi mengembalikan y′(t) = 2y(t) + t.</p>
  <h4>Batas Cakupan</h4><p>Transformasi yang ditunjukkan hanya mengubah representasi MNA dan tidak menentukan selang keberadaan maksimal, keunikan, atau perilaku solusi pada waktu jauh.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menerapkan ekuivalensi dari Subbab A dan penggunaan teorema dasar kalkulus dari Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah menulis y(t) di dalam integrand ketika variabel integrasinya s, lupa mengganti t pada koefisien dengan s, atau mempertahankan batas bawah yang tidak sesuai dengan titik awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Iterasi Picard</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membangun aproksimasi solusi masalah nilai awal melalui iterasi integral Picard, memeriksa syarat awal, dan memahami kaitannya dengan deret pangkat. Pembahasan berfokus pada konstruksi serta konvergensi lokal, bukan metode khusus untuk mencari solusi eksak, analisis garis fase, atau persamaan autonom.</p>
  <details>
  <summary><h3>A. Konstruksi barisan aproksimasi berturut-turut φ₀, φ₁, φ₂, ...</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan rumus iterasi integral dan kondisi lokal yang mendukung konvergensinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana masalah nilai awal diubah menjadi persamaan integral dan bagaimana persamaan itu menghasilkan barisan fungsi aproksimasi.</p>
  <h4>Poin bahasan</h4><p>Untuk masalah nilai awal y′ = f(t,y), y(t₀) = y₀, integrasi dari t₀ sampai t memberikan persamaan integral y(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,y(s)) ds. Iterasi Picard membentuk φ₀(t) = y₀ dan φ<sub>n+1</sub>(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,φ<sub>n</sub>(s)) ds untuk n ≥ 0 (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil persegi panjang R = {(t,y): |t − t₀| ≤ a, |y − y₀| ≤ b}. Jika f kontinu pada R, f terbatas di sana dengan |f| ≤ M, dan memenuhi syarat Lipschitz terhadap y, yaitu |f(t,u) − f(t,v)| ≤ L|u − v|, pemilihan selang yang cukup pendek membantu memastikan semua iterasi tetap berada dalam R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih δ > 0 sehingga δ ≤ a dan Mδ ≤ b, lalu kerjakan berurutan: tetapkan φ₀(t) = y₀, hitung φ₁ dari integral f(s,φ₀(s)), kemudian gunakan φ₁ untuk menghitung φ₂, dan teruskan dengan aturan yang sama. Untuk t di sekitar t₀, estimasi selisih berturut-turut dapat dibatasi oleh |φ<sub>n+1</sub>(t) − φ<sub>n</sub>(t)| ≤ M L<sup>n</sup>|t − t₀|<sup>n+1</sup>/(n + 1)!.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = t + y, y(0) = 0, berlaku φ₀ = 0 dan φ₁(t) = ∫₀ᵗ s ds = t²/2. Langkah berikutnya memberi φ₂(t) = ∫₀ᵗ (s + s²/2) ds = t²/2 + t³/6. Untuk |t| ≤ 1, f(t,y) = t + y kontinu dan Lipschitz terhadap y dengan L = 1; iterasi tersebut karenanya merupakan konstruksi lokal yang sah. Latihan terarah: tuliskan φ₃ untuk masalah yang sama dengan menggunakan φ₂ sebagai fungsi di dalam integral.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan konstruksi serta alasan konvergensi lokal dalam kondisi keterbatasan dan Lipschitz yang sesuai.</p>
  <h4>Keterkaitan</h4><p>Rumus iterasi menjadi dasar bagi pemeriksaan syarat awal pada Subbab B dan perhitungan konkret pada Subbab C–D.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti φ₀ dengan fungsi sembarang tanpa memeriksa bahwa iterasi yang dihasilkan tetap terdefinisi dan berada di daerah kerja.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa bahwa setiap iterasi φ_n memenuhi syarat awal φ_n(t₀) = y₀</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa setiap fungsi hasil iterasi mengambil nilai awal yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan syarat awal dipertahankan dari satu iterasi ke iterasi berikutnya, tanpa mengacaukan sifat tersebut dengan fakta bahwa aproksimasi belum tentu merupakan solusi eksak.</p>
  <h4>Poin bahasan</h4><p>Fungsi awal ditetapkan sebagai φ₀(t) = y₀, sehingga φ₀(t₀) = y₀. Untuk setiap n ≥ 0, substitusi t = t₀ ke definisi φ<sub>n+1</sub> menghasilkan integral dengan batas atas dan batas bawah yang sama. Integral itu bernilai nol; akibatnya φ<sub>n+1</sub>(t₀) = y₀. Argumen ini berlaku berulang kali selama integral iterasi terdefinisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan operator Picard T yang didefinisikan oleh (Tψ)(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,ψ(s)) ds, iterasi dapat ditulis φ<sub>n+1</sub> = Tφ<sub>n</sub>. Titik t₀ adalah titik awal integrasi dan syarat awal menetapkan nilai y di titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan dilakukan dengan dua langkah. Pertama, hitung φ₀(t₀) = y₀ dari definisi fungsi awal. Kedua, untuk indeks n yang sembarang, gunakan φ<sub>n+1</sub>(t₀) = y₀ + ∫<sub>t₀</sub><sup>t₀</sup> f(s,φ<sub>n</sub>(s)) ds = y₀. Karena langkah kedua tidak bergantung pada bentuk terperinci φ<sub>n</sub>, induksi memastikan semua iterasi memenuhi nilai awal yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = y, y(2) = 3, φ₀(t) = 3. Iterasi pertama ialah φ₁(t) = 3 + ∫₂ᵗ 3 ds = 3 + 3(t − 2), dan φ₁(2) = 3. Iterasi kedua ialah φ₂(t) = 3 + ∫₂ᵗ [3 + 3(s − 2)] ds = 3 + 3(t − 2) + 3(t − 2)²/2, sehingga φ₂(2) = 3 juga. Latihan terarah: untuk masalah nilai awal umum y′ = f(t,y), y(t₀) = y₀, tuliskan pemeriksaan satu baris yang membuktikan φ₄(t₀) = y₀ dari rumus iterasi.</p>
  <h4>Batas Cakupan</h4><p>Kesamaan nilai di t₀ tidak membuktikan bahwa φ<sub>n</sub> memenuhi persamaan diferensial secara tepat untuk semua t.</p>
  <h4>Keterkaitan</h4><p>Sifat ini melengkapi konstruksi Subbab A dan memudahkan pemeriksaan hasil hitung pada contoh linear maupun taklinear. Jika barisan konvergen pada selang yang memuat t₀, keseragaman konvergensi memastikan nilai limit di t₀ tetap y₀ (Simmons, 2017).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan konseptual yang perlu dihindari ialah menganggap integral dari t₀ sampai t₀ masih menyumbangkan nilai fungsi integran, padahal nilainya nol.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan manual tiga iterasi awal pada persamaan linear sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung tiga pembaruan Picard secara eksplisit untuk persamaan linear dengan koefisien konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih substitusi berulang ke dalam integral dan mengenali pola suku-suku yang muncul tanpa menjadikan pola tersebut pengganti pembuktian konvergensi.</p>
  <h4>Poin bahasan</h4><p>Untuk y′ = λy, y(0) = 1, aturan Picard ialah φ₀(t) = 1 dan φ<sub>n+1</sub>(t) = 1 + λ∫₀ᵗ φ<sub>n</sub>(s) ds. Setiap pembaruan mengintegralkan polinom sebelumnya, sehingga pangkat t bertambah dan koefisien berturut-turut memuat pangkat λ serta faktor faktorial.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter λ adalah konstanta real, dan tiga iterasi awal yang dimaksud di sini ialah φ₁, φ₂, dan φ₃ setelah fungsi awal φ₀. Nilai t dapat positif atau negatif; integral tentu dari 0 sampai t menggunakan orientasi batas yang sesuai. Semua perhitungan berikut berlaku untuk setiap t dan λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari φ₀(t) = 1. Kemudian φ₁(t) = 1 + λ∫₀ᵗ 1 ds = 1 + λt. Selanjutnya φ₂(t) = 1 + λ∫₀ᵗ (1 + λs) ds = 1 + λt + λ²t²/2. Satu pembaruan lagi memberi φ₃(t) = 1 + λ∫₀ᵗ (1 + λs + λ²s²/2) ds = 1 + λt + λ²t²/2 + λ³t³/6. Substitusi tiap polinom di bawah tanda integral, bukan sekadar menambah suku berdasarkan dugaan, merupakan langkah yang memastikan koefisiennya benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika λ = 2 dan t = 1, diperoleh φ₁(1) = 3, φ₂(1) = 5, dan φ₃(1) = 19/3. Angka-angka ini adalah nilai aproksimasi berurutan, bukan tiga solusi berbeda bagi masalah nilai awal. Untuk setiap iterasi, substitusi t = 0 menghasilkan φ<sub>n</sub>(0) = 1. Latihan terarah: untuk λ = −1, hitung φ₃(1) dari polinom umum di atas dan sederhanakan hasilnya.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini hanya memperlihatkan mekanisme integral pada satu persamaan linear sederhana.</p>
  <h4>Keterkaitan</h4><p>Perhitungan ini menerapkan definisi pada Subbab A dan menyediakan contoh eksplisit untuk sifat nilai awal pada Subbab B. Polinom yang muncul juga menjadi ilustrasi awal hubungan antara iterasi Picard dan koefisien deret pangkat, yang dibahas lebih lanjut pada Subbab E (Trench, 2013).</p>
  <h4>Kesalahan umum</h4><p>Jangan lupa bahwa λ berada di luar integral sebagai faktor pengali, sedangkan variabel integrasi s menggantikan t di dalam integran.</p>
  </details>
  <details>
  <summary><h3>D. Iterasi Picard pada persamaan taklinear seperti y′ = t² + y²</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara menghitung beberapa iterasi untuk ruas kanan yang memuat kuadrat solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempraktikkan substitusi fungsi taklinear ke dalam integral dan membedakan hasil iterasi hingga dari solusi limit.</p>
  <h4>Poin bahasan</h4><p>Gunakan masalah nilai awal y′ = t² + y², y(0) = 0. Karena y muncul dalam bentuk kuadrat, integran pada langkah berikutnya menjadi polinom yang lebih rumit daripada contoh linear. Walaupun demikian, aturan Picard tidak berubah: φ₀(t) = 0 dan φ<sub>n+1</sub>(t) = ∫₀ᵗ [s² + φ<sub>n</sub>(s)²] ds.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f(t,y) = t² + y² kontinu pada setiap persegi panjang terbatas dan lokal Lipschitz terhadap y, sebab |u² − v²| = |u − v||u + v| ≤ 2K|u − v| jika |u|, |v| ≤ K. Karena itu, teorema lokal dapat diterapkan di sekitar data awal dengan daerah dan selang yang dipilih sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iterasi pertama ialah φ₁(t) = ∫₀ᵗ s² ds = t³/3. Dengan menguadratkan φ₁, iterasi kedua menjadi φ₂(t) = ∫₀ᵗ [s² + s⁶/9] ds = t³/3 + t⁷/63. Untuk iterasi ketiga, kuadrat fungsi sebelumnya adalah φ₂(s)² = s⁶/9 + 2s¹⁰/189 + s¹⁴/3969. Maka φ₃(t) = ∫₀ᵗ [s² + s⁶/9 + 2s¹⁰/189 + s¹⁴/3969] ds = t³/3 + t⁷/63 + 2t¹¹/2079 + t¹⁵/59535.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada t = 1, hasilnya φ₁(1) = 1/3, φ₂(1) = 22/63, dan φ₃(1) = 22/63 + 2/2079 + 1/59535. Nilai φ₃(1) tersebut ditulis sebagai jumlah pecahan agar asal setiap suku tetap terlihat. Ketiga iterasi memenuhi φ<sub>n</sub>(0) = 0, tetapi umumnya bukan solusi eksak pada seluruh selang. Latihan terarah: hitung φ₁ dan φ₂ untuk y′ = t² + y² dengan syarat awal y(0) = 1, dengan menetapkan φ₀(t) = 1.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini membatasi diri pada tiga iterasi awal di sekitar titik awal.</p>
  <h4>Keterkaitan</h4><p>Contoh taklinear ini memperlihatkan penggunaan syarat Lipschitz lokal serta aturan umum dari Subbab A. Koefisien awalnya juga dapat dibandingkan dengan koefisien deret pangkat solusi, tetapi perbandingan itu perlu dilakukan secara cermat sebagaimana dijelaskan pada Subbab E (Ross, 1984).</p>
  <h4>Kesalahan umum</h4><p>Ketika menguadratkan φ₂, jangan menghilangkan suku silang 2s¹⁰/189.</p>
  </details>
  <details>
  <summary><h3>E. Kaitan barisan Picard dengan deret pangkat solusi eksak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan hubungan lokal antara aproksimasi Picard dan koefisien deret pangkat, dengan membedakan kedua konstruksi tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa iterasi Picard dapat membantu mengungkap suku awal solusi, tetapi tidak identik dengan metode penentuan deret pangkat atau dengan solusi eksak pada setiap tahap.</p>
  <h4>Poin bahasan</h4><p>Jika ruas kanan cukup teratur, khususnya analitik pada lingkungan data awal, solusi lokal dapat direpresentasikan oleh deret pangkat y(t) = ∑<sub>k=0</sub><sup>∞</sup> a<sub>k</sub>(t − t₀)<sup>k</sup>. Substitusi deret tersebut ke persamaan diferensial menghasilkan hubungan antarkoefisien.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien a<sub>k</sub> menyatakan koefisien pangkat ke-k di sekitar t₀, dengan a₀ = y₀. Untuk bentuk analitik y′ = f(t,y), substitusi deret ke ruas kanan memungkinkan perbandingan koefisien pada kedua sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y′ = λy, y(0) = 1, pencocokan koefisien memberi a₀ = 1 dan (k + 1)a<sub>k+1</sub> = λa<sub>k</sub>, sehingga a<sub>k</sub> = λ<sup>k</sup>/k!. Polinom φ₃ pada Subbab C memuat tepat suku-suku sampai pangkat tiga dari deret solusi tersebut. Pada contoh taklinear y′ = t² + y², y(0) = 0, pencocokan koefisien memberi suku awal y(t) = t³/3 + t⁷/63 + 2t¹¹/2079 + ⋯.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persamaan linear y′ = 2y, y(0) = 1, deret pangkat memiliki a₀ = 1, a₁ = 2, a₂ = 2, dan a₃ = 4/3. Karena itu, polinom Taylor sampai pangkat tiga ialah 1 + 2t + 2t² + 4t³/3, sama dengan φ₃ yang dihitung dari iterasi Picard. Kesamaan ini berlaku pada contoh tersebut untuk suku-suku yang ditampilkan dan tidak menyatakan bahwa φ₃ merupakan solusi eksak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ini hanya menyoroti hubungan lokal saat solusi dapat dikembangkan dalam deret pangkat.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyatukan perhitungan linear dan taklinear sebelumnya dengan gagasan solusi limit dari iterasi Picard. Barisan Picard memberi pendekatan integral, sedangkan pencocokan koefisien memberi pendekatan deret; keduanya dapat saling memeriksa bila asumsi analitik terpenuhi (Boyce et al., 2017).</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan aproksimasi Picard ke-n dengan polinom Taylor sampai pangkat n tanpa pembuktian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kekonvergenan Iterasi Picard</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun kekonvergenan iterasi Picard melalui pembatasan kemiringan, estimasi faktorial, dan konvergensi seragam, lalu menunjukkan bahwa limitnya memenuhi persamaan integral. Pembahasan ditutup dengan sudut pandang titik tetap Banach; metode mencari solusi eksak dan analisis garis fase tidak termasuk cakupan.</p>
  <details>
  <summary><h3>A. Batas Kemiringan dan Lebar Selang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memilih selang tempat seluruh iterasi tetap berada dalam daerah yang mengendalikan nilai fungsi ruas kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan selang kerja yang cukup kecil agar fungsi iterasi Picard terdefinisi dan tidak keluar dari persegi panjang tempat batas kemiringan berlaku.</p>
  <h4>Poin bahasan</h4><p>Pertimbangkan masalah nilai awal (MNA) y′ = f(t,y), y(t₀) = y₀. Misalkan f kontinu pada persegi panjang R = {(t,y): |t − t₀| ≤ a, |y − y₀| ≤ b}, dengan a,b &gt; 0. Karena R kompak, terdapat batas M = max<sub>R</sub> |f(t,y)|. Pilih h = min(a,b/M) jika M &gt; 0 (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah batas atas tajam pada persegi panjang R bagi besar kemiringan f; h adalah setengah panjang selang kerja di sekitar t₀. Definisikan φ₀(t) = y₀ dan, untuk k ≥ 0, φ<sub>k+1</sub>(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,φ<sub>k</sub>(s)) ds.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari φ₀ yang konstan. Jika φ<sub>k</sub> berada dalam pita |y − y₀| ≤ b, maka |φ<sub>k+1</sub>(t) − y₀| ≤ ∫<sub>t₀</sub><sup>t</sup> |f(s,φ<sub>k</sub>(s))| |ds| ≤ M|t − t₀| ≤ Mh ≤ b. Dengan induksi, setiap iterasi berada di R pada selang [t₀ − h,t₀ + h]. Jika M = 0, f = 0 di R; gunakan h = a, dan iterasi tetap sama dengan y₀ selama nilainya berada di R.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = t + y, y(0) = 1, pilih R dengan a = 1 dan b = 1. Pada R, |t + y| ≤ |t| + |y| ≤ 1 + 2 = 3; bahkan nilai 3 tercapai di (1,2), sehingga M = 3. Maka h = min(1,1/3) = 1/3. Batas perubahan yang dijamin adalah Mh = 1, sehingga semua iterasi tetap dalam |y − 1| ≤ 1.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan h di sini menjamin iterasi tertahan dalam persegi panjang, bukan bahwa h adalah selang maksimal solusi.</p>
  <h4>Keterkaitan</h4><p>Setelah setiap iterasi diketahui berada di R, syarat Lipschitz dapat diterapkan secara konsisten untuk mengendalikan selisih dua iterasi berurutan dan menghasilkan batas faktorial.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan |f| ≤ M di luar R, atau memilih h = b/M tanpa memastikan h ≤ a. Bila M = 0, rumus b/M tidak terdefinisi dan harus diganti dengan penanganan khusus.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Telescoping dan Batas Faktorial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa selisih-selisih iterasi Picard memiliki batas faktorial yang membuat jumlah teleskopiknya konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa iterasi merupakan barisan Cauchy secara seragam dengan menjumlahkan batas bagi |φ<sub>k+1</sub> − φ<sub>k</sub>|.</p>
  <h4>Poin bahasan</h4><p>Andaikan f kontinu pada R dan memenuhi syarat Lipschitz dalam variabel y di R: |f(t,y₁) − f(t,y₂)| ≤ L|y₁ − y₂| dengan L ≥ 0. Batas pertama berasal dari |φ₁(t) − φ₀(t)| ≤ M|t − t₀|. Setiap penerapan operator integral menambah satu faktor L, satu pangkat jarak waktu, dan satu faktor penyebut dari pengintegralan (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Tuliskan d<sub>k</sub>(t) = |φ<sub>k+1</sub>(t) − φ<sub>k</sub>(t)|. Batas faktorial yang dipakai, untuk k ≥ 0, adalah d<sub>k</sub>(t) ≤ (M L<sup>k</sup>|t − t₀|<sup>k+1</sup>)/(k+1)!. Untuk k = 0, tetapkan L⁰ = 1, termasuk ketika L = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah awal memberi d₀(t) ≤ M|t − t₀|. Selanjutnya, |φ<sub>k+2</sub>(t) − φ<sub>k+1</sub>(t)| ≤ L∫<sub>t₀</sub><sup>t</sup> |φ<sub>k+1</sub>(s) − φ<sub>k</sub>(s)| |ds|. Dengan memasukkan batas d<sub>k</sub>(s) dan mengintegralkan pangkat |s − t₀|<sup>k+1</sup>, diperoleh d<sub>k+1</sub>(t) ≤ (M L<sup>k+1</sup>|t − t₀|<sup>k+2</sup>)/(k+2)!. Induksi membuktikan batas untuk semua k.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk persamaan y′ = y, y(0) = 1, ambil M = 1 dan L = 1 pada R = { |t| ≤ 1, |y − 1| ≤ 1}; memang 0 ≤ y ≤ 2 dan |f| ≤ 2, sehingga gunakan M = 2. Batas yang konsisten adalah d<sub>k</sub>(t) ≤ 2|t|<sup>k+1</sup>/(k+1)!, dan pada |t| ≤ 1 jumlah batasnya adalah 2(e − 1). Nilai batas itu bukan galat eksak, melainkan pengendali bagi jumlah selisih iterasi.</p>
  <h4>Batas Cakupan</h4><p>Estimasi faktorial menjamin konvergensi deret selisih pada setiap h terbatas yang menjaga iterasi di R. Estimasi tersebut tidak menyatakan bahwa solusi dapat diperpanjang tanpa batas waktu.</p>
  <h4>Keterkaitan</h4><p>Deret pembatas yang konvergen seragam menjadi dasar uji-M Weierstrass pada subbab C. Jumlah teleskopik juga memberi kendali kuantitatif terhadap jarak iterasi ke fungsi limit.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti (k+1)! dengan k!, sebab setiap pengintegralan menghasilkan faktor baru dalam penyebut. Jangan pula menyatakan selisih pertama dibatasi oleh L: batas awalnya adalah M|t − t₀|.</p>
  </details>
  <details>
  <summary><h3>C. Konvergensi Seragam Menuju Fungsi Limit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan uji-M Weierstrass pada deret teleskopik untuk memperoleh fungsi limit kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan keberadaan satu fungsi φ yang menjadi limit seragam seluruh iterasi pada selang kerja. Kontinuitas limit diperlukan agar persamaan integral dapat diturunkan dengan sah pada subbab D.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap t dalam I = [t₀ − h,t₀ + h], deret φ₀ + Σ<sub>k=0</sub><sup>∞</sup>(φ<sub>k+1</sub> − φ<sub>k</sub>) merekonstruksi limit iterasi. Dari subbab B, nilai mutlak suku ke-k tidak melebihi bilangan tak bergantung pada t, yaitu M L<sup>k</sup>h<sup>k+1</sup>/(k+1)!. Deret bilangan ini konvergen, termasuk ketika L = 0 (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji-M Weierstrass menyatakan bahwa jika fungsi g<sub>k</sub> memenuhi |g<sub>k</sub>(t)| ≤ A<sub>k</sub> pada I dan deret ΣA<sub>k</sub> konvergen, maka Σg<sub>k</sub> konvergen seragam pada I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji-M memastikan Σg<sub>k</sub> konvergen seragam dan, oleh identitas teleskopik, φ<sub>n</sub> konvergen seragam menuju φ. Setiap φ<sub>n</sub> kontinu karena f kontinu dan operasi integral mempertahankan kontinuitas. Limit seragam fungsi kontinu pada I adalah kontinu, sehingga φ kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = y, y(0) = 1, iterasi awalnya φ₀(t) = 1, φ₁(t) = 1 + t, dan φ₂(t) = 1 + t + t²/2. Dengan pilihan R: |t| ≤ 1, |y − 1| ≤ 1, batas |f| ≤ 2 dan L = 1 memberi deret pembatas Σ<sub>k=0</sub><sup>∞</sup>2/(k+1)!, yang konvergen. Maka iterasi konvergen seragam pada selang kerja menuju fungsi kontinu.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan ini membuktikan adanya limit kontinu bagi iterasi pada I, tetapi belum membuktikan bahwa limit tersebut menyelesaikan MNA. Sifat itu memerlukan lewatnya limit ke dalam integral.</p>
  <h4>Keterkaitan</h4><p>Konvergensi seragam mengendalikan galat secara serentak untuk semua t di I dan membuat integran f(s,φ<sub>n</sub>(s)) mendekati f(s,φ(s)) secara seragam melalui syarat Lipschitz.</p>
  <h4>Kesalahan umum</h4><p>Konvergensi titik demi titik saja tidak boleh langsung disebut seragam. Dalam penerapan uji-M, pembatas A<sub>k</sub> harus bebas dari t dan jumlah ΣA<sub>k</sub> harus konvergen.</p>
  </details>
  <details>
  <summary><h3>D. Pertukaran Limit dan Integral</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa fungsi limit memenuhi persamaan integral yang setara dengan MNA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan konvergensi seragam iterasi dengan keberadaan solusi: fungsi limit φ harus memenuhi φ(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,φ(s)) ds.</p>
  <h4>Poin bahasan</h4><p>Setiap iterasi memenuhi φ<sub>n+1</sub>(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,φ<sub>n</sub>(s)) ds. Karena φ<sub>n</sub> menuju φ seragam dan f Lipschitz dalam y, selisih integran dibatasi seragam oleh L sup<sub>I</sub>|φ<sub>n</sub> − φ|. Batas ini menuju nol (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan ‖u‖<sub>∞</sub> = sup<sub>t∈I</sub>|u(t)|. Untuk semua t ∈ I, perbedaan antara integral dengan φ<sub>n</sub> dan integral dengan φ tidak melebihi |t − t₀| L‖φ<sub>n</sub> − φ‖<sub>∞</sub>. Batas berlaku pula untuk t kurang dari t₀ dengan mengambil nilai mutlak panjang integral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil limit n → ∞ pada φ<sub>n+1</sub>(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,φ<sub>n</sub>(s)) ds. Memang, |∫<sub>t₀</sub><sup>t</sup>[f(s,φ<sub>n</sub>(s)) − f(s,φ(s))] ds| ≤ |t − t₀|L‖φ<sub>n</sub> − φ‖<sub>∞</sub> → 0. Karena φ<sub>n+1</sub>(t) → φ(t), diperoleh φ(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,φ(s)) ds.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = y, y(0) = 1, iterasi memenuhi φ<sub>n+1</sub>(t) = 1 + ∫₀<sup>t</sup> φ<sub>n</sub>(s) ds. Karena iterasi konvergen seragam dan f(t,y) = y memiliki konstanta Lipschitz L = 1, limit memenuhi φ(t) = 1 + ∫₀<sup>t</sup>φ(s) ds, sehingga φ′ = φ dan φ(0) = 1. Langkah ini membuktikan bahwa limit adalah solusi, tanpa menggunakan bentuk solusi eksak.</p>
  <h4>Batas Cakupan</h4><p>Argumen ini membuktikan keberadaan solusi pada selang kerja.</p>
  <h4>Keterkaitan</h4><p>Persamaan integral adalah bentuk titik tetap bagi operator Picard. Pada subbab E, bentuk tersebut dipakai untuk menafsirkan kembali konstruksi limit sebagai prinsip titik tetap.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar limit dan integral hanya karena φ<sub>n</sub> konvergen titik demi titik. Di sini pertukaran dibenarkan oleh konvergensi seragam dan batas Lipschitz atas selisih integran.</p>
  </details>
  <details>
  <summary><h3>E. Sudut Pandang Titik Tetap Banach</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum iterasi Picard sebagai penerapan operator pada ruang fungsi dan membedakan kontraksi dari estimasi faktorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan bagaimana keberadaan solusi dapat dipahami sebagai pencarian titik tetap operator integral, serta mengidentifikasi kondisi yang membuat prinsip titik tetap Banach langsung berlaku.</p>
  <h4>Poin bahasan</h4><p>Pada ruang fungsi kontinu C(I), dengan norma ‖u‖<sub>∞</sub>, definisikan (Tu)(t) = y₀ + ∫<sub>t₀</sub><sup>t</sup>f(s,u(s)) ds. Solusi MNA adalah titik tetap Tφ = φ. Jika T memetakan himpunan tertutup yang sesuai ke dirinya sendiri dan merupakan kontraksi, iterasi berulang T menghasilkan titik tetap tunggal di himpunan tersebut (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator T disebut kontraksi jika terdapat q dengan 0 ≤ q kurang dari 1 sehingga ‖Tu − Tv‖<sub>∞</sub> ≤ q‖u − v‖<sub>∞</sub> untuk semua u,v dalam himpunan. Dari syarat Lipschitz pada f diperoleh ‖Tu − Tv‖<sub>∞</sub> ≤ Lh‖u − v‖<sub>∞</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memastikan T memetakan himpunan tertutup X = {u ∈ C(I): ‖u − y₀‖<sub>∞</sub> ≤ b} ke dirinya sendiri, batas |f| ≤ M memberi ‖Tu − y₀‖<sub>∞</sub> ≤ Mh ≤ b. Jika sekaligus Lh &lt; 1, teorema titik tetap Banach memberikan satu titik tetap di X dan iterasi φ<sub>n+1</sub> = Tφ<sub>n</sub> konvergen kepadanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = y, y(0) = 1, pada I = [−1/4,1/4] dan X = {u: ‖u − 1‖<sub>∞</sub> ≤ 1}, berlaku 0 ≤ u ≤ 2. Maka |Tu(t) − 1| ≤ ∫₀<sup>t</sup>|u(s)| |ds| ≤ 2(1/4) = 1/2, sehingga T memetakan X ke dirinya sendiri. Selain itu, ‖Tu − Tv‖<sub>∞</sub> ≤ (1/4)‖u − v‖<sub>∞</sub>, jadi T kontraktif dengan q = 1/4 dan memiliki titik tetap tunggal di X.</p>
  <h4>Batas Cakupan</h4><p>Sudut pandang ini menyatukan iterasi, keberadaan, dan keunikan lokal, tetapi tidak menggantikan analisis selang maksimal, kemungkinan blow-up, atau dependensi kontinu dan parametrik yang dibahas pada cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Operator T mengubah persamaan integral pada subbab D menjadi masalah titik tetap.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan syarat Lh &lt; 1 dengan syarat perlu bagi konvergensi Picard; itu syarat cukup untuk kontraksi pada norma yang dipakai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Syarat Lipschitz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan kondisi Lipschitz terhadap peubah terikat, cara mengujinya, serta perbedaannya dari kekontinuan biasa dan pertumbuhan linear. Pembahasan dibatasi pada peran kondisi tersebut dalam teorema keberadaan dan keunikan; metode penyelesaian eksak dan analisis garis fase tidak dibahas.</p>
  <details>
  <summary><h3>A. Definisi kondisi Lipschitz lokal dalam peubah y dengan konstanta L</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan Lipschitz lokal terhadap y secara seragam pada lingkungan x yang ditinjau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat yang membatasi perubahan nilai fungsi ketika peubah terikat berubah, sekaligus membedakan Lipschitz terhadap y dari kekontinuan terhadap seluruh peubah.</p>
  <h4>Poin bahasan</h4><p>Misalkan persamaan diferensial ditulis y′ = f(x,y), dengan f terdefinisi pada daerah D di bidang (x,y) (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Secara lebih terperinci, dapat dipilih persegi panjang R = [x<sub>0</sub> − a, x<sub>0</sub> + a] × [y<sub>0</sub> − b, y<sub>0</sub> + b], dengan a,b lebih dari 0, yang seluruhnya berada dalam D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa definisi secara langsung, tetapkan x, ambil sembarang y<sub>1</sub> ≠ y<sub>2</sub> dalam lingkungan, lalu hitung rasio |f(x,y<sub>1</sub>) − f(x,y<sub>2</sub>)|/|y<sub>1</sub> − y<sub>2</sub>|. Jika rasio tersebut memiliki batas atas berhingga yang sama untuk semua pilihan x,y<sub>1</sub>,y<sub>2</sub> dalam lingkungan, batas atas itu dapat dipakai sebagai L.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(x,y) = 3y + x, ambil sebarang x dan y<sub>1</sub>, y<sub>2</sub>. Maka |f(x,y<sub>1</sub>) − f(x,y<sub>2</sub>)| = |3y<sub>1</sub> − 3y<sub>2</sub>| = 3|y<sub>1</sub> − y<sub>2</sub>|. Jadi f memenuhi kondisi Lipschitz terhadap y dengan L = 3 pada setiap daerah, bahkan pada seluruh bidang.</p>
  <h4>Batas Cakupan</h4><p>Definisi ini sendiri bukan prosedur untuk menemukan solusi.</p>
  <h4>Keterkaitan</h4><p>Kondisi ini menjadi dasar uji turunan pada Subbab B dan perbandingan dengan kekontinuan biasa pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan kesalahan di bagian ini ialah membiarkan konstanta L bergantung pada y<sub>1</sub> atau y<sub>2</sub>, padahal satu L harus mengendalikan semua pasangan dalam daerah yang diuji.</p>
  </details>
  <details>
  <summary><h3>B. Uji cukup diferensial: |∂f/∂y| ≤ L pada daerah konveks tertutup R</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa turunan parsial terhadap y yang terbatas memberi kondisi Lipschitz melalui teorema nilai rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan batas turunan parsial untuk memperoleh konstanta Lipschitz tanpa harus menghitung rasio definisi untuk setiap pasangan nilai y secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Jika turunan parsial ∂f/∂y ada di interior daerah dan terbatas secara seragam oleh L, variasi f terhadap y dapat dikendalikan oleh variasi y. Konveksitas memastikan bahwa ruas garis antara dua titik yang dibandingkan tetap berada di dalam daerah tempat batas turunan berlaku (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan R adalah daerah konveks tertutup pada bidang (x,y), f kontinu pada R, serta ∂f/∂y ada pada interior R dan memenuhi |∂f(x,y)/∂y| ≤ L di sana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan x tetap, gunakan teorema nilai rata-rata pada fungsi satu peubah g(y) = f(x,y). Jika y<sub>1</sub> ≠ y<sub>2</sub>, terdapat ξ di antara keduanya sehingga f(x,y<sub>1</sub>) − f(x,y<sub>2</sub>) = (∂f/∂y)(x,ξ)(y<sub>1</sub> − y<sub>2</sub>). Mengambil nilai mutlak dan memakai batas |∂f/∂y| ≤ L menghasilkan pertidaksamaan Lipschitz.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil f(x,y) = sin y pada R = [−1,1] × [−2,2], yang konveks dan tertutup. Turunannya ialah ∂f/∂y = cos y, sehingga |∂f/∂y| ≤ 1 di R. Teorema nilai rata-rata memberi |sin y<sub>1</sub> − sin y<sub>2</sub>| ≤ |y<sub>1</sub> − y<sub>2</sub>| untuk setiap x dalam interval dan y<sub>1</sub>,y<sub>2</sub> dalam [−2,2]; L = 1 sah.</p>
  <h4>Batas Cakupan</h4><p>Uji ini merupakan syarat cukup, bukan syarat perlu.</p>
  <h4>Keterkaitan</h4><p>Uji ini menerjemahkan syarat abstrak pada Subbab A menjadi perhitungan turunan yang sering lebih mudah.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa turunan yang ada otomatis terbatas; turunan dapat membesar tanpa batas mendekati batas daerah.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Lipschitz lokal, Lipschitz global, dan kekontinuan biasa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan cakupan daerah dan kekuatan tiga sifat yang kerap tertukar dalam penerapan teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apa yang dijamin oleh Lipschitz lokal atau global, serta menghindari anggapan keliru bahwa setiap fungsi kontinu otomatis memenuhi syarat keunikan.</p>
  <h4>Poin bahasan</h4><p>Lipschitz lokal terhadap y berarti pertidaksamaan berlaku dengan suatu konstanta pada lingkungan kecil yang sesuai; konstanta itu dapat berubah dari satu lingkungan ke lingkungan lain (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk x tetap, Lipschitz global pada suatu rentang J dalam y berarti ada L ≥ 0 sehingga |f(x,y<sub>1</sub>) − f(x,y<sub>2</sub>)| ≤ L|y<sub>1</sub> − y<sub>2</sub>| untuk semua y<sub>1</sub>,y<sub>2</sub> ∈ J, dengan L yang seragam terhadap x bila x turut bervariasi dalam daerah yang ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membedakan ketiganya, tentukan terlebih dahulu rentang y dan cakupan x yang dimaksud. Kemudian cari apakah satu L berlaku untuk semua pasangan dalam rentang tersebut (global), atau hanya ada L pada setiap lingkungan titik (lokal). Terakhir, periksa apakah yang diketahui hanya kekontinuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi f(y) = y<sup>2</sup> kontinu pada seluruh garis dan Lipschitz lokal di setiap titik. Pada rentang [−M,M], teorema nilai rata-rata memberi |y<sub>1</sub><sup>2</sup> − y<sub>2</sub><sup>2</sup>| = |y<sub>1</sub> + y<sub>2</sub>||y<sub>1</sub> − y<sub>2</sub>| ≤ 2M|y<sub>1</sub> − y<sub>2</sub>|, sehingga L = 2M sah di sana.</p>
  <h4>Batas Cakupan</h4><p>Istilah lokal dan global selalu bergantung pada domain yang dinyatakan. Fungsi dapat Lipschitz pada setiap selang terbatas tetapi tidak Lipschitz global pada seluruh garis.</p>
  <h4>Keterkaitan</h4><p>Perbedaan ini menjelaskan mengapa syarat lokal cukup untuk kesimpulan keunikan pada lingkungan data awal, sedangkan syarat global lebih kuat dan dapat berguna dalam argumen pada rentang yang luas.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan “kontinu di setiap titik” dengan “Lipschitz lokal di setiap titik”; keduanya berbeda kekuatan.</p>
  </details>
  <details>
  <summary><h3>D. Contoh klasik fungsi kontinu tetapi tak Lipschitz: f(y) = y<sup>1/3</sup> di y = 0</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan kegagalan Lipschitz lokal di nol dan mengaitkannya dengan kemungkinan tidak uniknya solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dengan perhitungan langsung bahwa kekontinuan di titik tidak cukup untuk memenuhi kondisi Lipschitz, serta memperlihatkan relevansi perbedaan tersebut bagi masalah nilai awal.</p>
  <h4>Poin bahasan</h4><p>Fungsi akar pangkat tiga f(y) = y<sup>1/3</sup> terdefinisi dan kontinu untuk y real, termasuk di y = 0. Akan tetapi, perubahan f di dekat nol tidak sebanding dengan perubahan y melalui satu konstanta berhingga (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk y ≠ 0, |f(y) − f(0)|/|y − 0| = |y|<sup>1/3</sup>/|y| = 1/|y|<sup>2/3</sup>. Nilai rasio ini menuju ∞ saat y → 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan kegagalan, andaikan ada lingkungan nol dan L berhingga yang memenuhi |f(y) − f(0)| ≤ L|y|. Untuk y ≠ 0 dalam lingkungan itu, pembagian dengan |y| menghasilkan 1/|y|<sup>2/3</sup> ≤ L. Pilih y cukup dekat ke nol sehingga |y|<sup>2/3</sup> &lt; 1/L (untuk L &gt; 0); akibatnya 1/|y|<sup>2/3</sup> &gt; L, suatu kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pertimbangkan masalah nilai awal y′ = y<sup>1/3</sup>, y(0) = 0. Solusi y(t) = 0 berlaku. Untuk setiap c ≥ 0, fungsi y(t) = 0 saat t ≤ c dan y(t) = [2(t − c)/3]<sup>3/2</sup> saat t ≥ c juga merupakan solusi pada interval yang memuat t = 0. Fungsi itu kontinu di t = c; turunan di kedua sisi bernilai 0 pada c.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini membahas satu fungsi dan satu titik; ia tidak menyatakan bahwa setiap fungsi kontinu tetapi tak Lipschitz selalu menghasilkan masalah nilai awal yang tidak unik.</p>
  <h4>Keterkaitan</h4><p>Contoh ini melengkapi perbedaan pada Subbab C: kekontinuan mendukung teorema keberadaan Peano dalam keadaan yang sesuai, sedangkan keunikan memerlukan hipotesis tambahan seperti Lipschitz lokal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa fungsi tidak kontinu hanya karena turunannya tak terbatas di nol; fungsi ini justru kontinu di sana.</p>
  </details>
  <details>
  <summary><h3>E. Kaitan pertumbuhan linear dengan kondisi Lipschitz global</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan batas pertumbuhan linear fungsi dari batas perubahan linear yang diwajibkan oleh Lipschitz global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran pertumbuhan linear dalam analisis solusi dan menghindari kekeliruan menganggapnya setara dengan kondisi Lipschitz global.</p>
  <h4>Poin bahasan</h4><p>Untuk medan f(x,y), batas pertumbuhan linear terhadap y biasanya berbentuk |f(x,y)| ≤ A + B|y|, dengan A,B ≥ 0 yang seragam pada rentang x yang ditinjau. Syarat ini membatasi besar nilai f, tetapi tidak secara langsung membatasi selisih f(x,y<sub>1</sub>) − f(x,y<sub>2</sub>) (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas pertumbuhan linear ialah |f(x,y)| ≤ A + B|y| untuk semua (x,y) dalam domain yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji pertumbuhan linear, cari batas seragam bagi |f(x,y)|/(1 + |y|), atau buktikan langsung pertidaksamaan dengan A dan B tertentu. Untuk menguji Lipschitz global, periksa rasio |f(x,y<sub>1</sub>) − f(x,y<sub>2</sub>)|/|y<sub>1</sub> − y<sub>2</sub>| untuk semua pasangan berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi f(y) = sin(y<sup>2</sup>) memenuhi |f(y)| ≤ 1, sehingga memenuhi batas pertumbuhan linear dengan A = 1 dan B = 0. Namun, fungsi ini tidak Lipschitz global: turunannya 2y cos(y<sup>2</sup>) tidak terbatas.</p>
  <h4>Batas Cakupan</h4><p>Pertumbuhan linear bukan syarat Lipschitz dan bukan pengganti hipotesis keunikan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi pembahasan selang solusi: Lipschitz global merupakan batas perubahan yang kuat dan dapat mendukung keunikan secara seragam, sedangkan pertumbuhan linear mengendalikan besar laju perubahan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan fungsi yang nilainya tumbuh paling cepat secara linear dengan fungsi yang perubahan nilainya selalu dibatasi secara linear terhadap perubahan input.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Teorema Picard-Lindelof</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas syarat keberadaan dan keunikan lokal, bukti keunikan, jaminan global untuk persamaan linear, serta cara menghitung lebar selang jaminan. Pembahasan dibatasi pada teorema dan penerapannya; metode solusi eksak, garis fase, dan analisis persamaan autonom tidak menjadi fokus.</p>
  <details>
  <summary><h3>A. Pernyataan lengkap hipotesis dan kesimpulan lokal Teorema Picard–Lindelöf</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan teorema lokal untuk masalah nilai awal dan menjelaskan arti setiap hipotesisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kondisi yang menjamin bahwa masalah nilai awal memiliki tepat satu solusi pada suatu selang di sekitar titik awal.</p>
  <h4>Poin bahasan</h4><p>Pertimbangkan masalah nilai awal y′ = f(x,y), y(x<sub>0</sub>) = y<sub>0</sub>. Ambil a,b&gt;0 dan persegi panjang R = {(x,y): |x−x<sub>0</sub>|≤a, |y−y<sub>0</sub>|≤b} (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal disingkat MNA. Syarat Lipschitz di sini berlaku seragam terhadap x pada persegi panjang R; konstanta L boleh nol. Karena f kontinu pada R yang kompak, M = max<sub>R</sub>|f(x,y)| berhingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menerapkan teorema, tentukan (x<sub>0</sub>,y<sub>0</sub>), pilih R yang memuat titik awal, lalu verifikasi kekontinuan f serta ketaksamaan Lipschitz dalam y. Hitung atau batasi M pada R. Pilih h positif dengan h≤a dan hM≤b; syarat kedua otomatis terpenuhi jika M=0. Pada |x−x<sub>0</sub>|≤h, solusi yang dibangun tetap berada dalam R karena |y(x)−y<sub>0</sub>|≤M|x−x<sub>0</sub>|≤b.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′=x+y, y(0)=1, ambil R dengan |x|≤1 dan |y−1|≤1. Di R berlaku |f(x,y)|=|x+y|≤3, sehingga M=3. Selain itu, |f(x,y<sub>1</sub>)−f(x,y<sub>2</sub>)|=|y<sub>1</sub>−y<sub>2</sub>|, jadi L=1. Teorema menjamin solusi unik setidaknya pada |x|≤1/3. Latihan terarah: untuk y′=x−2y, y(0)=0, gunakan R: |x|≤1, |y|≤1; tentukan batas M, konstanta Lipschitz L, dan pilihan h dari rumus teorema.</p>
  <h4>Batas Cakupan</h4><p>Teorema ini tidak dengan sendirinya memberikan rumus eksplisit solusi, selang maksimal, atau perilaku solusi setelah meninggalkan R.</p>
  <h4>Keterkaitan</h4><p>Hipotesis dan selang lokal pada subbab ini menjadi dasar bukti keunikan pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang sering luput ialah menganggap kekontinuan f saja menjamin keunikan, memakai konstanta Lipschitz yang hanya berlaku di satu titik, atau menyimpulkan solusi global dari teorema lokal.</p>
  </details>
  <details>
  <summary><h3>B. Bukti keunikan solusi menggunakan ketaksamaan Grönwall</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa dua solusi dengan data awal yang sama tidak dapat berbeda selama keduanya berada di wilayah Lipschitz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan keunikan dari syarat Lipschitz dengan mengubah persamaan diferensial menjadi persamaan integral, lalu menerapkan ketaksamaan Grönwall.</p>
  <h4>Poin bahasan</h4><p>Misalkan y<sub>1</sub> dan y<sub>2</sub> menyelesaikan y′=f(x,y) pada selang bersama I dan memenuhi y<sub>1</sub>(x<sub>0</sub>)=y<sub>2</sub>(x<sub>0</sub>)=y<sub>0</sub>. Anggap keduanya berada di wilayah tempat |f(x,u)−f(x,v)|≤L|u−v|. Integrasi dari x<sub>0</sub> ke x menghasilkan selisih solusi sebagai integral selisih ruas kanan (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisikan d(x)=|y<sub>1</sub>(x)−y<sub>2</sub>(x)|. Ketaksamaan integral Grönwall menyatakan bahwa jika u(x) kontinu, tak negatif, dan memenuhi u(x)≤C+L∫<sub>x<sub>0</sub></sub><sup>x</sup>u(s)ds untuk x≥x<sub>0</sub>, dengan C,L≥0, maka u(x)≤Ce<sup>L(x−x<sub>0</sub>)</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari bentuk integral solusi diperoleh y<sub>i</sub>(x)=y<sub>0</sub>+∫<sub>x<sub>0</sub></sub><sup>x</sup>f(s,y<sub>i</sub>(s))ds untuk i=1,2. Mengurangkan kedua identitas dan memakai Lipschitz memberi d(x)≤L∫<sub>x<sub>0</sub></sub><sup>x</sup>d(s)ds untuk x≥x<sub>0</sub>. Terapkan Grönwall dengan C=0, sehingga d(x)≤0·e<sup>L(x−x<sub>0</sub>)</sup>=0. Karena d(x)≥0, diperoleh d(x)=0.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan pada suatu selang dua solusi memenuhi persamaan yang ruas kanannya Lipschitz dengan L=2 dan selisih awalnya nol. Ketaksamaan Grönwall memberi d(x)≤0·e<sup>2|x−x<sub>0</sub>|=0, sehingga tidak ada pemisahan solusi. Jika selisih awalnya hanya diketahui d(x<sub>0</sub>)≤0,05, versi Grönwall memberi d(x)≤0,05e<sup>2|x−x<sub>0</sub></sup> pada arah yang sesuai.</p>
  <h4>Batas Cakupan</h4><p>Bukti ini mengasumsikan kedua solusi telah ada pada selang bersama dan tetap berada di daerah tempat kondisi Lipschitz berlaku.</p>
  <h4>Keterkaitan</h4><p>Argumen Grönwall merupakan pembenaran langsung atas bagian keunikan dalam Teorema Picard–Lindelöf.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang nilai mutlak sebelum mengendalikan tanda integral, dan jangan menggunakan ketaksamaan Grönwall dengan syarat yang tidak dipenuhi oleh fungsi d.</p>
  </details>
  <details>
  <summary><h3>C. Versi linear global: jaminan solusi unik di seluruh selang kekontinuan koefisien</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan teorema keberadaan dan keunikan pada persamaan linear orde satu untuk memperoleh solusi unik di seluruh selang koefisien kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa persamaan linear y′+p(x)y=g(x) mempunyai satu solusi untuk setiap data awal selama p dan g kontinu pada selang yang memuat titik awal.</p>
  <h4>Poin bahasan</h4><p>Tulis persamaan sebagai y′=f(x,y)=g(x)−p(x)y. Pada setiap persegi panjang terbatas di dalam selang kekontinuan p dan g, fungsi f kontinu. Untuk dua nilai y<sub>1</sub>,y<sub>2</sub>, berlaku |f(x,y<sub>1</sub>)−f(x,y<sub>2</sub>)|=|p(x)||y<sub>1</sub>−y<sub>2</sub>|. Karena p terbatas pada subselang kompak, f Lipschitz lokal terhadap y (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan I adalah selang terbuka yang memuat x<sub>0</sub>, dan p,g kontinu pada I. Faktor integrasi didefinisikan μ(x)=e<sup>∫<sub>x<sub>0</sub></sub><sup>x</sup>p(s)ds</sup>, yang selalu positif dan terdiferensialkan pada I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persamaan dengan μ. Karena μ′=pμ, diperoleh (μy)′=μg. Integrasi dari x<sub>0</sub> ke x menghasilkan μ(x)y(x)−μ(x<sub>0</sub>)y<sub>0</sub>=∫<sub>x<sub>0</sub></sub><sup>x</sup>μ(s)g(s)ds. Dengan μ(x<sub>0</sub>)=1, solusi diberikan oleh y(x)=μ(x)<sup>−1</sup>[y<sub>0</sub>+∫<sub>x<sub>0</sub></sub><sup>x</sup>μ(s)g(s)ds].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′+2y=e<sup>x</sup>, y(0)=1 pada I=ℝ, μ(x)=e<sup>2x</sup>. Maka y(x)=e<sup>−2x</sup>[1+∫<sub>0</sub><sup>x</sup>e<sup>3s</sup>ds]=e<sup>−2x</sup>[1+(e<sup>3x</sup>−1)/3]=(e<sup>x</sup>+2e<sup>−2x</sup>)/3. Rumus terdefinisi untuk semua x∈ℝ, sehingga solusi unik global pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Jaminan global ini khusus untuk persamaan linear dengan koefisien kontinu pada selang yang ditinjau.</p>
  <h4>Keterkaitan</h4><p>Persamaan linear memenuhi hipotesis Lipschitz lokal karena ketergantungan pada y bersifat linear.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan “global pada I” dengan “global pada seluruh garis bilangan” jika koefisien hanya kontinu pada I.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan lebar selang jaminan h secara eksplisit dari a, b, M, dan L</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan pilihan kuantitatif untuk lebar selang lokal berdasarkan ukuran persegi panjang dan batas fungsi serta konstanta Lipschitz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah jaminan lokal yang bersifat kualitatif menjadi batas h yang dapat dihitung. Lebar selang harus cukup kecil agar lintasan Picard tetap berada di persegi panjang dan pemetaan integral bersifat kontraksi (Boyce et al., 2017).</p>
  <h4>Poin bahasan</h4><p>Gunakan R: |x−x<sub>0</sub>|≤a, |y−y<sub>0</sub>|≤b, dengan |f|≤M dan konstanta Lipschitz L. Syarat h≤a menjaga x tetap di R, sedangkan hM≤b menjaga perubahan y tidak melebihi tinggi persegi panjang. Untuk pembuktian kontraksi melalui norma maksimum, cukup pula hL&lt;1. Pilihan konservatif dengan 1/(2L) menghindari kasus batas kesamaan (Simmons, 2017) (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan Picard ialah (Tφ)(x)=y<sub>0</sub>+∫<sub>x<sub>0</sub></sub><sup>x</sup>f(s,φ(s))ds pada selang [x<sub>0</sub>−h,x<sub>0</sub>+h]. Pertimbangkan himpunan fungsi kontinu yang memenuhi |φ(x)−y<sub>0</sub>|≤b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk M&gt;0 dan L&gt;0, pilihan eksplisit yang aman adalah h=min(a,b/M,1/(2L)). Jika M=0, abaikan b/M; jika L=0, abaikan 1/(2L). Dengan demikian h&gt;0, h≤a, hM≤b, dan hL≤1/2 bila L&gt;0. Pemetaan T mempertahankan himpunan fungsi yang dibatasi oleh b dan merupakan kontraksi dengan faktor paling besar 1/2. Titik tetapnya memenuhi persamaan integral, sehingga merupakan solusi MNA.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan a=2, b=1, M=4, dan L=3. Maka b/M=1/4 dan 1/(2L)=1/6; jadi h=min(2,1/4,1/6)=1/6. Pada |x−x<sub>0</sub>|≤1/6, perubahan solusi dibatasi M h=2/3≤1, dan faktor kontraksi paling besar hL=1/2. Latihan terarah: jika a=1, b=2, M=2, L=1, hitung h dengan pilihan aman di atas serta verifikasi dua kendala utamanya.</p>
  <h4>Batas Cakupan</h4><p>Nilai h bergantung pada persegi panjang dan batas M,L yang dipakai; pilihan daerah lain atau estimasi lebih tajam dapat menghasilkan selang lebih besar.</p>
  <h4>Keterkaitan</h4><p>Perhitungan ini melengkapi hipotesis lokal pada Subbab A dan memperlihatkan bagaimana bukti titik tetap menghasilkan keberadaan sekaligus keunikan.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai h=b/M saat M=0 tanpa menangani pembagian dengan nol; dalam keadaan itu batas perubahan y adalah nol.</p>
  </details>
  <details>
  <summary><h3>E. Contoh penerapan teorema untuk menolak perpotongan dua kurva solusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan keunikan untuk menunjukkan bahwa dua solusi dari persamaan yang sama tidak dapat berpotongan tanpa menjadi solusi yang sama pada selang bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Teorema Picard–Lindelöf pada titik perpotongan yang diduga terjadi.</p>
  <h4>Poin bahasan</h4><p>Andaikan y<sub>1</sub> dan y<sub>2</sub> adalah solusi dari y′=f(x,y) pada selang bersama, dan grafiknya berpotongan di (x<sub>*</sub>,y<sub>*</sub>). Keduanya memenuhi MNA dengan data y(x<sub>*</sub>)=y<sub>*</sub> (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>Perpotongan kurva berarti terdapat x<sub>*</sub> pada domain bersama sehingga y<sub>1</sub>(x<sub>*</sub>)=y<sub>2</sub>(x<sub>*</sub>). “Berimpit” berarti nilai kedua fungsi sama untuk setiap x pada selang atau komponen yang sedang dibahas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji klaim perpotongan, substitusikan titik itu sebagai data awal bagi kedua solusi. Periksa terlebih dahulu bahwa f memenuhi kekontinuan dan Lipschitz lokal di sekitar (x<sub>*</sub>,y<sub>*</sub>). Jika syarat berlaku, keunikan memberi y<sub>1</sub>(x)=y<sub>2</sub>(x) di sekitar x<sub>*</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′=y, fungsi y<sub>1</sub>(x)=e<sup>x</sup> dan y<sub>2</sub>(x)=3e<sup>x</sup> adalah solusi pada ℝ, tetapi tidak berpotongan: persamaan e<sup>x</sup>=3e<sup>x</sup> mengharuskan 1=3 karena e<sup>x</sup>&gt;0. Secara teoretis, f(x,y)=y kontinu dan Lipschitz global dalam y dengan L=1.</p>
  <h4>Batas Cakupan</h4><p>Larangan perpotongan bergantung pada keunikan lokal di titik perpotongan.</p>
  <h4>Keterkaitan</h4><p>Kesimpulan ini merupakan penerapan langsung bukti keunikan pada Subbab B dan hipotesis lokal pada Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa dua kurva yang berbeda tidak mungkin berpotongan tanpa memeriksa keunikan di titik perpotongan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Keberadaan tanpa keunikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana kekontinuan medan laju dapat menjamin adanya solusi lokal tanpa menjamin bahwa solusi itu tunggal. Fokusnya adalah teorema Peano, contoh ketidakunikan, dan konsekuensinya bagi penafsiran model; metode solusi eksak khusus serta analisis garis fase tidak dibahas.</p>

  <details>
  <summary><h3>A. Pernyataan Teorema Peano: kekontinuan f cukup untuk keberadaan lokal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan syarat yang menjamin setidaknya satu solusi lokal bagi masalah nilai awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan antara jaminan keberadaan dan jaminan keunikan untuk persamaan diferensial skalar orde satu.</p>
  <h4>Poin bahasan</h4><p>Pertimbangkan masalah nilai awal y′ = f(t,y), y(t<sub>0</sub>) = y<sub>0</sub>.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkungan persegi panjang tertutup dapat ditulis R = {(t,y): |t − t<sub>0</sub>| ≤ a, |y − y<sub>0</sub>| ≤ b}, dengan a,b lebih dari 0. Kekontinuan f pada R menjamin f terbatas di sana; tuliskan |f(t,y)| ≤ M.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema Peano memberikan kesimpulan keberadaan jika f kontinu pada lingkungan data awal. Batas laju M membantu memilih rentang waktu agar perubahan y tidak keluar dari R; secara intuitif, pilih δ sehingga Mδ ≤ b, dan δ ≤ a. Syarat ini menjelaskan kendali lokal, bukan prosedur untuk menghasilkan satu-satunya solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = 1 + t<sup>2</sup> + y<sup>2</sup>, y(0) = 0, ruas kanan kontinu pada setiap persegi panjang terbatas di sekitar (0,0). Karena itu Teorema Peano menjamin setidaknya satu solusi pada suatu selang di sekitar 0. Pernyataan ini sendiri tidak menghitung solusi dan tidak membuktikan keunikannya.</p>
  <h4>Batas Cakupan</h4><p>Teorema ini menjamin keberadaan lokal, bukan keberadaan global, keunikan, bentuk eksplisit, maupun kestabilan solusi.</p>
  <h4>Keterkaitan</h4><p>Contoh pada subbab berikut menunjukkan mengapa kesimpulan Peano tidak boleh diperluas menjadi keunikan. Perbandingan dengan kondisi Lipschitz membantu memisahkan asumsi yang cukup untuk keberadaan dari asumsi yang lazim menjamin keunikan lokal (Trench, 2013).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan yang kerap muncul ialah menyebut solusi “unik” hanya karena ruas kanan kontinu, atau menganggap keberadaan lokal berarti solusi berlaku untuk semua t.</p>
  </details>

  <details>
  <summary><h3>B. Analisis contoh klasik y′ = 3y<sup>2/3</sup>, y(0) = 0 dengan takhingga banyak solusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa satu data awal dapat menghasilkan takhingga banyak solusi meskipun ruas kanan kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan satu masalah nilai awal untuk melihat secara langsung bahwa keberadaan solusi tidak sama dengan keunikan. Analisis dilakukan dengan memeriksa fungsi calon solusi ke persamaan dan kondisi awal.</p>
  <h4>Poin bahasan</h4><p>Untuk y real, tetapkan y<sup>2/3</sup> = (∛y)<sup>2</sup> = |y|<sup>2/3</sup>. Maka f(y) = 3|y|<sup>2/3</sup> kontinu di seluruh garis real, termasuk y = 0. Namun, perubahan f dekat nol tidak dibatasi secara linear oleh perubahan y: untuk y ≠ 0, |f(y) − f(0)|/|y| = 3|y|<sup>−1/3</sup>, yang membesar tanpa batas saat y mendekati nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah yang dikaji adalah y′ = 3|y|<sup>2/3</sup>, y(0) = 0. Keluarga solusi yang akan diperiksa mencakup fungsi nol dan fungsi kubik y(t) = (t − c)<sup>3</sup>, dengan c konstanta real. Nilai c menentukan waktu ketika cabang kubik bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y(t) = (t − c)<sup>3</sup>, turunan y′(t) = 3(t − c)<sup>2</sup>. Di sisi lain, 3|y(t)|<sup>2/3</sup> = 3|(t − c)<sup>3</sup>|<sup>2/3</sup> = 3(t − c)<sup>2</sup>. Jadi fungsi tersebut memenuhi persamaan. Agar memenuhi data awal, perlu y(0) = (−c)<sup>3</sup> = 0, sehingga cabang kubik tanpa penundaan yang memenuhi data itu adalah y(t) = t<sup>3</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Selain y(t) = 0 dan y(t) = t<sup>3</sup>, untuk setiap c ≥ 0 definisikan y<sub>c</sub>(t) = 0 jika t ≤ c, dan y<sub>c</sub>(t) = (t − c)<sup>3</sup> jika t ≥ c. Pada t = c, kedua rumus memberi nilai nol dan turunan dari kedua sisi sama dengan nol; karena itu y<sub>c</sub> terdiferensialkan di sana.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini membuktikan ketidakunikan untuk data awal tertentu; contoh tersebut tidak menyatakan bahwa setiap data awal atau setiap persamaan kontinu memiliki banyak solusi.</p>
  <h4>Keterkaitan</h4><p>Konstruksi dengan waktu tunggu pada subbab C memperluas contoh ini: solusi tidak hanya dapat memilih antara diam dan bergerak sejak awal, tetapi dapat mulai bergerak setelah berbagai waktu. Perhitungan rasio di atas menghubungkan ketidakunikan dengan kegagalan Lipschitz (Boyce et al., 2017).</p>
  <h4>Kesalahan umum</h4><p>Jangan menafsirkan y<sup>2/3</sup> sebagai bilangan kompleks ketika y negatif; untuk solusi real, definisi yang digunakan adalah (∛y)<sup>2</sup> = |y|<sup>2/3</sup>.</p>
  </details>

  <details>
  <summary><h3>C. Solusi nol, solusi pangkat tiga, dan konstruksi solusi cabang di t = c</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merinci pencocokan cabang solusi pada waktu tunggu dan menjelaskan mengapa pencocokan tersebut sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa ketidakunikan pada contoh klasik berasal dari kebebasan memilih kapan solusi meninggalkan keadaan y = 0.</p>
  <h4>Poin bahasan</h4><p>Solusi nol y(t) = 0 berlaku pada seluruh selang karena y′ = 0 dan 3|y|<sup>2/3</sup> = 0. Solusi pangkat tiga y(t) = t<sup>3</sup> juga memenuhi persamaan dan data awal. Di antara keduanya terdapat keluarga yang menahan solusi tetap nol hingga waktu c ≥ 0, lalu mengikuti cabang kubik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk c ≥ 0, definisikan y<sub>c</sub>(t) = 0 untuk t ≤ c dan y<sub>c</sub>(t) = (t − c)<sup>3</sup> untuk t ≥ c. Nilai di t = c tidak ambigu karena kedua cabang sama-sama bernilai nol. Cabang kiri dan kanan berarti rumus yang digunakan sebelum dan sesudah titik sambung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sambungan dilakukan dalam tiga langkah. Pertama, nilai fungsi cocok: y<sub>c</sub>(c−) = y<sub>c</sub>(c+) = 0. Kedua, turunan kiri adalah 0, sedangkan turunan kanan adalah 3(t − c)<sup>2</sup> yang menuju 0 saat t → c; jadi turunan ada dan bernilai 0. Ketiga, ruas kanan di titik sambung adalah 3|0|<sup>2/3</sup> = 0, sama dengan turunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil c = 2. Pada −1 ≤ t ≤ 2, solusi y<sub>2</sub> bernilai 0; pada 2 ≤ t ≤ 4, nilainya (t − 2)<sup>3</sup>. Di t = 2, turunan dari kiri dan kanan sama dengan 0, dan persamaan memberi y′ = 0. Karena 0 berada pada cabang nol, kondisi awal y(0) = 0 terpenuhi. Mengambil c = 1 atau c = 3 memberi fungsi berbeda yang juga memenuhi kondisi awal.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi ini memberi keluarga solusi yang cukup untuk menunjukkan ketidakunikan; tidak diperlukan klaim bahwa keluarga tersebut mencakup semua kemungkinan solusi.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan titik sambung mengajarkan bahwa fungsi sepotong-sepotong hanya menjadi solusi jika kontinuitas dan persamaan diferensial juga cocok di sambungan. Contoh akar pada subbab D menggunakan mekanisme waktu tunggu yang serupa, tetapi dengan bentuk cabang yang berbeda (Simmons, 2017).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan penting ialah menganggap bahwa karena setiap cabang memenuhi persamaan pada sisi masing-masing, fungsi gabungannya otomatis menjadi solusi.</p>
  </details>

  <details>
  <summary><h3>D. Contoh y′ = 2√|y|, y(0) = 0 dan gagalnya kondisi Lipschitz</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan kembali ketidakunikan melalui fungsi akar dan memeriksa secara eksplisit kegagalan Lipschitz terhadap variabel y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji peran regularitas ruas kanan dengan membedakan kekontinuan dari Lipschitz lokal. Contoh ini memperlihatkan bahwa fungsi yang kontinu di sekitar data awal masih dapat menghasilkan lebih dari satu solusi.</p>
  <h4>Poin bahasan</h4><p>Ruas kanan f(t,y) = 2√|y| kontinu untuk setiap (t,y), dan tidak bergantung pada t. Akan tetapi, f bukan Lipschitz lokal terhadap y di sekitar y = 0. Untuk y ≠ 0, rasio |f(y) − f(0)|/|y − 0| = 2/√|y|, yang tidak terbatas ketika y mendekati nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan awal adalah y′ = 2√|y|, y(0) = 0, dengan akar kuadrat bernilai nonnegatif. Fungsi nol adalah salah satu solusi. Cabang kuadrat yang akan digunakan setelah waktu tunggu c ≥ 0 adalah (t − c)<sup>2</sup>; pada cabang ini t ≥ c sehingga turunannya cocok dengan ruas kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk t ≥ c, jika y(t) = (t − c)<sup>2</sup>, maka y′(t) = 2(t − c), sedangkan 2√|y(t)| = 2√((t − c)<sup>2</sup>) = 2|t − c| = 2(t − c). Definisikan y<sub>c</sub>(t) = 0 untuk t ≤ c dan y<sub>c</sub>(t) = (t − c)<sup>2</sup> untuk t ≥ c. Di t = c, nilai cabang cocok dan turunan dari kedua sisi bernilai 0, sama dengan 2√|y(c)|. Jika c ≥ 0, kondisi awal juga terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk c = 1, solusi tetap nol pada 0 ≤ t ≤ 1, lalu menjadi (t − 1)<sup>2</sup> untuk t ≥ 1. Pada t = 2, y = 1, y′ = 2, dan 2√|y| = 2; pada t = 1, y = y′ = 0. Sebaliknya, solusi y(t) = t<sup>2</sup> untuk t ≥ 0 juga memenuhi persamaan dan data awal, sehingga solusi tidak unik.</p>
  <h4>Batas Cakupan</h4><p>Kegagalan Lipschitz di sini terjadi pada y = 0, tepat pada nilai awal, sehingga kriteria keunikan lokal yang mensyaratkan Lipschitz di lingkungan data awal tidak tersedia.</p>
  <h4>Keterkaitan</h4><p>Teorema Peano berlaku karena f kontinu dan menjamin keberadaan setidaknya satu solusi. Keluarga solusi yang dibangun menunjukkan bahwa kesimpulan tersebut tidak dapat dinaikkan menjadi keunikan tanpa syarat tambahan (Ross, 1984).</p>
  <h4>Kesalahan umum</h4><p>Jangan menyederhanakan √((t − c)<sup>2</sup>) menjadi t − c tanpa memperhatikan tanda.</p>
  </details>

  <details>
  <summary><h3>E. Pelajaran pemodelan: kapan model deterministik kehilangan daya prediksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan ketidakunikan sebagai keterbatasan prediksi dari model yang hanya memberi laju dan kondisi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan apa yang dapat dan tidak dapat disimpulkan ketika suatu model persamaan diferensial memiliki beberapa solusi untuk data awal yang sama.</p>
  <h4>Poin bahasan</h4><p>Model deterministik biasanya menetapkan aturan perubahan melalui y′ = f(t,y) dan menetapkan keadaan awal y(t<sub>0</sub>) = y<sub>0</sub>. Jika masalah nilai awal tidak unik, kedua informasi itu belum memilih satu lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Keberadaan berarti setidaknya satu lintasan memenuhi hukum dan kondisi awal. Keunikan berarti setiap dua lintasan yang memenuhi keduanya berimpit pada selang yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menilai klaim prediksi, periksa berurutan: apakah ruas kanan kontinu di sekitar data; apakah solusi lokal dijamin ada; apakah asumsi keunikan, seperti Lipschitz lokal terhadap y, dipenuhi; dan apakah solusi dapat diteruskan selama rentang waktu yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada y′ = 3|y|<sup>2/3</sup>, y(0) = 0, kedua lintasan y(t) = 0 dan y(t) = t<sup>3</sup> memenuhi model dan data awal. Untuk t &gt; 0, nilai yang diprediksi berbeda: lintasan pertama tetap 0, sedangkan lintasan kedua bernilai positif. Maka model tersebut tidak memberikan satu prediksi masa depan.</p>
  <h4>Batas Cakupan</h4><p>Ketidakunikan matematis tidak dengan sendirinya menentukan apakah model fisik atau sosial keliru; ketidakunikan dapat menandakan perlunya kondisi tambahan, pembatasan domain, atau pemilihan model yang lebih lengkap.</p>
  <h4>Keterkaitan</h4><p>Teorema Peano memberi dasar keberadaan, sementara contoh dengan Lipschitz yang gagal menunjukkan batas kesimpulan prediktif. Untuk membangun model yang menghasilkan prediksi tunggal, perumusan hukum dan kondisi awal perlu disertai asumsi yang mendukung keunikan pada wilayah yang relevan (Trench, 2013).</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan sifat deterministik bentuk persamaan dengan keunikan solusi: persamaan yang ditulis tanpa unsur acak tetap dapat memiliki banyak lintasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Selang Maksimal Solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan arti perpanjangan solusi, cara mengenali batas selang maksimal, serta hubungan antara domain persamaan dan perilaku solusi. Pembahasan mencakup contoh solusi yang meledak dalam waktu hingga dan alasan pertumbuhan sublinear dapat mendukung keberadaan global.</p>
  <details>
  <summary><h3>A. Definisi perpanjangan solusi dan selang keberadaan maksimal (α, β)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan bahasa dan kriteria untuk membedakan solusi lokal dari solusi yang maksimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa keberadaan lokal tidak dengan sendirinya menentukan berapa lama solusi dapat diteruskan, dan merumuskan makna selang maksimal (α, β) bagi masalah nilai awal y′ = f(t,y), y(t₀) = y₀.</p>
  <h4>Poin bahasan</h4><p>Misalkan Ω ⊂ ℝ × ℝⁿ adalah himpunan terbuka yang memuat (t₀,y₀), dan f: Ω → ℝⁿ kontinu serta memenuhi syarat lokal yang menjamin keunikan, misalnya Lipschitz lokal terhadap y. Teorema Picard–Lindelöf memberikan solusi pada suatu selang terbuka yang memuat t₀ (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi φ pada selang I ⊂ ℝ adalah fungsi terdiferensialkan yang memenuhi (t,φ(t)) ∈ Ω dan φ′(t)=f(t,φ(t)) untuk setiap t ∈ I. Solusi ψ pada J memperpanjang φ jika I ⊂ J dan ψ(t)=φ(t) untuk seluruh t ∈ I. Solusi maksimal tidak memiliki perpanjangan sejati semacam itu di dalam Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menyusun solusi maksimal secara konseptual, mulailah dengan solusi lokal yang dijamin di sekitar t₀. Perpanjang solusi itu selama grafiknya tetap berada di Ω dan persamaan masih dapat diselesaikan secara lokal di setiap titik yang dicapai. Gabungkan semua perpanjangan yang cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′=0, y(0)=3, fungsi φ(t)=3 memenuhi persamaan pada seluruh ℝ. Karena domain persamaan ℝ² dan φ terdefinisi untuk setiap t, selang maksimalnya adalah (−∞,∞). Sebagai latihan terarah, tentukan selang maksimal untuk y′=1, y(2)=−1 pada domain ℝ²; verifikasi bahwa fungsi yang diusulkan memenuhi nilai awal, lalu jelaskan mengapa tidak ada ujung waktu berhingga.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas definisi dan kerangka perpanjangan, bukan teknik mencari bentuk eksplisit solusi.</p>
  <h4>Keterkaitan</h4><p>Selang maksimal menghubungkan teorema lokal dengan pertanyaan jangka panjang: untuk berapa lama solusi ada?</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan solusi yang maksimal dengan solusi yang terdefinisi pada seluruh ℝ.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip keluar dari kompak (escape from compact sets)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatakan kriteria perpanjangan yang menjelaskan apa yang harus terjadi jika solusi mencapai ujung waktu berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan prinsip keluar dari kompak untuk menyimpulkan bahwa solusi pada selang maksimal tidak dapat terus berada dalam suatu bagian kompak domain jika ujung selangnya berhingga.</p>
  <h4>Poin bahasan</h4><p>Untuk sistem y′=f(t,y), grafik solusi adalah himpunan titik (t,φ(t)) di ruang waktu-keadaan. Andaikan f kontinu dan lokal Lipschitz terhadap y pada domain terbuka Ω (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan kompak K ⊂ Ω berarti tertutup dan terbatas dalam ruang berdimensi hingga, serta seluruh titiknya berada di dalam Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip perpanjangan dapat dipahami melalui kekompakan dan teorema lokal. Jika grafik tetap di K ⊂ Ω dekat β, f terbatas di K, sehingga |φ′(t)| ≤ M untuk suatu M. Maka |φ(t₂)−φ(t₁)| ≤ M|t₂−t₁| untuk waktu yang cukup dekat ke β. Akibatnya φ(t) memiliki limit y<sub>β</sub> ketika t → β<sup>−</sup>. Karena K kompak dan berada di Ω, titik batas (β,y<sub>β</sub>) termasuk Ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Pertimbangkan y′=y pada Ω=ℝ² dengan y(0)=1. Solusi φ(t)=e<sup>t</sup> terdefinisi untuk semua t ∈ ℝ; pada setiap ujung waktu berhingga, grafiknya berada dalam suatu himpunan kompak Ω, sehingga tidak ada hambatan perpanjangan. Sebagai latihan terarah, untuk y′=y², y(0)=1, gunakan solusi φ(t)=1/(1−t) pada t&lt;1.</p>
  <h4>Batas Cakupan</h4><p>Kriteria ini memberikan syarat perlu bagi kegagalan perpanjangan pada ujung berhingga, bukan rumus eksplisit untuk solusi ataupun jaminan bahwa solusi pasti meledak.</p>
  <h4>Keterkaitan</h4><p>Prinsip ini mengubah masalah perpanjangan menjadi pemeriksaan perilaku grafik di dekat ujung selang.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa solusi global hanya karena f kontinu atau karena solusi ada pada setiap selang lokal. Keberadaan lokal tidak mencegah pertumbuhan tak terbatas dalam waktu hingga.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan domain persamaan dengan selang maksimal solusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan waktu ketika persamaan terdefinisi dari waktu ketika solusi tertentu dapat diperpanjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dua sumber batas selang maksimal: keterbatasan domain persamaan dan perilaku solusi itu sendiri.</p>
  <h4>Poin bahasan</h4><p>Domain Ω berada di ruang (t,y), sedangkan selang maksimal (α,β) berada di sumbu waktu. Proyeksi Ω pada sumbu t hanya menunjukkan waktu yang mungkin menjadi bagian domain persamaan untuk suatu keadaan; proyeksi itu tidak menentukan bahwa setiap solusi ada sepanjang proyeksi tersebut (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk masalah nilai awal (t₀,y₀) ∈ Ω, selang maksimal I<sub>max</sub>=(α,β) adalah selang waktu terbesar tempat solusi yang dimulai di titik tersebut dapat diperpanjang sebagai solusi di Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menganalisis ujung berhingga β, lakukan tiga pemeriksaan. Pertama, tentukan apakah waktu β termasuk rentang waktu tempat f terdefinisi. Kedua, periksa apakah grafik tetap berada dalam suatu bagian kompak Ω ketika t → β<sup>−</sup>; jika ya, teorema perpanjangan memberi kelanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil persamaan y′=1/t dengan domain Ω={(t,y):t&gt;0}. Untuk kondisi awal y(1)=0, fungsi φ(t)=ln t memenuhi persamaan pada t&gt;0. Selang maksimalnya adalah (0,∞): di ujung kiri, waktu t=0 merupakan batas Ω, sedangkan di ujung kanan solusi dapat diteruskan untuk semua waktu positif.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini hanya mengilustrasikan pengaruh domain dan tidak membahas teknik umum penyelesaian persamaan.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini melengkapi prinsip keluar dari kompak: jika Ω seluruh ruang, kegagalan perpanjangan pada waktu berhingga mengharuskan grafik tidak tetap kompak; jika Ω terbatas atau memiliki batas, grafik dapat mendekati batas domain.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut proyeksi domain Ω pada sumbu waktu sebagai selang maksimal solusi tanpa pemeriksaan lebih lanjut.</p>
  </details>
  <details>
  <summary><h3>D. Contoh solusi rasional yang berhenti di asimtot tegak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan satu solusi eksplisit untuk menunjukkan blow-up dalam waktu berhingga pada domain persamaan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahwa asimtot tegak pada solusi dapat menandai ujung berhingga selang maksimal, dan menghubungkannya dengan prinsip keluar dari kompak.</p>
  <h4>Poin bahasan</h4><p>Pertimbangkan masalah nilai awal y′=y², y(0)=1 pada Ω=ℝ². Fungsi φ(t)=1/(1−t) memenuhi φ(0)=1. Turunannya adalah φ′(t)=1/(1−t)², sedangkan φ(t)²=1/(1−t)², sehingga persamaan terpenuhi untuk t≠1. Pada komponen selang yang memuat t₀=0, fungsi terdefinisi untuk t&lt;1 dan φ(t) → +∞ ketika t → 1<sup>−</sup> (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Blow-up dalam waktu hingga berarti norma solusi menjadi tak terbatas saat waktu mendekati suatu ujung berhingga. Dalam contoh ini, φ(t) → +∞ di ujung kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi persamaan dan nilai awal terlebih dahulu, lalu tentukan komponen domain fungsi yang memuat t₀. Untuk memastikan maksimalitas, andaikan solusi dapat diperpanjang melewati t=1. Setiap solusi demikian harus kontinu di t=1 dan berimpit dengan φ untuk t&lt;1, berdasarkan keunikan lokal pada domain ℝ².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk data awal umum y(t₀)=y₀&gt;0 pada persamaan yang sama, fungsi φ(t)=y₀/[1−y₀(t−t₀)] memenuhi persamaan selama penyebut tidak nol. Asimtot kanannya berada pada t=t₀+1/y₀, dan selang maksimal yang memuat t₀ adalah (−∞,t₀+1/y₀). Sebagai latihan terarah, ambil t₀=2 dan y₀=3; tuliskan fungsi solusi, hitung waktu asimtot, serta nyatakan selang maksimalnya.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini dipakai untuk menganalisis perpanjangan, bukan sebagai pengembangan metode solusi eksak atau teknik pemisahan variabel.</p>
  <h4>Keterkaitan</h4><p>Contoh ini memenuhi gambaran prinsip keluar dari kompak: ketika t → 1<sup>−</sup>, pasangan (t,φ(t)) meninggalkan setiap himpunan kompak dalam ℝ².</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut t=1 sebagai titik tempat solusi mencapai nilai tak hingga; solusi bernilai nyata tidak mengambil nilai ∞. t=1 adalah batas selang, dan nilai solusi tak terbatas dalam limit.</p>
  </details>
  <details>
  <summary><h3>E. Kasus solusi global pada sistem dengan pertumbuhan sublinear</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana batas pertumbuhan ruas kanan dapat mencegah blow-up dalam waktu berhingga dan menghasilkan solusi global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan estimasi pertumbuhan sublinear untuk membuktikan bahwa solusi masalah nilai awal sistem dengan domain penuh dapat diperpanjang untuk semua waktu.</p>
  <h4>Poin bahasan</h4><p>Untuk sistem y′=f(t,y), y ∈ ℝⁿ, andaikan f kontinu dan lokal Lipschitz terhadap y pada ℝ × ℝⁿ. Misalkan terdapat konstanta C&gt;0 dan 0≤p&lt;1 sehingga |f(t,y)|≤C(1+|y|)<sup>p</sup> untuk seluruh t dan y. Pertumbuhan yang lebih lambat daripada linear ini membatasi laju kenaikan norma solusi (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi global berarti solusi terdefinisi pada seluruh sumbu waktu ℝ, sehingga selang maksimalnya (−∞,∞). Norma |·| adalah norma Euclid pada ℝⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan solusi ada pada selang maksimal (α,β), dan periksa kemungkinan β&lt;∞. Dari persamaan integral dan batas pertumbuhan, untuk t₀≤t&lt;β diperoleh |y(t)|≤|y(t₀)|+C∫<sub>t₀</sub><sup>t</sup>(1+|y(s)|)<sup>p</sup>ds. Tetapkan u(t)=1+|y(t)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem skalar y′=√(1+y²), domainnya ℝ² dan ruas kanan mulus, sehingga lokal Lipschitz terhadap y. Selain itu, √(1+y²)≤(1+|y|)<sup>1/2</sup>, sebab 1+y²≤(1+|y|). Jadi batas pertumbuhan berlaku dengan C=1 dan p=1/2. Teorema di atas memastikan solusi untuk setiap data awal ada secara global, meskipun pembahasan ini tidak memerlukan bentuk eksplisitnya.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan global bergantung pada domain penuh, keteraturan lokal yang cukup untuk keunikan, dan batas pertumbuhan seragam yang dinyatakan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merupakan penerapan langsung prinsip keluar dari kompak: estimasi pertumbuhan menjaga solusi tetap terbatas pada setiap rentang waktu berhingga, sehingga grafik tidak dapat keluar dari semua himpunan kompak di ujung berhingga.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan syarat Lipschitz lokal jika kesimpulan yang diinginkan mencakup keunikan. Kontinuitas saja dapat menjamin keberadaan lokal, tetapi tidak selalu keunikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Ledakan solusi berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana solusi persamaan diferensial dapat menjadi tak terbatas dalam waktu berhingga, cara mengenali dan menaksir waktu ledak, serta makna fenomena tersebut dalam model. Fokusnya adalah perilaku solusi dan batas berlakunya model, bukan metode solusi eksak umum, analisis garis fase, atau persamaan autonom sebagai topik tersendiri.</p>
  <details>
  <summary><h3>A. Definisi blow-up waktu berhingga</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan arti ledakan waktu berhingga dan hubungannya dengan selang keberadaan maksimal solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa ledakan waktu berhingga adalah perilaku solusi yang normanya menuju tak hingga saat waktu mendekati suatu batas berhingga, serta membedakannya dari solusi yang sekadar tidak dapat diperpanjang karena alasan lain.</p>
  <h4>Poin bahasan</h4><p>Pertimbangkan masalah nilai awal y′ = f(t,y), y(t<sub>0</sub>) = y<sub>0</sub>, dengan f kontinu pada suatu daerah. Solusi maksimal didefinisikan pada suatu selang terbuka I yang memuat t<sub>0</sub> dan tidak dapat diperpanjang menjadi solusi pada selang lebih besar dalam daerah yang ditetapkan (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>T<sub>*</sub> adalah waktu ledak kanan apabila T<sub>*</sub> merupakan ujung kanan berhingga selang maksimal dan |y(t)| tumbuh tanpa batas saat t mendekati T<sub>*</sub> dari kiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji klaim ledakan, pertama tentukan selang maksimal yang sedang dibahas dan ujung kanan T<sub>*</sub>-nya. Berikutnya periksa apakah T<sub>*</sub> berhingga. Terakhir, buktikan bahwa untuk setiap M &gt; 0 terdapat waktu t cukup dekat ke T<sub>*</sub> dengan |y(t)| &gt; M; ini menyatakan lim |y(t)| = ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y′ = y², y(0) = 1, memiliki solusi y(t) = 1/(1 − t) untuk t &lt; 1. Saat t → 1−, penyebut positif menuju nol sehingga y(t) → ∞; jadi T<sub>*</sub> = 1 adalah waktu ledak kanan. Solusi tidak dapat diperpanjang sebagai solusi bernilai riil yang berhingga melewati t = 1. Latihan terarah: untuk y(t) = 2/(3 − 2t), tentukan waktu ledak kanan dan limit solusinya.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan metode mencari solusi eksak selain ilustrasi yang langsung diperlukan, dan tidak membahas klasifikasi kestabilan atau garis fase.</p>
  <h4>Keterkaitan</h4><p>Definisi ini menjadi dasar untuk membaca solusi kanonik y′ = y² pada subbab B, menafsirkan pengaruh kondisi awal pada subbab C, dan membedakan estimasi waktu ledak dari bukti keberadaan solusi.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum dalam praktik ialah menyebut setiap solusi yang tidak terdefinisi setelah waktu tertentu sebagai blow-up, tanpa membuktikan normanya menuju tak hingga; mengabaikan arah limit pada ujung kanan; atau menyatakan bahwa solusi bernilai tak hingga pada T<sub>*</sub>.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kanonik y′ = y², y(0) = y₀ &gt; 0</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung solusi positif secara lengkap dan menunjukkan waktu ledak kanonik T<sub>*</sub> = 1/y₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pertumbuhan nonlinear kuadratik dengan ledakan dalam waktu berhingga, serta menjelaskan selang maksimal berdasarkan nilai awal positif.</p>
  <h4>Poin bahasan</h4><p>Untuk y′ = y² dengan y(0) = y₀ &gt; 0, solusi tetap positif selama terdefinisi dan meningkat karena y′ &gt; 0. Dengan memisahkan variabel pada solusi positif, diperoleh 1/y(t) = 1/y₀ − t. Bentuk ini berlaku selama ruas kanan positif (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>y₀ adalah nilai awal positif, t adalah waktu, dan T<sub>*</sub> = 1/y₀ adalah waktu ledak kanan yang diukur dari waktu awal t = 0. Ungkapan “waktu sampai ledak” merujuk pada selisih T<sub>*</sub> − 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selama y ≠ 0, tulis dy/dt = y², lalu integrasikan dy/y² = dt. Karena ∫y<sup>−2</sup>dy = −1/y, didapat −1/y(t) + 1/y₀ = t, atau y(t) = y₀/(1 − y₀t) = 1/(1/y₀ − t). Penyebut positif tepat ketika t &lt; 1/y₀. Saat t → (1/y₀)−, penyebut turun menuju nol dari sisi positif dan pembilang tetap positif, sehingga y(t) → ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika y₀ = 2, maka y(t) = 2/(1 − 2t), berlaku untuk t &lt; 1/2, dan T<sub>*</sub> = 1/2. Jika y₀ = 1/4, maka y(t) = (1/4)/(1 − t/4) = 1/(4 − t), berlaku untuk t &lt; 4; waktu ledaknya 4. Latihan terarah: tentukan solusi maksimal dan waktu ledak untuk y′ = y², y(0) = 3. Jawaban: y(t) = 3/(1 − 3t), selang maksimal yang memuat nol ialah (−∞, 1/3), dan T<sub>*</sub> = 1/3.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini hanya menyelesaikan persamaan khusus y′ = y² untuk nilai awal positif.</p>
  <h4>Keterkaitan</h4><p>Rumus eksplisit ini memberikan contoh konkret definisi blow-up pada subbab A.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis T<sub>*</sub> = y₀ atau menganggap waktu ledak tidak berubah ketika nilai awal berubah: rumus yang benar adalah 1/y₀ untuk waktu awal nol.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan waktu ledak pada besaran dan tanda kondisi awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bagaimana besar dan tanda nilai awal mengubah keberadaan ledakan pada persamaan kanonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan perbedaan perilaku solusi y′ = y² untuk kondisi awal positif, nol, dan negatif, serta menafsirkan perubahan waktu ledak akibat perubahan besar kondisi awal.</p>
  <h4>Poin bahasan</h4><p>Untuk y₀ &gt; 0, solusi meledak ke arah waktu maju setelah selang waktu 1/y₀. Semakin besar y₀, semakin kecil waktu yang tersisa sampai ledakan; jika y₀ mendekati nol dari sisi positif, waktu ledak menjauh tanpa batas. Untuk y₀ = 0, solusi konstan nol dan tidak meledak (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai awal y₀ dapat memiliki tanda positif, nol, atau negatif. Waktu ledak kanan berarti batas keberadaan maksimal dalam arah t yang meningkat; waktu ledak kiri berarti ujung selang maksimal pada arah t yang menurun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y₀ ≠ 0, solusi pada setiap bagian selang yang tidak melewati titik singular adalah y(t) = y₀/(1 − y₀t). Jika y₀ &gt; 0, syarat penyebut positif pada komponen selang yang memuat t = 0 adalah t &lt; 1/y₀. Jika y₀ &lt; 0, syarat tersebut ialah t &gt; 1/y₀. Jadi selang maksimal yang memuat nol adalah (−∞, 1/y₀) untuk y₀ &gt; 0 dan (1/y₀, ∞) untuk y₀ &lt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk y₀ = −2, y(t) = −2/(1 + 2t), dengan selang maksimal (−1/2, ∞). Saat t → (−1/2)+, penyebut menuju nol dari sisi positif dan y(t) → −∞; pada waktu maju, y(t) → 0−. Untuk y₀ = 0, solusi identik nol. Latihan terarah: tentukan apakah y′ = y², y(0) = −1/3 mengalami ledakan dalam waktu maju, dan tentukan ujung kiri selang maksimal.</p>
  <h4>Batas Cakupan</h4><p>Analisis ini khusus untuk persamaan y′ = y².</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi solusi kanonik pada subbab B dengan membedakan ledakan kanan dan kiri.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut t = 1/y₀ sebagai waktu ledak kanan untuk semua tanda y₀, atau menafsirkan pertumbuhan y(t) pada waktu negatif sebagai ledakan dalam waktu maju.</p>
  </details>
  <details>
  <summary><h3>D. Uji perbandingan diferensial untuk menaksir batas atas waktu ledak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana laju pertumbuhan yang dibatasi dari bawah dapat memberikan batas atas bagi waktu ledak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan ketaksamaan diferensial untuk menyimpulkan bahwa solusi harus menjadi tak terbatas sebelum waktu tertentu, tanpa harus mengetahui rumus solusi secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Misalkan y(t) positif dan terdiferensialkan pada suatu selang kanan, y(t<sub>0</sub>) = a &gt; 0, serta y′(t) ≥ c y(t)<sup>p</sup>, dengan c &gt; 0 dan p &gt; 1. Selama solusi ada, y′ &gt; 0 sehingga y tetap positif dan meningkat (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>a adalah nilai awal positif, c konstanta positif, dan p eksponen yang lebih besar dari satu. T<sub>*</sub> menyatakan ujung kanan keberadaan maksimal. “Batas atas” berarti T<sub>*</sub> ≤ t<sub>0</sub> + a<sup>1−p</sup>/[c(p − 1)]; solusi bisa meledak lebih awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena y &gt; 0, kalikan y′ ≥ c y<sup>p</sup> dengan (1 − p)y<sup>−p</sup>, yang bernilai negatif; arah ketaksamaan berbalik dan diperoleh d(y<sup>1−p</sup>)/dt ≤ −c(p − 1). Integrasi dari t<sub>0</sub> sampai t memberi y(t)<sup>1−p</sup> ≤ a<sup>1−p</sup> − c(p − 1)(t − t<sub>0</sub>). Ruas kanan menjadi nol pada t<sub>c</sub> = t<sub>0</sub> + a<sup>1−p</sup>/[c(p − 1)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: andaikan y(0) = 2 dan y′ ≥ 3y² selama solusi positif. Dengan a = 2, c = 3, p = 2, diperoleh T<sub>*</sub> ≤ 0 + 2<sup>−1</sup>/3 = 1/6. Kesimpulan ini menyatakan ledakan terjadi paling lambat pada waktu 1/6, dengan asumsi solusi berada dalam daerah tempat ketaksamaan dan syarat perpanjangan berlaku.</p>
  <h4>Batas Cakupan</h4><p>Uji ini mensyaratkan nilai awal positif, c &gt; 0, p &gt; 1, dan pertidaksamaan yang berlaku sepanjang selang terkait.</p>
  <h4>Keterkaitan</h4><p>Kasus y′ = y² pada subbab B diperoleh dengan c = 1 dan p = 2, sehingga batas perbandingan cocok dengan waktu ledak eksaknya.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan konseptual yang perlu dihindari ialah membalik tanda ketaksamaan secara keliru saat mengalikan dengan 1 − p, memakai y′ ≥ c y<sup>p</sup> tanpa memastikan y positif, atau mengklaim waktu ledak tepat sama dengan batas atas.</p>
  </details>
  <details>
  <summary><h3>E. Makna praktis ledakan pada model termal dan populasi tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan blow-up sebagai peringatan tentang asumsi, skala waktu, dan batas kegunaan model, bukan sebagai ramalan literal besaran fisik tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana ledakan matematis dapat menandai ketidakstabilan pertumbuhan atau kegagalan model sebelum besaran yang dimodelkan benar-benar menjadi tak terbatas.</p>
  <h4>Poin bahasan</h4><p>Dalam model termal sederhana, suhu berlebih u dapat memenuhi persamaan seperti u′ = k u², dengan k &gt; 0, apabila laju pemanasan diasumsikan meningkat sebanding dengan kuadrat suhu berlebih. Untuk u(0) = u₀ &gt; 0, model ini memberikan waktu ledak 1/(k u₀) (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>u menyatakan besaran termal terukur, seperti suhu berlebih dalam suatu skala yang ditentukan; k adalah koefisien positif dalam model ilustratif. n menyatakan ukuran populasi, r adalah koefisien pertumbuhan, dan n₀ adalah kondisi awal positif. Persamaan tersebut adalah idealisasi kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model q′ = αq² dengan q(0) = q₀ &gt; 0 dan α &gt; 0, solusi pada 0 ≤ t &lt; 1/(αq₀) adalah q(t) = q₀/(1 − αq₀t), sehingga T<sub>*</sub> = 1/(αq₀). Dalam penafsiran praktis, tentukan dahulu satuan dan rentang kondisi ketika model berlaku, lalu hitung T<sub>*</sub> sebagai waktu karakteristik menurut persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model termal u′ = 0,5u² dengan u(0) = 4 memberikan T<sub>*</sub> = 1/(0,5 × 4) = 0,5 satuan waktu dan u(t) = 4/(1 − 2t). Ini adalah waktu ledak dalam model ideal, bukan jaminan bahwa benda nyata mencapai suhu tak hingga setelah 0,5 satuan waktu. Latihan terarah: untuk model populasi n′ = 0,2n² dengan n(0) = 5, hitung waktu ledak formal dan jelaskan satu batas penafsirannya.</p>
  <h4>Batas Cakupan</h4><p>Contoh termal dan populasi hanya menunjukkan cara menafsirkan struktur matematika persamaan kuadrat; keduanya bukan model empiris yang tervalidasi untuk keadaan tertentu.</p>
  <h4>Keterkaitan</h4><p>Interpretasi praktis bertumpu pada definisi blow-up dan selang maksimal di subbab A, rumus eksak persamaan kuadrat di subbab B, pengaruh kondisi awal di subbab C, serta penaksiran berbasis ketaksamaan di subbab D.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan ledakan matematis dengan nilai fisik tak hingga, menganggap waktu ledak sebagai ramalan tepat tanpa memeriksa asumsi, atau mengabaikan satuan koefisien dan kondisi awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Dependensi terhadap syarat awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana keberadaan, keunikan, dan perubahan kecil pada syarat awal menentukan perubahan solusi masalah nilai awal. Pembahasan dibatasi pada dependensi terhadap data awal dan tidak menguraikan metode solusi eksak, garis fase, atau analisis persamaan autonom secara khusus.</p>
  <details>
  <summary><h3>A. Konsep well-posedness Hadamard pada masalah nilai awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum tiga unsur well-posedness dan kaitannya dengan masalah nilai awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa penyelesaian masalah nilai awal tidak cukup hanya dengan memperoleh sebuah fungsi yang memenuhi persamaan.</p>
  <h4>Poin bahasan</h4><p>Untuk persamaan y′ = f(t,y) dengan syarat y(t₀) = y₀, tiga unsur yang lazim dikaitkan dengan well-posedness Hadamard adalah keberadaan solusi, keunikan solusi, dan dependensi kontinu solusi terhadap data (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal (MNA) adalah pasangan persamaan diferensial dan kondisi y(t₀)=y₀. Solusi pada selang I adalah fungsi terdiferensialkan y:I→ℝ yang memenuhi y′(t)=f(t,y(t)) dan nilai awal tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerangka pemeriksaan yang praktis adalah: tentukan domain f; periksa syarat keberadaan, misalnya kekontinuan f di sekitar (t₀,y₀); periksa syarat keunikan, misalnya kondisi Lipschitz lokal terhadap y; lalu periksa estimasi yang mengendalikan selisih solusi untuk data awal yang berdekatan. Jika f kontinu, teorema keberadaan lokal menjamin setidaknya satu solusi lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pertimbangkan y′=y dengan y(0)=a. Fungsi φ(t;0,a)=aeᵗ memenuhi persamaan dan nilai awal karena φ′=aeᵗ=φ serta φ(0)=a. Untuk setiap a, solusi tunggal ini ada pada seluruh garis bilangan. Jika data awal a dan b dibandingkan, selisihnya |φ(t;0,a)−φ(t;0,b)|=|a−b|eᵗ; untuk t∈[0,T], selisih paling besar dibatasi |a−b|eᵀ.</p>
  <h4>Batas Cakupan</h4><p>Well-posedness di sini dipakai sebagai kerangka untuk MNA orde satu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi estimasi kuantitatif pada subbab B dan penafsiran konstanta Lipschitz pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut masalah well-posed hanya karena satu solusi telah ditemukan, atau menganggap keberadaan otomatis menjamin keunikan.</p>
  </details>
  <details>
  <summary><h3>B. Pertidaksamaan kestabilan Grönwall |φ(t) − ψ(t)| ≤ |y₀ − z₀| e^{L|t−t₀|}</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan batas Grönwall untuk membandingkan dua solusi dari persamaan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperoleh estimasi eksplisit bagi selisih dua solusi yang memiliki waktu awal sama tetapi nilai awal berbeda.</p>
  <h4>Poin bahasan</h4><p>Misalkan φ dan ψ memenuhi y′=f(t,y), dengan φ(t₀)=y₀ dan ψ(t₀)=z₀. Jika pada wilayah yang dilalui kedua solusi berlaku |f(t,u)−f(t,v)|≤L|u−v| dengan L≥0, maka selisihnya dapat dibatasi oleh nilai awal dikalikan faktor eksponensial (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta L adalah batas Lipschitz seragam terhadap variabel keadaan pada wilayah yang relevan. Notasi φ(t) dan ψ(t) menyingkat φ(t;t₀,y₀) dan φ(t;t₀,z₀). Selang bersama adalah irisan selang tempat kedua solusi terdefinisi dan tetap berada pada wilayah berlakunya batas Lipschitz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari bentuk integral persamaan, untuk t≥t₀ diperoleh |φ(t)−ψ(t)|≤|y₀−z₀|+∫<sub>t₀</sub><sup>t</sup>|f(s,φ(s))−f(s,ψ(s))|ds. Dengan sifat Lipschitz, ruas kanan tidak melebihi |y₀−z₀|+L∫<sub>t₀</sub><sup>t</sup>|φ(s)−ψ(s)|ds. Lemma Grönwall kemudian memberi |φ(t)−ψ(t)|≤|y₀−z₀|e^{L(t−t₀)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′=2y, fungsi dari data awal a pada t₀=0 ialah φ(t)=ae^{2t}. Ambil y₀=1 dan z₀=1,01. Selisih tepatnya |φ(t)−ψ(t)|=0,01e^{2t}; karena |f(u)−f(v)|=2|u−v|, konstanta L=2 dan batas Grönwall menjadi 0,01e^{2t} untuk t≥0, sama dengan selisih tepat. Pada t=1, selisihnya 0,01e²≈0,0739.</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini memerlukan Lipschitz seragam pada lintasan yang dibandingkan. Ia merupakan batas atas, bukan selalu nilai selisih yang sebenarnya.</p>
  <h4>Keterkaitan</h4><p>Grönwall memberi bentuk kuantitatif dari dependensi kontinu yang dibahas pada subbab A. Makna L sebagai laju batas pemisahan dijelaskan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghapus nilai mutlak pada selang waktu di kiri t₀, dan jangan menerapkan rumus ketika solusi berada di luar wilayah berlakunya L.</p>
  </details>
  <details>
  <summary><h3>C. Arti konstanta Lipschitz L sebagai laju pemisahan maksimum solusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan L sebagai batas laju perubahan jarak, bukan sebagai laju pemisahan yang pasti terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kondisi Lipschitz pada ruas kanan persamaan dengan perubahan jarak sesaat antara dua solusi. Penafsiran ini membantu membedakan batas teoretis dari perilaku aktual solusi.</p>
  <h4>Poin bahasan</h4><p>Jika f Lipschitz terhadap y dengan konstanta L, maka perubahan nilai f akibat perubahan keadaan sebesar d paling besar Ld. Untuk dua solusi φ dan ψ, hal itu membatasi selisih turunannya: |φ′(t)−ψ′(t)|≤L|φ(t)−ψ(t)|. Persamaan ini membatasi kecepatan perubahan bertanda dari selisih, sedangkan Grönwall memberi batas eksponensial pada jarak (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada himpunan keadaan D, f bersifat Lipschitz dengan konstanta L jika |f(t,u)−f(t,v)|≤L|u−v| untuk semua pasangan u,v∈D dan waktu t yang dipertimbangkan. Konstanta yang memenuhi ketaksamaan ini belum tentu unik: setiap nilai yang lebih besar juga merupakan konstanta Lipschitz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk solusi yang berbeda, tulis d(t)=φ(t)−ψ(t). Maka d′(t)=f(t,φ(t))−f(t,ψ(t)), sehingga |d′(t)|≤L|d(t)|. Pada saat d(t)≠0, turunan jarak memenuhi |(|d|)′|≤L|d|; bentuk integral dan Grönwall tetap dapat digunakan tanpa mengandalkan pembagian oleh |d| pada saat d=0. Dengan demikian, selama selang waktu berukuran τ dari waktu awal, |d(t)|≤|d(t₀)|e^{Lτ}.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil y′=−y pada seluruh garis bilangan. Untuk f(y)=−y, berlaku |f(u)−f(v)|=|u−v|, jadi L=1. Dua solusi dari data awal a dan b adalah ae^{−t} dan be^{−t}; jarak tepatnya |a−b|e^{−t} untuk t≥0, sehingga jarak justru mengecil. Grönwall hanya memberi batas |a−b|eᵗ, yang benar tetapi longgar.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi sebagai laju pemisahan maksimum adalah interpretasi dalam bentuk ketaksamaan dan estimasi.</p>
  <h4>Keterkaitan</h4><p>Subbab B menggunakan L dalam faktor Grönwall.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi adalah menyebut L sebagai laju pertumbuhan aktual, padahal ia hanya batas yang boleh longgar.</p>
  </details>
  <details>
  <summary><h3>D. Kekontinuan aliran solusi terhadap gangguan kecil data awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan estimasi perbandingan untuk menyatakan kekontinuan solusi secara seragam pada selang waktu terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti operasional dari aliran solusi yang kontinu terhadap nilai awal.</p>
  <h4>Poin bahasan</h4><p>Anggap persamaan y′=f(t,y) memenuhi syarat keberadaan dan keunikan pada wilayah yang memuat solusi untuk data awal di sekitar y₀. Jika f Lipschitz seragam di wilayah itu dengan konstanta L, maka untuk waktu t dalam selang bersama, perbedaan solusi dibatasi oleh perbedaan awal dikalikan e^{L|t−t₀|} (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk t₀ tetap, aliran solusi pada waktu t ditulis Φ<sub>t,t₀</sub>(y₀)=φ(t;t₀,y₀), apabila solusi tunggal terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membatasi perubahan solusi pada toleransi ε, pertama pilih selang pengamatan dengan panjang maksimum T dan konstanta Lipschitz seragam L. Terapkan |φ(t)−ψ(t)|≤|y₀−z₀|e^{L|t−t₀|}≤|y₀−z₀|e^{LT}. Maka syarat |y₀−z₀|&lt;εe^{−LT} menjamin selisih solusi kurang dari ε sepanjang selang itu. Jika batas awal diketahui sebagai |y₀−z₀|≤δ, batas galat solusi adalah δe^{LT}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada y′=y, solusi dari data awal a pada t₀=0 ialah aeᵗ. Untuk 0≤t≤3, konstanta Lipschitz L=1 memberi |φ(t;0,a)−φ(t;0,b)|≤e³|a−b|. Jika diinginkan perubahan solusi kurang dari 0,02 pada seluruh selang itu, cukup mensyaratkan |a−b|&lt;0,02e<sup>−3</sup>≈0,000996.</p>
  <h4>Batas Cakupan</h4><p>Kekontinuan yang dibahas berlaku pada waktu dan wilayah yang memenuhi asumsi, bukan otomatis pada horizon tak terbatas.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerjemahkan estimasi Grönwall pada subbab B menjadi kriteria ε–δ untuk aliran solusi. Besar faktor e^{LT} bergantung pada makna L yang diuraikan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan kekontinuan seragam pada seluruh selang tanpa memeriksa apakah L seragam dan semua solusi tetap ada di wilayah yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi ketidakpastian pengukuran awal pada horizon waktu panjang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan batas dependensi untuk menilai bagaimana galat awal dapat memengaruhi prediksi pada waktu yang jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan ketidakpastian pengukuran y₀ sebagai ketidakpastian pada solusi, dengan membedakan jaminan batas matematis dari kepastian mengenai perubahan aktual.</p>
  <h4>Poin bahasan</h4><p>Jika nilai awal hanya diketahui hingga galat paling besar δ, dua solusi yang konsisten dengan data tersebut dapat berbeda paling besar δe^{L|t−t₀|} berdasarkan Grönwall. Untuk L&gt;0, batas ini meningkat eksponensial ketika jarak waktu membesar (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat awal δ adalah batas pada ketidakpastian nilai awal, misalnya |y₀−z₀|≤δ, dengan z₀ nilai yang dipakai dalam perhitungan dan y₀ nilai awal yang sebenarnya. Galat prediksi pada waktu t ialah selisih antara solusi yang berawal dari kedua nilai itu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memperoleh batas pada horizon H≥0, tetapkan rentang wilayah tempat solusi dibandingkan tetap ada dan Lipschitz dengan konstanta L. Jika ketidakpastian awal paling besar δ, maka pada |t−t₀|≤H berlaku |φ(t)−ψ(t)|≤δe^{LH}. Jika batas galat prediksi yang dikehendaki adalah ε, syarat cukup pada galat awal ialah δ≤εe<sup>−LH</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′=y, misalkan nilai awal yang dipakai adalah 1, sedangkan nilai sebenarnya diketahui hanya berada dalam jarak δ=0,001 darinya. Pada waktu T=5, dua solusi berbeda paling besar δe⁵≈0,1484 menurut estimasi, sebab L=1. Solusi eksplisit memperlihatkan bahwa batas itu tepat untuk perbedaan awal sebesar 0,001.</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini hanya mengukur propagasi galat data awal dalam model diferensial yang sama.</p>
  <h4>Keterkaitan</h4><p>Subbab ini adalah penerapan langsung kekontinuan aliran pada subbab D dan estimasi Grönwall pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap data awal yang sangat teliti menjamin prediksi yang sama telitinya untuk waktu tak terbatas, atau membaca δe^{LH} sebagai galat aktual yang pasti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Dependensi terhadap parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana solusi masalah nilai awal berubah ketika parameter pada persamaan diferensial atau data awalnya berubah. Fokusnya adalah dependensi kontinu dan sensitivitas lokal, bukan pencarian solusi eksak umum, analisis garis fase, ataupun klasifikasi bifurkasi.</p>
  <details>
  <summary><h3>A. Masalah nilai awal berparameter y′ = f(t,y,λ), y(t₀) = y₀</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan masalah nilai awal berparameter serta menjelaskan syarat dasar agar solusi ada dan bergantung secara teratur pada data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa parameter λ menentukan satu anggota dalam suatu keluarga masalah nilai awal, dan bahwa pertanyaan tentang solusi mencakup keberadaan, keunikan, selang solusi, serta perubahan solusi ketika λ berubah.</p>
  <h4>Poin bahasan</h4><p>Masalah yang dikaji berbentuk y′ = f(t,y,λ), y(t₀) = y₀, dengan λ berada dalam himpunan parameter Λ. Jika λ ditetapkan, persamaan tersebut menjadi masalah nilai awal biasa. Apabila solusi tunggalnya dapat ditentukan untuk setiap λ dalam lingkungan tertentu, keluarga solusi dapat ditulis y(t;λ).</p>
  <p>Keberadaan lokal dapat diperoleh, misalnya, jika f kontinu di sekitar (t₀,y₀,λ₀). Untuk memperoleh keunikan yang seragam terhadap parameter, syarat yang lazim digunakan adalah f Lipschitz lokal terhadap y, dengan konstanta Lipschitz yang dapat dipilih seragam bagi λ di lingkungan λ₀. Agar solusi berubah kontinu terhadap λ, diperlukan pula kendali terhadap perubahan f ketika λ berubah, misalnya kontinuitas seragam lokal atau batas turunan ∂f/∂λ. Syarat-syarat ini bersifat lokal; keberadaan solusi pada seluruh garis waktu tidak otomatis mengikuti keberadaan lokal.</p>
  <p>Dalam bentuk integral, solusi memenuhi y(t;λ) = y₀ + ∫<sub>t₀</sub><sup>t</sup> f(s,y(s;λ),λ) ds. Persamaan integral ini menjadi dasar untuk membandingkan dua solusi dan menurunkan persamaan sensitivitas. Selang tempat solusi berlaku dapat bergantung pada λ. Karena itu, pernyataan dependensi pada suatu selang bersama harus menyebutkan bahwa semua solusi yang dibandingkan memang terdefinisi di selang tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>λ₀ menyatakan parameter acuan dan λ nilai yang dibandingkan dengannya. Solusi y(t;λ) adalah fungsi yang memenuhi persamaan diferensial dan kondisi awal untuk parameter λ tertentu. Notasi ‖·‖ dapat digunakan untuk nilai mutlak pada skalar atau norma pada vektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dasar adalah menetapkan nilai acuan λ₀, memeriksa kontinuitas f serta kondisi Lipschitz terhadap y di lingkungan yang relevan, lalu memastikan solusi untuk parameter yang dibandingkan terdefinisi pada selang bersama I. Untuk λ dekat λ₀, tulis solusi sebagai y(t;λ) dan bandingkan persamaan integralnya dengan persamaan untuk y(t;λ₀).</p>
  <h4>Contoh &amp; latihan</h4><p>Pertimbangkan y′ = λy, y(0) = 1. Untuk setiap λ tetap, f(t,y,λ) = λy kontinu dan Lipschitz global terhadap y dengan konstanta |λ|, sehingga solusi tunggal ada untuk semua t. Solusinya adalah y(t;λ) = e<sup>λt</sup>. Untuk λ₀ = 0, solusi acuan y(t;0) = 1; untuk setiap t tetap, e<sup>λt</sup> → 1 ketika λ → 0.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya merumuskan masalah berparameter dan syarat umum dependensi.</p>
  <h4>Keterkaitan</h4><p>Rumusan keluarga y(t;λ) menjadi dasar bagi batas perbedaan solusi pada subbab B dan turunan terhadap parameter pada subbab C. Keunikan penting agar notasi y(t;λ) menunjuk satu solusi, sedangkan selang bersama penting agar perbandingan antarsolusi bermakna (Boyce et al., 2017).</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap kontinuitas f saja selalu cukup untuk keunikan; kondisi Lipschitz terhadap y merupakan syarat standar yang menjamin keunikan lokal.</p>
  </details>
  <details>
  <summary><h3>B. Batas perbedaan solusi akibat gangguan parameter δλ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan batas kuantitatif untuk selisih dua solusi ketika parameter berubah sedikit, dengan asumsi kendali Lipschitz dan kendali perubahan ruas kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan ketaksamaan Grönwall untuk mengukur seberapa besar solusi dapat berubah akibat gangguan parameter.</p>
  <h4>Poin bahasan</h4><p>Misalkan y(t;λ) dan y(t;λ₀) menyelesaikan masalah nilai awal pada selang bersama I yang berawal di t₀. Andaikan f Lipschitz terhadap y dengan konstanta L yang sama untuk parameter dalam lingkungan acuan, dan terdapat konstanta K sehingga |f(t,y,λ)−f(t,y,λ₀)| ≤ K|λ−λ₀| pada wilayah yang relevan (Boyce et al., 2017).</p>
  <p>Jika kondisi awal turut berubah dari y₀(λ₀) menjadi y₀(λ), selisih awal harus dimasukkan ke batas. Untuk waktu maju t ≥ t₀, batas Grönwall memiliki bentuk jumlah dua sumbangan: selisih kondisi awal yang diperbesar paling banyak secara eksponensial, dan gangguan ruas kanan yang diakumulasikan sepanjang waktu. Untuk waktu mundur, bentuk yang sama berlaku dengan panjang interval |t−t₀| setelah orientasi waktu diperhitungkan.</p>
  <p>Konstanta L dan K harus seragam pada suatu himpunan yang mencakup kedua lintasan. Jika solusi meninggalkan wilayah itu, batas lokal tidak dapat diteruskan begitu saja. Faktor eksponensial e<sup>L|t−t₀|</sup> juga menunjukkan bahwa batas dapat membesar pada interval panjang, sekalipun gangguan parameter kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Tetapkan δλ = λ−λ₀ dan δy(t) = y(t;λ)−y(t;λ₀). Jika kondisi awal bergantung pada parameter, tulis δy₀ = y₀(λ)−y₀(λ₀). Konstanta L ≥ 0 adalah konstanta Lipschitz terhadap y, sedangkan K ≥ 0 membatasi perubahan f terhadap λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari persamaan integral diperoleh |δy(t)| ≤ |δy₀| + ∫<sub>t₀</sub><sup>t</sup>(L|δy(s)| + K|δλ|) ds untuk t ≥ t₀. Penerapan ketaksamaan Grönwall memberi |δy(t)| ≤ |δy₀|e<sup>L(t−t₀)</sup> + K|δλ|(e<sup>L(t−t₀)</sup>−1)/L jika L &gt; 0. Jika L = 0, batasnya menjadi |δy(t)| ≤ |δy₀| + K|δλ|(t−t₀). Dalam kasus kondisi awal sama, δy₀ = 0, sehingga hanya suku gangguan parameter yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil y′ = λ, y(0) = 0, dan bandingkan λ dengan λ₀ = 1 pada 0 ≤ t ≤ 2. Di sini L = 0 dan K = 1, sehingga batas memberi |y(t;λ)−y(t;1)| ≤ |λ−1|t. Memang, y(t;λ) = λt dan selisih tepatnya |λ−1|t; batas tersebut sama dengan selisih sebenarnya. Jika λ = 1,02, pada t = 2 selisihnya 0,04.</p>
  <h4>Batas Cakupan</h4><p>Batas ini bersifat deterministik dan bergantung pada asumsi Lipschitz serta kendali K di wilayah yang memuat lintasan.</p>
  <h4>Keterkaitan</h4><p>Estimasi pada subbab ini memberi dasar kuantitatif bagi dependensi kontinu: jika δλ menuju nol dan δy₀ juga menuju nol, batas memaksa δy menuju nol pada selang terbatas yang memenuhi asumsi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan suku |δy₀| jika kondisi awal berubah. Jangan menggunakan K tanpa memastikan f benar-benar memiliki batas perubahan terhadap parameter pada wilayah lintasan.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan sensitivitas (variasional) untuk turunan ∂y/∂λ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan asumsi yang memungkinkan turunan solusi terhadap parameter dan menurunkan persamaan diferensial yang dipenuhi sensitivitas tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan persamaan bagi u(t) = ∂y(t;λ)/∂λ, yang menyatakan laju perubahan solusi terhadap parameter pada nilai acuan.</p>
  <h4>Poin bahasan</h4><p>Anggap f(t,y,λ) memiliki turunan parsial kontinu terhadap y dan λ pada wilayah yang memuat solusi, dan kondisi awal y₀(λ) terdiferensialkan. Dengan asumsi keberadaan serta keunikan yang sesuai, solusi dapat terdiferensialkan terhadap λ pada selang terbatas yang relevan.</p>
  <p>Jika kondisi awal tidak bergantung pada parameter, kondisi awal sensitivitas adalah u(t₀) = 0. Jika y₀ = y₀(λ), kondisi awalnya menjadi u(t₀) = y₀′(λ). Persamaan ini berlaku untuk turunan terhadap parameter pada nilai λ yang sedang dikaji. Untuk parameter vektor, sensitivitas menjadi matriks atau kumpulan kolom, satu untuk setiap komponen parameter.</p>
  <p>Persamaan variasional ini berbeda dari persamaan asli: peubah u mengukur perubahan solusi, bukan solusi baru dari masalah nilai awal semula. Persamaan sensitivitas biasanya diselesaikan bersamaan dengan persamaan untuk y, sebab koefisien f<sub>y</sub> dan f<sub>λ</sub> dievaluasi di sepanjang lintasan y(t;λ).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk parameter skalar, u(t) = ∂y(t;λ)/∂λ. Notasi f<sub>y</sub> berarti turunan parsial f terhadap y, dan f<sub>λ</sub> berarti turunan parsial f terhadap λ. Jika y skalar, u skalar; jika y ∈ ℝ<sup>n</sup>, u adalah vektor kolom dan f<sub>y</sub> adalah matriks Jacobi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diferensiasi terhadap λ memberikan u′(t) = f<sub>y</sub>(t,y(t;λ),λ)u(t) + f<sub>λ</sub>(t,y(t;λ),λ), dengan u(t₀) = y₀′(λ). Untuk memperoleh sensitivitas, pertama selesaikan atau hitung numerik persamaan bagi y; kemudian evaluasi f<sub>y</sub> dan f<sub>λ</sub> di sepanjang y; akhirnya selesaikan persamaan linear bagi u dengan kondisi awal yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = λy, y(0) = 1, persamaan sensitivitas adalah u′ = λu + y dengan u(0) = 0. Karena y(t;λ) = e<sup>λt</sup>, turunan langsung memberi u(t) = te<sup>λt</sup>. Pemeriksaan: u′ = e<sup>λt</sup> + λte<sup>λt</sup> = y + λu, dan u(0) = 0. Pada λ = 0, diperoleh y = 1 dan u = t. Latihan terarah: untuk y′ = λy, y(0) = 2, turunkan persamaan sensitivitas dan tentukan u(t) pada λ = 0.</p>
  <h4>Batas Cakupan</h4><p>Persamaan sensitivitas memerlukan keteraturan terdiferensialkan yang lebih kuat daripada sekadar kontinuitas solusi terhadap parameter.</p>
  <h4>Keterkaitan</h4><p>Estimasi pada subbab B mengendalikan perubahan hingga untuk δλ kecil, sedangkan u pada subbab ini menggambarkan kemiringan lokal ketika δλ menuju nol. Nilai sensitivitas tersebut menjadi masukan bagi perkiraan perubahan luaran model pada subbab D (Simmons, 2017).</p>
  <h4>Kesalahan umum</h4><p>Jangan menurunkan f terhadap λ sambil mengabaikan bahwa y juga bergantung pada λ; suku f<sub>y</sub>u wajib disertakan. Jangan pula memakai u(t₀) = 0 jika kondisi awal bergantung pada parameter.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi linear perubahan luaran model saat parameter bergeser</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan sensitivitas untuk memperkirakan perubahan suatu luaran ketika parameter bergeser sedikit serta membedakan pendekatan linear dari nilai sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan turunan terhadap parameter untuk menghitung pendekatan orde pertama bagi perubahan keadaan atau luaran yang diturunkan dari keadaan.</p>
  <h4>Poin bahasan</h4><p>Jika y(t;λ) terdiferensialkan terhadap λ di sekitar λ₀, perubahan untuk δλ kecil memenuhi y(t;λ₀+δλ) ≈ y(t;λ₀) + u(t;λ₀)δλ. Suku uδλ adalah perkiraan linear perubahan, bukan solusi persis untuk parameter baru. Untuk luaran skalar J(λ) = g(y(T;λ),λ), aturan rantai memberi J′(λ) = g<sub>y</sub>(y(T;λ),λ)u(T;λ) + g<sub>λ</sub>(y(T;λ),λ).</p>
  <p>Untuk perubahan yang tidak sangat kecil, perkiraan linear dapat meleset karena kelengkungan hubungan antara luaran dan parameter. Jika turunan kedua tersedia dan terbatas, galat pendekatan Taylor orde pertama berorde O((δλ)<sup>2</sup>) secara lokal. Penggunaan pendekatan sebaiknya mencatat nilai acuan, ukuran δλ, satuan, dan asumsi bahwa perubahan tetap berada dalam lingkungan keteraturan solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>T menyatakan waktu evaluasi luaran; J(λ) adalah besaran yang diamati; g memetakan keadaan akhir dan, bila relevan, parameter langsung ke luaran. u(T;λ₀) adalah sensitivitas keadaan akhir di nilai acuan. Simbol ≈ menunjukkan pendekatan, bukan kesamaan eksak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung solusi acuan y(t;λ₀), lalu selesaikan persamaan sensitivitas untuk memperoleh u(t;λ₀). Untuk keadaan pada waktu T, gunakan Δy ≈ u(T;λ₀)δλ. Untuk luaran J = g(y(T;λ),λ), hitung J′(λ₀) = g<sub>y</sub>u(T;λ₀) + g<sub>λ</sub>, kemudian gunakan ΔJ ≈ J′(λ₀)δλ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = λy, y(0) = 1, luaran pada T = 1 ialah J(λ) = y(1;λ), dengan nilai acuan λ₀ = 0. Di sini y(1;0) = 1 dan u(1;0) = 1, sehingga untuk δλ = 0,1 pendekatan linear memberi J(0,1) ≈ 1 + 1(0,1) = 1,1. Nilai sebenarnya adalah e<sup>0,1</sup> ≈ 1,10517, sehingga galat pendekatan sekitar 0,00517.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini bersifat lokal dan tidak menjamin ketepatan untuk pergeseran parameter besar.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerjemahkan persamaan sensitivitas menjadi perkiraan yang dapat ditafsirkan untuk keadaan akhir atau luaran model. Batas perbedaan pada subbab B memberikan kendali untuk perubahan hingga, sementara sensitivitas memberikan arah dan laju perubahan lokal (Ross, 1984).</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan perkiraan linear dengan solusi tepat, dan jangan melupakan ketergantungan langsung luaran pada parameter jika g memiliki argumen λ.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan dependensi kontinu parametrik dengan bifurkasi (rumpun 06)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan perubahan solusi yang kontinu terhadap parameter dari perubahan kualitatif yang dikaji sebagai bifurkasi, tanpa membahas metode analisis bifurkasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan dependensi parametrik dalam batas konsep yang tepat: solusi dapat berubah kontinu, bahkan terdiferensialkan, tanpa terjadi bifurkasi.</p>
  <h4>Poin bahasan</h4><p>Dependensi kontinu menjawab pertanyaan kuantitatif lokal: ketika λ berubah sedikit, apakah solusi yang bersesuaian tetap dekat pada waktu hingga yang ditinjau? Di bawah asumsi yang memadai, jawaban dapat diberikan melalui batas pada selisih solusi (Teschl, 2009).</p>
  <p>Bifurkasi, dalam penggunaan umum, berkaitan dengan perubahan kualitatif pada struktur solusi ketika parameter melewati nilai tertentu, misalnya perubahan jumlah atau jenis keadaan setimbang maupun perubahan kestabilan. Pertanyaan tersebut tidak dijawab hanya dengan menunjukkan bahwa y(t;λ) kontinu terhadap λ untuk setiap t pada interval terbatas. Perilaku jangka panjang, keadaan setimbang, dan kestabilan memerlukan objek serta kriteria analisis yang berbeda dari sensitivitas lintasan awal.</p>
  <p>Kedua gagasan tidak saling meniadakan. Suatu keluarga solusi awal dapat bergantung kontinu pada parameter pada setiap waktu terbatas, sementara struktur jangka panjangnya mengalami perubahan kualitatif. Sebaliknya, perubahan luaran yang besar tetapi tetap kontinu bukan dengan sendirinya bukti bifurkasi. Kesimpulan tentang bifurkasi tidak boleh ditarik dari satu grafik numerik atau dari satu nilai sensitivitas tanpa analisis yang sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Dependensi kontinu parametrik di sini berarti kontinuitas y(t;λ) terhadap λ untuk masalah nilai awal dan rentang waktu yang ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menilai dependensi kontinu, tetapkan λ₀ dan selang bersama I, periksa syarat keberadaan serta keunikan, lalu gunakan batas selisih untuk menguji apakah sup<sub>t∈I</sub>|y(t;λ)−y(t;λ₀)| menuju nol saat λ → λ₀. Untuk menilai sensitivitas, periksa keterdiferensialan dan selesaikan persamaan variasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada y′ = λy, y(0) = 1, solusi y(t;λ) = e<sup>λt</sup> kontinu terhadap λ untuk setiap t hingga, bahkan seragam pada interval waktu terbatas. Namun, jika λ &gt; 0, besar solusi bertambah tanpa batas saat t → ∞; jika λ &lt; 0, solusi menuju nol; dan jika λ = 0, solusi tetap satu.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membedakan jenis pertanyaan dan memberi contoh konseptual.</p>
  <h4>Keterkaitan</h4><p>Dependensi kontinu dan sensitivitas melengkapi teori keberadaan serta keunikan dengan menerangkan respons solusi terhadap perubahan data.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut setiap perubahan besar sebagai bifurkasi; perubahan besar dapat tetap kontinu. Jangan menyimpulkan perilaku saat t → ∞ hanya dari dependensi pada setiap waktu hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel uji Lipschitz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan cara terstruktur memeriksa kekontinuan dan kondisi Lipschitz terhadap variabel tak bebas pada masalah nilai awal. Tabel dan alur kerja dibatasi pada keberadaan, keunikan, serta implikasi lokalnya; bab ini tidak membahas metode solusi eksak atau analisis garis fase.</p>
  <details>
  <summary><h3>A. Tabel diagnostik uji kekontinuan f dan turunan parsial ∂f/∂y</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pemeriksaan kekontinuan ruas kanan dari pemeriksaan syarat cukup untuk keunikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan informasi yang perlu dikumpulkan sebelum menerapkan teorema keberadaan dan keunikan pada masalah nilai awal y′ = f(t,y), y(t<sub>0</sub>) = y<sub>0</sub>.</p>
  <h4>Poin bahasan</h4><p>Tabel diagnostik berikut merangkum implikasi umum. Keberadaan lokal: kekontinuan f di suatu lingkungan persegi panjang yang memuat (t<sub>0</sub>,y<sub>0</sub>) cukup untuk menjamin setidaknya satu solusi lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk suatu himpunan R pada bidang (t,y), f Lipschitz terhadap y pada R jika terdapat L ≥ 0 sehingga |f(t,y<sub>1</sub>) − f(t,y<sub>2</sub>)| ≤ L|y<sub>1</sub> − y<sub>2</sub>| untuk setiap (t,y<sub>1</sub>) dan (t,y<sub>2</sub>) di R dengan t yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah dengan menandai domain f, termasuk nilai t dan y yang membuat penyebut nol, argumen akar tidak sah, atau fungsi komposisi tak terdefinisi. Selanjutnya, periksa kekontinuan f pada lingkungan titik awal. Jika f kontinu, keberadaan lokal tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh. Ambil f(t,y) = t + y² pada R = [−1,1] × [−2,2]. Fungsi f kontinu dan ∂f/∂y = 2y, sehingga |∂f/∂y| ≤ 4 di R. Karena R persegi panjang, untuk setiap t tetap dan y<sub>1</sub>, y<sub>2</sub> di [−2,2] berlaku |f(t,y<sub>1</sub>) − f(t,y<sub>2</sub>)| = |y<sub>1</sub> − y<sub>2</sub>||y<sub>1</sub> + y<sub>2</sub>| ≤ 4|y<sub>1</sub> − y<sub>2</sub>|.</p>
  <h4>Batas Cakupan</h4><p>Uji ini memberi kondisi cukup untuk keberadaan atau keunikan, bukan syarat perlu bagi semua masalah nilai awal.</p>
  <h4>Keterkaitan</h4><p>Hasil pemeriksaan menjadi dasar klasifikasi bentuk fungsi pada subbab B dan pemilihan konstanta pada subbab C. Perbedaan antara keberadaan dan keunikan juga diperlukan untuk memahami contoh Peano, ketika kekontinuan dapat menjamin keberadaan tetapi tidak menjamin keunikan (Boyce et al., 2017).</p>
  <h4>Kesalahan umum</h4><p>Titik rawan kesalahan di bagian ini ialah menganggap f kontinu saja sudah menjamin keunikan, atau menganggap ∂f/∂y yang tidak kontinu otomatis meniadakan keunikan.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi cepat fungsi polinomial, rasional, trigonometri, dan akar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan pemeriksaan awal berdasarkan bentuk fungsi dan batas domainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dengan cepat kapan bentuk umum f(t,y) berpeluang memenuhi kekontinuan dan kondisi Lipschitz terhadap y pada persegi panjang tertentu.</p>
  <h4>Poin bahasan</h4><p>Polinomial dalam t dan y kontinu serta memiliki turunan parsial kontinu pada seluruh bidang; pada persegi panjang terbatas, turunan parsialnya terbatas sehingga f Lipschitz terhadap y di sana.</p>
  <h4>Definisi &amp; notasi</h4><p>Persegi panjang R = [a,b] × [c,d] adalah wilayah kompak dengan interval t dan y. “Terpisah dari singularitas” berarti penyebut tidak nol di seluruh R dan, karena R kompak serta penyebut kontinu, nilai mutlak penyebut memiliki batas bawah positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk polinomial, hitung ∂f/∂y dan cari batas maksimum nilai mutlaknya di R. Untuk rasional, periksa terlebih dahulu penyebut; kemudian hitung turunan dengan aturan hasil bagi dan cari batas pada R. Untuk trigonometri, gunakan batas |sin u| ≤ 1 dan |cos u| ≤ 1 hanya jika faktor lain yang muncul juga terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh. Untuk f(t,y) = √y pada R = [0,1] × [0,1], f kontinu, maka teorema kekontinuan menjamin keberadaan lokal bagi masalah nilai awal di titik dalam R yang sesuai. Namun f tidak Lipschitz terhadap y pada R: jika y<sub>1</sub> = h² dan y<sub>2</sub> = 0 dengan 0 &lt; h ≤ 1, maka |f(t,h²) − f(t,0)|/|h² − 0| = h/h² = 1/h, yang tak terbatas saat h → 0<sup>+</sup>.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi berdasarkan bentuk tidak menggantikan pemeriksaan pada R yang sebenarnya.</p>
  <h4>Keterkaitan</h4><p>Klasifikasi ini menyiapkan pemilihan wilayah aman dan estimasi turunan pada subbab C serta membantu mengenali singularitas pada subbab D. Kesimpulan yang diperoleh kemudian dimasukkan ke alur keputusan pada subbab E (Simmons, 2017).</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan semua fungsi rasional atau akar otomatis Lipschitz hanya karena kontinu pada sebagian domain.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan konstanta L optimal pada persegi panjang R</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan konstanta Lipschitz yang memadai dari konstanta terkecil yang mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas Lipschitz terhadap y secara dapat diperiksa, serta menjelaskan arti konstanta optimal pada wilayah tertentu.</p>
  <h4>Poin bahasan</h4><p>Jika f memiliki ∂f/∂y kontinu pada persegi panjang tertutup R, konstanta M = max<sub>(t,y)∈R</sub>|∂f/∂y(t,y)| adalah batas Lipschitz yang sah.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta optimal L<sub>*</sub> pada R berarti infimum seluruh L ≥ 0 yang memenuhi ketaksamaan Lipschitz untuk pasangan titik yang digunakan. Pada R kompak dengan ∂f/∂y kontinu, supremum turunan tercapai sehingga L<sub>*</sub> = max<sub>R</sub>|∂f/∂y|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung g(t,y) = ∂f/∂y(t,y). Tentukan batas atas terkecil yang mudah dihitung bagi |g| pada R; gunakan batas itu sebagai L. Untuk menguji apakah batas tersebut optimal, cari titik atau barisan titik yang mendekati nilai supremum |g|, atau hitung hasil bagi selisih secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh. Ambil f(t,y) = t y² pada R = [0,2] × [−1,3]. Turunannya ∂f/∂y = 2ty, sehingga nilai maksimum |2ty| pada R adalah 12, dicapai di (t,y) = (2,3). Maka L = 12 sah. Untuk membuktikan optimalitas, tetapkan t = 2 dan ambil y = 3, y<sub>2</sub> = 3 − h, dengan 0 &lt; h ≤ 4.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini berlaku pada R yang dinyatakan dan tidak otomatis menjadi batas global di luar R.</p>
  <h4>Keterkaitan</h4><p>Konstanta L memberi ukuran kuantitatif bagi syarat keunikan Picard–Lindelöf. Estimasi yang sama menjadi masukan bagi ketaksamaan Gronwall dalam pembahasan dependensi kontinu dan parametrik; pemilihan persegi panjang tetap harus menghormati domain f (Trench, 2013).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut suatu batas turunan sebagai konstanta optimal tanpa menunjukkan bahwa batas itu dapat didekati atau dicapai.</p>
  </details>
  <details>
  <summary><h3>D. Tanda bahaya singularitas di penyebut dan titik akar pecahan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyoroti titik tempat kekontinuan atau estimasi Lipschitz dapat gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi sejak awal singularitas yang menghalangi penerapan teorema standar pada lingkungan titik awal.</p>
  <h4>Poin bahasan</h4><p>Pada f yang memuat 1/q(t,y), titik q = 0 berada di luar domain rumus dan dapat menjadi penghalang kekontinuan atau keterbatasan turunan. Bahkan bila q tidak nol di setiap titik R, jika R mendekati himpunan q = 0, batas turunan bisa tidak seragam (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan singularitas penyebut adalah titik-titik yang memenuhi q(t,y) = 0 ketika rumus f memuat pembagian dengan q. Batas akar adalah himpunan g(t,y) = 0 untuk fungsi yang mengandung √g.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan domain sebelum menghitung turunan. Untuk pecahan, cari semua nol penyebut; jika R kompak dan penyebut kontinu serta tak pernah nol di R, maka min<sub>R</sub>|q| &gt; 0. Setelah itu, periksa apakah turunan terhadap y terbatas. Untuk akar, pisahkan wilayah g &gt; 0 dari batas g = 0; gunakan rumus turunan akar hanya pada wilayah pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh. Pertimbangkan f(t,y) = 1/√y untuk y &gt; 0. Pada R = [0,1] × [1,4], f kontinu, dan ∂f/∂y = −1/(2y<sup>3/2</sup>), sehingga |∂f/∂y| ≤ 1/2. Maka f Lipschitz terhadap y dengan L = 1/2 di R. Akan tetapi, bila wilayah diperluas hingga y = 0, f tidak terdefinisi di batas tersebut dan tidak memenuhi hipotesis kekontinuan pada persegi panjang itu.</p>
  <h4>Batas Cakupan</h4><p>Adanya singularitas pada rumus hanya menunjukkan bahwa teorema standar tidak dapat diterapkan langsung pada wilayah yang memuatnya; hal itu bukan putusan umum tentang keberadaan atau keunikan solusi.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan singularitas menentukan apakah persegi panjang untuk uji Lipschitz dapat dipilih di sekitar titik awal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap penyebut yang tidak nol di titik awal pasti tetap jauh dari nol pada seluruh R yang dipilih.</p>
  </details>
  <details>
  <summary><h3>E. Alur kerja ringkas menyimpulkan status keberadaan dan keunikan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan pemeriksaan lokal, estimasi Lipschitz, dan batas kesimpulan teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan urutan keputusan yang menghasilkan kesimpulan yang tepat dan tidak lebih kuat daripada hipotesisnya.</p>
  <h4>Poin bahasan</h4><p>Langkah pertama adalah menentukan domain dan memilih persegi panjang R di sekitar (t<sub>0</sub>,y<sub>0</sub>) yang berada di dalam domain f. Langkah kedua adalah memeriksa kekontinuan f pada R; jika kontinu, teorema Peano memberi setidaknya satu solusi lokal (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi lokal adalah fungsi terdiferensialkan yang memenuhi persamaan dan nilai awal pada suatu interval terbuka di sekitar t<sub>0</sub>. Solusi maksimal adalah solusi yang tidak dapat diperluas sebagai solusi pada interval yang lebih besar dalam domain persamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menyimpulkan keunikan, cari L sehingga |f(t,y<sub>1</sub>) − f(t,y<sub>2</sub>)| ≤ L|y<sub>1</sub> − y<sub>2</sub>| pada R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh. Untuk y′ = y, y(0) = y<sub>0</sub>, f(t,y) = y kontinu dan ∂f/∂y = 1, sehingga f Lipschitz terhadap y dengan L = 1 pada setiap persegi panjang. Picard–Lindelöf menjamin solusi lokal tunggal. Membandingkan data awal y<sub>0</sub> dan z<sub>0</sub>, solusi memenuhi |y(t) − z(t)| = |y<sub>0</sub> − z<sub>0</sub>|e<sup>t</sup> untuk t ≥ 0, sesuai batas Gronwall.</p>
  <h4>Batas Cakupan</h4><p>Alur ini tidak menggantikan pembuktian teorema dan tidak menentukan interval maksimal hanya dari pemeriksaan satu persegi panjang.</p>
  <h4>Keterkaitan</h4><p>Subbab A–D menyediakan seluruh bahan diagnostik untuk alur ini: kekontinuan, bentuk fungsi, konstanta Lipschitz, dan singularitas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang harus dihindari ialah menyimpulkan keunikan dari keberadaan, menyimpulkan tidak ada solusi ketika syarat teorema gagal, atau memperluas estimasi melampaui interval dan wilayah tempat hipotesisnya berlaku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum kajian keberadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kekeliruan yang sering muncul saat menerapkan teorema keberadaan dan keunikan solusi persamaan diferensial orde satu. Pembahasan dibatasi pada penafsiran asumsi, batas lokal, dan domain; metode memperoleh solusi eksak serta analisis garis fase bukan cakupan bab ini.</p>
  <details>
  <summary><h3>A. Mengira kekontinuan f saja sudah menjamin keunikan solusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan jaminan keberadaan dari jaminan keunikan dan menunjukkan mengapa kekontinuan saja tidak cukup untuk yang kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa kekontinuan fungsi ruas kanan f pada suatu lingkungan memberikan dasar bagi teorema keberadaan lokal Peano, tetapi tidak dengan sendirinya memastikan solusi awal tunggal.</p>
  <h4>Poin bahasan</h4><p>Persoalan nilai awal berbentuk y′ = f(t,y), y(t₀) = y₀. Jika f kontinu di sekitar (t₀,y₀), setidaknya ada solusi lokal berdasarkan teorema keberadaan Peano. Namun, lebih dari satu fungsi dapat memenuhi persamaan dan nilai awal yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f Lipschitz terhadap y pada suatu himpunan jika ada konstanta L ≥ 0 sehingga |f(t,y₁) − f(t,y₂)| ≤ L|y₁ − y₂| untuk semua pasangan titik yang relevan pada himpunan itu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dahulu apakah f kontinu di lingkungan data awal; hal ini mendukung keberadaan lokal, bukan keunikan. Berikutnya, uji Lipschitz terhadap y, misalnya melalui ketaksamaan langsung atau dengan memeriksa apakah ∂f/∂y kontinu dan terbatas pada suatu persegi panjang tertutup di sekitar data awal. Jika hipotesis Lipschitz terpenuhi, Picard–Lindelöf memberi keberadaan dan keunikan lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pertimbangkan y′ = √|y|, y(0) = 0. Fungsi f(t,y) = √|y| kontinu, tetapi bukan Lipschitz lokal terhadap y di sekitar 0.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menunjukkan kegagalan keunikan, bukan klasifikasi lengkap semua solusi atau analisis selang maksimalnya.</p>
  <h4>Keterkaitan</h4><p>Pembedaan antara keberadaan dan keunikan menjadi dasar untuk menilai klaim pada subbab berikutnya. Pemeriksaan Lipschitz juga berkaitan dengan batas pada persegi panjang yang dibahas pada subbab C dan E (Boyce et al., 2017).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan utama ialah mengubah pernyataan “ada solusi” menjadi “ada tepat satu solusi”.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan selang jaminan h lokal dengan selang maksimal eksak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan panjang selang yang dijamin teorema lokal dari seluruh selang tempat solusi dapat berlanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah penafsiran keliru bahwa batas waktu h yang diperoleh dari teorema lokal adalah titik akhir sebenarnya dari solusi.</p>
  <h4>Poin bahasan</h4><p>Ambil persegi panjang R = {(t,y): |t − t₀| ≤ a, |y − y₀| ≤ b}. Jika f kontinu di R dan |f(t,y)| ≤ M di R, teorema lokal memberi jaminan solusi setidaknya pada selang sekitar t₀ dengan panjang yang ditentukan oleh batas waktu a dan batas perubahan y, umumnya h = min(a,b/M) untuk M &gt; 0. Jaminan ini hanya menggunakan informasi di R.</p>
  <h4>Definisi &amp; notasi</h4><p>Selang keberadaan adalah selang tempat suatu solusi terdefinisi dan memenuhi persoalan nilai awal. Selang maksimal solusi adalah selang keberadaan yang tidak dapat diperluas lebih jauh sebagai solusi persoalan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan R terlebih dahulu, lalu cari M = sup<sub>(t,y)∈R</sub>|f(t,y)|. Untuk M &gt; 0, bandingkan a dengan b/M dan ambil h = min(a,b/M) sebagai batas jaminan standar. Jika M = 0, perubahan y yang dibatasi oleh estimasi tersebut tidak membatasi h melalui b/M; batas waktu yang tersedia tetap harus menghormati lingkungan waktu dan hipotesis teorema.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = y², y(0) = 1, pilih R dengan |t| ≤ 1 dan |y − 1| ≤ 1, sehingga 0 ≤ y ≤ 2. Di R, f kontinu dan M = 4, maka h = min(1,1/4) = 1/4. Nilai ini menjamin solusi lokal setidaknya untuk |t| ≤ 1/4 menurut batas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menggunakan solusi eksplisit hanya untuk memperjelas perbedaan antara jaminan lokal dan selang maksimal.</p>
  <h4>Keterkaitan</h4><p>Penentuan h bergantung pada batas M dan lebar vertikal b, sehingga perlu kehati-hatian dalam menghitung M sebagaimana dijelaskan pada subbab C. Perbedaan antara keberadaan lokal dan kelanjutan maksimal juga menjadi konteks pembahasan blow-up pada subbab D (Simmons, 2017).</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut h sebagai waktu blow-up atau sebagai panjang selang maksimal.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan syarat |y − y₀| ≤ b saat menghitung batas M</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan bahwa batas M harus dihitung pada persegi panjang yang ditentukan, termasuk batas vertikal terhadap y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan estimasi M sesuai dengan wilayah yang digunakan dalam teorema lokal.</p>
  <h4>Poin bahasan</h4><p>Persegi panjang R memuat sekaligus syarat waktu |t − t₀| ≤ a dan syarat keadaan |y − y₀| ≤ b. Konstanta M harus memenuhi |f(t,y)| ≤ M untuk setiap (t,y) di R. Batas yang terlalu kecil membuat perhitungan h = min(a,b/M) tidak sah, karena langkah teorema memerlukan kendali atas perubahan y di seluruh wilayah itu.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar setengah horizontal a membatasi t, sedangkan lebar setengah vertikal b membatasi y di sekitar nilai awal y₀. Batas M adalah konstanta nonnegatif yang mengendalikan besar laju perubahan |y′| = |f(t,y)| di seluruh R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kedua ketaksamaan pembentuk R sebelum mengestimasi f. Ganti |y − y₀| ≤ b dengan interval eksplisit y₀ − b ≤ y ≤ y₀ + b, lalu gunakan batas tersebut bersama batas t. Hitung atau estimasi supremum |f| pada seluruh wilayah. Setelah memperoleh M yang sah, gunakan h = min(a,b/M) untuk M &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = t + y, y(0) = 1, pilih R: |t| ≤ 1 dan |y − 1| ≤ 1. Maka 0 ≤ y ≤ 2 dan |f(t,y)| = |t + y| ≤ |t| + |y| ≤ 1 + 2 = 3, sehingga M = 3 adalah batas sah. Dengan a = 1 dan b = 1 diperoleh h = min(1,1/3) = 1/3. Mengambil M = 2 hanya karena f(0,1) = 1 atau karena menilai f di garis y = 1 tidak sah: misalnya pada (t,y) = (1,2), |f| = 3.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini hanya mengestimasi batas fungsi untuk menerapkan teorema keberadaan lokal. Tidak ditentukan selang maksimal solusi, dan tidak dibahas teknik memperoleh solusi eksak.</p>
  <h4>Keterkaitan</h4><p>Batas M menentukan salah satu masukan utama dalam jaminan h pada subbab B. Pemilihan R juga menentukan wilayah tempat asumsi kontinuitas dan kondisi Lipschitz harus diperiksa, termasuk pemeriksaan domain pada subbab E (Trench, 2013).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang sering luput ialah menyubstitusikan y = y₀ untuk seluruh persegi panjang, padahal y dapat berubah sebesar b ke kedua arah.</p>
  </details>
  <details>
  <summary><h3>D. Mengklaim solusi unik global untuk persamaan taklinear tanpa uji batas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa keunikan lokal tidak otomatis memberi keberadaan global pada seluruh waktu, terutama ketika solusi dapat mengalami blow-up.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan keunikan solusi selama solusi ada dari jaminan bahwa solusi ada untuk semua t.</p>
  <h4>Poin bahasan</h4><p>Jika f memenuhi syarat Picard–Lindelöf secara lokal, persoalan nilai awal memiliki solusi unik pada suatu lingkungan waktu awal. Pernyataan ini tidak menyatakan bahwa solusi dapat diperpanjang ke semua garis waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Keunikan global pada suatu selang berarti setiap solusi yang memenuhi data awal sama berimpit pada bagian bersama selang keberadaannya; istilah ini tidak dengan sendirinya menyatakan bahwa selang tersebut adalah seluruh ℝ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keteraturan f dan syarat keunikan lokal di sekitar titik awal. Sesudah itu, pisahkan pertanyaan apakah solusi unik dari pertanyaan apakah solusi dapat diperpanjang tanpa batas waktu. Untuk menilai keberadaan global, cari estimasi yang membatasi |y(t)| pada setiap selang waktu berhingga yang relevan atau gunakan kriteria kelanjutan yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = y², y(0) = 1, fungsi f(y) = y² memiliki turunan terhadap y sebesar 2y, yang kontinu; karena itu persoalan memiliki solusi unik lokal. Solusinya y(t) = 1/(1 − t), terdefinisi untuk t &lt; 1 dan memenuhi data awal. Saat t mendekati 1 dari kiri, y(t) menuju ∞, sehingga solusi tidak memiliki perpanjangan bernilai hingga melewati t = 1.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menunjukkan satu mekanisme kegagalan keberadaan global, yaitu blow-up berwaktu hingga.</p>
  <h4>Keterkaitan</h4><p>Perbedaan antara h lokal dan selang maksimal pada subbab B menjadi penting saat menilai kapan solusi dapat diteruskan. Keunikan lokal tetap bermakna pada selang keberadaan, meskipun selang maksimalnya terbatas (Ross, 1984).</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan “solusi unik” dengan “solusi ada untuk semua t”.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan nilai ∂f/∂y di luar domain R untuk mengklaim Lipschitz</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan bahwa uji turunan untuk kondisi Lipschitz harus berlaku pada wilayah yang benar-benar memuat pasangan titik yang dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penggunaan batas turunan dari luar domain yang relevan untuk menyimpulkan bahwa f Lipschitz pada R.</p>
  <h4>Poin bahasan</h4><p>Jika ∂f/∂y kontinu dan terbatas pada persegi panjang R, teorema nilai rata-rata memberi |f(t,y₁) − f(t,y₂)| ≤ L|y₁ − y₂| untuk pasangan (t,y₁) dan (t,y₂) yang terhubung oleh segmen vertikal di R, dengan L sebagai batas |∂f/∂y| pada R (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk R = {(t,y): |t − t₀| ≤ a, |y − y₀| ≤ b}, konstanta L yang digunakan dalam uji turunan harus memenuhi |∂f/∂y(t,y)| ≤ L pada R, atau pada wilayah yang mencakup semua segmen vertikal yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis domain f dan R secara eksplisit. Pastikan R berada dalam domain dan bahwa ∂f/∂y ada serta terbatas pada R. Bila batas turunan tersedia, gunakan L = sup<sub>R</sub>|∂f/∂y|, lalu terapkan teorema nilai rata-rata terhadap y dengan t tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil f(t,y) = 1/(1 − y) dengan domain y ≠ 1, dan R: |t| ≤ 1, |y| ≤ 1/2. Di R, |∂f/∂y| = 1/(1 − y)² ≤ 4, sehingga f Lipschitz terhadap y pada R dengan L = 4. Nilai turunan di y = 1 tidak dapat dipakai sebagai bagian dari pemeriksaan R: titik itu berada di luar R dan f bahkan tidak terdefinisi di sana.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini membatasi klaim Lipschitz pada R yang seluruhnya berada di domain f.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan domain melengkapi penghitungan M pada subbab C: keduanya harus dilakukan pada persegi panjang yang sama dengan wilayah penerapan teorema.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengutip turunan atau batasnya di titik yang tidak termasuk R untuk membenarkan kondisi pada R.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Iterasi Picard</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembentukan iterasi Picard untuk masalah nilai awal (MNA), pemeriksaan kecocokan dengan deret Taylor, serta verifikasi syarat awal dan batas galat. Pembahasan berfokus pada latihan dan pemeriksaan; metode solusi eksak, analisis garis fase, dan klasifikasi persamaan autonom tidak dibahas.</p>
  <details>
  <summary><h3>A. Latihan Picard pada MNA linear homogen dengan kondisi awal tak nol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membangun iterasi Picard untuk persamaan linear homogen dan memeriksa peran kondisi awal tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun beberapa aproksimasi berurutan bagi solusi MNA linear homogen, memahami bahwa setiap iterasi diperoleh dengan mengintegralkan fungsi pada iterasi sebelumnya, dan memverifikasi bahwa semua iterasi mempertahankan nilai awal.</p>
  <h4>Poin bahasan</h4><p>Untuk MNA y′ = f(t,y), y(t<sub>0</sub>) = y<sub>0</sub>, iterasi Picard dimulai dari φ<sub>0</sub>(t) = y<sub>0</sub> dan didefinisikan oleh φ<sub>n+1</sub>(t) = y<sub>0</sub> + ∫<sub>t₀</sub><sup>t</sup> f(s,φ<sub>n</sub>(s)) ds.</p>
  <h4>Definisi &amp; notasi</h4><p>φ<sub>n</sub> menyatakan aproksimasi Picard ke-n, bukan turunan ke-n. Dengan φ<sub>0</sub>(t) = 1, setiap iterasi berikutnya dihitung melalui φ<sub>n+1</sub>(t) = 1 + ∫<sub>0</sub><sup>t</sup> φ<sub>n</sub>(s) ds.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari φ<sub>0</sub>(t) = 1. Iterasi pertama ialah φ<sub>1</sub>(t) = 1 + ∫<sub>0</sub><sup>t</sup> 1 ds = 1 + t. Iterasi kedua ialah φ<sub>2</sub>(t) = 1 + ∫<sub>0</sub><sup>t</sup> (1+s) ds = 1 + t + t²/2. Iterasi ketiga ialah φ<sub>3</sub>(t) = 1 + ∫<sub>0</sub><sup>t</sup> (1+s+s²/2) ds = 1 + t + t²/2 + t³/6.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bagi MNA y′ = y, y(0) = 1, sampai iterasi ketiga diperoleh φ<sub>0</sub> = 1, φ<sub>1</sub> = 1+t, φ<sub>2</sub> = 1+t+t²/2, dan φ<sub>3</sub> = 1+t+t²/2+t³/6. Setiap fungsi memenuhi φ<sub>n</sub>(0) = 1. Latihan terarah: untuk y′ = 2y, y(0) = 3, hitung φ<sub>1</sub> dan φ<sub>2</sub> dari φ<sub>0</sub> = 3; periksa bahwa keduanya bernilai 3 saat t = 0. (Boyce et al., 2017)</p>
  <h4>Batas Cakupan</h4><p>Latihan membatasi diri pada pembentukan iterasi dan pemeriksaan suku awal; rumus umum hasil iterasi tidak dimaksudkan sebagai pembahasan metode penyelesaian eksak persamaan linear.</p>
  <h4>Keterkaitan</h4><p>Prosedur ini menerapkan definisi Picard secara langsung dan menjadi dasar untuk membandingkan iterasi pada persamaan takhomogen dan taklinear dalam subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari meliputi menghilangkan konstanta y<sub>0</sub>, mengintegralkan terhadap t tetapi mengganti batas dengan variabel yang tidak konsisten, serta menganggap φ<sub>n</sub> sebagai turunan solusi.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Picard pada MNA linear takhomogen sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana suku takhomogen masuk ke dalam setiap langkah iterasi dan memengaruhi aproksimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung iterasi Picard untuk MNA linear takhomogen sederhana, membedakan kontribusi suku y dan suku bebas, serta memeriksa kondisi awal pada hasilnya.</p>
  <h4>Poin bahasan</h4><p>Gunakan MNA y′ = y + 1, y(0) = 0. Persamaan ini takhomogen karena ruas kanan memuat suku konstan 1. Pemetaan Picard-nya adalah φ<sub>n+1</sub>(t) = ∫<sub>0</sub><sup>t</sup>(φ<sub>n</sub>(s)+1) ds, dengan tebakan awal φ<sub>0</sub>(t) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku φ<sub>n</sub>(s) berasal dari bagian yang bergantung pada keadaan, sedangkan 1 adalah suku pemaksa takhomogen. Keduanya harus dimasukkan ke integran pada setiap langkah. Nilai awal nol dipakai sebagai fungsi awal konstan, bukan sebagai pernyataan bahwa solusi harus tetap nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pertama memberi φ<sub>1</sub>(t) = ∫<sub>0</sub><sup>t</sup>(0+1) ds = t. Langkah kedua memberi φ<sub>2</sub>(t) = ∫<sub>0</sub><sup>t</sup>(s+1) ds = t+t²/2. Langkah ketiga memberi φ<sub>3</sub>(t) = ∫<sub>0</sub><sup>t</sup>(s+s²/2+1) ds = t+t²/2+t³/6. Jadi, hingga iterasi ketiga, koefisien suku-sukunya sama dengan bagian takkonstan deret e<sup>t</sup>−1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk iterasi kedua, integran ialah φ<sub>1</sub>(s)+1 = s+1, sehingga hasil integralnya t+t²/2 dan φ<sub>2</sub>(0)=0. Latihan terarah: bagi y′ = 2y+1, y(0)=0, gunakan φ<sub>0</sub>=0 untuk menghitung φ<sub>1</sub> dan φ<sub>2</sub>; tuliskan integran yang dipakai pada masing-masing langkah dan verifikasi nilai di t=0. (Simmons, 2017)</p>
  <h4>Batas Cakupan</h4><p>Fokusnya ialah dampak suku takhomogen pada rekursi Picard; pembahasan tidak mencakup teknik khusus untuk memperoleh solusi eksak atau klasifikasi umum persamaan linear.</p>
  <h4>Keterkaitan</h4><p>Contoh ini memperluas latihan homogen pada subbab A: fungsi awal tetap ditentukan oleh kondisi awal, tetapi integran kini memuat tambahan suku bebas.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan suku 1 dari integran, menambahkan konstanta integrasi yang terpisah dari rumus integral tentu, atau memakai φ<sub>n+1</sub> di dalam integran yang seharusnya memuat φ<sub>n</sub>.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Picard dua sampai tiga langkah pada MNA taklinear</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih substitusi fungsi iterasi ke dalam ruas kanan taklinear dengan perhitungan polinomial yang dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rekursi Picard pada MNA taklinear, menghitung dua hingga tiga langkah tanpa mengabaikan hasil kali suku, dan memastikan kondisi awal tetap terpenuhi.</p>
  <h4>Poin bahasan</h4><p>Ambil y′ = y², y(0) = 1, sehingga φ<sub>n+1</sub>(t) = 1 + ∫<sub>0</sub><sup>t</sup>φ<sub>n</sub>(s)² ds. Berbeda dari kasus linear, integran diperoleh dengan menguadratkan seluruh polinom iterasi sebelumnya. Ketelitian pengembangan kuadrat menentukan koefisien pada iterasi berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>φ<sub>0</sub>(t)=1 merupakan tebakan konstan yang cocok dengan nilai awal. Simbol s adalah variabel integrasi sementara; setelah integrasi, hasilnya ditulis kembali sebagai fungsi t. Iterasi ke-n selalu dibentuk dari kuadrat φ<sub>n−1</sub>, bukan dari kuadrat φ<sub>n</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iterasi pertama adalah φ<sub>1</sub>(t)=1+∫<sub>0</sub><sup>t</sup>1 ds=1+t. Iterasi kedua adalah φ<sub>2</sub>(t)=1+∫<sub>0</sub><sup>t</sup>(1+s)² ds=1+t+t²+t³/3. Untuk iterasi ketiga, kuadrat yang diperlukan ialah φ<sub>2</sub>(s)² = 1+2s+3s²+(8/3)s³+(5/3)s⁴+(2/3)s⁵+(1/9)s⁶. Maka φ<sub>3</sub>(t)=1+t+t²+t³+(2/3)t⁴+(1/3)t⁵+(1/9)t⁶+t⁷/63.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: koefisien s³ pada φ<sub>2</sub>(s)² berasal dari 2s·s² dan 2·(s³/3), sehingga nilainya 2+2/3=8/3; setelah diintegralkan, kontribusinya pada φ<sub>3</sub> ialah (2/3)t⁴. Latihan terarah: untuk y′=y², y(0)=2, hitung φ<sub>1</sub> dan φ<sub>2</sub> dengan φ<sub>0</sub>=2, lalu uji bahwa φ<sub>1</sub>(0)=φ<sub>2</sub>(0)=2. (Trench, 2013)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan berhenti pada iterasi yang ditetapkan dan tidak mengklaim bahwa polinom iterasi merupakan solusi eksak pada seluruh selang waktu.</p>
  <h4>Keterkaitan</h4><p>Latihan ini memperlihatkan bahwa rumus rekursi yang sama berlaku pada ruas kanan taklinear, sementara aljabar substitusi menjadi lebih rumit.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah menguadratkan suku secara tidak lengkap, salah menggabungkan suku dengan pangkat sama, atau mengintegralkan s<sup>k</sup> tanpa membagi koefisiennya dengan k+1.</p>
  </details>
  <details>
  <summary><h3>D. Latihan memeriksa kesesuaian suku awal dengan ekspansi deret Taylor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan turunan berulang dan iterasi Picard sebagai dua pemeriksaan silang bagi koefisien awal suatu aproksimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kecocokan suku awal hasil iterasi dengan ekspansi Taylor solusi di sekitar kondisi awal, tanpa mencampuradukkan pemeriksaan lokal ini dengan pembuktian konvergensi global.</p>
  <h4>Poin bahasan</h4><p>Pilih MNA y′=ty, y(0)=2. Dari persamaan, y′(0)=0. Dengan mendiferensialkan y′=ty, diperoleh y″=y+ty′, sehingga y″(0)=2. Diferensiasi sekali lagi memberi y‴=2y′+ty″, sehingga y‴(0)=0. Karena itu, suku Taylor sampai derajat empat dapat dibandingkan dengan suku-suku awal iterasi Picard.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinom Taylor berderajat m di sekitar t=0 ialah ∑<sub>k=0</sub><sup>m</sup> y<sup>(k)</sup>(0)t<sup>k</sup>/k!. y<sup>(k)</sup>(0) adalah nilai turunan ke-k solusi pada kondisi awal. Deret Taylor dipakai di sini untuk memeriksa koefisien, bukan sebagai definisi iterasi Picard.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunan keempat memenuhi y⁽⁴⁾=3y″+ty‴, sehingga y⁽⁴⁾(0)=6. Polinom Taylor hingga derajat empat adalah 2+0t+(2/2!)t²+0t³+(6/4!)t⁴=2+t²+t⁴/4. Sekarang mulai Picard dengan φ<sub>0</sub>=2. Diperoleh φ<sub>1</sub>(t)=2+∫<sub>0</sub><sup>t</sup>2s ds=2+t², lalu φ<sub>2</sub>(t)=2+∫<sub>0</sub><sup>t</sup>s(2+s²) ds=2+t²+t⁴/4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: koefisien t⁴ dari iterasi kedua berasal dari ∫<sub>0</sub><sup>t</sup>s·s² ds=t⁴/4, sama dengan y⁽⁴⁾(0)/4!=6/24. Latihan terarah: untuk y′=ty, y(0)=3, hitung φ<sub>1</sub> dan φ<sub>2</sub>, lalu tentukan koefisien t² dan t⁴ dari keduanya dan cocokkan dengan turunan solusi yang diperoleh melalui diferensiasi persamaan. (Ross, 1984)</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan dibatasi pada koefisien awal dan turunan di titik awal; tidak dibahas radius konvergensi deret Taylor ataupun cara menyelesaikan persamaan secara eksak.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi latihan polinomial pada A–C dengan pemeriksaan independen atas suku-suku awal.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan faktor k!</p>
  </details>
  <details>
  <summary><h3>E. Rubrik verifikasi syarat awal dan batas galat tiap iterasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan pemeriksaan sistematis terhadap nilai awal, rekursi, dan batas galat yang berlaku pada selang tempat syarat Lipschitz dan batas fungsi dipenuhi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah perhitungan iterasi memenuhi kondisi awal dan rumus Picard, serta menggunakan estimasi galat yang sah dengan menyatakan asumsi dan selang berlakunya.</p>
  <h4>Poin bahasan</h4><p>Misalkan f kontinu pada persegi panjang D = {|t−t<sub>0</sub>|≤a, |y−y<sub>0</sub>|≤b} dan memenuhi syarat Lipschitz terhadap y dengan konstanta L (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah batas atas bagi |f| pada D, L adalah konstanta Lipschitz, dan h adalah setengah panjang selang yang ditinjau di sekitar t<sub>0</sub>. Selisih iterasi berturutan adalah φ<sub>n</sub>−φ<sub>n−1</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rubrik pemeriksaan: pertama, catat φ<sub>0</sub>=y<sub>0</sub> dan pastikan semua iterasi memenuhi φ<sub>n</sub>(t<sub>0</sub>)=y<sub>0</sub>. Kedua, substitusikan φ<sub>n</sub> ke dalam integran f(s,φ<sub>n</sub>(s)) untuk membentuk φ<sub>n+1</sub>, lalu evaluasi integral tentu dengan variabel dan batas yang konsisten. Ketiga, pastikan iterasi tetap di daerah D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk y′=y, y(0)=1 pada 0≤t≤h, ambil D yang memuat iterasi dan solusi, M sebagai batas |y| pada D, serta L=1. Batas selisih iterasi pertama ialah |φ<sub>1</sub>−φ<sub>0</sub>|≤Mt; batas selisih kedua ialah |φ<sub>2</sub>−φ<sub>1</sub>|≤Mt²/2.</p>
  <h4>Batas Cakupan</h4><p>Estimasi tidak boleh digunakan di luar daerah tempat f terbatas dan Lipschitz, atau sebelum iterasi dipastikan tetap berada di daerah itu.</p>
  <h4>Keterkaitan</h4><p>Rubrik ini menggabungkan perhitungan pada A–D dengan syarat yang menopang keberadaan dan keunikan lokal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan batas selisih dua iterasi dengan galat total, menggunakan L atau M tanpa menyatakan daerah berlakunya, atau mengklaim batas numerik tanpa memeriksa bahwa iterasi tetap berada di D.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Uji Lipschitz</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan syarat Lipschitz untuk menilai keberadaan dan keunikan solusi, termasuk batas selang yang dijamin teorema serta ketepatan argumen kuantitatif. Pembahasan dibatasi pada latihan uji dan penalarannya; metode khusus untuk memperoleh solusi eksak serta analisis garis fase tidak dibahas.</p>
  <details>
  <summary><h3>A. Latihan menentukan M, L, dan h pada persegi panjang tertutup R</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih perhitungan batas fungsi, konstanta Lipschitz, dan panjang selang lokal dari data pada persegi panjang tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan konstanta M dan L yang memenuhi hipotesis teorema Picard–Lindelöf pada suatu persegi panjang R, lalu menghitung panjang selang h yang dijamin untuk masalah nilai awal.</p>
  <h4>Poin bahasan</h4><p>Untuk persamaan y′ = f(t,y) dengan data y(t<sub>0</sub>) = y<sub>0</sub>, gunakan persegi panjang R = [t<sub>0</sub> − a, t<sub>0</sub> + a] × [y<sub>0</sub> − b, y<sub>0</sub> + b], dengan a,b &gt; 0. Jika f kontinu di R, ambil M sebagai batas atas |f| di R (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta M memenuhi |f(t,y)| ≤ M untuk semua (t,y) ∈ R. Konstanta L memenuhi |f(t,y<sub>1</sub>) − f(t,y<sub>2</sub>)| ≤ L|y<sub>1</sub> − y<sub>2</sub>| untuk setiap t dan y<sub>1</sub>, y<sub>2</sub> yang titik-titiknya berada pada R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pertama, periksa kontinuitas f dan ∂f/∂y pada R. Langkah kedua, cari batas atas M dan L yang benar-benar berlaku di seluruh R; nilai maksimum tidak wajib dihitung jika batas atas yang lebih sederhana sudah terbukti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pertimbangkan y′ = t + y, y(0) = 1, pada R = [−1,1] × [0,2]. Karena |t + y| ≤ |t| + |y| ≤ 1 + 2 = 3, dapat diambil M = 3. Selain itu, |f(t,y<sub>1</sub>) − f(t,y<sub>2</sub>)| = |y<sub>1</sub> − y<sub>2</sub>|, sehingga L = 1. Di sini a = 1 dan b = 1, jadi h = min(1,1/3) = 1/3. Teorema menjamin solusi unik setidaknya untuk −1/3 ≤ t ≤ 1/3.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini hanya memberikan jaminan lokal dari batas pada satu persegi panjang.</p>
  <h4>Keterkaitan</h4><p>Latihan ini menjadi dasar bagi uji kegagalan Lipschitz pada subbab B dan penalaran tentang perpotongan solusi pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan yang kerap muncul ialah menghitung M hanya pada kurva solusi, bukan pada seluruh R; mengabaikan bahwa L harus seragam terhadap t; atau menggunakan nilai turunan parsial di satu titik sebagai konstanta Lipschitz pada seluruh persegi panjang.</p>
  </details>
  <details>
  <summary><h3>B. Latihan membuktikan kegagalan kondisi Lipschitz di titik singular</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembuktian kegagalan syarat Lipschitz lokal dan membedakannya dari kegagalan kontinuitas atau ketiadaan solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah suatu fungsi ruas kanan Lipschitz terhadap y di sekitar titik awal, serta menyimpulkan secara tepat apa yang dapat dan tidak dapat disimpulkan ketika syarat tersebut gagal (Trench, 2013).</p>
  <h4>Poin bahasan</h4><p>Uji Lipschitz lokal meminta keberadaan lingkungan titik dan suatu konstanta L &lt; ∞ sehingga ketaksamaan Lipschitz berlaku untuk setiap pasangan nilai y dalam lingkungan itu. Untuk menunjukkan kegagalan, cukup membuktikan bahwa tidak ada L seragam pada setiap lingkungan yang memuat titik singular (Trench, 2013) (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f(t,y) Lipschitz lokal terhadap y di sekitar (t<sub>0</sub>,y<sub>0</sub>) apabila ada lingkungan yang memuat titik tersebut dan konstanta L sehingga |f(t,y<sub>1</sub>) − f(t,y<sub>2</sub>)| ≤ L|y<sub>1</sub> − y<sub>2</sub>| untuk semua pasangan yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f dapat diturunkan terhadap y, ketakberhinggaan ∂f/∂y dekat titik belum selalu cukup sebagai bukti langsung tanpa alasan tambahan. Cara yang kuat adalah memilih pasangan y<sub>1</sub>,y<sub>2</sub> yang mendekati titik singular dan menunjukkan bahwa rasio |f(t,y<sub>1</sub>) − f(t,y<sub>2</sub>)|/|y<sub>1</sub> − y<sub>2</sub>| tidak terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(t,y) = |y|<sup>1/3</sup> kontinu, termasuk di y = 0. Untuk y<sub>1</sub> = ε &gt; 0 dan y<sub>2</sub> = 0, rasio Lipschitz adalah |ε<sup>1/3</sup> − 0|/|ε − 0| = ε<sup>−2/3</sup>. Ketika ε → 0<sup>+</sup>, rasio menuju ∞; karena ε dapat dipilih di dalam setiap lingkungan y = 0, fungsi itu tidak Lipschitz lokal terhadap y di titik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini tidak menyatakan bahwa setiap fungsi yang gagal Lipschitz menghasilkan banyak solusi.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menghubungkan uji rasio dengan peran Lipschitz dalam keunikan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa solusi tidak ada hanya karena Lipschitz gagal. Jangan pula menyatakan fungsi tidak kontinu: |y|<sup>1/3</sup> justru kontinu di nol.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menguji apakah dua kurva solusi boleh bersinggungan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penggunaan keunikan untuk menilai perpotongan dan persinggungan dua solusi pada masalah nilai awal yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan dua kurva solusi dari persamaan diferensial orde satu dapat bertemu atau bersinggungan, dengan membedakan persamaan yang memenuhi keunikan lokal dari persamaan yang tidak memenuhi hipotesisnya.</p>
  <h4>Poin bahasan</h4><p>Jika ruas kanan memenuhi syarat keunikan lokal di sekitar titik perpotongan, kedua solusi yang melalui titik itu harus sama pada suatu lingkungan waktu titik tersebut. Pada interval bersama yang terhubung, penerapan keunikan secara berulang mencegah dua solusi berbeda terpisah setelah bertemu (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua solusi y<sub>1</sub> dan y<sub>2</sub> berpotongan pada t<sub>*</sub> jika y<sub>1</sub>(t<sub>*</sub>) = y<sub>2</sub>(t<sub>*</sub>). Keduanya bersinggungan di sana apabila selain memiliki nilai yang sama, kemiringannya juga sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji kemungkinan perpotongan, tetapkan keadaan bersama y<sub>*</sub> = y<sub>1</sub>(t<sub>*</sub>) = y<sub>2</sub>(t<sub>*</sub>). Jika f Lipschitz lokal terhadap y di sekitar (t<sub>*</sub>,y<sub>*</sub>), masalah nilai awal dengan data y(t<sub>*</sub>) = y<sub>*</sub> memiliki solusi lokal unik. Kedua kurva harus cocok di sekitar t<sub>*</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh unik: y′ = y. Fungsi ruas kanan f(t,y) = y Lipschitz global terhadap y dengan L = 1. Dua solusi yang memiliki nilai sama pada t<sub>*</sub> menyelesaikan masalah nilai awal yang sama; oleh keunikan keduanya identik pada interval bersama. Jadi dua solusi berbeda tidak dapat berpotongan di sana. Contoh tanpa keunikan: y′ = 3|y|<sup>2/3</sup>.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan “tidak dapat berpotongan” berlaku pada interval bersama dan di wilayah tempat syarat keunikan lokal berlaku.</p>
  <h4>Keterkaitan</h4><p>Argumen ini menerapkan langsung makna keunikan dari teorema Picard–Lindelöf.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap kesamaan kemiringan saja membuktikan bahwa dua kurva sama; banyak kurva dapat memiliki nilai dan turunan sama di satu titik.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menentukan selang keberadaan global pada ODE linear</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penggunaan kontinuitas koefisien untuk menentukan selang keberadaan dan keunikan global bagi masalah nilai awal linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan selang tempat solusi masalah nilai awal linear orde satu dijamin ada dan unik, serta mengenali bagaimana singularitas koefisien dapat membatasi kesimpulan global.</p>
  <h4>Poin bahasan</h4><p>Tuliskan persamaan linear sebagai y′ = a(t)y + g(t). Jika a dan g kontinu pada suatu interval I yang memuat t<sub>0</sub>, ruas kanan kontinu dan Lipschitz global terhadap y pada interval itu: untuk semua t ∈ I, selisih nilai ruas kanan pada y<sub>1</sub> dan y<sub>2</sub> sama dengan |a(t)||y<sub>1</sub> − y<sub>2</sub>| (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>Selang keberadaan global relatif terhadap domain koefisien berarti solusi terdefinisi pada seluruh interval I tempat a dan g kontinu, bukan otomatis pada seluruh garis real.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertama, tentukan domain bersama tempat a(t) dan g(t) kontinu. Kedua, periksa bahwa f(t,y) = a(t)y + g(t) Lipschitz terhadap y dengan konstanta L<sub>J</sub> = sup<sub>t∈J</sub>|a(t)| pada setiap subinterval kompak J di dalam domain. Ketiga, simpulkan keberadaan dan keunikan pada seluruh komponen interval domain yang memuat t<sub>0</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y′ = [1/(1 + t²)]y + sin t, y(0) = 0. Fungsi a(t) = 1/(1 + t²) dan g(t) = sin t kontinu untuk semua t ∈ ℝ. Untuk setiap interval kompak J, L<sub>J</sub> = sup<sub>t∈J</sub>1/(1 + t²) ≤ 1, sehingga syarat lokal keunikan berlaku di seluruh garis real.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini menggunakan keteraturan koefisien, bukan perhitungan solusi eksplisit.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan uji Lipschitz pada bentuk linear dan membedakan jaminan lokal dari kesimpulan global.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan “koefisien kontinu pada interval yang memuat data awal” dengan “koefisien kontinu pada seluruh ℝ”.</p>
  </details>
  <details>
  <summary><h3>E. Rubrik koreksi ketepatan ketaksamaan dan kuantifier</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan rubrik untuk memeriksa apakah bukti Lipschitz dan kesimpulan keberadaan atau keunikan menyatakan ketaksamaan serta kuantifier secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai argumen secara konsisten berdasarkan ketepatan domain, konstanta, urutan kuantifier, dan kekuatan kesimpulan. Rubrik ini ditujukan untuk koreksi latihan, bukan untuk menggantikan pembuktian teorema.</p>
  <h4>Poin bahasan</h4><p>Pernyataan Lipschitz bukan sekadar klaim bahwa f “cukup teratur”; ia harus menyebut domain, variabel yang dibandingkan, serta konstanta seragam. Untuk keberadaan Picard–Lindelöf, perlu kontinuitas f dan syarat Lipschitz lokal terhadap y di lingkungan data awal (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantifier utama syarat Lipschitz lokal dapat dibaca: terdapat lingkungan yang sesuai dan terdapat L ≥ 0 sehingga untuk setiap t serta setiap pasangan y<sub>1</sub>, y<sub>2</sub> pada lingkungan tersebut berlaku |f(t,y<sub>1</sub>) − f(t,y<sub>2</sub>)| ≤ L|y<sub>1</sub> − y<sub>2</sub>|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rubrik 10 poin: (1) 2 poin untuk menyatakan domain atau lingkungan yang tepat; (2) 2 poin untuk menulis ketaksamaan dengan variabel yang benar; (3) 2 poin untuk memberikan konstanta L yang seragam dan membuktikannya; (4) 2 poin untuk menyebut hipotesis kontinuitas atau keteraturan yang diperlukan; (5) 2 poin untuk menyatakan kesimpulan dengan kekuatan dan selang yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penilaian: seorang siswa menyatakan untuk f(t,y) = t + y pada R = [−1,1] × [0,2] bahwa |f(t,y<sub>1</sub>) − f(t,y<sub>2</sub>)| = |y<sub>1</sub> − y<sub>2</sub>| ≤ 1|y<sub>1</sub> − y<sub>2</sub>| untuk setiap t ∈ [−1,1] dan y<sub>1</sub>,y<sub>2</sub> ∈ [0,2]. Ini membuktikan L = 1 secara seragam; f juga kontinu.</p>
  <h4>Batas Cakupan</h4><p>Rubrik menilai kebenaran logika dan ketaksamaan, bukan kerapian aljabar atau pemilihan metode penyelesaian persamaan.</p>
  <h4>Keterkaitan</h4><p>Rubrik merangkum keterampilan dari subbab A sampai D: batas pada persegi panjang, uji kegagalan Lipschitz, implikasi keunikan, dan pembatasan selang global.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan paling penting ialah membiarkan L bergantung pada y<sub>1</sub> atau y<sub>2</sub> tanpa batas seragam; membuktikan ketaksamaan hanya untuk satu pasangan; menukar kontinuitas dengan Lipschitz; dan menyebut selang lokal sebagai selang maksimal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Soal Cerita Jaminan Solusi Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teorema keberadaan dan keunikan pada model pendinginan, pencampuran, serta tangki bocor, lalu membedakan kegagalan syarat Lipschitz dari kegagalan keunikan yang sesungguhnya. Pembahasan dibatasi pada model orde satu dan makna fisiknya, bukan metode solusi eksak umum atau analisis garis fase.</p>
  <details>
  <summary><h3>A. Pemodelan pendinginan dan pencampuran dengan jaminan solusi unik global</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membangun model pendinginan dan pencampuran yang ruas kanannya Lipschitz serta menjelaskan jaminan solusi unik untuk semua waktu operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan soal cerita sebagai masalah nilai awal, memeriksa syarat Picard–Lindelöf, dan menunjukkan bagaimana batas waktu operasi ditentukan oleh asumsi model serta keterbatasan fisik.</p>
  <h4>Poin bahasan</h4><p>Pada pendinginan Newton, suhu benda T(t) di lingkungan bersuhu tetap T<sub>a</sub> dimodelkan oleh T′ = −k(T − T<sub>a</sub>), dengan k &gt; 0 dan T(0) = T<sub>0</sub> (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal berbentuk x′ = f(t,x), x(t<sub>0</sub>) = x<sub>0</sub>. Syarat Lipschitz lokal terhadap x berarti pada lingkungan yang ditinjau terdapat L ≥ 0 sehingga |f(t,x<sub>1</sub>) − f(t,x<sub>2</sub>)| ≤ L|x<sub>1</sub> − x<sub>2</sub>|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendinginan, f(t,T) = −k(T − T<sub>a</sub>) memiliki konstanta Lipschitz k terhadap T. Maka untuk setiap data awal terdapat solusi lokal unik. Karena ruas kanan linear dan tidak meledak dalam waktu berhingga, solusi berlanjut untuk semua t ≥ 0. Untuk pencampuran, c′ = (q/V)(c<sub>in</sub> − c) dengan q/V konstan; ruas kanan memiliki konstanta Lipschitz q/V.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil T<sub>a</sub> = 20 °C, k = 0,1 menit<sup>−1</sup>, dan T(0) = 80 °C. Persamaan T′ = −0,1(T − 20) memiliki ruas kanan Lipschitz global dengan L = 0,1. Solusi adalah T(t) = 20 + 60e<sup>−0,1t</sup>, sehingga solusi unik ada untuk setiap t ≥ 0 dan tetap berhingga.</p>
  <h4>Batas Cakupan</h4><p>Jaminan global di sini bergantung pada bentuk model linear, parameter konstan, dan domain keadaan yang tidak membatasi solusi.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menjadi tolok ukur bagi model tangki bocor pada subbab berikutnya: ruas kanan Lipschitz memberi jaminan langsung, sedangkan hukum akar kuadrat gagal memenuhi syarat itu di dasar tangki.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan solusi global hanya dari keberadaan dan keunikan lokal.</p>
  </details>
  <details>
  <summary><h3>B. Pemodelan tangki bocor hukum Torricelli di dekat dasar h = 0</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memodelkan penurunan tinggi air menurut hukum Torricelli dan memeriksa perilaku ruas kanan pada batas kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan laju keluarnya air dengan persamaan h′ = −k√h, menetapkan domain fisik yang tepat, dan mengidentifikasi mengapa teorema Picard–Lindelöf tidak langsung berlaku di h = 0.</p>
  <h4>Poin bahasan</h4><p>Untuk tangki dengan geometri tetap, luas penampang tangki A dan lubang a dianggap konstan, sedangkan kecepatan keluarnya air sebanding dengan √(2gh). Setelah neraca volume dan konstanta geometri digabungkan, tinggi air memenuhi h′ = −k√h, dengan k &gt; 0 dan h ≥ 0 (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>h(t) menyatakan tinggi kolom air, k adalah konstanta positif yang merangkum gravitasi dan geometri, dan t<sub>0</sub> adalah waktu pengamatan awal. Fungsi f(h) = −k√h kontinu pada h ≥ 0, tetapi turunannya f′(h) = −k/(2√h) tidak terbatas saat h → 0<sup>+</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk h<sub>0</sub> &gt; 0, pemisahan variabel selama h &gt; 0 memberi ∫<sub>h₀</sub><sup>h(t)</sup> dh/√h = −k∫<sub>t₀</sub><sup>t</sup> ds, sehingga 2√h(t) = 2√h<sub>0</sub> − k(t − t<sub>0</sub>). Dengan demikian, sebelum mencapai dasar, h(t) = (√h<sub>0</sub> − k(t − t<sub>0</sub>)/2)<sup>2</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika k = 0,4 m<sup>1/2</sup>/menit dan h(0) = 1 m, maka untuk 0 ≤ t ≤ 5 menit diperoleh h(t) = (1 − 0,2t)<sup>2</sup> m. Pada t = 5 menit, h = 0. Tepat sebelum saat itu, h′ = −0,4√h; pada saat kosong, ruas kanan tetap terdefinisi dan bernilai nol.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan lubang terbuka, geometri tetap, cairan tak termampatkan, dan tidak ada aliran masuk.</p>
  <h4>Keterkaitan</h4><p>Ketidak-Lipschitz-an di h = 0 berarti teorema keunikan standar tidak dapat digunakan langsung pada titik tersebut, tetapi hal itu sendiri belum membuktikan bahwa ada lebih dari satu solusi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap f′ yang tak terbatas otomatis berarti solusi tidak unik. Jangan pula menggunakan rumus kuadrat tanpa membatasi waktu berlakunya atau mengizinkan h menjadi negatif.</p>
  </details>
  <details>
  <summary><h3>C. Analisis mengapa tangki dapat kosong dalam waktu berhingga</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung waktu pengosongan dan menjelaskan selang maksimal serta kelanjutan solusi pada keadaan kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa tinggi air mencapai nol pada waktu berhingga, lalu membedakan waktu kejadian fisik itu dari kegagalan keberadaan solusi matematis.</p>
  <h4>Poin bahasan</h4><p>Untuk h<sub>0</sub> &gt; 0 pada waktu t<sub>0</sub>, solusi positif memenuhi h(t) = (√h<sub>0</sub> − k(t − t<sub>0</sub>)/2)<sup>2</sup>. Waktu pengosongan adalah T = t<sub>0</sub> + 2√h<sub>0</sub>/k. Pada selang [t<sub>0</sub>, T], tinggi tetap nonnegatif dan menurun (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Selang maksimal bagi suatu solusi ialah selang terhubung terbesar tempat solusi memenuhi persamaan dan tetap berada dalam domain model. Dalam domain D = [0,∞), solusi dari h<sub>0</sub> lebih dari 0 mencapai batas domain pada T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa kelanjutan, substitusikan h(t) = 0 setelah T: turunan di sisi kanan adalah nol dan −k√0 = 0, sehingga persamaan terpenuhi. Di T, turunan dari rumus sebelum T juga mendekati nol, sebab h′ = −k(√h<sub>0</sub> − k(t − t<sub>0</sub>)/2) → 0 saat t → T<sup>−</sup>. Jadi sambungan dengan solusi konstan adalah solusi terdiferensialkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk h<sub>0</sub> = 1 m, k = 0,4 m<sup>1/2</sup>/menit, dan t<sub>0</sub> = 0, waktu pengosongan T = 2(1)/0,4 = 5 menit. Solusi h(t) = (1 − 0,2t)<sup>2</sup> untuk 0 ≤ t ≤ 5, lalu h(t) = 0 untuk t ≥ 5. Sambungan ini memenuhi persamaan pada kedua bagian dan di t = 5.</p>
  <h4>Batas Cakupan</h4><p>Kelanjutan konstan sesudah T adalah kelanjutan matematis model tanpa aliran masuk; secara fisik, tinggi nol berarti tidak ada lagi cairan yang dapat keluar.</p>
  <h4>Keterkaitan</h4><p>Hasil ini memperjelas bahwa pengosongan dalam waktu berhingga bukan blow-up: h tetap terbatas dan justru mencapai batas bawah domain.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut T sebagai waktu blow-up; blow-up biasanya berarti besaran solusi menjadi tak terbatas, sedangkan di sini h → 0.</p>
  </details>
  <details>
  <summary><h3>D. Revisi batas domain agar solusi tetap unik selama operasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara menyatakan ulang domain dan fase operasi supaya jaminan keunikan digunakan pada bagian model yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pilihan pemodelan yang konsisten ketika tangki mendekati kosong, serta menjelaskan batas klaim teorema keberadaan dan keunikan pada domain yang bukan lingkungan terbuka penuh.</p>
  <h4>Poin bahasan</h4><p>Untuk fase pengosongan dengan h<sub>0</sub> &gt; 0, domain operasional dapat dibatasi pada h ≥ h<sub>min</sub> &gt; 0. Pada domain ini, turunan −k/(2√h) terbatas, sehingga ruas kanan Lipschitz lokal dan solusi unik sampai waktu ketika h mencapai h<sub>min</sub> (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>h<sub>min</sub> adalah tinggi minimum yang masih dianggap layak untuk operasi, sedangkan t<sub>min</sub> adalah waktu pertama ketika h(t) = h<sub>min</sub>. Kejadian penghentian adalah aturan tambahan yang mengakhiri fase model, bukan perubahan pada teorema keberadaan lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika 0 &lt; h<sub>min</sub> &lt; h<sub>0</sub>, maka h(t) = (√h<sub>0</sub> − k(t − t<sub>0</sub>)/2)<sup>2</sup> berlaku sampai t<sub>min</sub> = t<sub>0</sub> + 2(√h<sub>0</sub> − √h<sub>min</sub>)/k. Pada h ≥ h<sub>min</sub>, |f′(h)| ≤ k/(2√h<sub>min</sub>), sehingga f Lipschitz pada interval tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil h<sub>0</sub> = 1 m, k = 0,4 m<sup>1/2</sup>/menit, dan h<sub>min</sub> = 0,04 m. Karena √h<sub>min</sub> = 0,2, diperoleh t<sub>min</sub> = 2(1 − 0,2)/0,4 = 4 menit. Pada 0,04 ≤ h ≤ 1, konstanta Lipschitz dapat dipilih L = 0,4/(2 × 0,2) = 1 menit<sup>−1</sup>. Jadi solusi unik terjamin sepanjang fase operasi yang berhenti pada h<sub>min</sub>.</p>
  <h4>Batas Cakupan</h4><p>Membatasi operasi pada h ≥ h<sub>min</sub> tidak mengubah sifat fungsi di h = 0; batas bawah itu sengaja dikeluarkan dari fase yang dijamin Lipschitz.</p>
  <h4>Keterkaitan</h4><p>Pemilihan domain menghubungkan teori lokal dengan kebutuhan rekayasa: jaminan dapat dibuat untuk seluruh selang operasi yang memang didefinisikan, tanpa mengklaim bahwa satu persamaan sederhana mewakili semua keadaan alat.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan bahwa memotong domain menjadi h ≥ h<sub>min</sub> membuktikan keunikan pada h = 0.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi rekayasa kegagalan keunikan pada kondisi kosong</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan secara hati-hati arti kegagalan keunikan atau kegagalan syarat Lipschitz ketika keadaan tangki mencapai batas kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah penafsiran berlebihan terhadap ketidak-Lipschitz-an, membedakan ketidakpastian model dari ketidakunikan solusi, dan menyusun diagnosis rekayasa yang dapat ditindaklanjuti.</p>
  <h4>Poin bahasan</h4><p>Pada h′ = −k√h, f tidak Lipschitz di nol, sehingga teorema Picard–Lindelöf tidak memberi jaminan langsung di titik itu. Namun, untuk solusi nonnegatif dan waktu maju, kondisi h(0) = 0 bersama h′ ≤ 0 memaksa h(t) = 0 selama persamaan yang sama berlaku. Jadi model ini tidak menunjukkan banyak solusi maju dari keadaan kosong (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Keunikan berarti bahwa dua solusi yang memenuhi persamaan, data awal, dan domain yang sama harus berimpit pada selang bersama. Ketidakpastian model berarti hukum atau parameter yang dipakai tidak ditetapkan secara memadai oleh informasi fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk diagnosis, periksa berurutan: tentukan variabel keadaan dan domain fisiknya; tuliskan persamaan pada tiap fase; identifikasi titik batas seperti h = 0; uji kontinuitas dan Lipschitz, tetapi jangan berhenti pada uji tersebut; lalu periksa arah medan dan syarat domain secara langsung. Untuk tangki kosong, jika h ≥ 0 dan h′ = −k√h, maka h′ ≤ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan tangki kosong, h(0) = 0, dan hukum keluarnya tetap h′ = −0,4√h dengan syarat h ≥ 0. Karena ruas kanan tidak positif, h tidak meningkat; karena h tidak boleh negatif, satu-satunya solusi maju ialah h(t) = 0. Tidak ada solusi yang menunggu lalu naik dalam model ini.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menentukan respons tangki dengan pompa, katup otomatis, kebocoran yang berubah, atau aliran balik; setiap keadaan tersebut membutuhkan persamaan dan aturan operasi tersendiri.</p>
  <h4>Keterkaitan</h4><p>Penalaran ini merangkum hubungan antara regularitas ruas kanan, selang maksimal, dan validitas fisik model.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan “teorema tidak berlaku” dengan “solusi tidak unik”. Jangan menyebut ketidakpastian perangkat sebagai ketidakunikan matematis sebelum masalah nilai awalnya ditentukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menaksir Selang Keberlakuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membangun dan menilai taksiran selang keberlakuan solusi masalah nilai awal, termasuk batas yang diperoleh dari teorema Picard–Lindelöf, perbandingan waktu ledak, dan ketidakpastian data awal. Pembahasan dibatasi pada taksiran keberadaan dan dependensi; metode solusi eksak khusus serta analisis garis fase dan persamaan autonom tidak menjadi fokus.</p>
  <details>
  <summary><h3>A. Memilih rasio persegi panjang (a, b) untuk memaksimumkan h = min(a, b/M)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemilihan ukuran persegi panjang lokal agar jaminan waktu dari teorema Picard–Lindelöf sebesar mungkin di bawah batas luas yang ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan bagaimana lebar waktu a dan tinggi nilai b memengaruhi selang keberadaan yang dijamin oleh teorema.</p>
  <h4>Poin bahasan</h4><p>Untuk masalah nilai awal y′ = f(t,y), y(t<sub>0</sub>) = y<sub>0</sub>, ambil persegi panjang R = {(t,y): |t − t<sub>0</sub>| ≤ a, |y − y<sub>0</sub>| ≤ b}. Jika |f(t,y)| ≤ M pada R dan syarat regularitas teorema dipenuhi, batas waktu lokal yang dijamin adalah h = min(a, b/M), dengan M &gt; 0 (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter a dan b adalah setengah-lebar waktu dan setengah-tinggi nilai dari persegi panjang berpusat di (t<sub>0</sub>,y<sub>0</sub>). M adalah batas atas |f| pada seluruh persegi panjang, bukan sekadar nilai |f(t<sub>0</sub>,y<sub>0</sub>)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan ab = S, tulis b = S/a sehingga h(a) = min(a, S/(Ma)). Nilai minimum dua besaran ini maksimum ketika keduanya sama: a = b/M. Jika a &lt; b/M, h = a dan menaikkan a sambil menyesuaikan b dapat menaikkan h; jika a &gt; b/M, h = b/M dan menurunkan a sambil menyesuaikan b dapat menaikkan h.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan M = 4 dan luas yang tersedia S = 9. Pilihan optimal ialah a = √(9/4) = 3/2 dan b = √(36) = 6. Pemeriksaan memberi ab = 9 dan h = min(3/2, 6/4) = 3/2. Jika dipilih a = 1 dan b = 9, luas tetap 9 tetapi h = min(1, 9/4) = 1; jika dipilih a = 3 dan b = 3, h = min(3, 3/4) = 3/4. Jadi kedua pilihan menghasilkan jaminan yang lebih pendek.</p>
  <h4>Batas Cakupan</h4><p>Optimisasi ini memilih geometri persegi panjang dengan batas M yang sudah diketahui; subbab ini tidak menentukan cara mencari batas M paling tajam untuk fungsi umum.</p>
  <h4>Keterkaitan</h4><p>Ukuran optimal di sini menjadi dasar untuk menafsirkan selang Picard–Lindelöf pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum dalam praktik ialah menganggap h dapat dimaksimumkan tanpa kendala, memakai nilai f di satu titik sebagai M untuk seluruh R, atau mengabaikan faktor M pada b/M.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan selang jaminan Picard–Lindelöf dengan selang eksak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan selang yang dijamin teorema lokal dari domain solusi yang dapat ditentukan melalui rumus eksak pada contoh tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pembacaan berlebihan terhadap teorema keberadaan dan keunikan: selang yang dijamin oleh estimasi lokal belum tentu merupakan selang maksimal solusi.</p>
  <h4>Poin bahasan</h4><p>Picard–Lindelöf memberikan keberadaan dan keunikan lokal ketika f kontinu dan memenuhi syarat Lipschitz lokal terhadap y pada lingkungan data awal. Pemilihan persegi panjang dan batas M menghasilkan selang simetris yang aman (Trench, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Selang jaminan adalah selang yang dijamin oleh teorema menggunakan batas pada persegi panjang terpilih. Selang maksimal solusi adalah selang terbuka terbesar yang memuat t<sub>0</sub> tempat solusi tetap terdefinisi dan memenuhi persamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan: pertama, pilih R dan hitung M sehingga h = min(a,b/M); kedua, periksa syarat keberadaan dan keunikan pada R; ketiga, bila solusi eksplisit tersedia, tentukan titik tempat rumus solusi tetap terdefinisi dan memenuhi persamaan; terakhir, nyatakan hubungan kedua selang tanpa menyamakan batas jaminan dengan batas maksimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pertimbangkan y′ = y<sup>2</sup>, y(0) = 1. Pada R dengan |t| ≤ 1/2 dan 0 ≤ y ≤ 2, berlaku |f| = y<sup>2</sup> ≤ 4, dan f kontinu serta Lipschitz terhadap y di R karena |∂f/∂y| = |2y| ≤ 4. Ambil a = 1/2, b = 1, dan M = 4; teorema menjamin solusi unik setidaknya untuk |t| &lt; 1/4. Solusi eksplisitnya y(t) = 1/(1 − t), yang memenuhi data awal dan terdefinisi pada selang maksimal (−∞,1).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini tidak mengajarkan metode khusus untuk memperoleh solusi eksak dan tidak menyatakan bahwa setiap masalah mempunyai rumus eksplisit.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjelaskan bagaimana h terbentuk dari geometri dan batas laju perubahan, sedangkan contoh ini menunjukkan bahwa h bergantung pada persegi panjang yang dipilih.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa solusi tidak ada di luar selang jaminan, atau bahwa solusi eksak yang terdefinisi pada suatu rumus otomatis menjadi solusi maksimal tanpa pemeriksaan.</p>
  </details>
  <details>
  <summary><h3>C. Taksiran waktu ledak lewat perbandingan fungsi lebih besar dan kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan pertidaksamaan diferensial untuk membatasi waktu ledak dari atas dan bawah tanpa mengandalkan penyelesaian eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir seberapa cepat solusi positif yang meningkat dapat menjadi tak terbatas, dengan membandingkan laju pertumbuhannya terhadap fungsi pembanding yang lebih sederhana (Simmons, 2017).</p>
  <h4>Poin bahasan</h4><p>Untuk solusi y(t) &gt; 0 yang memenuhi m y<sup>p</sup> ≤ y′ ≤ M y<sup>p</sup>, dengan p &gt; 1 dan 0 &lt; m ≤ M, kedua pertidaksamaan membatasi laju pertumbuhan. Laju yang lebih besar mendorong ledak paling lambat pada waktu tertentu, sedangkan laju yang lebih kecil membatasi seberapa cepat ledak dapat terjadi (Simmons, 2017) (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu ledak T adalah ujung hingga selang keberlakuan ketika y(t) → ∞ saat t mendekati T dari kiri. Nilai y<sub>0</sub> = y(t<sub>0</sub>) harus positif. Untuk p lebih dari 1, turunan z = y<sup>1−p</sup> memenuhi z′ = (1 − p)y<sup>−p</sup>y′.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari m y<sup>p</sup> ≤ y′ ≤ M y<sup>p</sup> diperoleh −(p−1)M ≤ z′ ≤ −(p−1)m. Integrasi dari t<sub>0</sub> sampai t memberi y<sub>0</sub><sup>1−p</sup> − (p−1)M(t−t<sub>0</sub>) ≤ z(t) ≤ y<sub>0</sub><sup>1−p</sup> − (p−1)m(t−t<sub>0</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil y′ = y<sup>2</sup> + 1, y(0) = 1. Selama y ≥ 1, berlaku y<sup>2</sup> ≤ y′ ≤ 2y<sup>2</sup>. Solusi meningkat, sehingga syarat y ≥ 1 tetap berlaku ke depan. Dengan p = 2, m = 1, M = 2, dan y<sub>0</sub> = 1, batas waktu ledaknya adalah 1/2 ≤ T ≤ 1. Pemeriksaan dengan solusi y(t) = tan(t + π/4) memberi T = π/4, dan 1/2 ≤ π/4 ≤ 1 memang benar.</p>
  <h4>Batas Cakupan</h4><p>Pertidaksamaan laju saja tidak membenarkan kesimpulan ledak jika solusi dapat berhenti karena alasan lain, misalnya keluar dari domain f yang ditetapkan.</p>
  <h4>Keterkaitan</h4><p>Subbab B membedakan jaminan lokal dari selang maksimal.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan tanda sering muncul karena turunan y<sup>1−p</sup> mengandung faktor negatif.</p>
  </details>
  <details>
  <summary><h3>D. Analisis perdagangan antara rentang prediksi t dan lebar galat data awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengukur bagaimana ketidakpastian pada nilai awal dapat membesar seiring waktu dan bagaimana lama rentang prediksi memengaruhi ketelitian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan lebar galat data awal dengan batas galat solusi pada waktu mendatang melalui estimasi dependensi kontinu.</p>
  <h4>Poin bahasan</h4><p>Misalkan dua solusi y dan ỹ memenuhi y′ = f(t,y) dan ỹ′ = f(t,ỹ) pada domain yang sama, serta f Lipschitz terhadap y dengan konstanta L ≥ 0. Jika selisih data awal paling besar δ, estimasi Grönwall memberi |y(t) − ỹ(t)| ≤ δe<sup>L|t−t<sub>0</sub>|} pada rentang waktu yang memenuhi asumsi (Ross, 1984).</p>
  <h4>Definisi &amp; notasi</h4><p>δ adalah batas selisih nilai awal, yaitu |y(t<sub>0</sub>) − ỹ(t<sub>0</sub>)| ≤ δ. L adalah konstanta Lipschitz seragam pada domain yang memuat kedua lintasan, dan ε adalah toleransi galat yang dikehendaki pada waktu prediksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk t ≥ t<sub>0</sub>, tulis D(t) = |y(t) − ỹ(t)|. Dari persamaan integral dan sifat Lipschitz diperoleh D(t) ≤ δ + L∫<sub>t₀</sub><sup>t</sup>D(s) ds. Ketaksamaan Grönwall menghasilkan D(t) ≤ δe<sup>L(t−t<sub>0</sub>)</sup>. Agar D(t) ≤ ε sampai waktu t<sub>0</sub> + T, cukup memilih δ ≤ εe<sup>−LT</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y′ = 2y, dua solusi dengan data awal yang berbeda sebesar paling besar δ memenuhi |y(t) − ỹ(t)| = e<sup>2t</sup>|y(0) − ỹ(0)| untuk t ≥ 0. Jika δ = 0,01 dan prediksi diminta sampai T = 1, batas galatnya 0,01e<sup>2</sup> ≈ 0,0739. Sebaliknya, agar galat pada T = 1 tidak melebihi ε = 0,05, cukup mensyaratkan δ ≤ 0,05e<sup>−2</sup> ≈ 0,00677.</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini bukan prediksi probabilistik dan tidak menyatakan seberapa mungkin galat tertentu terjadi.</p>
  <h4>Keterkaitan</h4><p>Keberadaan dan keunikan memastikan bahwa solusi yang dibandingkan bermakna, sedangkan estimasi Lipschitz mengukur kepekaannya terhadap data awal.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai δ sebagai batas galat akhir tanpa faktor penguatan, atau menggunakan e<sup>LT</sup> dengan L yang hanya dihitung pada titik awal.</p>
  </details>
  <details>
  <summary><h3>E. Latihan sintesis evaluasi domain keberlakuan MNA</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan pemeriksaan keberadaan, batas lokal, kelanjutan, dan ketidakpastian data awal dalam evaluasi satu masalah nilai awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penyusunan kesimpulan yang memisahkan apa yang dijamin teorema lokal, apa yang dapat disimpulkan dari perilaku solusi, dan apa yang hanya merupakan batas galat.</p>
  <h4>Poin bahasan</h4><p>Evaluasi domain keberlakuan dimulai dengan mengidentifikasi titik data awal dan domain fungsi ruas kanan, kemudian memeriksa kontinuitas serta syarat Lipschitz lokal. Sesudah itu, tentukan persegi panjang dan batas M untuk memperoleh jaminan lokal (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada MNA y′ = f(t,y), y(t<sub>0</sub>) = y<sub>0</sub>, selang keberlakuan adalah interval yang memuat t<sub>0</sub> tempat solusi terdefinisi dan memenuhi persamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menilai suatu MNA, lakukan urutan berikut dalam bentuk laporan ringkas: nyatakan f dan titik awal; tentukan lingkungan tempat f kontinu dan Lipschitz terhadap y; hitung batas M pada persegi panjang yang dipilih; peroleh h = min(a,b/M); lalu periksa apakah terdapat informasi tambahan tentang pertumbuhan, kendala domain, atau batas galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi MNA y′ = −y, y(0) = 1 pada persegi panjang |t| ≤ 1, 0 ≤ y ≤ 2. Di dalam persegi panjang, |f| = |y| ≤ 2 dan ∂f/∂y = −1, sehingga f Lipschitz terhadap y dengan L = 1. Dengan a = 1, b = 1, dan M = 2, teorema memberi h = min(1,1/2) = 1/2; jadi keberadaan dan keunikan dijamin setidaknya pada (−1/2,1/2). Solusi e<sup>−t</sup> terdefinisi untuk semua t, sehingga domain maksimalnya ℝ.</p>
  <h4>Batas Cakupan</h4><p>Contoh menunjukkan cara menata kesimpulan, bukan prosedur umum untuk menentukan selang maksimal tanpa informasi tambahan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum pilihan persegi panjang pada Subbab A, perbandingan selang jaminan dan maksimal pada Subbab B, taksiran ledak pada Subbab C, serta perdagangan antara waktu prediksi dan galat awal pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan sintesis yang perlu dihindari ialah menyebut h sebagai selang maksimal, mengklaim keunikan hanya dari kontinuitas f, atau memakai batas galat tanpa konstanta Lipschitz yang berlaku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus kepekaan model terhadap data awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan model pertumbuhan logistik untuk mengkaji keberadaan dan keunikan solusi serta kepekaannya terhadap data awal dan parameter. Pembahasan dibatasi pada alat analisis teoretis; metode khusus untuk memperoleh solusi eksak dan analisis garis fase tidak dibahas sebagai pokok bahasan.</p>
  <details>
  <summary><h3>A. Deskripsi model pertumbuhan logistik dengan ketidakpastian pengukuran awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan model logistik dan mengartikan ketidakpastian nilai awal sebagai rentang data yang mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan masalah nilai awal yang mewakili pertumbuhan dengan kapasitas dukung terbatas serta menjelaskan bagaimana kesalahan pengukuran pada populasi awal masuk ke dalam analisis.</p>
  <h4>Poin bahasan</h4><p>Misalkan P(t) menyatakan populasi pada waktu t ≥ 0, r &gt; 0 adalah laju pertumbuhan intrinsik, dan K &gt; 0 adalah kapasitas dukung. Modelnya ialah P′ = rP(1 − P/K), dengan data awal P(0) = P<sub>0</sub>.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi ruas kanan ditulis f(P) = rP(1 − P/K). Nilai P<sub>0</sub> adalah kondisi awal yang diberikan, sedangkan P<sub>−</sub> dan P<sub>+</sub> membatasi nilai awal yang dianggap masuk akal. Selisih dua pengukuran awal ditulis δ<sub>0</sub> = |P<sub>0</sub> − Q<sub>0</sub>|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk suatu P<sub>0</sub> positif, masalah nilai awal ialah P′ = f(P), P(0) = P<sub>0</sub>. Pertama, tentukan wilayah nilai P yang relevan, misalnya [0,K]. Berikutnya, periksa keteraturan f pada wilayah tersebut untuk memperoleh hasil keberadaan dan keunikan. Terakhir, bandingkan solusi dari dua data awal atau dua nilai parameter dengan mengendalikan selisihnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil r = 0,4 per tahun, K = 1000 individu, dan hasil pengukuran awal 200 individu dengan ketidakpastian ±5 individu. Maka P<sub>0</sub> ∈ [195,205] dan modelnya P′ = 0,4P(1 − P/1000). Ketiga nilai awal berada di antara 0 dan K, sehingga cocok untuk kajian pertumbuhan di bawah kapasitas dukung. Ketidakpastian awal maksimum terhadap nilai nominal adalah 5 individu.</p>
  <h4>Batas Cakupan</h4><p>Model ini tidak memasukkan struktur umur, migrasi, gangguan acak, atau perubahan kapasitas dukung.</p>
  <h4>Keterkaitan</h4><p>Perumusan ini menyediakan masalah nilai awal bagi pembuktian keberadaan dan keunikan pada subbab B. Rentang data awal menjadi dasar pengukuran amplifikasi galat pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan konseptual yang perlu dihindari ialah menganggap ketidakpastian P<sub>0</sub> sebagai ketidakpastian r atau K, mencampur satuan waktu dengan satuan laju, atau menyimpulkan bahwa model memprediksi satu lintasan tertentu sebelum nilai awal ditetapkan.</p>
  <p>(Boyce et al., 2017)</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian keberadaan dan keunikan global lewat batas Lipschitz lokal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan solusi tunggal dan memperpanjang keberadaannya untuk semua waktu maju melalui keteraturan ruas kanan dan keterbatasan lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa setiap nilai awal positif menghasilkan tepat satu solusi logistik untuk seluruh t ≥ 0, tanpa mengandalkan rumus solusi sebagai pengganti teorema.</p>
  <h4>Poin bahasan</h4><p>Fungsi f(P) = rP(1 − P/K) adalah polinom, sehingga kontinu dan memiliki turunan kontinu. Pada setiap selang terbatas, turunannya terbatas; akibatnya f memenuhi syarat Lipschitz lokal terhadap P. Teorema Picard–Lindelöf memberikan solusi lokal yang ada dan tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f memenuhi syarat Lipschitz pada himpunan I jika terdapat L ≥ 0 sehingga |f(u) − f(v)| ≤ L|u − v| untuk semua u,v ∈ I. Lipschitz lokal berarti setiap titik memiliki lingkungan tempat ketaksamaan tersebut berlaku dengan suatu konstanta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunan ruas kanan ialah f′(P) = r(1 − 2P/K). Pada [0,K], berlaku |f′(P)| ≤ r. Teorema nilai rata-rata lalu memberi |f(u) − f(v)| ≤ r|u − v| untuk u,v ∈ [0,K].</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil r = 0,6 dan K = 50. Pada [0,50], |f′(P)| = |0,6(1 − 2P/50)| ≤ 0,6, sehingga f Lipschitz dengan L = 0,6 di wilayah itu. Untuk P<sub>0</sub> = 20, teorema Picard–Lindelöf memberi solusi lokal tunggal; batas invarian [0,50] dan keterbatasan f memperpanjangnya ke semua t ≥ 0.</p>
  <h4>Batas Cakupan</h4><p>Argumen global di sini berlaku ke depan untuk nilai awal dalam [0,K].</p>
  <h4>Keterkaitan</h4><p>Konstanta Lipschitz pada [0,K] juga menjadi masukan langsung bagi estimasi Grönwall pada subbab C. Keunikan memastikan bahwa perbandingan lintasan tidak ambigu.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan Lipschitz lokal dengan Lipschitz global pada seluruh garis bilangan, atau menganggap keberadaan lokal otomatis berarti keberadaan global.</p>
  <p>(Simmons, 2017)</p>
  </details>
  <details>
  <summary><h3>C. Penerapan batas Grönwall untuk menghitung amplifikasi galat awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan konstanta Lipschitz untuk membatasi jarak dua solusi yang berawal dari data awal berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah ketidakpastian pengukuran awal menjadi batas kuantitatif bagi perbedaan prediksi pada waktu mendatang.</p>
  <h4>Poin bahasan</h4><p>Misalkan P(t) dan Q(t) adalah solusi model yang sama dengan nilai awal P<sub>0</sub> dan Q<sub>0</sub> di [0,K]. Karena f Lipschitz dengan konstanta r di wilayah tersebut, selisih kedua solusi dibatasi oleh selisih awal yang dikalikan faktor eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat antarlintasan pada waktu t didefinisikan sebagai E(t) = |P(t) − Q(t)|. Galat awal ialah E(0) = δ<sub>0</sub> = |P<sub>0</sub> − Q<sub>0</sub>|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari persamaan diferensial diperoleh |P(t) − Q(t)| ≤ |P<sub>0</sub> − Q<sub>0</sub>| + ∫<sub>0</sub><sup>t</sup>|f(P(s)) − f(Q(s))| ds. Sifat Lipschitz memberi E(t) ≤ δ<sub>0</sub> + r∫<sub>0</sub><sup>t</sup>E(s) ds. Maka, menurut Grönwall, E(t) ≤ δ<sub>0</sub>e<sup>rt</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil r = 0,2 per tahun dan dua nilai awal yang berbeda 3 unit. Pada t = 2 tahun, batas galatnya ialah E(2) ≤ 3e<sup>0,4</sup> ≈ 4,48 unit. Ini batas atas dari estimasi Grönwall, bukan nilai galat yang pasti. Latihan terarah: jika r = 0,1 per tahun, δ<sub>0</sub> = 2, dan t = 5 tahun, hitung batas galat. Jawaban: E(5) ≤ 2e<sup>0,5</sup> ≈ 3,30 unit.</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini membandingkan solusi dengan parameter sama dan nilai awal berbeda.</p>
  <h4>Keterkaitan</h4><p>Hasil ini merupakan bentuk dependensi kontinu terhadap data awal: perubahan kecil pada nilai awal menghasilkan perubahan solusi yang terkendali pada selang waktu terbatas.</p>
  <h4>Kesalahan umum</h4><p>Jangan menafsirkan e<sup>rt</sup> sebagai faktor amplifikasi yang pasti terjadi. Grönwall memberikan batas atas, bukan kesamaan.</p>
  <p>(Trench, 2013)</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi dampak perubahan parameter laju pertumbuhan terhadap proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan proyeksi ketika laju pertumbuhan berubah, dengan nilai awal dan kapasitas dukung tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai secara kuantitatif pengaruh perubahan r terhadap prediksi logistik dan membedakan kepekaan parameter dari kepekaan data awal.</p>
  <h4>Poin bahasan</h4><p>Untuk 0 &lt; P<sub>0</sub> &lt; K, solusi model logistik dapat ditulis P(t;r) = K/[1 + (K/P<sub>0</sub> − 1)e<sup>−rt</sup>]. Bentuk ini digunakan di sini sebagai alat perbandingan parameter. Dengan P<sub>0</sub> dan K tetap, nilai r yang lebih besar mempercepat pendekatan menuju K untuk t &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan parameter ditulis Δr = r<sub>2</sub> − r<sub>1</sub>, sedangkan perbedaan proyeksi pada waktu t ialah ΔP(t) = P(t;r<sub>2</sub>) − P(t;r<sub>1</sub>). Turunan sensitivitas terhadap parameter adalah ∂P/∂r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan A = K/P<sub>0</sub> − 1 &gt; 0, turunkan rumus solusi terhadap r: ∂P/∂r = KAt e<sup>−rt</sup>/[1 + Ae<sup>−rt</sup>]<sup>2</sup> ≥ 0. Untuk perubahan kecil Δr, pendekatan orde pertama ialah ΔP(t) ≈ (∂P/∂r)Δr, dengan turunan dievaluasi pada parameter acuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil P<sub>0</sub> = 100, K = 1000, dan t = 2 tahun. Untuk r<sub>1</sub> = 0,2, diperoleh P(2;r<sub>1</sub>) = 1000/[1 + 9e<sup>−0,4</sup>] ≈ 146,0. Untuk r<sub>2</sub> = 0,3, diperoleh P(2;r<sub>2</sub>) = 1000/[1 + 9e<sup>−0,6</sup>] ≈ 169,1. Selisih proyeksi sekitar 23,1 individu, dan tandanya positif sesuai ∂P/∂r ≥ 0.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan menganggap P<sub>0</sub> dan K diketahui tetap serta r konstan sepanjang waktu.</p>
  <h4>Keterkaitan</h4><p>Subbab C mengukur pengaruh perubahan kondisi awal ketika parameter tetap, sedangkan subbab ini mengukur pengaruh perubahan r ketika kondisi awal tetap.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menafsirkan selisih proyeksi sebagai akibat data awal padahal r juga berubah, menggunakan pendekatan orde pertama untuk perubahan parameter besar tanpa pemeriksaan, atau menyimpulkan bahwa r yang lebih besar menaikkan K.</p>
  <p>(Ross, 1984)</p>
  </details>
  <details>
  <summary><h3>E. Sintesis batas teori keunikan dan pengantar ke analisis garis fase (Buku 03)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum jaminan dan batas teorema keunikan serta menghubungkan kajian solusi dengan pertanyaan kualitatif yang akan dibahas kemudian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan hal yang dijamin oleh teorema keberadaan dan keunikan dari hal yang masih perlu dianalisis, sekaligus menyiapkan peralihan menuju garis fase pada Buku 03.</p>
  <h4>Poin bahasan</h4><p>Untuk model logistik dengan r &gt; 0, K &gt; 0, dan nilai awal dalam [0,K], kontinuitas serta sifat Lipschitz lokal menjamin solusi lokal tunggal; keterjagaan lintasan memberi keberadaan global ke depan. Grönwall membatasi kepekaan terhadap data awal, sedangkan rumus sensitivitas memperlihatkan pengaruh parameter r.</p>
  <h4>Definisi &amp; notasi</h4><p>Dependensi kontinu terhadap data awal berarti solusi berubah secara terkendali ketika nilai awal berubah sedikit, pada wilayah dan rentang waktu yang memenuhi asumsi teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model yang dikaji, batas |P(t) − Q(t)| ≤ |P<sub>0</sub> − Q<sub>0</sub>|e<sup>rt</sup> memberikan kendali dependensi kontinu pada setiap rentang waktu terbatas. Selain itu, 0 ≤ P(t) ≤ K untuk nilai awal dalam [0,K], sehingga tidak terjadi blow-up ke depan dan solusi dapat diperpanjang untuk semua t ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk persamaan y′ = y² dengan y(0) = 1, ruas kanan kontinu dan Lipschitz lokal terhadap y, sehingga ada solusi lokal tunggal. Solusi y(t) = 1/(1 − t) terdefinisi untuk t &lt; 1 dan tak terbatas saat t mendekati 1 dari kiri; selang maksimal ke depan ialah [0,1), bukan seluruh t ≥ 0. Contoh ini menunjukkan bahwa keunikan lokal tidak menjamin keberadaan global.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memberi pengantar konseptual tentang selang maksimal dan blow-up.</p>
  <h4>Keterkaitan</h4><p>Kajian kasus memperlihatkan tiga lapis kesimpulan: solusi ada dan tunggal, galat data awal dapat dibatasi, dan perubahan parameter dapat menggeser proyeksi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan keberadaan global hanya dari sifat Lipschitz lokal, menyamakan keunikan dengan kestabilan, atau menganggap setiap solusi yang tumbuh besar pasti mengalami blow-up dalam waktu hingga.</p>
  <p>(Boyce et al., 2017)</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Ross, S. L. (1984). <em>Differential Equations</em> (Edisi ke-3). New York: John Wiley &amp; Sons.</li>
<li>Simmons, G. F. (2017). <em>Differential Equations with Applications and Historical Notes</em> (Edisi ke-3). Boca Raton, FL: CRC Press / Taylor &amp; Francis.</li>
<li>Trench, W. F. (2013). <em>Elementary Differential Equations with Boundary Value Problems</em>. San Antonio, TX: Trinity University.</li>
<li>Teschl, G. (2009). <em>Ordinary Differential Equations and Dynamical Systems</em> (Graduate Studies in Mathematics, Vol. 140). Providence, RI: American Mathematical Society. <a href="https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf">https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf</a></li>
</ul>
