<h1>Inversi dan Proyeksi</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Buku "Inversi dan Proyeksi" membahas dua pilar transformasi non-isometrik dan pemetaan ruang ke bidang: pertama, geometri inversi terhadap lingkaran (lingkaran acuan, pusat inversi, sifat titik tetap dan involusi, inversi garis dan lingkaran, kuasa titik, konstruksi jangka-penggaris, pengawetan sudut, serta aplikasi pembuktian teorema klasik seperti lingkaran singgung); kedua, proyeksi geometri (proyeksi sejajar, proyeksi tegak lurus pada garis dan bidang, tampak atas-depan-samping, proyeksi isometri, skala gambar, proyeksi peta, kajian kasus gambar teknik komponen mekanik, dan proyek mini tampak tiga arah). Dalam rumpun 05. Transformasi, Inversi &amp; Proyeksi, translasi dan rotasi dibahas pada Buku 18, refleksi dan simetri pada Buku 19, serta dilatasi dan kesebangunan pada Buku 20; ketiganya tidak diulang di buku ini.</p>

<details>
<summary><h2>Bab 1: Pengertian inversi terhadap lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan transformasi inversi terhadap lingkaran acuan beserta hukum hasil kali jarak tetap, koordinat Kartesius, dan pertukaran wilayah dalam-luar.</p>
  <details>
  <summary><h3>A. Lingkaran acuan dan unsur-unsurnya dalam inversi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan lingkaran inversi sebagai cermin melingkar yang menjadi acuan pemetaan seluruh titik di bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi pusat $O$ dan jari-jari $k$ lingkaran acuan serta memaknai perannya sebagai batas pembalikan ruang dalam-luar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi lingkaran inversi $\omega(O, k)$ sebagai lingkaran berpusat $O$ dan berjari-jari $k > 0$.</li>
    <li>Analogi cermin datar pada refleksi garis (Buku 19) dengan cermin melingkar pada inversi bidang.</li>
    <li>Penetapan konstanta daya inversi $k^2$ yang bergantung penuh pada ukuran jari-jari lingkaran acuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran acuan $\omega(O, k)$ dengan pusat inversi $O$ dan jari-jari inversi $k > 0$; $k^2$ disebut daya (power) inversi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan lingkaran acuan berpusat $O(0,0)$ adalah $x^2 + y^2 = k^2$; setiap titik $Q$ pada $\omega$ memenuhi $OQ = k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan lingkaran acuan $\omega$ berpusat $O(0,0)$ dengan jari-jari $k = 6\text{ cm}$. Daya inversinya adalah $k^2 = 36\text{ cm}^2$, dan titik $Q(3\sqrt{2}, 3\sqrt{2})$ berjarak $\sqrt{18+18} = 6\text{ cm}$ sehingga terletak tepat pada lingkaran acuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada inversi positif ($k^2 > 0$) di bidang Euclidean dua dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi seluruh kajian inversi pada Bab 1–7 dan Bab 15. (Sumber: Coxeter & Greitzer, Geometry Revisited, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jari-jari $k$ boleh bernilai nol atau negatif pada definisi lingkaran acuan standar.</p>
  </details>
  <details>
  <summary><h3>B. Titik pusat inversi dan arah sinar bayangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kedudukan titik pusat $O$ sebagai acuan arah sinar radial yang menghubungkan titik asal $P$ dengan bayangannya $P'$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan syarat kesegarisan (kolinearitas) antara pusat inversi $O$, titik asal $P$, dan titik bayangan $P'$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat sinar tunggal: $P'$ selalu terletak pada sinar $\overrightarrow{OP}$ yang berpangkal di $O$ dan melewati $P$.</li>
    <li>Orientasi radial: $P$ dan $P'$ selalu berada pada sisi yang sama dari titik pusat $O$ (untuk inversi positif).</li>
    <li>Perbedaan mendasar dengan refleksi terhadap titik $O$ (rotasi $180^\circ$) di mana $P$ dan $P'$ berada pada sisi berlawanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinar $\overrightarrow{OP}$ adalah setengah garis dari $O$ menuju $P$; $P'$ berada pada sinar tersebut sehingga $\angle POP' = 0^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam bentuk vektor: $\overrightarrow{OP'} = \lambda \overrightarrow{OP}$ dengan skalar positif $\lambda = \frac{k^2}{|\overrightarrow{OP}|^2} > 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pusat inversi $O(1, 2)$ dan titik asal $P(4, 6)$, vektor arah $\overrightarrow{OP} = (3, 4)$ berpanjang $5$. Bayangan $P'$ pasti berada pada garis sinar berarah $(3, 4)$ dari $O$, bukan di kuadran berlawanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inversi negatif ($OP \cdot OP' = -k^2$) yang merupakan komposisi inversi positif dengan rotasi $180^\circ$.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penentuan jarak eksak $OP'$ pada Subbab 1.C. (Sumber: Wolfram MathWorld, Inversion).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan bayangan $P'$ di seberang pusat $O$ seolah-olah $O$ adalah titik cermin pusat simetri.</p>
  </details>
  <details>
  <summary><h3>C. Hasil kali jarak tetap terhadap pusat inversi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan hukum jarak dasar $OP \cdot OP' = k^2$ yang mendefinisikan pemetaan inversi secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak bayangan $OP'$ atau menentukan koordinat Kartesius $P'(x', y')$ dari titik asal $P(x, y)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum dasar inversi: hasil kali jarak dari pusat ke titik asal dan ke bayangannya selalu konstan sama dengan kuadrat jari-jari acuan ($OP \cdot OP' = k^2$).</li>
    <li>Rumus koordinat Kartesius untuk pusat $O(0,0)$: $x' = \frac{k^2 x}{x^2 + y^2}$ dan $y' = \frac{k^2 y}{x^2 + y^2}$.</li>
    <li>Rumus umum untuk pusat $O(a, b)$ melalui pergeseran koordinat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$OP = r$ jarak asal ke pusat, $OP' = r'$ jarak bayangan ke pusat, dengan $r \cdot r' = k^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$OP' = \frac{k^2}{OP}$; untuk $O(a,b)$ dan $P(x,y)$: $P' = \left(a + \frac{k^2(x-a)}{(x-a)^2+(y-b)^2},\; b + \frac{k^2(y-b)}{(x-a)^2+(y-b)^2}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran inversi berpusat $O(0,0)$ dengan $k = 6$. Titik $P(3, 4)$ berjarak $OP = 5$, sehingga jarak bayangannya $OP' = \frac{36}{5} = 7{,}2$, dan koordinatnya $P' = \left(\frac{36 \cdot 3}{25}, \frac{36 \cdot 4}{25}\right) = (4{,}32;\, 5{,}76)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh titik $P \neq O$ pada bidang Euclidean.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rumus kerja utama untuk pembuktian garis dan lingkaran pada Bab 3 dan Bab 4. (Sumber: Coxeter, Introduction to Geometry, 1969).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jarak $OP'$ berbanding lurus dengan $OP$ ($r' = \lambda r$ seperti dilatasi), padahal berbanding terbalik ($r' = k^2/r$).</p>
  </details>
  <details>
  <summary><h3>D. Pertukaran daerah di dalam dan di luar lingkaran acuan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana inversi menukar bagian dalam lingkaran acuan (kecuali $O$) dengan seluruh daerah di luar lingkaran acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan letak relatif bayangan $P'$ (di dalam, tepat pada, atau di luar $\omega$) berdasarkan nilai $OP$ terhadap $k$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $0 < OP < k$ (di dalam $\omega$), maka $OP' = \frac{k^2}{OP} > k$ (terlempar ke luar $\omega$).</li>
    <li>Jika $OP > k$ (di luar $\omega$), maka $0 < OP' < k$ (ditarik ke dalam $\omega$).</li>
    <li>Makin dekat $P$ ke pusat $O$, makin jauh $P'$ terlempar ke luar; titik-titik sangat jauh dari $O$ mengumpul dekat $O$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interior lingkaran $\text{int}(\omega) = \{P : OP < k\}$ dan eksterior lingkaran $\text{ext}(\omega) = \{P : OP > k\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketaksamaan pemetaan: $0 < OP < k \iff OP' > k$; sedangkan $OP > k \iff 0 < OP' < k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $k = 10\text{ cm}$, titik $A$ berjarak $2\text{ cm}$ (di dalam) dipetakan ke $A'$ berjarak $50\text{ cm}$ (di luar); titik $B$ berjarak $0{,}5\text{ cm}$ dipetakan ke $B'$ berjarak $200\text{ cm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perilaku kualitatif pertukaran wilayah dalam-luar sebelum membahas kasus batas $P = O$ di Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa kurva terbatas di dalam lingkaran bisa berubah menjadi garis tak terbatas pada Bab 3–4. (Sumber: Cut-the-Knot, Inversion: Introduction).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik di dalam lingkaran selalu memiliki bayangan yang juga berada di dalam lingkaran seperti pada dilatasi berfaktor $0 < s < 1$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan dasar menghitung dan memplot titik inversi</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan berhitung koordinat dan memplot titik-titik hasil inversi pada kertas berpetak atau bidang koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengerjakan pemetaan inversi beberapa titik sekaligus dan memverifikasi kesegarisan serta hasil kali jaraknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur 3 langkah: hitung $OP^2$, bagi $k^2$ dengan $OP^2$ untuk mendapat faktor skala radial, lalu kalikan vektor $\overrightarrow{OP}$.</li>
    <li>Pemetaan himpunan titik pada garis radial atau lingkaran sepusat.</li>
    <li>Pemeriksaan numerik silang: cek bahwa $OP \cdot OP' = k^2$ dan $\frac{y'}{x'} = \frac{y}{x}$ (untuk $O(0,0)$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor skala radial lokal untuk titik $P$ adalah $\lambda_P = \frac{k^2}{OP^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk segmen titik $P_1, P_2, \dots, P_n$, hitung $P_i' = O + \frac{k^2}{|P_i - O|^2}(P_i - O)$ secara terpisah untuk tiap titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $O(0,0)$ dan $k = 4$ ($k^2 = 16$): titik $A(2, 0) \mapsto A'(8, 0)$, titik $B(4, 0) \mapsto B'(4, 0)$, dan titik $C(2, 2)$ ($OC^2 = 8$) $\mapsto C'(4, 4)$. Perhatikan bahwa $A, B, C$ segaris vertikal $x = 2$ tidak lagi segaris menjadi $A', B', C'$ karena inversi tidak mengawetkan garis lurus sembarang.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan dibatasi pada titik-titik diskret dengan angka bulat atau rasional sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi intuisi awal bahwa garis lurus tidak melalui $O$ akan melengkung menjadi lingkaran di Bab 3. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu faktor pengali $\lambda$ yang sama untuk semua titik pada suatu bangun (kesalahan menyamakan inversi dengan dilatasi).</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Sifat dasar inversi titik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sifat-sifat inti pemetaan titik pada inversi: titik tetap di lingkaran acuan, peran titik tak hingga di pusat, sifat involusi, rumus jarak antartitik bayangan, dan konstruksi segitiga siku-siku.</p>
  <details>
  <summary><h3>A. Titik-titik pada lingkaran acuan bersifat tetap (invarian)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa seluruh titik tepat di keliling lingkaran acuan menjadi titik tetap (fixed points) di bawah transformasi inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa $P' = P$ jika dan hanya jika $P$ terletak tepat pada lingkaran acuan $\omega(O, k)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $OP = k$ ke rumus $OP \cdot OP' = k^2$ langsung menghasilkan $OP' = k = OP$.</li>
    <li>Karena $P'$ berada pada sinar $\overrightarrow{OP}$ dan berjarak sama dari $O$, maka $P' = P$.</li>
    <li>Perbandingan titik tetap: refleksi garis memiliki sumbu cermin sebagai garis titik tetap, sedangkan inversi memiliki lingkaran acuan sebagai lingkaran titik tetap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik tetap (invariant point) adalah titik yang dipetakan ke dirinya sendiri: $I(P) = P$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$P \in \omega(O, k) \iff OP = k \iff OP' = \frac{k^2}{k} = k \iff P' = P$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada lingkaran acuan $x^2 + y^2 = 25$ ($k = 5$), titik $P(-3, 4)$ memenuhi $(-3)^2 + 4^2 = 25$, sehingga bayangannya $P' = \left(\frac{25(-3)}{25}, \frac{25(4)}{25}\right) = (-3, 4) = P$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada inversi positif; pada inversi negatif tidak ada titik tetap real.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk mengenali titik potong dua kurva yang tidak berubah posisi saat inversi dilakukan. (Sumber: Coxeter, 1969).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hanya empat titik sumbu koordinat pada lingkaran acuan yang tetap, bukan seluruh keliling lingkaran.</p>
  </details>
  <details>
  <summary><h3>B. Pusat inversi tidak memiliki pasangan di bidang Euclidean dan konsep titik tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan singularitas di titik pusat $O$ serta bagaimana penambahan satu titik tak hingga $\infty$ menyempurnakan bidang inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami alasan $O$ tidak memiliki bayangan di bidang Euclidean biasa dan bagaimana $\infty$ membuat inversi menjadi bijeksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian oleh nol: saat $P \to O$, jarak $OP \to 0$ sehingga $OP' = \frac{k^2}{OP} \to \infty$.</li>
    <li>Di bidang Euclidean biasa, titik $O$ dikecualikan dari daerah asal maupun daerah hasil inversi.</li>
    <li>Dengan menambahkan satu titik ideal $\infty$ (bidang inversi / bidang Möbius $\mathbb{R}^2 \cup \{\infty\}$), didefinisikan $I(O) = \infty$ dan $I(\infty) = O$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik ideal tak hingga $\infty$ melengkapi bidang Euclidean menjadi bidang inversi tertutup (topologis setara permukaan bola).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\lim_{OP \to 0^+} OP' = +\infty$ dan $\lim_{OP \to +\infty} OP' = 0$; pemetaan $I: \widehat{\mathbb{R}^2} \to \widehat{\mathbb{R}^2}$ bersifat bijektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $k = 1$, barisan titik $P_n = (10^{-n}, 0)$ yang mendekati pusat $O(0,0)$ dipetakan ke $P_n' = (10^n, 0)$ yang menjauh tak terbatas ke kanan, tidak menuju satu titik Euclidean mana pun.</p>
  <h4>Batas Cakupan</h4>
  <p>Memperkenalkan konsep $\infty$ secara intuitif untuk kelengkapan bijeksi tanpa masuk ke topologi manifold kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa garis lurus dapat dipandang sebagai lingkaran yang melalui $\infty$ pada Bab 3 dan Bab 4. (Sumber: Coxeter, Inversive Geometry, 1971).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan bahwa bayangan pusat inversi $O$ adalah titik pusat $O$ itu sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Sifat involusi: dua kali inversi mengembalikan ke titik asal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa inversi terhadap lingkaran yang sama merupakan transformasi berorde dua (involusi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar dan geometris bahwa $I(I(P)) = P$ untuk setiap $P \neq O$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $P'$ bayangan $P$, maka $P'$ pada sinar $\overrightarrow{OP}$ dan $OP \cdot OP' = k^2$.</li>
    <li>Menginversi ulang $P'$ memberi $P''$ pada sinar yang sama dengan $OP' \cdot OP'' = k^2$, sehingga $OP'' = OP$ dan $P'' = P$.</li>
    <li>Konsekuensi praktis: relasi antara $P$ dan $P'$ bersifat simetris (saling berinversi satu sama lain).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi $T$ disebut involusi jika $T(T(P)) = P$ atau $T^{-1} = T$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$OP'' = \frac{k^2}{OP'} = \frac{k^2}{k^2 / OP} = OP \implies P'' = P$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $k = 6$, titik $P(2, 0)$ dipetakan ke $P'(18, 0)$. Jika $P'(18, 0)$ diinversi lagi terhadap lingkaran yang sama, jarak barunya $\frac{36}{18} = 2$, tepat kembali ke $P(2, 0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku apabila kedua inversi memakai pusat $O$ dan jari-jari $k$ yang sama persis; komposisi dua inversi terhadap lingkaran berbeda bukan involusi.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan pembuktian dua arah antara garis dan lingkaran pada Bab 3 dan Bab 4. (Sumber: Cut-the-Knot, Inversion: Introduction).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menginversi terhadap lingkaran berpusat sama dengan jari-jari berbeda ($k_1 \neq k_2$) tetap mengembalikan titik ke posisi semula (padahal menghasilkan dilatasi berskala $(k_2/k_1)^2$).</p>
  </details>
  <details>
  <summary><h3>D. Hubungan jarak antara dua pasangan titik hasil inversi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus jarak $P'Q'$ antara dua titik bayangan dalam suku jarak asal $PQ$, $OP$, $OQ$, dan $k^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dan menggunakan rumus $P'Q' = \frac{k^2 \cdot PQ}{OP \cdot OQ}$ melalui kesebangunan segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesebangunan $\triangle OPQ \sim \triangle OQ'P'$ karena $\angle POQ = \angle Q'OP'$ dan $\frac{OP}{OQ'} = \frac{OQ}{OP'}$ (dari $OP \cdot OP' = OQ \cdot OQ' = k^2$).</li>
    <li>Perbandingan sisi bersesuaian menghasilkan $\frac{P'Q'}{PQ} = \frac{OP'}{OQ} = \frac{k^2}{OP \cdot OQ}$.</li>
    <li>Kesimpulan: inversi bukan isometri karena tidak mengawetkan jarak ($P'Q' \neq PQ$ secara umum).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan segitiga $\triangle OPQ$ dan $\triangle OQ'P'$ sebangun dengan urutan simpul terbalik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$P'Q' = \frac{k^2 \cdot PQ}{OP \cdot OQ}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $O(0,0)$ dan $k = 6$, titik $P(3, 0)$ dan $Q(0, 4)$ berjarak $PQ = 5$. Bayangannya adalah $P'(12, 0)$ dan $Q'(0, 9)$, yang berjarak $P'Q' = \sqrt{12^2 + 9^2} = 15$; sesuai rumus $\frac{36 \cdot 5}{3 \cdot 4} = 15$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sembarang dua titik $P, Q \neq O$, baik segaris dengan $O$ maupun tidak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama untuk membuktikan Teorema Ptolemy dengan inversi pada Bab 15. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang perbandingan kesebangunan tanpa membalik urutan simpul ($\triangle OPQ \sim \triangle OP'Q'$ adalah salah kecuali $OP = OQ$).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa hasil bayangan dengan jangka dan pembuktian sifat segitiga siku-siku</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi konstruksi titik inversi secara grafis memakai sifat proyeksi segitiga siku-siku pada lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi titik inversi $P'$ dari $P$ dengan jangka dan penggaris lalu memverifikasi panjang $OP'$ secara aljabar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk $P$ di luar lingkaran $\omega(O, k)$: buat dua garis singgung dari $P$ ke $\omega$ di titik $T_1, T_2$; titik potong $T_1T_2$ dengan $OP$ adalah $P'$.</li>
    <li>Bukti lewat segitiga siku-siku $\triangle OTP$ ($\angle T = 90^\circ$): tinggi $TP'$ membagi sisi miring sehingga $OP' \cdot OP = OT^2 = k^2$.</li>
    <li>Untuk $P$ di dalam $\omega$: tarik garis tegak lurus $OP$ di $P$ memotong $\omega$ di $T$, lalu buat garis singgung di $T$ memotong sinar $\overrightarrow{OP}$ di $P'$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis $T_1T_2$ disebut garis kutub (polar) dari titik kutub (pole) $P$ terhadap lingkaran $\omega$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $\triangle OTP$ siku-siku di $T$ dengan $TP' \perp OP$, berlaku teorema proyeksi Euclid: $OT^2 = OP' \cdot OP$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $k = 6\text{ cm}$ dan $OP = 10\text{ cm}$, garis singgung $PT = \sqrt{10^2 - 6^2} = 8\text{ cm}$. Tinggi dari $T$ ke $OP$ memotong di $P'$ sejauh $OP' = \frac{6^2}{10} = 3{,}6\text{ cm}$ dari $O$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada konstruksi dasar satu titik; konstruksi kurva dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri inversi dengan proyeksi tegak lurus segitiga siku-siku yang akan diperdalam di Bab 9–10. (Sumber: Cut-the-Knot, Inversion: Introduction).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan titik tengah segmen $OP$ sebagai pusat lingkaran bantu untuk kasus $P$ di dalam lingkaran acuan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Inversi garis menjadi lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bagaimana garis lurus yang melalui pusat inversi tetap menjadi dirinya sendiri sedangkan garis di luar pusat berubah menjadi lingkaran yang melewati pusat inversi.</p>
  <details>
  <summary><h3>A. Garis yang melalui pusat inversi dipetakan ke dirinya sendiri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku invarian himpunan pada setiap garis lurus yang melewati titik pusat inversi $O$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa garis $\ell$ yang melalui pusat $O$ dipetakan ke garis $\ell$ itu sendiri (tanpa $O$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk setiap titik $P \in \ell$ ($P \neq O$), sinar $\overrightarrow{OP}$ berimpit dengan garis $\ell$, sehingga $P' \in \ell$.</li>
    <li>Karena inversi bersifat involusi, seluruh titik pada $\ell \setminus \{O\}$ saling bertukar posisi di sepanjang garis yang sama.</li>
    <li>Garis $\ell$ bersifat invarian secara keseluruhan (setwise invariant), meski hanya dua titik potongnya dengan $\omega$ yang tetap secara titik demi titik (pointwise invariant).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian himpunan (setwise invariant) berarti $I(\ell \setminus \{O\}) = \ell \setminus \{O\}$, berbeda dari invarian titik demi titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Garis melalui $O(0,0)$ berbentuk $ax + by = 0$; substitusi $x' = \frac{k^2 x}{r^2}, y' = \frac{k^2 y}{r^2}$ menghasilkan $ax' + by' = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Garis $y = 2x$ diinversi terhadap $x^2 + y^2 = 20$. Titik $(1, 2)$ dipetakan ke $(4, 8)$ dan titik $(2, 4)$ ke $(2, 4)$, keduanya tetap berada pada garis $y = 2x$.</p>
  <h4>Batas Cakupan</h4>
  <p>Memisahkan kasus khusus garis melalui $O$ dari garis umum yang tidak melalui $O$ pada Subbab 3.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembuktian cepat saat memilih pusat inversi di titik potong garis. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa setiap titik pada garis yang melalui $O$ tidak berpindah posisi sama sekali.</p>
  </details>
  <details>
  <summary><h3>B. Garis tidak melalui pusat inversi berubah menjadi lingkaran melalui pusat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan salah satu teorema paling mencolok dalam inversi: garis lurus biasa berubah menjadi lingkaran yang melewati pusat $O$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa bayangan garis $\ell$ yang tidak melalui pusat $O$ adalah lingkaran melalui $O$ (dikurangi titik $O$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tarik garis tegak lurus dari pusat $O$ ke garis $\ell$ dengan titik kaki $A$ ($OA = d > 0$), dan tentukan bayangannya $A'$ ($OA' = \frac{k^2}{d}$).</li>
    <li>Untuk sembarang titik $P \in \ell$, segitiga $\triangle OAP$ siku-siku di $A$; dari kesebangunan $\triangle OAP \sim \triangle OP'A'$ diperoleh $\angle OP'A' = \angle OAP = 90^\circ$.</li>
    <li>Menurut teorema Thales, himpunan titik $P'$ yang memenuhi $\angle OP'A' = 90^\circ$ adalah lingkaran berdiameter $OA'$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$A$ proyeksi tegak lurus $O$ ke $\ell$, $d = OA > 0$ jarak pusat ke garis, dan $OA'$ adalah diameter lingkaran bayangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $P \in \ell$, maka $P'$ terletak pada lingkaran berdiameter $OA'$ dengan pusat $C' = \frac{1}{2}(O + A')$ dan jari-jari $r' = \frac{k^2}{2d}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Garis $x = 3$ ($d = 3$) diinversi terhadap $x^2 + y^2 = 36$ ($k = 6$). Kaki tegak lurus $A(3, 0)$ dipetakan ke $A'(12, 0)$, sehingga bayangan garis adalah lingkaran berdiameter $OA' = 12$ (pusat $(6, 0)$, jari-jari $6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Titik $O$ sendiri pada lingkaran bayangan berkorespondensi dengan titik $\infty$ pada garis $\ell$.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan kebalikan langsung dari teorema lingkaran melalui $O$ pada Subbab 4.A. (Sumber: Wolfram MathWorld, Inversion).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lingkaran bayangan berdiameter sama dengan jarak $OA$ atau berpusat di titik $A$.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan pusat dan jari-jari lingkaran bayangan dari persamaan garis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus aljabar langsung untuk pusat dan jari-jari lingkaran hasil inversi suatu garis lurus $ax + by = c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah persamaan garis linear $ax + by = c$ ($c \neq 0$) menjadi persamaan lingkaran hasil inversi beserta pusat dan jari-jarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi inversi balik $x = \frac{k^2 x'}{x'^2 + y'^2}$ dan $y = \frac{k^2 y'}{x'^2 + y'^2}$ ke $ax + by = c$.</li>
    <li>Perkalian kedua ruas dengan $\frac{x'^2 + y'^2}{c}$ menghasilkan persamaan lingkaran $x'^2 + y'^2 - \frac{ak^2}{c}x' - \frac{bk^2}{c}y' = 0$.</li>
    <li>Identifikasi pusat lingkaran bayangan $\left(\frac{ak^2}{2c}, \frac{bk^2}{2c}\right)$ dan jari-jari $r' = \frac{k^2 \sqrt{a^2+b^2}}{2|c|} = \frac{k^2}{2d}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan garis umum $ax + by = c$ dengan $c \neq 0$ berjarak $d = \frac{|c|}{\sqrt{a^2+b^2}}$ dari pusat $O(0,0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$x'^2 + y'^2 - \frac{ak^2}{c}x' - \frac{bk^2}{c}y' = 0$; pusat $C'\left(\frac{ak^2}{2c}, \frac{bk^2}{2c}\right)$, jari-jari $r' = \frac{k^2}{2d}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Garis $3x + 4y = 10$ diinversi terhadap $x^2 + y^2 = 25$ ($k^2 = 25$): $d = \frac{10}{5} = 2$, pusat bayangan $C'\left(\frac{75}{20}, \frac{100}{20}\right) = (3{,}75;\, 5)$, dan jari-jari $r' = \frac{25}{4} = 6{,}25$. Cek: $\sqrt{3{,}75^2 + 5^2} = 6{,}25$, tepat melalui $O(0,0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan sistem koordinat dengan pusat inversi di titik asal $O(0,0)$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan metode aljabar cepat untuk memverifikasi hasil konstruksi geometris di Bab 6. (Sumber: Wolfram MathWorld, Inversion).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa tanda koefisien pusat lingkaran berlawanan dengan tanda pada bentuk $x'^2 + y'^2 + Dx' + Ey' = 0$.</p>
  </details>
  <details>
  <summary><h3>D. Kasus khusus: garis sejajar, garis bersinggungan lingkaran, dan garis memotong lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana kedudukan garis terhadap lingkaran acuan menentukan bentuk dan posisi lingkaran bayangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memprediksi posisi lingkaran bayangan dari garis yang memotong, menyinggung, atau tidak memotong lingkaran acuan $\omega$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis memotong $\omega$ di dua titik $M, N$: lingkaran bayangan juga melewati $M, N$, dan $O$ (karena $M, N$ titik tetap).</li>
    <li>Garis menyinggung $\omega$ di titik $T$: lingkaran bayangan berdiameter $OT$ dan menyinggung $\omega$ dari dalam tepat di $T$.</li>
    <li>Dua garis sejajar yang tidak melalui $O$: bayangannya adalah dua lingkaran yang saling bersinggungan di $O$ dengan garis singgung bersama sejajar kedua garis asal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong garis dengan lingkaran acuan $\omega$ adalah titik tetap yang wajib dilalui lingkaran bayangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Garis singgung $\omega$ ($d = k$) $\implies$ lingkaran bayangan berjari-jari $r' = \frac{k^2}{2k} = \frac{k}{2}$ (berdiameter $k$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Garis $x = 6$ menyinggung $x^2 + y^2 = 36$ di $T(6, 0)$. Bayangannya adalah lingkaran berdiameter $OT = 6$ dengan pusat $(3, 0)$ dan jari-jari $3\text{ cm}$, menyinggung $\omega$ di $(6, 0)$. Garis sejajar $x = 12$ menjadi lingkaran berpusat $(1{,}5;\, 0)$ berjari-jari $1{,}5$, sehingga kedua lingkaran bayangan bersinggungan di $O(0,0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada garis-garis yang tidak melalui $O$ (garis melalui $O$ sudah dibahas di Subbab 3.A).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana kesejajaran berubah menjadi persinggungan di pusat $O$, kunci pembuktian Bab 15. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua garis sejajar tetap menghasilkan dua lingkaran yang saling lepas setelah diinversi.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun bukti dan memeriksa hasil inversi garis</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan bukti geometris dua arah bahwa setiap lingkaran melalui $O$ berasal dari tepat satu garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan langkah pembuktian lengkap konversi garis ke lingkaran dan menguji titik sampel pada hasil bayangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur bukti formal: (1) tetapkan kaki tegak lurus $A$, (2) buktikan kesebangunan $\triangle OAP \sim \triangle OP'A'$, (3) terapkan sudut keliling $90^\circ$ (Thales).</li>
    <li>Pengecekan tiga titik sampel pada garis untuk memastikan ketiganya memenuhi persamaan lingkaran bayangan.</li>
    <li>Verifikasi titik-titik tetap jika garis memotong lingkaran acuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti dua arah (jika dan hanya jika) memanfaatkan sifat involusi $I(I(\ell)) = \ell$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji titik sampel $P_i \in \ell$: pastikan $P_i'$ memenuhi $(x' - h)^2 + (y' - m)^2 = r'^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk garis $y = 4$ dan $k = 4$: lingkaran bayangan berpusat $(0, 2)$ berjari-jari $2$. Uji titik $P(4, 4)$ ($OP^2 = 32$) menghasilkan $P' = \left(\frac{16 \cdot 4}{32}, \frac{16 \cdot 4}{32}\right) = (2, 2)$, yang memenuhi $2^2 + (2-2)^2 = 4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada ketertiban penulisan bukti geometris tingkat menengah-atas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci pemahaman inversi garis sebelum berlanjut ke inversi lingkaran umum pada Bab 4. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bukti cukup dengan menguji dua titik lalu menyimpulkan kurva bayangan pasti lingkaran tanpa argumen sudut siku-siku.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Inversi lingkaran menjadi lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas transformasi lingkaran di bawah inversi: lingkaran melalui pusat menjadi garis lurus, sedangkan lingkaran lainnya tetap menjadi lingkaran dengan pusat dan jari-jari baru.</p>
  <details>
  <summary><h3>A. Lingkaran yang melalui pusat inversi berubah menjadi garis lurus</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kebalikan dari Subbab 3.B: lingkaran yang melewati pusat inversi $O$ terbentang menjadi garis lurus yang tidak melewati $O$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan persamaan garis lurus hasil inversi dari lingkaran yang melalui pusat $O$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan langsung sifat involusi pada Subbab 3.B: jika garis $\ell$ ($O \notin \ell$) dipetakan ke lingkaran $C$ ($O \in C$), maka $C \setminus \{O\}$ dipetakan kembali ke $\ell$.</li>
    <li>Arah garis bayangan $\ell'$ selalu tegak lurus terhadap garis yang menghubungkan pusat $O$ dan pusat lingkaran asal $C$.</li>
    <li>Penentuan posisi garis bayangan lewat bayangan diameter $OA$ yang melalui pusat $O$: garis $\ell'$ melalui $A'$ dan tegak lurus $OA$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran $C$ melalui $O$ berdiameter $OA = 2R$ dipetakan ke garis $\ell'$ melalui $A'$ tegak lurus $OA$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkaran $x^2 + y^2 + Dx + Ey = 0$ ($O(0,0)$ pada lingkaran) diinversi terhadap $x^2 + y^2 = k^2$ menjadi garis lurus $Dx' + Ey' + k^2 = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran $(x - 5)^2 + y^2 = 25$ (berpusat $(5,0)$, jari-jari $5$, melalui $O(0,0)$) ditulis $x^2 + y^2 - 10x = 0$. Diinversi terhadap $x^2 + y^2 = 36$, bayangannya adalah garis $-10x' + 36 = 0 \implies x' = 3{,}6$ (tegak lurus sumbu-$x$).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkaran harus tepat melewati pusat inversi $O$; jika meleset sedikit saja dari $O$, bayangannya tetap lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan teknik paling sering dipakai dalam pembuktian olimpiade untuk meluruskan lingkaran yang berpotongan di $O$. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lingkaran yang melalui $O$ menghasilkan garis yang juga melewati $O$.</p>
  </details>
  <details>
  <summary><h3>B. Lingkaran yang tidak melalui pusat inversi tetap menjadi lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika pusat $O$ tidak berada pada keliling lingkaran asal $C$, bayangannya tetap berupa lingkaran tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat ketertutupan lingkaran oleh inversi dan membedakan posisi pusat bayangan terhadap pusat lingkaran asal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti aljabar: substitusi $x = \frac{k^2 x'}{r'^2}, y = \frac{k^2 y'}{r'^2}$ ke $x^2 + y^2 + Dx + Ey + F = 0$ ($F \neq 0$) menghasilkan $F(x'^2 + y'^2) + Dk^2 x' + Ek^2 y' + k^4 = 0$.</li>
    <li>Karena $F \neq 0$, koefisien $x'^2$ dan $y'^2$ sama dan tak nol, membuktikan kurva bayangan adalah lingkaran.</li>
    <li>Peringatan penting: pusat lingkaran bayangan $C'$ BUKAN bayangan inversi dari pusat lingkaran asal $C$ ($C' \neq I(C)$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta $F$ pada persamaan umum lingkaran $x^2 + y^2 + Dx + Ey + F = 0$ sama dengan kuasa titik $O$ terhadap lingkaran tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $F \neq 0$, hasil inversi adalah lingkaran $x'^2 + y'^2 + \frac{Dk^2}{F}x' + \frac{Ek^2}{F}y' + \frac{k^4}{F} = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran $(x - 5)^2 + y^2 = 9$ ($C(5,0)$, $r = 3$, tidak melalui $O$) memiliki $x^2 + y^2 - 10x + 16 = 0$ ($F = 16$). Diinversi terhadap $x^2 + y^2 = 16$ ($k^2 = 16$) menghasilkan $x'^2 + y'^2 - 10x' + 16 = 0$ (lingkaran itu sendiri!), padahal $I(5,0) = (3{,}2;\, 0) \neq (5,0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk semua lingkaran yang tidak melewati $O$, baik $O$ di dalam maupun di luar lingkaran asal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan suku konstanta $F$ secara langsung dengan konsep kuasa titik yang akan dibahas mendalam di Bab 5. (Sumber: Wolfram MathWorld, Inversion).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pusat lingkaran bayangan $C'$ dapat dicari dengan menginversi titik pusat $C$ secara langsung.</p>
  </details>
  <details>
  <summary><h3>C. Rumus pusat dan jari-jari lingkaran bayangan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksplisit untuk menghitung jari-jari $r'$ dan jarak pusat $OC'$ lingkaran bayangan dari parameter lingkaran asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pusat $C'$ dan jari-jari $r'$ lingkaran bayangan menggunakan $k^2$, jarak pusat $d = OC$, dan jari-jari asal $r$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari persamaan $F = d^2 - r^2$ (kuasa titik $O$ terhadap lingkaran $C$), faktor skala dilatasi homotetik dari $C$ ke $C'$ adalah $s = \frac{k^2}{d^2 - r^2}$.</li>
    <li>Jari-jari bayangan: $r' = \left|\frac{k^2}{d^2 - r^2}\right| r = \frac{k^2 r}{|d^2 - r^2|}$.</li>
    <li>Posisi vektor pusat bayangan: $\overrightarrow{OC'} = \frac{k^2}{d^2 - r^2} \overrightarrow{OC}$ (searah jika $O$ di luar $C$, berlawanan arah jika $O$ di dalam $C$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$d = OC$ jarak pusat inversi ke pusat lingkaran asal $C$, $r$ jari-jari asal, dan $p = d^2 - r^2$ kuasa titik $O$ terhadap $C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$r' = \frac{k^2 r}{|d^2 - r^2|}$; $\overrightarrow{OC'} = \frac{k^2}{d^2 - r^2}\overrightarrow{OC}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran berpusat $C(6, 0)$ ($d = 6$) dan berjari-jari $r = 4$ diinversi terhadap $O(0,0)$ dengan $k = 5$ ($k^2 = 25$). Kuasa $d^2 - r^2 = 36 - 16 = 20$. Maka $r' = \frac{25 \cdot 4}{20} = 5$ dan pusat $C' = \left(\frac{25}{20} \cdot 6,\; 0\right) = (7{,}5;\, 0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus tidak berlaku saat $d = r$ (karena penyebut nol, lingkaran melalui $O$ menjadi garis lurus).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan inversi dengan konsep homothety (dilatasi berpusat $O$) pada Subbab 4.D. (Sumber: Wolfram MathWorld, Inversion).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memberi tanda nilai mutlak pada $|d^2 - r^2|$ ketika $O$ berada di dalam lingkaran asal ($d < r$).</p>
  </details>
  <details>
  <summary><h3>D. Contoh memetakan dua lingkaran sepusat dan tidak sepusat</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana inversi mengubah dua lingkaran sepusat atau dua lingkaran yang tidak sepusat tergantung posisi $O$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan bayangan dua lingkaran sepusat maupun dua lingkaran terpisah setelah inversi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua lingkaran sepusat berpusat di $O$ (konsentris terhadap pusat inversi): tetap sepusat di $O$ dengan jari-jari $\frac{k^2}{r_1}$ dan $\frac{k^2}{r_2}$ (urutannya tertukar).</li>
    <li>Dua lingkaran sepusat dengan pusat $C \neq O$: setelah diinversi TIDAK lagi sepusat karena faktor $\frac{k^2}{d^2 - r_i^2}$ bergantung pada $r_i$.</li>
    <li>Kebalikannya (sifat penting): sembarang dua lingkaran yang tidak berpotongan selalu dapat diinversi menjadi sepusat dengan memilih pusat $O$ yang tepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran konsentris terhadap $O$ memiliki $d = 0$, sehingga $\overrightarrow{OC'} = \vec{0}$ dan $r_i' = \frac{k^2}{r_i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $C(d, 0) \neq O$, lingkaran berjari-jari $r_1 < r_2$ menghasilkan $OC_1' = \frac{k^2 d}{d^2 - r_1^2} \neq OC_2' = \frac{k^2 d}{d^2 - r_2^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua lingkaran berpusat $C(5, 0)$ berjari-jari $r_1 = 2$ dan $r_2 = 3$ diinversi terhadap $O(0,0)$ ($k = 4$, $k^2 = 16$). Lingkaran pertama menjadi berpusat $\left(\frac{80}{21}, 0\right)$ ($r_1' = \frac{32}{21}$), sedangkan yang kedua berpusat $(5, 0)$ ($r_2' = 3$); keduanya tidak lagi sepusat.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas perhitungan langsung bayangan; cara mencari titik $O$ pembuat sepusat (titik batas/limiting points) dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan perbedaan perilaku pusat $C = O$ vs $C \neq O$ dan menjadi motivasi teknik penyederhanaan soal di Bab 15. (Sumber: Cut-the-Knot, Inversion: Introduction).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua lingkaran sepusat di mana pun pusatnya akan selalu tetap sepusat setelah diinversi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menggambar dan memverifikasi bayangan lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan bayangan lingkaran baik secara aljabar maupun grafis menggunakan ujung-ujung diameter pada garis pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi lingkaran bayangan $C'$ dengan hanya menginversi kedua ujung diameter lingkaran $C$ yang segaris dengan $O$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tarik garis melalui $O$ dan pusat $C$ yang memotong lingkaran $C$ di dua titik diameter ekstrem $P_1$ dan $P_2$.</li>
    <li>Inversi titik $P_1$ ke $P_1'$ dan $P_2$ ke $P_2'$ pada garis $OC$.</li>
    <li>Karena $OC$ tegak lurus terhadap $C$ di $P_1$ dan $P_2$, bayangannya juga tegak lurus terhadap $OC$ di $P_1'$ dan $P_2'$, sehingga segmen $P_1'P_2'$ tepat merupakan diameter lingkaran bayangan $C'$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_1, P_2$ adalah titik potong garis sentral $OC$ dengan lingkaran asal $C$ ($OP_1 = d - r$ atau $|d - r|$, $OP_2 = d + r$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pusat bayangan $C'$ adalah titik tengah segmen $P_1'P_2'$, dan jari-jari $r' = \frac{1}{2}|OP_1' - OP_2'|$ (atau $\frac{1}{2}(OP_1' + OP_2')$ jika $O$ di dalam $C$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $O(0,0)$, $k = 6$, dan lingkaran berpusat $C(5, 0)$ dengan $r = 3$: ujung diameter adalah $P_1(2, 0)$ dan $P_2(8, 0)$. Inversinya $P_1'(18, 0)$ dan $P_2'(4{,}5;\, 0)$. Titik tengahnya $C'(11{,}25;\, 0)$ dan jari-jarinya $\frac{18 - 4{,}5}{2} = 6{,}75$ (cocok dengan rumus $\frac{36 \cdot 3}{25 - 9} = 6{,}75$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk semua lingkaran yang tidak melalui $O$ dengan memperhatikan arah vektor saat $O$ berada di dalam $C$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan metode aljabar Subbab 4.C dengan metode konstruksi praktis di Bab 6. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil titik tengah dari hasil inversi dua titik sembarang pada lingkaran yang tidak terletak pada garis sentral $OC$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Kuasa titik dalam inversi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan kuasa titik terhadap lingkaran dengan jari-jari inversi, lingkaran ortogonal yang bersifat invarian, serta sumbu kuasa dua lingkaran.</p>
  <details>
  <summary><h3>A. Hubungan langsung kuasa titik terhadap lingkaran dengan inversi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep klasik kuasa titik (power of a point) terhadap lingkaran dengan pemetaan inversi melalui sekant dan garis singgung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami definisi kuasa titik $p(O, C) = d^2 - r^2$ dan menafsirkan artinya bagi inversi lingkaran $C$ terhadap pusat $O$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kuasa titik $O$ terhadap lingkaran $C(M, r)$: $\Pi_C(O) = OM^2 - r^2 = d^2 - r^2$.</li>
    <li>Jika garis melalui $O$ memotong $C$ di $A$ dan $B$, maka $OA \cdot OB = |d^2 - r^2|$ (bertanda positif jika $O$ di luar, negatif jika $O$ di dalam, nol jika $O \in C$).</li>
    <li>Jika $k^2 = \Pi_C(O)$ (ketika $O$ di luar $C$), maka titik $A$ dan $B$ saling berinversi satu sama lain, sehingga lingkaran $C$ bersifat invarian himpunan!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Pi_C(O) = d^2 - r^2$ adalah kuasa titik $O$ terhadap lingkaran $C(M, r)$ dengan $d = OM$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $O$ di luar $C$ dan ditarik garis singgung $OT$ ($T \in C$), maka $OT^2 = d^2 - r^2 = OA \cdot OB$; memilih $k = OT$ membuat $I(C) = C$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran $C$ berpusat $M(5, 0)$ berjari-jari $r = 3$ memiliki kuasa terhadap $O(0,0)$ sebesar $\Pi_C(O) = 5^2 - 3^2 = 16$. Panjang garis singgung dari $O$ adalah $OT = \sqrt{16} = 4$. Jika dipilih lingkaran acuan berjari-jari $k = 4$, setiap garis melalui $O$ yang memotong $C$ di $A, B$ memenuhi $OA \cdot OB = 16 = k^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada kuasa titik di bidang datar 2D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan makna geometris di balik penyebut $d^2 - r^2$ yang muncul pada Subbab 4.C. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tanda kuasa titik selalu positif, padahal bernilai negatif saat $O$ berada di dalam lingkaran $C$.</p>
  </details>
  <details>
  <summary><h3>B. Lingkaran ortogonal terhadap lingkaran acuan dan sifat invarian</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa lingkaran yang memotong lingkaran acuan secara tegak lurus ($90^\circ$) selalu dipetakan ke dirinya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi syarat ortogonalitas dua lingkaran ($d^2 = k^2 + r^2$) dan membuktikan sifat invarian lingkaran ortogonal di bawah inversi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua lingkaran berpusat $O, M$ dan berjari-jari $k, r$ saling tegak lurus (ortogonal) jika dan hanya jika $OM^2 = k^2 + r^2$ (teorema Pythagoras pada titik potong $T$).</li>
    <li>Syarat tersebut ekuivalen dengan $\Pi_C(O) = OM^2 - r^2 = k^2$.</li>
    <li>Akibat langsung: lingkaran $C$ yang ortogonal terhadap lingkaran acuan $\omega$ bersifat invarian himpunan ($I(C) = C$), menukar busur di dalam $\omega$ dengan busur di luar $\omega$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua lingkaran berpotongan di $T$ disebut ortogonal jika garis singgung keduanya di $T$ membentuk sudut $90^\circ$ (atau $\angle OTM = 90^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat ortogonalitas: $d^2 - r^2 = k^2 \iff r' = \frac{k^2 r}{d^2 - r^2} = r$ dan $C' = \frac{k^2}{d^2 - r^2} C = C$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran acuan $\omega$: $x^2 + y^2 = 9$ ($k = 3$). Lingkaran $C$ berpusat $M(5, 0)$ dan berjari-jari $r = 4$ memenuhi $OM^2 = 25 = 3^2 + 4^2$, sehingga $C$ tegak lurus $\omega$ di titik potongnya. Garis dari $O$ memotong $C$ di $(1,0)$ dan $(9,0)$ yang memenuhi $1 \cdot 9 = 9 = k^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ortogonalitas dua lingkaran; ortogonalitas garis-lingkaran (garis melalui pusat) sudah menjadi kasus khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi definisi alternatif inversi: $P'$ adalah titik potong kedua dari semua lingkaran melalui $P$ yang ortogonal terhadap $\omega$. (Sumber: Cut-the-Knot, Inversion: Introduction).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua lingkaran yang berpotongan tegak lurus mempunyai jarak pusat $d = k + r$, padahal $d = \sqrt{k^2 + r^2}$.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan jari-jari lingkaran acuan agar dua lingkaran atau titik saling berinversi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kuasa titik untuk memilih posisi pusat $O$ dan jari-jari $k$ agar sepasang titik atau dua lingkaran tertentu memenuhi relasi inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan nilai $k$ yang membuat lingkaran tetap menjadi dirinya sendiri atau menukar dua lingkaran satu sama lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Agar lingkaran $C(M, r)$ invarian dari titik luar $O$: pilih $k = \sqrt{OM^2 - r^2}$ (panjang garis singgung dari $O$ ke $C$).</li>
    <li>Agar dua titik $A, B$ saling berinversi terhadap $O$ pada sinar $\overrightarrow{OAB}$: pilih $k = \sqrt{OA \cdot OB}$.</li>
    <li>Agar dua lingkaran $C_1, C_2$ saling berinversi: pilih $O$ pada pusat homoteti (pusat kesebangunan) luar atau dalam keduanya dan $k^2$ sama dengan hasil kali jarak dua titik antihomolog.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik antihomolog adalah sepasang titik pada $C_1$ dan $C_2$ yang terletak pada satu garis melalui pusat homoteti tetapi tidak sejajar jari-jarinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk titik $A, B$ sepihak dari $O$: $k = \sqrt{OA \cdot OB}$; untuk lingkaran $C_1(r_1), C_2(r_2)$ dengan pusat homoteti luar $H$: $\frac{HC_2}{HC_1} = \frac{r_2}{r_1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Titik $A(2, 0)$ dan $B(8, 0)$ berada pada sinar positif sumbu-$x$ dari $O(0,0)$. Agar $A$ dan $B$ saling berinversi, jari-jari lingkaran acuan harus $k = \sqrt{2 \cdot 8} = 4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan pusat homoteti difokuskan pada dua lingkaran berjari-jari berbeda yang tidak sepusat.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka strategi memilih lingkaran inversi yang tepat pada pembuktian Bab 15. (Sumber: Cut-the-Knot, Inversion: Introduction).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $k = \frac{OA + OB}{2}$ (rata-rata aritmetika) alih-alih $\sqrt{OA \cdot OB}$ (rata-rata geometrik).</p>
  </details>
  <details>
  <summary><h3>D. Sumbu kuasa (radical axis) dan pusat kuasa tiga lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan garis sumbu kuasa tempat dua lingkaran memiliki kuasa sama serta kaitannya dengan keluarga lingkaran ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan persamaan sumbu kuasa dua lingkaran serta mengidentifikasi hubungan sumbu kuasa dengan lingkaran inversi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu kuasa dua lingkaran $C_1 = 0$ dan $C_2 = 0$ adalah tempat kedudukan titik $P$ dengan $\Pi_{C_1}(P) = \Pi_{C_2}(P)$, diperoleh dengan mengurangkan kedua persamaan lingkaran.</li>
    <li>Sifat kunci: sumbu kuasa selalu tegak lurus terhadap garis yang menghubungkan kedua pusat lingkaran.</li>
    <li>Setiap titik pada sumbu kuasa menjadi pusat lingkaran yang dapat dibuat ortogonal terhadap kedua lingkaran sekaligus (jika titik berada di luar keduanya).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $C_1: x^2 + y^2 + D_1x + E_1y + F_1 = 0$ dan $C_2: x^2 + y^2 + D_2x + E_2y + F_2 = 0$, sumbu kuasanya adalah $(D_1 - D_2)x + (E_1 - E_2)y + (F_1 - F_2) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $P$ pada sumbu kuasa berada di luar $C_1$ dan $C_2$, memilih $k = \sqrt{\Pi_{C_1}(P)}$ membuat kedua lingkaran invarian sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran $C_1: x^2 + y^2 - 4x = 0$ dan $C_2: x^2 + y^2 - 10x + 16 = 0$ memiliki sumbu kuasa $6x - 16 = 0 \implies x = \frac{8}{3}$. Titik $P\left(\frac{8}{3}, 0\right)$ memiliki kuasa sama terhadap $C_1$ dan $C_2$, yakni $\frac{64}{9} - \frac{32}{3} = -\frac{32}{9}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada lingkaran-lingkaran yang tidak sepusat (lingkaran sepusat tidak memiliki sumbu kuasa berhingga).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi alat kuasa titik untuk menyederhanakan sistem beberapa lingkaran sekaligus di Bab 15. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua lingkaran yang tidak berpotongan tidak memiliki sumbu kuasa, padahal sumbu kuasanya tetap ada di antara keduanya.</p>
  </details>
  <details>
  <summary><h3>E. Latihan hitungan terpadu kuasa titik dan inversi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan perhitungan panjang garis singgung, sekant, sumbu kuasa, dan inversi dalam satu rangkaian soal analitis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan soal-soal perhitungan kuasa titik untuk menentukan jari-jari inversi, jarak bayangan, dan titik potong ortogonal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung panjang tali busur hasil sekant dari pusat inversi menggunakan $OA \cdot OB = k^2$.</li>
    <li>Menentukan jari-jari lingkaran baru yang ortogonal terhadap dua atau tiga lingkaran yang diberikan.</li>
    <li>Memverifikasi hasil aljabar menggunakan konstruksi atau cek jarak Euclidean.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang segmen dalam lingkaran pada sekant $OAB$ adalah $AB = |OB - OA| = \left|\frac{k^2}{OA} - OA\right|$ (jika $k^2 = \Pi_C(O)$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $O$ berkuasa $p = d^2 - r^2 > 0$ terhadap $C$, lingkaran berpusat $O$ berjari-jari $k = \sqrt{p}$ memotong $C$ secara ortogonal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari pusat $O(0,0)$, suatu sekant memotong lingkaran $C$ di $A$ ($OA = 4\text{ cm}$) dan $B$ ($OB = 9\text{ cm}$). Maka panjang garis singgung dari $O$ ke $C$ adalah $OT = \sqrt{4 \cdot 9} = 6\text{ cm}$. Jika $C$ diinversi terhadap lingkaran berpusat $O$ dan jari-jari $k = 6\text{ cm}$, titik $A$ berpindah ke $B$ dan $C$ tetap menjadi dirinya sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Terfokus pada soal-soal terhitung tanpa bukti teorema lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan keahlian teknis untuk konstruksi grafis di Bab 6. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $OA + AB$ secara keliru atau lupa bahwa dalam rumus kuasa titik kedua segmen diukur dari titik luar $O$ ($OA$ dan $OB$), bukan $OA$ dan $AB$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Konstruksi bayangan hasil inversi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan metode konstruksi jangka dan penggaris untuk melukis bayangan titik, garis, lingkaran, serta busur hasil inversi beserta cara verifikasinya.</p>
  <details>
  <summary><h3>A. Konstruksi titik bayangan memakai garis singgung dan garis tegak lurus</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan metode konstruksi klasik Euclidean (hanya jangka dan penggaris tak berskala) untuk menemukan bayangan titik di dalam maupun di luar lingkaran acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi bayangan titik $P$ dengan dua metode standar jangka-penggaris tergantung apakah $OP > k$ atau $OP < k$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1 ($OP > k$): buat lingkaran berdiameter $OP$ (pusat titik tengah $M$) memotong $\omega$ di $T$; tarik garis dari $T$ tegak lurus $OP$ untuk mendapatkan $P'$ di $OP$.</li>
    <li>Kasus 2 ($0 < OP < k$): tarik garis melalui $P$ tegak lurus $OP$ memotong $\omega$ di $T$; buat garis singgung $\omega$ di $T$ (tegak lurus $OT$) hingga memotong sinar $\overrightarrow{OP}$ di $P'$.</li>
    <li>Kasus khusus ($OP = k$): tidak perlu konstruksi karena $P' = P$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi polar (garis kutub) memanfaatkan sifat bahwa segitiga $\triangle OTP$ atau $\triangle OTP'$ selalu siku-siku di $T$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti konstruksi: $\triangle OTP' \sim \triangle OPT$ (keduanya siku-siku dengan sudut persekutuan $\angle O$) $\implies OP \cdot OP' = OT^2 = k^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan $\omega$ berpusat $O$ dan $k = 5\text{ cm}$, serta $P$ berjarak $OP = 2{,}5\text{ cm}$ (di dalam). Tarik tegak lurus di $P$ memotong $\omega$ di $T$. Segitiga $\triangle OPT$ mempunyai sisi miring $5$ dan kaki $2{,}5$ ($\angle POT = 60^\circ$). Garis tegak lurus $OT$ di $T$ memotong sinar $\overrightarrow{OP}$ di $P'$ sejauh $OP' = \frac{5}{\cos 60^\circ} = 10\text{ cm}$ (tepat $2{,}5 \times 10 = 25$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai jangka dan penggaris lurus tanpa mengukur panjang dengan milimeter.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan kelanjutan operasional dari pembuktian segitiga siku-siku Subbab 2.E. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar garis singgung di $T$ tanpa memastikan sudut $\angle OTP' = 90^\circ$ menggunakan konstruksi tegak lurus.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi bayangan lingkaran menggunakan titik potong dan lingkaran ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan cara mengonstruksi bayangan garis atau lingkaran tanpa harus menghitung rumus jari-jari secara aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi lingkaran bayangan dari sebuah garis atau lingkaran asal menggunakan tiga titik kunci atau ujung diameter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi bayangan garis $\ell$ ($O \notin \ell$): tentukan kaki tegak lurus $A$ pada $\ell$, konstruksi $A'$, lalu buat lingkaran berdiameter $OA'$.</li>
    <li>Konstruksi bayangan lingkaran $C$ ($O \in C$): tarik diameter $OA$ dari $O$, konstruksi $A'$, lalu buat garis melalui $A'$ tegak lurus $OA$.</li>
    <li>Konstruksi bayangan lingkaran $C$ ($O \notin C$): tarik garis sentral $OC$ memotong $C$ di $P_1, P_2$, konstruksi $P_1', P_2'$, lalu gambar lingkaran berdiameter $P_1'P_2'$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis sentral adalah garis lurus yang menghubungkan pusat lingkaran inversi $O$ dan pusat lingkaran asal $C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketiga metode cukup mengonstruksi $1$ atau $2$ titik bayangan saja sebelum menggambar lingkaran/garis akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengonstruksi bayangan lingkaran $C$ berpusat $(4, 0)$ berjari-jari $2$ terhadap $\omega(O, 4)$: garis sentral adalah sumbu-$x$ yang memotong $C$ di $P_1(2, 0)$ dan $P_2(6, 0)$. Konstruksi memberi $P_1'(8, 0)$ dan $P_2'(2{,}67;\, 0)$, lalu bagi dua $P_1'P_2'$ untuk mendapat pusat lingkaran bayangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi standar memakai jangka dan penggaris; metode alternatif berbasis 3 titik tidak segaris dibahas di Subbab 6.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan algoritma titik tunggal Subbab 6.A ke seluruh objek kurva dari Bab 3 dan Bab 4. (Sumber: Cut-the-Knot, Inversion: Introduction).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengonstruksi bayangan pusat $C$ lalu menggambar lingkaran berpusat di $I(C)$ (kesalahan konseptual dari Bab 4.B).</p>
  </details>
  <details>
  <summary><h3>C. Menggambar busur lingkaran melalui tiga titik hasil inversi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara melukis bayangan suatu segmen garis atau busur lingkaran dengan memetakan tiga titik kunci (dua ujung dan satu titik tengah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi lingkaran atau busur bayangan melalui metode tiga titik bayangan serta menentukan batas busur yang bersesuaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil dua titik ujung $A, B$ dan satu titik tengah $M$ pada ruas garis atau busur asal.</li>
    <li>Konstruksi masing-masing bayangannya $A', B', M'$ menggunakan metode Subbab 6.A.</li>
    <li>Tentukan pusat lingkaran luar $\triangle A'M'B'$ dengan perpotongan dua sumbu ruas garis ($A'M'$ dan $M'B'$), lalu lukis busur dari $A'$ ke $B'$ melewati $M'$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu ruas garis (perpendicular bisector) dua tali busur selalu berpotongan tepat di pusat lingkaran luar segitiga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Busur terbuka $AB$ dipetakan menjadi busur terbuka $A'B'$ yang melewati $M'$; titik $M'$ menentukan sisi busur mana (minor atau mayor) yang menjadi bayangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruas garis vertikal dari $A(3, -3)$ ke $B(3, 3)$ dengan titik tengah $M(3, 0)$ diinversi terhadap $O(0,0), k = 6$: didapat $A'(6, -6)$, $M'(12, 0)$, $B'(6, 6)$. Sumbu tali busur berpotongan di $(6, 0)$ berjari-jari $6$, sehingga busur bayangan adalah setengah lingkaran kanan dari $(6,-6)$ lewat $(12,0)$ ke $(6,6)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku apabila $A', M', B'$ tidak segaris (bila segaris, bayangannya adalah ruas garis lurus melalui $O$).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk melukis citra segitiga atau poligon di bawah pemetaan inversi. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menginversi dua titik ujung $A$ dan $B$ lalu menghubungkannya dengan garis lurus atau memilih busur lingkaran sisi yang salah.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa ketepatan gambar konstruksi dengan sifat titik tetap dan kesebangunan</h3></summary>
  <p><strong>Catatan:</strong> Memberikan teknik uji cepat di atas kertas gambar untuk memverifikasi apakah konstruksi inversi yang dilukis sudah akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan tiga uji pemeriksaan grafis pada gambar hasil konstruksi inversi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji titik tetap: bila kurva asal memotong $\omega$, kurva bayangan harus melewati titik potong yang sama persis.</li>
    <li>Uji titik singgung: bila dua kurva asal bersinggungan di titik $T \neq O$, kedua bayangannya harus tetap bersinggungan di $T'$.</li>
    <li>Uji kesegarisan radial: letakkan penggaris di $O$ dan pastikan $P$ serta $P'$ selalu sejajar pada satu sinar dari $O$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik temu kurva pada $\omega$ menjadi jangkar visual gratis untuk mengkalibrasi ketebalan pensil dan bukaan jangka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat lolos uji grafis: deviasi jarak titik potong pada $\omega$ dan kesegarisan $\overrightarrow{OPP'}$ tidak melebihi toleransi ujung pensil ($\le 0{,}5\text{ mm}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat melukis bayangan garis $x = 3$ terhadap lingkaran $x^2 + y^2 = 25$ ($k = 5$), lingkaran bayangan harus tepat memotong $\omega$ di dua titik $(3, 4)$ dan $(3, -4)$ serta menembus $O(0,0)$. Jika meleset dari $(3, \pm 4)$, posisi pusat lingkaran bayangan bergeser.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk pemeriksaan gambar konstruksi manual di kertas.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kebiasaan verifikasi mandiri sebelum menggunakan konstruksi pada pembuktian sudut Bab 7 dan Bab 15. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketidakcocokan di titik potong lingkaran acuan saat mengevaluasi hasil lukisan jangka.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun urutan langkah konstruksi dan menuliskan bukti kebenarannya</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan algoritma konstruksi (langkah lukis) disertai bukti formal mengapa hasil lukisan memenuhi $OP \cdot OP' = k^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan prosedur konstruksi langkah-demi-langkah yang dapat direplikasi pembaca lain beserta pembenaran geometrisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format standar 4 bagian: (1) Diketahui, (2) Akan dilukis, (3) Langkah-langkah konstruksi bernomor, (4) Bukti kebenaran konstruksi.</li>
    <li>Penggunaan istilah konstruksi baku: buat busur, tarik sumbu segmen, tentukan titik potong, lukis garis tegak lurus.</li>
    <li>Studi kasus penulisan konstruksi bayangan sebuah segitiga yang satu sudutnya di pusat $O$ dan dua lainnya di luar $\omega$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma konstruksi hanya sah jika setiap langkahnya dapat direduksi menjadi operasi dasar jangka dan penggaris lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap langkah konstruksi wajib menjamin eksistensi titik potong (misalnya syarat dua lingkaran berpotongan: $|r_1 - r_2| < d < r_1 + r_2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk melukis bayangan garis singgung persekutuan luar dua lingkaran, langkah dimulai dengan menginversi keduanya terhadap lingkaran berpusat di titik singgung atau titik potong agar menjadi dua garis sejajar, lalu dilukis kembali.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pada konstruksi 2D Euclidean tanpa alat bantu busur derajat atau penggaris bertanda.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mempersiapkan pemahaman kekonformalan (pengawetan sudut) pada Bab 7. (Sumber: Euclid, Elements; Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis langkah konstruksi yang bergantung pada 'ukur dengan penggaris lalu bagi dua' tanpa menjelaskan cara membagi dua segmen dengan jangka.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Inversi dan sudut yang diawetkan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan sifat konformal inversi yang mempertahankan besar sudut antar-kurva, persinggungan, dan ketegaklurusan meski membalik orientasi.</p>
  <details>
  <summary><h3>A. Pengertian sudut antara dua kurva dan sifat konformal inversi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan bagaimana besar sudut antara dua kurva lengkung diukur melalui garis singgungnya serta membuktikan bahwa inversi mengawetkan besar sudut tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa inversi adalah pemetaan konformal yang mempertahankan besar sudut antarkurva namun membalik orientasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut antara dua kurva yang berpotongan di titik $P$ didefinisikan sebagai sudut antara dua garis singgung masing-masing kurva di titik $P$.</li>
    <li>Bukti konformalitas: untuk garis atau kurva melalui $P$ dan garis radial $OP$, refleksi pada sumbu simetri membuat bayangan kurva di $P'$ membentuk sudut sama besar namun berlawanan arah dengan sinar $\overrightarrow{OP}$.</li>
    <li>Penjumlahan dua sudut terhadap sinar $OP$ menyimpulkan bahwa sudut antara dua kurva di $P$ sama persis dengan sudut antara kedua bayangannya di $P'$, dengan orientasi terbalik (antikonformal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan konformal mempertahankan besar sudut ($|\angle(\gamma_1', \gamma_2')| = |\angle(\gamma_1, \gamma_2)|$); inversi membalik orientasi (searah jarum jam $\leftrightarrow$ berlawanan jarum jam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kurva $\gamma$ membentuk sudut $\alpha$ terhadap sinar $OP$ di $P$, maka bayangannya $\gamma'$ membentuk sudut $\alpha$ di sisi berlawanan terhadap sinar $OP$ di $P'$ (segitiga sama kaki ber-alas segmen infinitesimal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua garis melalui $(3, 4)$ membentuk sudut $45^\circ$ di titik potongnya. Setelah diinversi terhadap $x^2 + y^2 = 25$, kedua garis berubah menjadi dua lingkaran melalui $O(0,0)$ yang berpotongan di $(3, 4)$ (titik tetap) dengan sudut antara garis singgungnya tetap tepat $45^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan pendekatan garis singgung dan simetri lokal tanpa kalkulus variabel kompleks (holomorfik/antiholomorfik).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan sifat paling kuat dari geometri inversi yang membuka jalan bagi pembuktian persinggungan di Bab 15. (Sumber: Wolfram MathWorld, Inversion; Coxeter, 1969).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira inversi mengawetkan panjang atau perbandingan sisi segitiga, padahal yang diawetkan adalah besar sudut antar-kurva, bukan panjang maupun kelurusan sisi.</p>
  </details>
  <details>
  <summary><h3>B. Pengawetan persinggungan dan ketegaklurusan antarlingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan konsekuensi langsung sifat konformal pada sudut $0^\circ$ (bersinggungan) dan sudut $90^\circ$ (tegak lurus).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan sifat konformal untuk memetakan dua lingkaran bersinggungan atau ortogonal menjadi pasangan garis atau lingkaran yang tetap bersinggungan atau ortogonal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus sudut $0^\circ$: dua kurva bersinggungan di $P \neq O$ dipetakan menjadi dua kurva yang tetap bersinggungan di $P'$.</li>
    <li>Kasus khusus persinggungan di pusat inversi $O$: dua lingkaran yang bersinggungan di $O$ dipetakan menjadi dua garis lurus sejajar!</li>
    <li>Kasus sudut $90^\circ$: dua kurva saling tegak lurus di $P \neq O$ tetap saling tegak lurus di $P'$ (lingkaran ortogonal tetap ortogonal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persinggungan di $O$ berarti kedua kurva memiliki garis singgung yang sama di $O$ (sudut $0^\circ$ di $\infty$); bayangannya tidak berpotongan di bidang berhingga sehingga sejajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $C_1 \perp C_2$ di $P \neq O$, maka $I(C_1) \perp I(C_2)$ di $P'$; jika $C_1$ dan $C_2$ bersinggungan di $O$, maka $I(C_1) \parallel I(C_2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua lingkaran $x^2 + y^2 - 4x = 0$ (berpusat $(2,0), r=2$) dan $x^2 + y^2 - 8x = 0$ (berpusat $(4,0), r=4$) bersinggungan di $O(0,0)$. Diinversi terhadap $x^2 + y^2 = 16$, keduanya berubah menjadi dua garis sejajar vertikal $x' = 4$ dan $x' = 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Memisahkan kasus titik potong di $P \neq O$ dan titik potong tepat di pusat inversi $O$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi strategi utama dalam memecahkan masalah rantai lingkaran singgung (Pappus/Steiner chain) pada Bab 15. (Sumber: Cut-the-Knot, Inversion: Introduction).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua lingkaran yang bersinggungan di $O$ akan berubah menjadi dua garis yang berpotongan.</p>
  </details>
  <details>
  <summary><h3>C. Contoh melacak sudut dan persinggungan kurva hasil inversi</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri secara numerik dan analitis sudut perpotongan dua lingkaran sebelum dan sesudah inversi untuk memverifikasi teorema secara konkret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sudut perpotongan dua kurva sebelum dan sesudah inversi untuk membuktikan kesamaan besar sudutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghitungan sudut antara dua lingkaran $C_1(r_1), C_2(r_2)$ dengan jarak pusat $D$ memakai aturan kosinus: $\cos\theta = \frac{r_1^2 + r_2^2 - D^2}{2 r_1 r_2}$ (atau komplemennya).</li>
    <li>Pemetaan kedua lingkaran ke garis atau lingkaran baru dan penghitungan ulang sudut potongnya.</li>
    <li>Pemeriksaan kasus tiga lingkaran yang saling bersinggungan di luar (ketiganya membentuk kurva segitiga lengkung bersudut $0^\circ$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut antarlingkaran pada titik potong dihitung dari sudut antara kedua jari-jari yang menuju titik potong tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk lingkaran $C_1, C_2$ berpotongan dengan jarak pusat $D$, besar sudut antar-kurva $\phi$ memenuhi $|\cos\phi| = \frac{|D^2 - r_1^2 - r_2^2|}{2r_1 r_2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Garis $y = x$ dan sumbu-$x$ ($y = 0$) berpotongan di $O(0,0)$ dengan sudut $45^\circ$, dan keduanya memotong garis vertikal $x = 4$ di $(4,4)$ dan $(4,0)$ dengan sudut $45^\circ$ dan $90^\circ$. Diinversi terhadap $x^2+y^2=16$: $x=4$ menjadi lingkaran $(x'-2)^2 + y'^2 = 4$, yang tetap memotong garis $y'=x'$ di $(2,2)$ dengan sudut $45^\circ$ dan sumbu-$x$ di $(4,0)$ dengan sudut $90^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terfokus pada perhitungan sudut perpotongan lingkaran dan garis di bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat keyakinan pembaca pada sifat konformal sebelum menggunakannya sebagai alat bukti di Bab 15. (Sumber: Coxeter, 1969).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur sudut antardua lingkaran memakai sudut tali busur, bukan sudut garis singgung di titik potong.</p>
  </details>
  <details>
  <summary><h3>D. Mengubah masalah sudut sulit menjadi garis lurus lewat pemilihan pusat inversi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik geometris memilih pusat inversi di titik persekutuan dua lingkaran agar keduanya berubah menjadi dua garis lurus bersudut sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih pusat inversi strategis di titik potong kurva untuk menyederhanakan masalah sudut atau persinggungan lingkaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip pemilihan pusat: pilih $O$ di titik tempat paling banyak lingkaran melewati atau bersinggungan.</li>
    <li>Dua lingkaran berpotongan di $O$ dan $P$ berubah menjadi dua garis lurus berpotongan di $P'$ dengan sudut perpotongan sama persis.</li>
    <li>Lingkaran ketiga yang melalui $P$ berubah menjadi lingkaran yang melalui $P'$, atau jika melalui $O$ juga menjadi garis ketiga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meluruskan kurva di sekitar $O$ mengubah sistem lingkaran yang rumit menjadi segitiga atau garis sejajar Euclidean biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $C_1, C_2, C_3$ semuanya melalui $O$, ketiganya berubah menjadi tiga garis lurus yang membentuk segitiga (atau tiga garis sejajar jika bersinggungan di $O$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga lingkaran saling berpotongan di satu titik $O$ dan saling memotong berpasangan di $A, B, C$. Dengan menginversi terhadap pusat $O$, ketiga lingkaran berubah menjadi tiga garis pembentuk segitiga $A'B'C'$ sehingga jumlah sudut dalam lengkung di $A, B, C$ langsung terbukti $180^\circ$ (atau sesuai orientasi lengkungnya).</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pada pemilihan pusat inversi di titik potong atau titik singgung kurva.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori konformal Bab 7 langsung dengan teknik pembuktian Bab 15. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pusat inversi di pusat salah satu lingkaran alih-alih di titik keliling perpotongannya, sehingga lingkaran justru tidak berubah menjadi garis.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengidentifikasi sudut yang tetap dan orientasi yang berbalik</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian membedakan arah orientasi sudut (positif/negatif) pada bangun yang diinversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan besar sudut dan arah urutan titik pada bayangan segitiga lengkung atau dua kurva berpotongan hasil inversi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelacakan arah putaran tiga titik $A \to B \to C$ sebelum dan sesudah inversi (searah vs berlawanan jarum jam).</li>
    <li>Latihan menentukan sudut potong lingkaran bayangan tanpa menghitung koordinat penuh.</li>
    <li>Memeriksa bahwa dua kali inversi mengembalikan orientasi ke arah semula (sehingga komposisi dua inversi adalah pemetaan konformal yang mengawetkan orientasi / transformasi Möbius).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi konformal murni (direct conformal) mengawetkan besar dan arah sudut; antikonformal mengawetkan besar tetapi membalik arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Komposisi $I_2 \circ I_1$ (dua inversi berturut-turut) mengawetkan orientasi karena dua kali pembalikan arah kembali ke arah asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kurva tertutup $O \to A \to B$ yang berputar berlawanan jarum jam (positif), jika $O$ tidak berada di dalam lingkaran luar $\triangle OAB$, urutan bayangan $O \to A' \to B'$ pada garis $A'B'$ akan berbalik orientasi relatif terhadap $O$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup kajian teori dasar inversi (Bab 1–7) sebelum memasuki bagian kedua buku tentang proyeksi (Bab 8–14).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan konseptual ke pemetaan proyeksi peta konformal (seperti stereografik) di Bab 16. (Sumber: Coxeter, Inversive Geometry, 1971).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pembalikan orientasi hanya terjadi pada refleksi garis dan tidak terjadi pada inversi lingkaran.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Pengertian proyeksi sejajar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka bagian proyeksi geometri dengan membahas unsur proyeksi sejajar, sifat invarian kesejajaran dan rasio, perbedaan proyeksi miring dan sentral, serta aplikasi sinar matahari.</p>
  <details>
  <summary><h3>A. Arah sinar proyeksi sejajar dan perbedaannya dengan proyeksi sentral</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep proyeksi sejajar sebagai pemetaan ruang tiga dimensi ke bidang datar menggunakan berkas sinar yang sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami tiga komponen proyeksi sejajar (objek, arah proyektor sejajar, dan bidang proyeksi) serta membedakannya dari proyeksi sentral/perspektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga unsur utama proyeksi: objek ruang, bidang proyeksi $\Pi$, dan arah sinar pemroyeksi (proyektor) $\vec{v}$ yang sejajar satu sama lain.</li>
    <li>Perbedaan mendasar dengan proyeksi sentral (perspektif): pada proyeksi sejajar, titik pusat proyeksi berada di tak hingga sehingga garis-garis proyektor tidak pernah bertemu.</li>
    <li>Klasifikasi proyeksi sejajar menjadi proyeksi ortogonal (tegak lurus bidang $\Pi$) dan proyeksi miring/oblik (membentuk sudut $\neq 90^\circ$ terhadap $\Pi$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyektor adalah garis sinar lurus berarah vektor $\vec{v} \neq \vec{0}$ yang melalui titik objek $P(x,y,z)$ dan menembus bidang proyeksi $\Pi$ di bayangan $P'$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan proyeksi sejajar pada bidang $z = 0$ sepanjang vektor arah $\vec{v} = (a, b, c)$ ($c \neq 0$): $P'(x', y') = \left(x - \frac{a}{c}z,\; y - \frac{b}{c}z\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tiang vertikal dari $(2, 3, 0)$ ke $(2, 3, 4)$ terkena sinar matahari sejajar berarah $\vec{v} = (1, 0, -2)$. Bayangan ujung atasnya di tanah ($z=0$) jatuh di $x' = 2 - \frac{1}{-2}(4) = 4$, $y' = 3$, yakni $(4, 3, 0)$, menghasilkan panjang bayangan datar $2$ satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian proyeksi sejajar pada ruang 3D ke bidang datar 2D; proyeksi sentral/perspektif hanya dipakai sebagai pembanding konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembuka bagian kedua buku tentang proyeksi geometri (Bab 8–14). (Sumber: Huang, A Comparative Study on Central Projection and Parallel Projection, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pada proyeksi sejajar benda yang lebih jauh dari bidang gambar tampak lebih kecil daripada benda yang dekat (itu adalah sifat proyeksi perspektif/sentral).</p>
  </details>
  <details>
  <summary><h3>B. Bidang proyeksi dan sifat invarian pada proyeksi sejajar</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sifat-sifat geometris objek ruang yang tetap bertahan setelah diproyeksikan secara sejajar ke bidang datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa proyeksi sejajar selalu mengawetkan kelurusan, kesejajaran, dan perbandingan ruas garis segaris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengawetan garis lurus: proyeksi garis lurus adalah garis lurus (atau satu titik jika garis tersebut sejajar dengan arah proyektor $\vec{v}$).</li>
    <li>Pengawetan kesejajaran: dua garis sejajar di ruang selalu dipetakan menjadi dua garis yang tetap sejajar di bidang proyeksi (kecuali berimpit).</li>
    <li>Pengawetan rasio segmen: titik tengah ruas garis di ruang tetap menjadi titik tengah bayangannya; perbandingan $AP : PB$ tetap sama dengan $A'P' : P'B'$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi sejajar merupakan transformasi afin linear sehingga mempertahankan kombinasi afin dan rasio pembagian segmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $P = (1 - t)A + tB$ di ruang 3D, maka bayangannya memenuhi $P' = (1 - t)A' + tB'$ di bidang 2D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah balok memiliki rusuk $AB$ dan $CD$ yang sejajar serta sama panjang ($10\text{ cm}$) di ruang. Dalam gambar proyeksi sejajar apa pun (baik miring maupun isometri), bayangan $A'B'$ dan $C'D'$ pasti tetap sejajar dan sama panjang satu sama lain, meskipun panjangnya bisa memendek.</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan sifat invarian proyeksi sejajar; jarak dan sudut secara umum tidak diawetkan kecuali pada bidang sejajar bidang proyeksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa proyeksi sejajar dipilih untuk gambar teknik dan pengukuran daripada gambar perspektif. (Sumber: Huang, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap proyeksi sejajar mengawetkan besar sudut siku-siku pada semua orientasi (sudut $90^\circ$ di ruang sering tampak lancip atau tumpul di gambar proyeksi).</p>
  </details>
  <details>
  <summary><h3>C. Bayangan benda yang sejajar bidang proyeksi memiliki skala tetap (ukuran sebenarnya)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi khusus kapan ukuran dan bentuk bidang 2D pada benda ruang muncul persis sama (kongruen) pada bidang gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan syarat agar panjang ruas garis atau bentuk bidang datar tampil dalam ukuran penuh ($1:1$) pada proyeksi sejajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika suatu ruas garis atau bidang datar pada objek sejajar dengan bidang proyeksi $\Pi$, maka proyeksi sejajarnya membentuk bangun yang kongruen (sama bentuk dan ukuran).</li>
    <li>Akibatnya, besar sudut dan luas bidang yang sejajar $\Pi$ tidak mengalami distorsi sama sekali.</li>
    <li>Penerapan pada proyeksi miring (oblique): muka depan benda diletakkan sejajar bidang gambar sehingga tampil utuh, sementara rusuk kedalaman digambar miring ($45^\circ$) dengan skala penuh (Cavalier) atau setengah (Cabinet).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi Cavalier memakai faktor kedalaman $1{,}0$ (penuh); proyeksi Cabinet memakai faktor kedalaman $0{,}5$ agar tampak lebih proporsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk titik $(x, y, z)$ dengan muka depan sejajar $z=0$ dan sudut miring $\alpha = 45^\circ$ ke kanan atas: $x' = x + f z \cos 45^\circ$, $y' = y + f z \sin 45^\circ$ ($f = 1$ untuk Cavalier, $f = 0{,}5$ untuk Cabinet).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kubus bersisi $6\text{ cm}$ digambar dengan proyeksi Cabinet ($45^\circ$, faktor $0{,}5$). Sisi depan tetap digambar bujur sangkar $6\text{ cm} \times 6\text{ cm}$ bersudut $90^\circ$, sedangkan rusuk kedalaman digambar miring $45^\circ$ sepanjang $0{,}5 \times 6 = 3\text{ cm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan proyeksi miring pada pengenalan Cavalier dan Cabinet sebagai pembanding sebelum fokus ke proyeksi ortogonal dan isometri.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan dasar pemahaman mengapa sisi depan tampak utuh pada gambar teknik miring maupun tampak ortogonal di Bab 9 dan 12. (Sumber: Theory of Projection in Engineering Drawing; Huang, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar kedalaman $6\text{ cm}$ penuh pada sudut $45^\circ$ lalu menyebutnya proyeksi Cabinet (seharusnya $3\text{ cm}$, sedangkan $6\text{ cm}$ adalah Cavalier).</p>
  </details>
  <details>
  <summary><h3>D. Contoh terapan: bayangan matahari dan proyeksi sinar sejajar</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model sinar sejajar sinar matahari pada siang hari untuk menghitung panjang dan arah bayangan benda tegak maupun miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang bayangan tiang, tinggi benda dari panjang bayangan, serta luas bayangan bidang datar di bawah sinar matahari sejajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi fisik: karena jarak Matahari sangat jauh ($\approx 150\text{ juta km}$), sinar matahari yang tiba di suatu lokasi kecil di Bumi dapat dimodelkan sebagai sinar sejajar dengan sudut elevasi $\alpha$.</li>
    <li>Kesebangunan segitiga bayangan untuk benda tegak: $\tan\alpha = \frac{\text{tinggi benda}}{\text{panjang bayangan datar}}$.</li>
    <li>Perbandingan serempak dua benda pada waktu yang sama: $\frac{h_1}{b_1} = \frac{h_2}{b_2}$ (metode Thales mengukur tinggi piramida).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut elevasi matahari $\alpha$ adalah sudut antara sinar datang dan bidang tanah horizontal ($0^\circ < \alpha \le 90^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang bayangan tiang tegak setinggi $h$: $b = \frac{h}{\tan\alpha} = h \cot\alpha$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pukul 10.00 pagi, tongkat setinggi $1{,}5\text{ m}$ membentuk bayangan datar sepanjang $1{,}2\text{ m}$ ($	an\alpha = 1{,}25$). Pada saat bersamaan, sebuah menara menghasilkan bayangan sepanjang $18\text{ m}$, sehingga tinggi menara adalah $h = 18 \times 1{,}25 = 22{,}5\text{ m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan permukaan tanah datar dan sinar datang seragam di seluruh area pengamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan proyeksi sejajar dengan kesebangunan segitiga (Buku 20) dalam aplikasi pengukuran lapangan. (Sumber: Huang, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan perbandingan tinggi dan bayangan pada waktu yang berbeda dalam satu hari (saat sudut elevasi $\alpha$ sudah berubah).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kelurusan, kesejajaran, dan perbandingan gambar proyeksi sejajar</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan menguji apakah suatu gambar dua dimensi merupakan hasil proyeksi sejajar yang sah atau sudah mengalami kesalahan gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan uji kesejajaran dan uji rasio segmen untuk mendeteksi kesalahan pada sketsa proyeksi sejajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1 (Kesejajaran): rusuk-rusuk yang sejajar di benda nyata (misalnya 4 rusuk tinggi atau 4 rusuk lebar balok) harus ditarik sejajar di kertas.</li>
    <li>Uji 2 (Rasio segmen): titik tengah rusuk harus tetap jatuh di titik tengah bayangan; jendela di tengah dinding harus membagi sisa dinding sama panjang di kiri dan kanan.</li>
    <li>Uji 3 (Arah vektor proyektor): mengecek apakah pergeseran antarbidang sejajar mengikuti vektor konstan yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan konvergensi terjadi bila garis sejajar digambar menyempit ke satu titik (mencampur perspektif ke dalam proyeksi sejajar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada dua garis sejajar berarah $(dx, dy)$, gradien gambar keduanya harus sama ($\frac{dy_1}{dx_1} = \frac{dy_2}{dx_2}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sketsa balok menggambar rusuk kedalaman bawah ke kanan dengan kemiringan $30^\circ$, sementara rusuk kedalaman atas di sisi yang sama miring $35^\circ$ agar tampak 'menyatu ke belakang'. Gambar ini melanggar aturan proyeksi sejajar karena mencampur elemen perspektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk evaluasi sketsa proyeksi sejajar sebelum memasuki proyeksi ortogonal di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Membiasakan ketelitian visual dan matematis yang akan dipakai saat menggambar tampak teknik di Bab 12, 13, dan 17. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gambar yang tampak 'mirip perspektif' lebih benar secara teknik daripada gambar yang menjaga rusuk sejajar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Proyeksi tegak lurus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proyeksi ortogonal dengan berkas sinar tegak lurus bidang gambar, pembuktian sifat jarak terpendek, pemendekan panjang, dan luas bayangan bidang miring.</p>
  <details>
  <summary><h3>A. Sinar proyeksi tegak lurus bidang gambar (proyeksi ortogonal)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan proyeksi ortogonal sebagai proyeksi sejajar khusus dengan garis proyektor berdiri tegak lurus ($90^\circ$) terhadap bidang proyeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami definisi, matriks proyeksi koordinat, dan keunggulan utama proyeksi ortogonal dibanding proyeksi miring.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi proyeksi ortogonal: vektor arah proyektor $\vec{v}$ berimpit dengan vektor normal $\vec{n}$ bidang proyeksi $\Pi$.</li>
    <li>Penghapusan komponen tegak lurus bidang: titik ruang $P(x, y, z)$ diproyeksikan tegak lurus ke bidang $z = 0$ menjadi $P'(x, y, 0)$ (atau ke bidang $x = 0$ menjadi $(0, y, z)$).</li>
    <li>Keunggulan utama: tidak ada distorsi geser (shear), sehingga ukuran bidang sejajar $\Pi$ tampil $100\%$ akurat dan mudah diukur langsung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyektor ortogonal adalah garis melalui $P$ yang tegak lurus bidang $\Pi$ ($PP' \perp \Pi$); $P'$ disebut proyeksi ortogonal $P$ pada $\Pi$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks proyeksi ortogonal ke bidang $xy$ ($z = 0$): $\begin{pmatrix} x' \\ y' \end{pmatrix} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} \begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} x \\ y \end{pmatrix}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Titik $P(4, -3, 7)$ diproyeksikan tegak lurus ke lantai ($z = 0$) menghasilkan $P_{\text{lantai}}(4, -3, 0)$, dan diproyeksikan ke dinding depan ($y = 0$) menghasilkan $P_{\text{depan}}(4, 0, 7)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada proyeksi tegak lurus terhadap bidang koordinat dan bidang datar Euclidean.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar seluruh gambar teknik multiview pada Bab 12 dan Bab 17. (Sumber: Huang, 2025; SlideShare Proyeksi Orthogonal).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira proyeksi ortogonal hanya menghasilkan satu gambar yang cukup untuk menjelaskan kedalaman benda tiga dimensi.</p>
  </details>
  <details>
  <summary><h3>B. Sifat jarak terpendek antara titik dan bidang proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ruas garis proyektor tegak lurus $PP'$ merupakan jarak terpendek dari titik $P$ ke seluruh titik pada bidang $\Pi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema jarak terpendek proyeksi ortogonal menggunakan ketaksamaan segitiga siku-siku dan menghitung jarak titik ke bidang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk sembarang titik lain $Q \in \Pi$ ($Q \neq P'$), segitiga $\triangle PP'Q$ siku-siku di $P'$ karena $PP' \perp \Pi$.</li>
    <li>Oleh karena itu $PQ = \sqrt{PP'^2 + P'Q^2} > PP'$, membuktikan jarak terpendek dicapai tepat di kaki proyeksi $P'$.</li>
    <li>Rumus jarak titik $P(x_0, y_0, z_0)$ ke bidang $Ax + By + Cz + D = 0$: $d = \frac{|Ax_0 + By_0 + Cz_0 + D|}{\sqrt{A^2 + B^2 + C^2}}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaki proyeksi $P'$ adalah titik unik pada $\Pi$ yang meminimalkan jarak $PQ$ untuk semua $Q \in \Pi$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$PP' = \min_{Q \in \Pi} PQ$; dalam bentuk aljabar bidang: $PP' = \frac{|Ax_0 + By_0 + Cz_0 + D|}{\sqrt{A^2 + B^2 + C^2}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jarak titik $P(2, 3, 5)$ ke bidang miring $2x + y - 2z + 5 = 0$ adalah $PP' = \frac{|2(2) + 3 - 2(5) + 5|}{\sqrt{2^2 + 1^2 + (-2)^2}} = \frac{|2|}{3} = \frac{2}{3}$ satuan, sedangkan jarak ke sembarang titik lain di bidang tersebut selalu $> \frac{2}{3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada jarak titik ke bidang datar di ruang 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan konsep garis tinggi dan jarak minimal yang dipakai juga pada Bab 10 dan Bab 11. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak titik ke bidang miring menggunakan selisih koordinat $z$ vertikal saja, bukan jarak tegak lurus bidang.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan proyeksi tegak lurus dan proyeksi miring pada tiang dan bayangan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bayangan tegak lurus (matahari tepat di zenit) dengan bayangan miring (matahari condong) untuk memperjelas sifat pemendekan panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan panjang bayangan proyeksi ortogonal dan miring pada segmen vertikal maupun miring.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada proyeksi ortogonal ke lantai ($z = 0$), seluruh tiang vertikal ($x, y$ konstan) terproyeksi menjadi satu titik tunggal berpanjang $0$.</li>
    <li>Sebaliknya, pada proyeksi miring sudut elevasi $\alpha < 90^\circ$, tiang vertikal setinggi $h$ menghasilkan bayangan berpanjang $h \cot\alpha > 0$.</li>
    <li>Untuk ruas garis miring bersudut $\theta$ terhadap lantai: panjang proyeksi ortogonal adalah $L \cos\theta \le L$, selalu lebih pendek atau sama dengan panjang aslinya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pemendekan (foreshortening factor) proyeksi ortogonal untuk segmen bersudut $\theta$ terhadap bidang $\Pi$ adalah $\cos\theta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Proyeksi ortogonal segmen sepanjang $L$ bersudut $\theta$ terhadap $\Pi$: $L' = L \cos\theta$; tidak pernah melampaui $L$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tangga sepanjang $5\text{ m}$ bersandar miring membentuk sudut $53^\circ$ ($\cos 53^\circ \approx 0{,}6$) terhadap lantai. Bayangan ortogonalnya di lantai saat matahari tepat di atas kepala adalah $5 \times 0{,}6 = 3\text{ m}$, sedangkan saat matahari condong $45^\circ$ ke arah berlawanan bayangannya memanjang menjadi $3 + 4 = 7\text{ m}$ ($> 5\text{ m}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan perbandingan panjang bayangan pada satu arah bidang proyeksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan batas unik proyeksi ortogonal ($L' \le L$) yang tidak dimiliki proyeksi miring. (Sumber: Huang, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira panjang bayangan proyeksi ortogonal bisa lebih panjang daripada panjang benda aslinya.</p>
  </details>
  <details>
  <summary><h3>D. Proyeksi bangun datar miring dan luas bayangan ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus luas proyeksi ortogonal suatu bangun datar yang membentuk sudut dihedral $\theta$ terhadap bidang proyeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung luas bayangan proyeksi ortogonal bangun datar (segitiga, persegi panjang, atau lingkaran) menggunakan faktor $\cos\theta$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk persegi panjang berukuran $a \times b$ yang sisi $a$-nya sejajar bidang $\Pi$ dan bidangnya miring $\theta$ terhadap $\Pi$: sisi $a$ tetap $a$, sedangkan sisi $b$ memendek menjadi $b \cos\theta$.</li>
    <li>Perluasan ke sembarang bangun datar seluas $A$ yang bidangnya bersudut $\theta$ terhadap $\Pi$: luas proyeksinya selalu $A' = A \cos\theta$.</li>
    <li>Kasus lingkaran bersudut $\theta$: lingkaran berjari-jari $R$ terproyeksi secara ortogonal menjadi elips dengan sumbu semi-mayor $R$, semi-minor $R \cos\theta$, dan luas $\pi R^2 \cos\theta$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut $\theta \in [0^\circ, 90^\circ]$ adalah sudut dihedral antara bidang objek dan bidang proyeksi $\Pi$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$L_{\text{proyeksi}} = L_{\text{asal}} \cos\theta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Panel surya persegi panjang $2\text{ m} \times 1\text{ m}$ ($L = 2\text{ m}^2$) dipasang miring $30^\circ$ terhadap atap datar. Luas bayangan ortogonalnya di atap adalah $2 \cos 30^\circ = \sqrt{3} \approx 1{,}732\text{ m}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk bidang datar kaku dengan sudut kemiringan $\theta$ konstan terhadap $\Pi$.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan kebalikan dari rumus luas irisan elips pada silinder miring; dipakai langsung di Bab 11. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan luas asal dengan $\cos^2\theta$ karena menyangka panjang dan lebar sama-sama memendek saat papan hanya diputar pada satu sumbu.</p>
  </details>
  <details>
  <summary><h3>E. Menuliskan bukti sifat dasar dan pemeriksaan hasil proyeksi ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan bukti geometris sifat proyeksi ortogonal serta pemeriksaan akurasi koordinat bayangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat ortogonalitas garis proyektor dan memverifikasi hasil proyeksi dengan produk skalar (dot product).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat vektor kaki proyeksi $P'$ pada bidang: vektor $\overrightarrow{P'P}$ harus tegak lurus terhadap dua vektor arah bebas pada bidang $\Pi$ (produk skalar nol).</li>
    <li>Pengecekan kesesuaian teorema Pythagoras: $OP^2 = OP'^2 + PP'^2$ bila titik asal $O$ terletak pada $\Pi$.</li>
    <li>Latihan penulisan bukti singkat mengapa proyeksi dua garis tegak lurus di ruang tidak selalu tetap tegak lurus (kecuali minimal satu garis sejajar $\Pi$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Tiga Garis Tegak Lurus: dua garis di ruang berproyeksi tegak lurus pada $\Pi$ jika dan hanya jika salah satunya sejajar $\Pi$ dan keduanya saling tegak lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ortogonalitas vektor: $\overrightarrow{P'P} \cdot \vec{u} = 0$ untuk setiap vektor $\vec{u}$ pada bidang $\Pi$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk titik $P(3, 4, 5)$ dan bidang $z = 0$ dengan $P'(3, 4, 0)$, vektor proyektor $\overrightarrow{P'P} = (0, 0, 5)$ memenuhi dot product $(0,0,5) \cdot (x,y,0) = 0$ dan $OP^2 = 50 = OP'^2 + PP'^2 = 25 + 25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bukti geometris dan verifikasi vektor dasar 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan menyiapkan analisis proyeksi titik pada garis di Bab 10. (Sumber: Kemendikbudristek, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sudut siku-siku antara dua garis miring di ruang selalu tampak siku-siku pada gambar tampak atas.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Proyeksi titik pada garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menentukan kaki proyeksi titik pada garis lurus, menghitung panjang proyeksi skalar dan vektor, memeriksa ketegaklurusan, serta menerapkannya pada teorema proyeksi segitiga.</p>
  <details>
  <summary><h3>A. Menentukan titik kaki proyeksi pada garis lurus</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus dan konstruksi untuk mencari titik kaki proyeksi ortogonal $P'$ dari suatu titik $P$ ke garis lurus $\ell$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan koordinat kaki proyeksi $P'$ pada garis $\ell$ melalui pendekatan geometri maupun proyeksi vektor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi Euclidean: buat busur berpusat $P$ memotong garis $\ell$ di $A$ dan $B$, lalu buat sumbu segmen $AB$ untuk menemukan $P'$ sebagai titik tengah $AB$.</li>
    <li>Rumus vektor proyeksi: jika garis $\ell$ melalui titik $A$ berarah $\vec{u}$, maka $\overrightarrow{AP'} = \frac{\overrightarrow{AP} \cdot \vec{u}}{|\vec{u}|^2}\vec{u}$.</li>
    <li>Kasus garis $ax + by + c = 0$ di bidang 2D: $x' = x_0 - \frac{a(ax_0+by_0+c)}{a^2+b^2}$, $y' = y_0 - \frac{b(ax_0+by_0+c)}{a^2+b^2}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kaki proyeksi $P'$ adalah titik tunggal pada garis $\ell$ sehingga $\overrightarrow{P'P} \perp \ell$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$P' = A + \frac{\overrightarrow{AP} \cdot \vec{u}}{\vec{u} \cdot \vec{u}} \vec{u}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Garis $\ell$ melalui $A(1, 1)$ dengan vektor arah $\vec{u} = (3, 4)$ ($|\vec{u}|^2 = 25$), dan titik $P(6, 1)$. Vektor $\overrightarrow{AP} = (5, 0)$, sehingga $\overrightarrow{AP} \cdot \vec{u} = 15$. Maka $P' = (1,1) + \frac{15}{25}(3,4) = (2{,}8;\, 3{,}4)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku baik untuk garis di bidang 2D maupun garis di ruang 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar proyeksi segmen garis pada garis dan bidang di Subbab 10.B dan Bab 11. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira proyeksi titik $P$ ke garis miring cukup dengan menjatuhkan garis vertikal sejajar sumbu-$y$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung panjang proyeksi skalar dan vektor proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan antara panjang proyeksi skalar (bertanda maupun mutlak) dengan vektor proyeksi beserta rumus trigonometrinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang proyeksi ortogonal suatu vektor atau ruas garis pada garis acuan menggunakan produk skalar dan sudut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi skalar bertanda $\vec{a}$ pada arah $\vec{u}$: $p = \frac{\vec{a} \cdot \vec{u}}{|\vec{u}|} = |\vec{a}|\cos\theta$.</li>
    <li>Panjang proyeksi ortogonal (tak negatif): $|p| = \frac{|\vec{a} \cdot \vec{u}|}{|\vec{u}|}$.</li>
    <li>Vektor proyeksi: $\vec{p} = \left(\frac{\vec{a} \cdot \vec{u}}{|\vec{u}|^2}\right)\vec{u}$, dengan panjang vektor $|\vec{p}| = |p|$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi skalar adalah bilangan real (bertanda positif jika searah $\vec{u}$, negatif jika berlawanan); vektor proyeksi adalah besaran vektor sejajar $\vec{u}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang proyeksi $|\vec{p}| = \frac{|\vec{a} \cdot \vec{u}|}{|\vec{u}|}$; jarak tegak lurus $P$ ke garis adalah $\sqrt{|\vec{a}|^2 - |\vec{p}|^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Vektor $\vec{a} = (5, 0)$ diproyeksikan ke $\vec{u} = (3, 4)$ ($|\vec{u}| = 5$): proyeksi skalarnya $\frac{5(3) + 0(4)}{5} = 3$, vektor proyeksinya $\frac{15}{25}(3, 4) = (1{,}8;\, 2{,}4)$, dan jarak tegak lurus ujungnya ke garis $\sqrt{5^2 - 3^2} = 4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pada vektor posisi 2D dan 3D Euclidean.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri vektor dengan perhitungan panjang bayangan pada Subbab 9.C dan Bab 11. (Sumber: Kemendikbudristek, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $\vec{a} \cdot \vec{u}$ dengan $|\vec{u}|^2$ untuk mencari panjang proyeksi skalar (seharusnya dibagi $|\vec{u}|$, sedangkan $|\vec{u}|^2$ dipakai untuk vektor proyeksi).</p>
  </details>
  <details>
  <summary><h3>C. Contoh titik di luar garis serta kasus khusus titik pada garis</h3></summary>
  <p><strong>Catatan:</strong> Membahas variasi kedudukan titik terhadap garis (di luar garis, tepat pada garis, serta proyeksi ujung-ujung ruas garis) lengkap dengan hitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan kasus proyeksi titik di luar garis, titik yang sudah terletak di garis, dan proyeksi dua titik pada garis miring.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $P \in \ell$, proyeksi ortogonalnya adalah $P$ itu sendiri ($P' = P$) dan jarak ke garis adalah $0$.</li>
    <li>Proyeksi ruas garis $AB$ pada garis $\ell$: cukup proyeksikan titik ujung $A \mapsto A'$ dan $B \mapsto B'$ sehingga proyeksi segmen adalah $A'B'$.</li>
    <li>Hubungan panjang: $A'B' = AB \cos\alpha$ dengan $\alpha$ sudut antara garis $AB$ dan garis $\ell$ (jika sebidang).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segmen $A'B'$ adalah himpunan proyeksi seluruh titik pada ruas garis $AB$ ke garis $\ell$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $A(x_1, y_1)$ dan $B(x_2, y_2)$, panjang proyeksi $AB$ pada sumbu-$x$ adalah $|x_2 - x_1|$ dan pada sumbu-$y$ adalah $|y_2 - y_1|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruas garis dari $A(2, 5)$ ke $B(8, 1)$ berpanjang $\sqrt{6^2 + (-4)^2} = 2\sqrt{13}$. Proyeksinya pada sumbu-$x$ adalah segmen dari $(2,0)$ ke $(8,0)$ sepanjang $6$, dan proyeksinya pada garis $y = x$ berujung $A'(3{,}5;\, 3{,}5)$ dan $B'(4{,}5;\, 4{,}5)$ sepanjang $\sqrt{2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada garis di bidang 2D agar visualisasi grafik mudah diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pemahaman proyeksi ruas garis pada bidang miring di Bab 11. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira panjang proyeksi ruas garis pada sumbu-$x$ ditambah panjang proyeksi pada sumbu-$y$ sama dengan panjang ruas garis aslinya.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil proyeksi titik dengan gambar koordinat dan uji tegak lurus</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur pengecekan mandiri baik secara grafis maupun aljabar untuk memastikan titik kaki proyeksi benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi letak $P'$ di garis $\ell$ dan ketegaklurusan segmen $PP'$ terhadap garis $\ell$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1 (Keanggotaan garis): substitusikan koordinat $P'(x', y')$ ke persamaan garis $\ell$ untuk memastikan hasilnya nol.</li>
    <li>Uji 2 (Ketegaklurusan): cek apakah perkalian gradien $m_{\ell} \cdot m_{PP'} = -1$ (atau dot product $\overrightarrow{P'P} \cdot \vec{u} = 0$).</li>
    <li>Uji 3 (Pengecekan grafis): gunakan penggaris siku-siku atau busur jangka pada koordinat berpetak berskala sama pada sumbu-$x$ dan $y$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji ganda menjamin titik $P'$ tidak hanya terletak di garis $\ell$, tetapi juga benar-benar membentuk sudut $90^\circ$ dengan $P$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat validasi lengkap: $P' \in \ell$ DAN $\overrightarrow{P'P} \cdot \vec{u} = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk garis $3x + 4y = 25$ dan titik $P(0, 0)$, kaki proyeksi yang benar adalah $P'(3, 4)$. Uji 1: $3(3) + 4(4) = 25$ (benar). Uji 2: $\overrightarrow{P'P} = (-3, -4)$ tegak lurus vektor arah garis $(4, -3)$ karena $(-3)(4) + (-4)(-3) = 0$ (benar).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengharuskan skala sumbu-$x$ dan sumbu-$y$ sama ($1:1$) saat memeriksa sudut $90^\circ$ secara visual.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan gambar akibat skala sumbu yang berbeda sebelum masuk ke proyeksi bidang Bab 11. (Sumber: Kemendikbudristek, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji sudut $90^\circ$ pada grafik yang sumbu-$x$ dan sumbu-$y$-nya memakai skala tidak sama.</p>
  </details>
  <details>
  <summary><h3>E. Latihan konstruksi jangka-penggaris dan aplikasi teorema proyeksi segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan proyeksi titik pada garis dengan teorema proyeksi pada segitiga lancip, siku-siku, dan tumpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi proyeksi sisi segitiga dengan jangka-penggaris dan menghitung panjang sisi memakai rumus proyeksi Euclid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi kaki garis tinggi $\triangle ABC$ dari titik $C$ ke garis alas $AB$ menggunakan jangka.</li>
    <li>Teorema proyeksi pada segitiga lancip/tumpul: $a^2 = b^2 + c^2 - 2 c p$ (dengan $p$ proyeksi bertanda sisi $b$ pada sisi $c$).</li>
    <li>Penurunan langsung hukum kosinus dari rumus proyeksi karena $p = b \cos A$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\triangle ABC$, garis tinggi $CD$ membagi atau memperpanjang alas $AB$ sehingga $AD$ adalah proyeksi sisi $AC$ pada garis $AB$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$BC^2 = AC^2 + AB^2 - 2 \cdot AB \cdot AD'$ (dengan $AD' = +AD$ jika $\angle A < 90^\circ$ dan $-AD$ jika $\angle A > 90^\circ$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga $\triangle ABC$ memiliki $AB = 10\text{ cm}$, $AC = 7\text{ cm}$, dan proyeksi $AC$ pada $AB$ adalah $AD = 2\text{ cm}$ (lancip). Maka panjang $BC = \sqrt{7^2 + 10^2 - 2(10)(2)} = \sqrt{109} \approx 10{,}44\text{ cm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aplikasi proyeksi garis pada geometri segitiga datar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan memperlihatkan peran sentral proyeksi garis dalam trigonometri segitiga. (Sumber: Euclid, Elements Book II Prop. 12–13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda minus pada $a^2 = b^2 + c^2 - 2cp$ ketika sudut $\angle A$ tumpul (seharusnya tanda tambah $+2cp$ jika $p$ diambil positif di luar segmen $AB$).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Proyeksi pada bidang datar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas proyeksi ortogonal ke ruas garis dan bangun datar miring terhadap bidang datar serta cara memulihkan panjang sebenarnya.</p>
  <details>
  <summary><h3>A. Proyeksi ruas garis pada bidang datar</h3></summary>
  <p><strong>Catatan:</strong> Memperluas proyeksi titik pada garis (Bab 10) ke proyeksi sebuah ruas garis $AB$ terhadap bidang datar $\Pi$ di ruang tiga dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan segmen proyeksi $A'B'$ dari ruas garis $AB$ pada bidang datar $\Pi$ dan mengidentifikasi sudut antara garis dan bidang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi ruas garis $AB$ pada bidang $\Pi$ adalah ruas garis $A'B'$ yang menghubungkan kaki proyeksi ujung $A'$ dan $B'$.</li>
    <li>Sudut antara garis $AB$ dan bidang $\Pi$ didefinisikan sebagai sudut lancip $\theta$ antara garis $AB$ dan garis proyeksinya $A'B'$.</li>
    <li>Kasus khusus: jika $AB \perp \Pi$, proyeksinya berupa satu titik tunggal ($A' = B'$); jika $AB \parallel \Pi$, $A'B' = AB$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis proyeksi $A'B'$ adalah bayangan ortogonal ruas garis $AB$ pada bidang $\Pi$; $\theta \in [0^\circ, 90^\circ]$ adalah sudut elevasi garis terhadap bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang proyeksi $A'B' = AB \cos\theta$; jarak beda tinggi antara $A$ dan $B$ terhadap $\Pi$ adalah $|AA' - BB'| = AB \sin\theta$ (jika $A, B$ sepihak dari $\Pi$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruas garis dari $A(1, 2, 3)$ ke $B(5, 5, 15)$ diproyeksikan ortogonal ke bidang $z = 0$ menjadi $A'(1, 2, 0)$ ke $B'(5, 5, 0)$. Panjang bayangannya $A'B' = \sqrt{4^2 + 3^2} = 5$, beda tingginya $15 - 3 = 12$, sehingga panjang asli $AB = \sqrt{5^2 + 12^2} = 13$ dan $\cos\theta = \frac{5}{13}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pada proyeksi ortogonal ruas garis lurus terhadap satu bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah antara dari proyeksi titik (Bab 10) menuju proyeksi benda padat multiview (Bab 12). (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur sudut antara garis dan bidang menggunakan garis sembarang di bidang $\Pi$, bukan garis proyeksinya $A'B'$.</p>
  </details>
  <details>
  <summary><h3>B. Panjang bayangan miring dan faktor pemendekan proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana sudut kemiringan menentukan penyusutan panjang proyeksi ortogonal serta cara memulihkan panjang sebenarnya (true length).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang sebenarnya ruas garis dari panjang proyeksi dan beda elevasi, atau sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gambar tampak atas (proyeksi ke bidang horizontal), setiap garis miring tampak lebih pendek dari panjang sebenarnya ($L_{\text{tampak}} = L_{\text{asli}} \cos\theta$).</li>
    <li>Metode segitiga bantu (true-length triangle): panjang sebenarnya selalu sisi miring segitiga siku-siku dengan alas $A'B'$ dan tinggi $\Delta z = |BB' - AA'|$.</li>
    <li>Analisis dua tampak ortogonal (tampak atas dan tampak depan) untuk membaca seluruh tiga koordinat $(x, y, z)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang sebenarnya (true length) adalah jarak Euclidean 3D di ruang: $AB = \sqrt{(x_B-x_A)^2 + (y_B-y_A)^2 + (z_B-z_A)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$L_{\text{asli}} = \sqrt{L_{\text{proyeksi}}^2 + \Delta h^2}$, dengan $\Delta h$ selisih jarak kedua ujung ke bidang proyeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada denah atap (tampak atas), sebuah kaso atap tampak sepanjang $4{,}0\text{ m}$, sedangkan pada tampak depan terlihat ujung atasnya lebih tinggi $3{,}0\text{ m}$ dari ujung bawah. Panjang kayu kaso sebenarnya yang harus dibeli adalah $\sqrt{4^2 + 3^2} = 5{,}0\text{ m}$, bukan $4{,}0\text{ m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan metode segitiga siku-siku tanpa memerlukan metode putaran grafis (auxiliary view) yang rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan konsep pemendekan rusuk yang akan langsung dipakai pada proyeksi isometri Bab 13 dan gambar teknik Bab 17. (Sumber: Theory of Projection in Engineering Drawing).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengukur panjang rusuk miring dari gambar denah tampak atas tanpa memperhitungkan beda ketinggiannya.</p>
  </details>
  <details>
  <summary><h3>C. Contoh proyeksi bidang miring: papan miring, atap, dan tangga</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persoalan nyata tentang proyeksi bidang datar miring seperti papan reklame, atap rumah, dan bidang luncur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang sisi, sudut kemiringan, dan luas bayangan ortogonal pada bidang datar yang miring terhadap lantai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi garis kemiringan terbesar (line of greatest slope) yang tegak lurus terhadap garis engsel perpotongan papan dengan lantai.</li>
    <li>Sudut $\theta$ antara papan miring dan lantai diukur tepat pada garis kemiringan terbesar tersebut.</li>
    <li>Penghitungan luas bayangan proyeksi papan di lantai ($L' = L \cos\theta$) dan kebutuhan material penutup atap dari denah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis potong papan dengan bidang datar disebut garis jejak (trace); sudut $\theta$ diukur tegak lurus garis jejak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika denah horizontal atap seluas $A_{\text{denah}}$ dan atap miring bersudut $\theta$ seragam, luas genteng sebenarnya adalah $A_{\text{atap}} = \frac{A_{\text{denah}}}{\cos\theta}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rumah memiliki luas denah horizontal $80\text{ m}^2$ dengan atap pelana miring seragam $\theta = 30^\circ$ ($\cos 30^\circ \approx 0{,}866$). Luas permukaan atap sebenarnya untuk memesan genteng adalah $\frac{80}{0{,}866} \approx 92{,}38\text{ m}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kemiringan bidang seragam pada satu bidang datar tanpa lekukan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan aplikasi langsung rumus $L' = L \cos\theta$ dari Subbab 9.D dalam konstruksi bangunan. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan luas genteng sama dengan luas denah lantai rumah ($80\text{ m}^2$) tanpa membagi dengan $\cos\theta$.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil proyeksi bidang datar pada koordinat dan bangun ruang</h3></summary>
  <p><strong>Catatan:</strong> Melatih verifikasi proyeksi bangun ruang sederhana (kubus, limas, prisma) pada salah satu bidang alas atau sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan titik-titik sudut bangun ruang ke bidang proyeksi serta mengecek kelengkapan sisi yang tampak dan tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi titik-titik sudut poliedra ke bidang $z = 0$ (menghilangkan koordinat $z$) lalu menghubungkan rusuk-rusuk yang terhubung di ruang.</li>
    <li>Identifikasi rusuk yang berimpit menjadi satu titik atau satu garis pada gambar proyeksi.</li>
    <li>Pemeriksaan batas luar (siluet) bayangan proyeksi poligon.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siluet proyeksi adalah poligon terluar yang melingkupi seluruh bayangan titik-titik sudut bangun ruang pada bidang gambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika limas segiempat beraturan $T.ABCD$ berpusat $(0,0,0)$ diproyeksikan ke bidang alas $ABCD$, puncak $T$ jatuh tepat di pusat diagonal alas $(0,0,0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kubus satuan $[0,1]^3$ jika salah satu diagonal ruangnya berdiri tegak lurus terhadap bidang gambar akan terproyeksi ortogonal sebagai segi enam beraturan dengan sisi $\frac{\sqrt{6}}{3}$, dan bukan persegi!</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pada pengenalan proyeksi bangun polihedra sederhana; tampak multi-arah lengkap dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri ruang sisi datar (Buku 14) dengan teknik gambar tampak pada Bab 12. (Sumber: Hilbert & Cohn-Vossen, 1952).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira proyeksi ortogonal kubus dari segala arah selalu berbentuk persegi atau persegi panjang.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa konsistensi gambar proyeksi dengan metode garis tegak lurus</h3></summary>
  <p><strong>Catatan:</strong> Memberikan langkah verifikasi geometris memakai garis-garis proyektor paralel agar hubungan antar-titik pada gambar proyeksi tidak melenceng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kesesuaian posisi titik sudut benda ruang terhadap hasil proyeksinya memakai garis proyektor sejajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menarik garis proyektor tegak lurus bidang acuan dari setiap titik sudut pada tampak samping menuju tampak atas.</li>
    <li>Memastikan tidak ada titik yang bergeser ke kiri atau kanan di luar jalur proyektornya.</li>
    <li>Memeriksa pelabelan titik berimpit (misalnya titik atas $E$ dan titik bawah $A$ yang berproyeksi di posisi sama ditulis sebagai $E/A$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis proyektor (projection lines) adalah garis tipis bantu yang menghubungkan fitur yang sama antardua bidang proyeksi tegak lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap titik ruang $P(x, y, z)$ harus berbagi koordinat $x$ yang identik pada tampak depan $(x, z)$ dan tampak atas $(x, y)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada balok $ABCD.EFGH$, titik $E$ di atas $A$ pada tampak atas harus tepat berimpit di posisi $A$, dan pada tampak depan harus berada tepat di atas garis proyektor vertikal yang sama dengan $A$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada keselarasan koordinat dasar sebelum menyusun tata letak tampak tiga arah di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aturan emas keselarasan gambar yang digunakan penuh di Bab 12, 17, dan 18. (Sumber: SlideShare Proyeksi Orthogonal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar tampak atas dan tampak depan secara terpisah tanpa menyelaraskan lebar $x$ keduanya di garis vertikal yang sama.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Menggambar tampak atas dan samping</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas standar gambar multiview (tampak depan, atas, dan samping) menurut proyeksi Amerika dan Eropa, teknik garis miter 45 derajat, serta rekonstruksi bentuk 3D.</p>
  <details>
  <summary><h3>A. Memilih arah pandang utama (tampak depan, atas, dan samping)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kaidah pemilihan tampak depan utama pada benda tiga dimensi agar dua tampak pendamping lainnya memberikan informasi maksimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan orientasi terbaik untuk tampak depan suatu objek 3D serta memahami hubungan enam arah pandang kotak kaca.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep kotak kaca (glass box): benda diletakkan di dalam kubus transparan sehingga proyeksi ortogonal jatuh ke 6 sisi kotak yang kemudian dibuka rata.</li>
    <li>Kriteria memilih tampak depan: pilih sisi yang paling informatif memperlihatkan bentuk khas benda, memiliki bagian terpanjang, dan paling sedikit garis tersembunyi.</li>
    <li>Penentuan tiga tampak baku yang cukup untuk kebanyakan komponen: tampak depan, tampak atas, dan tampak samping (kanan atau kiri).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tampak ortogonal multiview adalah sistem proyeksi ortogonal pada tiga bidang yang saling tegak lurus ($xy$, $xz$, $yz$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga dimensi benda dipetakan oleh tiga tampak: Depan memuat (lebar $x$, tinggi $z$); Atas memuat (lebar $x$, kedalaman $y$); Samping memuat (kedalaman $y$, tinggi $z$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sebuah anak tangga berbentuk huruf L, sisi samping profil L dipilih sebagai tampak depan karena langsung memperlihatkan undakan tingginya, sedangkan tampak atas dan samping kanan cukup berupa persegi panjang berbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sistem tiga tampak standar; objek kompleks yang memerlukan tampak potong dibahas singkat di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan proyeksi bidang Bab 11 dengan standar gambar teknik internasional. (Sumber: ISO 128; SlideShare Proyeksi Orthogonal).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sisi polos yang tidak memperlihatkan lubang atau lekukan khas sebagai tampak depan utama.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan standar proyeksi Amerika (kuadran III) dan Eropa (kuadran I)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua standar tata letak gambar multiview yang berlaku di dunia teknik agar pembaca tidak tertukar membaca gambar kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan tata letak tampak atas dan samping pada proyeksi Amerika (sudut ketiga) dan proyeksi Eropa (sudut pertama) beserta simbolnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi Amerika (Third-Angle Projection, Kuadran III): bidang gambar berada di antara pengamat dan benda; tampak atas diletakkan DI ATAS tampak depan, tampak kanan diletakkan DI KANAN tampak depan.</li>
    <li>Proyeksi Eropa (First-Angle Projection, Kuadran I): benda berada di antara pengamat dan bidang proyeksi; tampak atas diletakkan DI BAWAH tampak depan, tampak kiri diletakkan DI KANAN tampak depan.</li>
    <li>Pengenalan simbol standar ISO (kerucut terpancung tampak samping dan tampak lingkaran) pada etiket gambar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol Proyeksi Amerika menampilkan lingkaran konsentris di sebelah kiri trapesium kerucut terpancung; Proyeksi Eropa menampilkannya di sebelah kanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tata letak Amerika: Atas di atas Depan, Kanan di kanan Depan. Aturan Eropa: Atas di bawah Depan, Kiri di kanan Depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah L-bracket menghadap ke kanan pada tampak depan, dalam proyeksi Amerika tampak dari sisi kanannya diletakkan di sebelah kanan tampak depan; namun dalam proyeksi Eropa gambar tampak dari sisi kiri-lah yang diletakkan di sebelah kanan tampak depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengenalkan kedua standar untuk literasi gambar; proyeksi mini Bab 18 akan memilih satu standar secara konsisten (disarankan Amerika).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan fatal membaca arah lubang atau coakan terbalik saat bekerja dengan gambar teknik di Bab 17. (Sumber: ISO 128; SlideShare Proyeksi Orthogonal).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur tata letak tampak atas ala Amerika dengan tampak samping ala Eropa dalam satu lembar gambar yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Menggambar tampak atas dan tampak depan dengan garis proyektor</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan langkah demi langkah menggambar tampak depan dan tampak atas secara selaras menggunakan garis proyektor dan garis putus-putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar pasangan tampak depan dan tampak atas suatu objek bertingkat lengkap dengan garis tepi tampak dan garis tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan lebar total $x$, tinggi $z$, dan kedalaman $y$ sebelum membagi area kertas.</li>
    <li>Menggambar tampak depan terlebih dahulu, lalu menarik garis proyektor vertikal tipis ke area tampak atas untuk mengunci seluruh batas lebar $x$.</li>
    <li>Membedakan garis tebal kontinu (tepi terlihat) dengan garis putus-putus (hidden line) untuk tepi atau lubang yang tertutup di balik permukaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis tersembunyi (hidden line) digambar putus-putus tipis untuk menunjukkan fitur internal atau tepi belakang yang terhalang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lebar pada tampak depan $\equiv$ lebar pada tampak atas (garis proyektor vertikal menghubungkan setiap titik sudut yang bersesuaian).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Balok berukuran $8\text{ cm} \times 4\text{ cm} \times 5\text{ cm}$ berlubang silinder tembus berdiameter $2\text{ cm}$ di tengahnya: pada tampak atas terlihat lingkaran $\varnothing 2\text{ cm}$ bergaris utuh, sedangkan pada tampak depan lubang silinder itu terlihat sebagai dua garis vertikal putus-putus berjarak $2\text{ cm}$ di tengah balok.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan objek balok berlubang atau bertangga sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dua dari tiga tampak wajib yang akan dilengkapi tampak samping pada Subbab 12.D. (Sumber: ISO 128).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menggambar garis putus-putus untuk lubang atau alur yang berada di belakang bidang depan.</p>
  </details>
  <details>
  <summary><h3>D. Menggambar tampak samping dengan bantuan garis sudut 45 derajat (miter line)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan teknik garis miter $45^\circ$ untuk mentransfer ukuran kedalaman $y$ dari tampak atas ke tampak samping tanpa mengukur ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar tampak samping secara presisi dari tampak depan dan tampak atas menggunakan garis proyektor horizontal serta garis bantu $45^\circ$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menarik garis bantu bersudut $45^\circ$ (miter line) di kuadran kosong sebelah kanan tampak atas (atau di sudut penyambung sesuai standar proyeksi).</li>
    <li>Mentransfer setiap garis kedalaman $y$ secara horizontal dari tampak atas ke garis $45^\circ$, lalu memantulkannya secara vertikal ke tampak samping.</li>
    <li>Mentransfer seluruh ketinggian $z$ secara horizontal dari tampak depan ke tampak samping; perpotongan keduanya langsung membentuk tampak samping.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis miter $45^\circ$ bertindak sebagai cermin pemantul yang mengubah koordinat kedalaman vertikal $y$ pada tampak atas menjadi koordinat horizontal $y$ pada tampak samping.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena $\tan 45^\circ = 1$, jarak horizontal dari garis lipat ke tampak samping selalu tepat sama dengan jarak vertikal dari garis lipat ke tampak atas ($\Delta x_{\text{samping}} = \Delta y_{\text{atas}}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah coakan sedalam $2\text{ cm}$ dari depan pada tampak atas diproyeksikan ke kanan menyentuh garis $45^\circ$, lalu turun vertikal ke tampak samping untuk langsung menandai lebar coakan $2\text{ cm}$ tanpa perlu memakai penggaris ukur lagi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konstruksi grafis tiga tampak standar pada satu bidang kertas datar.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan konsistensi ukuran di antara tiga tampak sebelum masuk ke proyeksi isometri di Bab 13 dan proyek mini di Bab 18. (Sumber: Theory of Projection in Engineering Drawing).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar garis miter dengan sudut selain $45^\circ$ (sehingga kedalaman di tampak samping memanjang atau menyusut dibanding tampak atas).</p>
  </details>
  <details>
  <summary><h3>E. Merekonstruksi bentuk 3D dari dua atau tiga gambar tampak</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan membaca terbalik (reverse visualization): membayangkan atau mensketsa objek 3D hanya dari gambar tampak 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merekonstruksi objek ruang yang konsisten dengan dua tampak yang diketahui dan membuktikan mengapa dua tampak saja terkadang ambigu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik membaca: cocokkan setiap garis dan batas wilayah di tampak depan dengan fitur koresponden di tampak atas melalui garis proyektor.</li>
    <li>Kasus ambiguitas dua tampak: tampak depan persegi dan tampak atas persegi dengan satu lingkaran di tengah bisa berupa kubus berlubang silinder atau kubus bertiang silinder di atasnya.</li>
    <li>Peran penentu tampak ketiga (tampak samping) untuk menghilangkan seluruh ambiguitas bentuk 3D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambiguitas multiview terjadi apabila dua benda 3D berbeda memiliki dua tampak proyeksi yang identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap fitur pada tampak depan harus memiliki pasangannya pada tampak atas (koordinat $x$) dan tampak samping (koordinat $z$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan tampak depan berupa persegi $4 \times 4$ dengan garis horizontal di $z = 2$, dan tampak atas berupa persegi $4 \times 4$ dengan garis vertikal di $x = 2$. Kedua tampak itu bisa cocok untuk dua benda berbeda: balok bertangga siku-siku maupun balok berbidang miring! Menambahkan tampak samping langsung membedakan profil tangga siku-siku dari profil segitiga miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada benda-benda poliedra dan silinder dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kemampuan berpikir spasial dua arah (3D $\to$ 2D dan 2D $\to$ 3D) untuk Bab 13 dan Bab 17. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan bentuk 3D hanya dari satu atau dua tampak tanpa mengecek kemungkinan bentuk alternatif.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa kesesuaian antar-tampak dan daftar periksa kelengkapan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa sistematis untuk mengaudit gambar tampak tiga arah agar bebas dari garis hilang atau ketidaksesuaian ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan audit silang terhadap dimensi, kelurusan proyektor, garis tersembunyi, dan garis sumbu simetri pada gambar tiga tampak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1 (Keselarasan): semua batas fitur tampak depan sejajar vertikal dengan tampak atas dan sejajar horizontal dengan tampak samping.</li>
    <li>Cek 2 (Kelengkapan garis): setiap perubahan kedalaman atau lekukan muncul di ketiga tampak (sebagai garis utuh atau garis putus-putus).</li>
    <li>Cek 3 (Garis sumbu/centerline): setiap fitur silinder atau lubang lingkaran memiliki garis sumbu putus-titik (chain line) yang memotong pusat lingkaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis sumbu (centerline) adalah garis tipis berpola titik-strip yang menandai pusat simetri lubang atau silinder.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan prioritas garis tumpang-tindih: Garis utuh (visible) mengalahkan garis putus-putus (hidden), dan garis putus-putus mengalahkan garis sumbu (centerline).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pemeriksaan gambar tampak sebuah pelat berlubang: ditemukan 2 garis proyektor di tampak depan belum memiliki pasangan garis putus-putus di tampak samping; penambahan 2 garis putus-putus dan 1 garis sumbu melengkapi gambar agar siap diproduksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 dan menjadi standar evaluasi wajib pada proyek mini Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan gambar tiga tampak yang rapi sebelum belajar menyajikan gambar 3D isometri di Bab 13. (Sumber: ISO 128).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan garis putus-putus yang berada di balik fitur utuh sehingga lubang internal tidak terlihat pada tampak samping.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Proyeksi isometri sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas gambar 3D proyeksi isometri bersumbu 30 derajat, metode kotak pembungkus, konstruksi garis non-isometris dan elips 4-pusat, serta konversi dari tiga tampak ortogonal.</p>
  <details>
  <summary><h3>A. Sudut tiga puluh derajat dan ketiga sumbu utama isometri</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan orientasi sumbu aksonometrik pada proyeksi isometri di mana ketiga sumbu koordinat membentuk sudut sama besar satu sama lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami alasan geometris sudut $30^\circ$ dari garis horizontal dan sudut $120^\circ$ antarsumbu pada gambar isometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga sumbu isometri ($x, y, z$) muncul dari satu titik pangkal dengan sudut saling berjarak tepat $120^\circ$.</li>
    <li>Orientasi baku: sumbu vertikal $z$ tegak lurus ($90^\circ$), sedangkan sumbu $x$ dan $y$ miring $30^\circ$ ke kiri dan ke kanan terhadap garis horizontal.</li>
    <li>Makna 'isometri' (ukuran sama): ketiga sumbu memiliki faktor pemendekan yang identik terhadap bidang gambar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi isometri adalah proyeksi ortogonal di mana benda diputar sehingga ketiga sumbu utama membentuk sudut sama ($\approx 35{,}26^\circ$) terhadap bidang proyeksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor pemendekan isometri teoretis: $\cos(35{,}26^\circ) = \sqrt{\frac{2}{3}} \approx 0{,}8165$; dalam gambar teknik praktis (isometric drawing), panjang sepanjang sumbu digambar $1:1$ ($100\%$) agar langsung terbaca mistar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menggambar kubus bersisi $5\text{ cm}$ secara gambar isometri praktis, tarik garis sumbu vertikal $5\text{ cm}$, lalu dua garis miring $30^\circ$ ke kanan dan ke kiri masing-masing sepanjang $5\text{ cm}$ (pada proyeksi isometri sejati panjangnya $5 \times 0{,}8165 \approx 4{,}08\text{ cm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Membedakan istilah proyeksi isometri teoretis ($0{,}8165$) dan gambar isometri praktis ($1:1$), lalu menggunakan skala $1:1$ untuk latihan menggambar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif tampilan 3D tunggal yang melengkapi tiga tampak ortogonal Bab 12. (Sumber: ISO 5456-3; Theory of Projection in Engineering Drawing).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar sumbu miring dengan sudut $45^\circ$ seperti proyeksi miring, yang merusak kesamaan sudut $120^\circ$ antarsumbu.</p>
  </details>
  <details>
  <summary><h3>B. Metode kotak pembungkus (boxing) untuk menggambar balok dan benda bertangga</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan teknik kotak pembungkus agar benda berlekuk atau bertangga tetap proporsional dan sejajar sumbu saat digambar dalam isometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan metode kotak pembungkus isometri untuk menggambar balok, anak tangga, dan coakan bersudut siku-siku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Gambar kotak balok pembungkus berukuran total $P \times L \times T$ sepanjang tiga sumbu isometri $30^\circ$-$30^\circ$-$90^\circ$.</li>
    <li>Langkah 2: Ukur jarak fitur bertangga atau coakan hanya di sepanjang garis yang sejajar ketiga sumbu isometri (isometric lines).</li>
    <li>Langkah 3: Hubungkan titik-titik hasil pengukuran lalu tebalkan tepi akhir dan hapus garis kotak bantu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis isometris adalah garis pada benda yang sejajar dengan salah satu dari ketiga sumbu utama $x, y, z$; hanya garis isometris yang boleh diukur langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap titik sudut $(x, y, z)$ diplot di kertas gambar pada posisi: $X_{\text{kertas}} = (x - y)\cos 30^\circ$, $Y_{\text{kertas}} = z + (x + y)\sin 30^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah balok $6 \times 4 \times 4\text{ cm}$ dipotong coakan atas kanan berukuran $3 \times 4 \times 2\text{ cm}$. Setelah kotak $6 \times 4 \times 4\text{ cm}$ digambar, ukur $3\text{ cm}$ dari kanan sepanjang sumbu panjang dan $2\text{ cm}$ ke bawah sepanjang sumbu tinggi, lalu hubungkan rusuk pemotongnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada benda bertepi sejajar sumbu utama; garis miring non-isometris dibahas pada Subbab 13.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat pengawetan kesejajaran proyeksi sejajar dari Bab 8 ke gambar 3D. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menggambar fitur coakan dari tengah tanpa membuat kotak pembungkus luar terlebih dahulu sehingga sudut rusuk melenceng.</p>
  </details>
  <details>
  <summary><h3>C. Menggambar garis miring (non-isometris) dan lingkaran isometri (elips)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa garis miring dan lingkaran tidak bisa diukur langsung dengan penggaris atau jangka biasa pada gambar isometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi garis miring (non-isometris) dengan memindahkan koordinat ujungnya dan menggambar elips isometri dengan metode 4 titik pusat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis non-isometris (tidak sejajar $x, y, z$) mengalami distorsi panjang yang berbeda-beda; cara menggambarnya adalah mencari kedua titik ujungnya di sepanjang sumbu isometri lalu menghubungkannya.</li>
    <li>Lingkaran di bidang isometri tampak sebagai elips isometris dengan rasio sumbu $1 : \sqrt{3}$ ($\approx 0{,}577$).</li>
    <li>Metode pendekatan empat pusat (four-center method) menggunakan kotak belah ketupat isometri bersisi diameter $D$ untuk melukis elips dengan jangka.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis non-isometris adalah ruas garis yang tidak sejajar ketiga sumbu utama isometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada bujur sangkar $D \times D$ isometri (sudut $60^\circ$ dan $120^\circ$), tarik garis dari dua sudut tumpul $120^\circ$ ke titik tengah dua sisi seberangnya; perpotongannya memberi dua pusat busur kecil dan sudut $120^\circ$ menjadi dua pusat busur besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menggambar lubang silinder berdiameter $D = 4\text{ cm}$ di permukaan atas kubus isometri: buat belah ketupat $4 \times 4\text{ cm}$ bersudut $60^\circ/120^\circ$, tandai 4 titik tengah sisi, tarik garis dari kedua sudut $120^\circ$ ke titik tengah seberang, lalu lukis 2 busur besar dan 2 busur kecil yang menyambung mulus.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan metode 4-pusat standar yang cukup presisi untuk gambar teknik manual tanpa plot koordinat elips analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan gambar isometri benda dengan bidang miring (segitiga/atap) dan fitur silinder. (Sumber: ISO 5456-3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar lubang silinder pada tampak isometri sebagai lingkaran utuh memakai jangka di satu titik pusat, atau mengukur panjang sisi miring atap langsung di gambar isometri.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa panjang rusuk, kesejajaran, dan distorsi pada gambar isometri</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengecekan kualitas gambar isometri agar tidak terjadi garis miring yang menyimpang atau ukuran yang tidak konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan pemeriksaan visual dan metrik terhadap sudut sumbu $30^\circ$, kesejajaran rusuk, dan panjang rusuk isometris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji sudut sumbu: semua garis kedalaman dan lebar isometris harus membentuk sudut tepat $30^\circ$ terhadap garis horizontal bawah kertas (cek dengan penggaris segitiga $30^\circ$-$60^\circ$).</li>
    <li>Uji panjang rusuk isometris: bandingkan panjang rusuk paralel yang berseberangan (harus identik).</li>
    <li>Uji garis tersembunyi: pada gambar isometri penyajian umum, garis putus-putus biasanya dihilangkan agar gambar tidak penuh sesak kecuali sangat diperlukan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggaris segitiga $30^\circ$-$60^\circ$-$90^\circ$ adalah instrumen baku untuk menggambar dan mengecek sudut isometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada balok isometri $P \times L \times T$, keempat rusuk panjang, keempat rusuk lebar, dan keempat rusuk tinggi masing-masing harus tepat sama panjang dan sejajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan cepat gambar isometri anak tangga menunjukkan rusuk belakang kiri miring $27^\circ$ (bukan $30^\circ$) sehingga rusuk atas tidak bertemu rapi di sudut belakang; koreksi dengan penggaris $30^\circ$ langsung menutup sudut dengan presisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada audit gambar isometri 3D dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi gambar isometri sebagai pelengkap gambar tampak tiga arah pada Bab 17 dan Bab 18. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan terlalu banyak garis putus-putus belakang pada gambar isometri sehingga tampilan 3D menjadi membingungkan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan konstruksi gambar isometri dari tiga tampak ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan Bab 12 dan Bab 13 dengan menerjemahkan gambar tampak depan-atas-samping menjadi satu gambar isometri utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah gambar tiga tampak ortogonal benda bertangga dan berlubang menjadi gambar isometri lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca lebar $x$, kedalaman $y$, dan tinggi $z$ dari tiga tampak ortogonal.</li>
    <li>Memilih orientasi sudut pandang isometri yang memperlihatkan paling banyak detail (menghindari fitur utama tersembunyi di sisi belakang).</li>
    <li>Melukis kotak pembungkus, memahat fitur bertingkat atau lubang elips, dan melakukan pemeriksaan ulang dimensi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi multiview-ke-isometri adalah keterampilan sintesis utama dalam membaca gambar teknik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan setiap simpul pada kotak isometri dengan koordinat $(x, y, z)$ dari pasangan tampak depan $(x,z)$ dan tampak atas $(x,y)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari tiga tampak sebuah blok penahan berbentuk U (lebar $6\text{ cm}$, tinggi $4\text{ cm}$, kedalaman $3\text{ cm}$, celah tengah $2 \times 2\text{ cm}$), digambar kotak isometri $6 \times 3 \times 4\text{ cm}$ lalu dipotong celah tengah sepanjang kedalaman $3\text{ cm}$ hingga tampak bentuk U dalam 3D.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada komponen mekanik sederhana tanpa ulir atau lekukan bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mempersiapkan penentuan skala pada Bab 14 sebelum kajian kasus Bab 17. (Sumber: ISO 5456-3).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah kanan dan kiri saat memindahkan tampak samping ke sisi kanan gambar isometri.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Skala gambar proyeksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemilihan skala standar pengecilan dan pembesaran (ISO 5455), konversi dimensi kertas ke ukuran asli, aturan pencantuman angka dimensi, serta konsistensi skala luas.</p>
  <details>
  <summary><h3>A. Memilih skala pengecilan dan pembesaran yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan standar angka skala gambar teknik (ISO 5455) serta kriteria memilih skala sesuai ukuran objek dan ukuran kertas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih rasio skala pengecilan ($1:k$) atau pembesaran ($k:1$) agar gambar tampak maupun isometri proporsional pada lembar kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi skala gambar: perbandingan antara ukuran linear pada gambar dengan ukuran linear benda sebenarnya ($\text{Skala} = \text{Ukuran Gambar} : \text{Ukuran Asli}$).</li>
    <li>Daftar skala standar ISO 5455: skala penuh ($1:1$), skala pengecilan ($1:2, 1:5, 1:10, 1:20, 1:50, 1:100$), dan skala pembesaran ($2:1, 5:1, 10:1$).</li>
    <li>Cara memilih skala: hitung ruang kertas tersedia untuk tiga tampak beserta jarak antar-tampak ($2$–$3\text{ cm}$) dan margin etiket, lalu pilih skala standar terbesar yang masih muat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala pengecilan ditulis $1 : n$ ($n > 1$); skala pembesaran ditulis $m : 1$ ($m > 1$); skala penuh ditulis $1 : 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat muat horizontal untuk tampak depan + tampak samping pada lebar kertas $W_{\text{bersih}}$: $s \cdot (P + L) + d_{\text{jarak}} \le W_{\text{bersih}}$, dengan $s$ faktor skala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah meja kerja berukuran $120\text{ cm} \times 60\text{ cm} \times 75\text{ cm}$ akan digambar tampak depan dan sampingnya pada kertas A4 mendatar (area bersih $25\text{ cm} \times 17\text{ cm}$, jarak antartampak $2\text{ cm}$). Lebar total yang dibutuhkan: $120 + 60 = 180\text{ cm}$; dengan $s = 1:10$ didapat $18 + 2 = 20\text{ cm} \le 25\text{ cm}$ dan tinggi $(75+60)/10 + 2 = 15{,}5\text{ cm} \le 17\text{ cm}$, sehingga skala $1:10$ paling optimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan standar skala ISO 5455 yang umum di gambar teknik dan arsitektur.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep kesebangunan/dilatasi (Buku 20) dengan tata letak gambar proyeksi Bab 12 dan Bab 13. (Sumber: ISO 5455; Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih skala tidak standar seperti $1:7$ atau $1:13$ yang menyulitkan pembacaan cepat dengan penggaris berskala.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung ukuran gambar di kertas dan mengembalikan ke ukuran asli</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi dua arah antara ukuran benda nyata dan ukuran gambar di kertas pada berbagai satuan panjang ($\text{mm}, \text{cm}, \text{m}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang garis di kertas dari dimensi asli maupun mengembalikan ukuran asli dari pengukuran gambar berskala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran gambar = $\text{Ukuran asli} \times \text{Faktor skala}$ (disamakan satuannya ke $\text{mm}$ atau $\text{cm}$).</li>
    <li>Ukuran asli = $\frac{\text{Ukuran gambar}}{\text{Faktor skala}}$.</li>
    <li>Aturan pencantuman angka dimensi (dimensioning): angka dimensi yang ditulis di atas garis ukur pada gambar teknik SELALU menyatakan ukuran asli benda, bukan panjang garis di kertas!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor skala $s = \frac{1}{n}$ (pengecilan $1:n$) atau $s = m$ (pembesaran $m:1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$L_{\text{gambar}} = s \cdot L_{\text{asli}}$; untuk luas bangun pada gambar berskala $s$: $A_{\text{gambar}} = s^2 \cdot A_{\text{asli}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah poros mesin panjang aslinya $450\text{ mm}$ digambar pada skala $1:5$. Panjang garis di kertas adalah $\frac{450}{5} = 90\text{ mm} = 9\text{ cm}$, tetapi teks angka ukuran yang dicantumkan di gambar tetap tertulis $450$ (dalam mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan konvensi satuan milimeter pada gambar teknik mekanik vs sentimeter/meter pada gambar bangunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk membaca angka dimensi pada kajian kasus baut/mur di Bab 17. (Sumber: ISO 5455).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan ukuran hasil skala ($90$) pada garis dimensi gambar kerja alih-alih ukuran asli ($450$), yang membuat bengkel salah memproduksi ukuran.</p>
  </details>
  <details>
  <summary><h3>C. Contoh skala pembesaran pada benda kecil (komponen elektronik dan jam)</h3></summary>
  <p><strong>Catatan:</strong> Membahas penerapan skala pembesaran ($5:1, 10:1$) untuk menggambar komponen mikro yang terlalu kecil jika digambar $1:1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dimensi gambar skala pembesaran serta memahami mengapa gambar kecil tetap memerlukan gambar sisipan $1:1$ sebagai pembanding.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan skala pembesaran ketika fitur seperti ulir halus, kaki IC, atau roda gigi jam berdiameter $\le 5\text{ mm}$.</li>
    <li>Penghitungan ukuran gambar di kertas menggunakan pengali $m : 1$.</li>
    <li>Konvensi menambahkan siluet kecil berskala $1:1$ di sudut gambar pembesaran agar pembaca langsung merasakan ukuran nyatanya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala pembesaran $m:1$ memetakan $1\text{ mm}$ benda asli menjadi $m\text{ mm}$ di kertas gambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$L_{\text{gambar}} = m \cdot L_{\text{asli}}$; nilai sudut tidak ikut dikalikan $m$ karena dilatasi mengawetkan besar sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pin konektor berdiameter $0{,}8\text{ mm}$ dan panjang $6\text{ mm}$ dengan alur pengunci selebar $0{,}4\text{ mm}$ digambar pada skala $10:1$. Di kertas, diameternya digambar $8\text{ mm}$, panjangnya $60\text{ mm}$, dan alurnya $4\text{ mm}$, sementara sudut talang ujung $45^\circ$ tetap digambar $45^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada komponen kecil mekanik/elektronik berdimensi milimeter.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan simetri antara skala pengecilan dan skala pembesaran sebelum studi kasus komponen kecil di Bab 17. (Sumber: ISO 5455).</p>
  <h4>Kesalahan umum</h4>
  <p>Ikut mengalikan besar sudut talang atau kemiringan dengan faktor skala $m$, padahal sudut bersifat invarian.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa ketepatan proporsi, rasio luas, dan pembulatan ukuran gambar</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara mendeteksi kesalahan skala pada suatu gambar proyeksi melalui uji perbandingan dua ukuran dan skala luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi skala di seluruh tampak serta menghitung rasio luas dan volume dari skala linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji konsistensi skala: ambil dua fitur berukuran diketahui pada gambar dan cek apakah rasio gambar-ke-asli keduanya identik.</li>
    <li>Skala luas adalah kuadrat skala linear ($s^2$), dan skala volume model fisik adalah pangkat tiga skala linear ($s^3$).</li>
    <li>Penanganan angka desimal milimeter saat menggambar manual (pembulatan ke $0{,}5\text{ mm}$ terdekat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi skala berarti faktor $s = \frac{L_{\text{gambar}}}{L_{\text{asli}}}$ bernilai sama untuk arah panjang, lebar, maupun tinggi pada tampak ortogonal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika skala panjang $1 : n$, maka $1\text{ cm}^2$ pada denah mewakili $n^2\text{ cm}^2$ luas sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada denah berskala $1:50$, ruang tamu terukur $8\text{ cm} \times 10\text{ cm}$. Panjang aslinya $4\text{ m} \times 5\text{ m} = 20\text{ m}^2$. Luas gambar $80\text{ cm}^2$ dikalikan $50^2 = 2.500$ menghasilkan $200.000\text{ cm}^2 = 20\text{ m}^2$ (konsisten).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada gambar ortogonal; pada gambar isometri sejati berlaku faktor tambahan $0{,}8165$, sedangkan pada gambar isometri praktis memakai $1:1$.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat hubungan aljabar skala sebelum menghitung luas daerah di peta pada Bab 16. (Sumber: Kemendikbudristek, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan luas pada denah dengan faktor skala linear $n$ saja, bukan $n^2$, saat mencari luas sebenarnya.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa hasil gambar dengan mistar skala dan penulisan etiket skala</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan mistar skala segitiga (scale ruler) serta penulisan informasi skala yang benar pada blok judul (title block).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca dan memverifikasi gambar proyeksi dengan mistar skala serta menuliskan notasi skala ganda jika ada detail berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara membaca mistar skala tanpa melakukan perkalian/pembagian berulang.</li>
    <li>Penulisan skala utama pada blok etiket (misal `Skala 1:2`) dan pencantuman label khusus di bawah gambar detail bila memakai skala berbeda (misal `Detail A (Skala 5:1)`).</li>
    <li>Verifikasi akhir bahwa seluruh tampak dalam satu proyeksi utama memakai skala yang seragam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Blok etiket (title block) adalah kotak informasi standar di sudut kanan bawah lembar gambar yang memuat judul, proyeksi, satuan, dan skala utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan konsistensi: tampak depan, atas, dan samping yang terhubung proyektor wajib menggunakan skala identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gambar kerja braket memakai skala utama $1:2$ untuk ketiga tampak ortogonalnya, tetapi lubang ulir kecil M4 digambar terpisah di sudut kanan atas dalam lingkaran detail bertuliskan `Detail B — Skala 5:1` agar ulirnya terbaca jelas.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bagian teori dasar proyeksi (Bab 8–14) sebelum memasuki bab-bab aplikasi tingkat lanjut (Bab 15–18).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman langsung untuk menyusun etiket dan skala pada proyek mini Bab 18. (Sumber: ISO 5455).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar tampak depan dengan skala $1:2$ dan tampak samping dengan skala $1:5$ dalam satu susunan proyeksi sejajar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Inversi sebagai alat bukti</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan kekuatan geometri inversi dalam memecahkan masalah sulit: rantai lingkaran Pappus, Teorema Ptolemy, kesiklisitas titik, hingga mekanisme gerak lurus Peaucellier-Lipkin.</p>
  <details>
  <summary><h3>A. Strategi memilih pusat dan jari-jari inversi untuk menyederhanakan soal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan seni memilih titik pusat inversi $O$ dan jari-jari $k$ agar soal geometri lingkaran yang rumit berubah menjadi soal garis lurus sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih titik pusat $O$ dan jari-jari $k$ secara strategis berdasarkan pola titik potong, persinggungan, dan keortogonalan pada soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan 1 (Titik temu terbanyak): pilih pusat $O$ di titik tempat banyak lingkaran atau garis bertemu agar semuanya berubah menjadi garis lurus.</li>
    <li>Aturan 2 (Titik singgung): pilih $O$ di titik singgung dua lingkaran agar keduanya berubah menjadi dua garis sejajar.</li>
    <li>Aturan 3 (Invarian): pilih $k$ sehingga satu lingkaran penting menjadi tetap (atau ortogonal) terhadap lingkaran acuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilihan pasangan $(O, k)$ yang tepat mereduksi jumlah lingkaran dalam konfigurasi soal tanpa mengubah sifat sudut dan persinggungannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkaran melalui $O$ $\to$ garis lurus; dua lingkaran bersinggungan di $O$ $\to$ dua garis sejajar; dua lingkaran berpotongan di $O$ dan $P$ $\to$ dua garis berpotongan di $P'$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan bahwa garis singgung dua lingkaran $C_1, C_2$ yang bersinggungan di $O$ saling berkaitan dengan lingkaran ketiga $C_3$ melalui $O$, memilih pusat inversi di $O$ mengubah $C_1, C_2$ menjadi dua garis sejajar dan $C_3$ menjadi garis transversal yang langsung memotong keduanya dengan sudut sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemilihan strategi inversi pada masalah bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh teorema Bab 1–7 menjadi metode pemecahan masalah olimpiade. (Sumber: Coxeter & Greitzer, Geometry Revisited, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pusat inversi $O$ di titik sembarang di luar konfigurasi soal sehingga lingkaran tetap menjadi lingkaran dan soal tidak menjadi lebih sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian rantai lingkaran bersinggungan (Pappus chain dan lingkaran singgung)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan inversi pada masalah klasik rantai lingkaran yang terselip di antara dua lingkaran yang saling bersinggungan di dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat rantai lingkaran Pappus ($h_n = 2 n r_n$) dengan mengubah dua lingkaran bersinggungan menjadi dua garis sejajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi rantai Pappus: lingkaran besar $C_1$ dan lingkaran lebih kecil $C_2$ bersinggungan dalam di titik $O$; lingkaran-lingkaran $D_1, D_2, \dots, D_n$ diselipkan berurutan di antara keduanya saling bersinggungan.</li>
    <li>Pilih pusat inversi di titik singgung $O$ dengan lingkaran acuan memotong lingkaran $D_n$ secara ortogonal (atau sembarang $k$): $C_1$ dan $C_2$ berubah menjadi dua garis sejajar vertikal!</li>
    <li>Bayangan $D_1', D_2', \dots, D_n'$ menjadi deretan lingkaran identik berjari-jari sama yang tersusun rapi di antara dua garis sejajar, sehingga jarak pusat ke garis sumbu adalah kelipatan diameternya ($h_n = 2 n r_n$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai Pappus adalah barisan lingkaran saling bersinggungan yang terjepit di dalam arbelos (dua setengah lingkaran bersinggungan dalam satu setengah lingkaran besar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah diinversi di $O$, lingkaran $D_n'$ berjari-jari sama $R'$ terletak pada ketinggian pusat $2n R'$ di atas sumbu simetri; kesebangunan dengan jarak inversi menghasilkan $h_n = 2n r_n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika lingkaran besar berdiameter $6$ dan lingkaran dalam berdiameter $4$ bersinggungan di $O$, lingkaran pertama pada arbelos berjari-jari $r_1$ memenuhi jarak pusat ke garis sentral $h_1 = 2 r_1$, lingkaran kedua $h_2 = 4 r_2$, dan lingkaran ketiga $h_3 = 6 r_3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan alur bukti geometris utama rantai Pappus; perhitungan aljabar panjang tiap jari-jari tidak diperpanjang.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan salah satu bukti paling indah dari sifat konformal dan garis sejajar pada Subbab 7.B. (Sumber: Cut-the-Knot, Inversion: Introduction).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan rantai Pappus dengan koordinat aljabar langsung tanpa inversi, yang memicu persamaan kuadrat bertumpuk.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan Teorema Ptolemy dengan inversi terhadap satu titik sudut</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hubungan $AB \cdot CD + BC \cdot AD = AC \cdot BD$ pada segiempat tali busur menggunakan inversi dan rumus jarak Subbab 2.D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan Teorema Ptolemy pada segiempat siklik hanya dalam tiga baris aljabar berkat inversi lingkaran luar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Misalkan segiempat tali busur $ABCD$ terletak pada satu lingkaran; pilih salah satu titik sudut, misalnya $D$, sebagai pusat inversi dengan sembarang $k$.</li>
    <li>Karena lingkaran luar melalui $D$, ketiga titik lainnya $A, B, C$ dipetakan ke $A', B', C'$ yang terletak pada SATU garis lurus (dengan $B'$ di antara $A'$ dan $C'$).</li>
    <li>Pada garis lurus berlaku $A'B' + B'C' = A'C'$; substitusi rumus jarak Subbab 2.D ($P'Q' = \frac{k^2 PQ}{DP \cdot DQ}$) dan penyederhanaan langsung menghasilkan $AB \cdot DC + BC \cdot DA = AC \cdot DB$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segiempat tali busur (siklik) adalah segiempat yang keempat titik sudutnya terletak pada satu lingkaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{k^2 AB}{DA \cdot DB} + \frac{k^2 BC}{DB \cdot DC} = \frac{k^2 AC}{DA \cdot DC} \xrightarrow{\times \frac{DA \cdot DB \cdot DC}{k^2}} AB \cdot DC + BC \cdot DA = AC \cdot DB$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segiempat siklik dengan sisi $AB=3, BC=4, CD=5, DA=6$ dan diagonal $AC$ serta $BD$: setelah inversi dari $D$ ($k=1$), ketiga bayangan $A', B', C'$ segaris sehingga jaraknya pasti memenuhi penjumlahan segmen lurus, menjamin $3\cdot 5 + 4\cdot 6 = 39 = AC \cdot BD$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan juga ketaksamaan Ptolemy ($AB\cdot CD + BC\cdot AD > AC\cdot BD$) saat $A,B,C,D$ tidak segilingkaran (karena $A'B'C'$ membentuk segitiga, bukan garis lurus).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kekuatan rumus jarak inversi Subbab 2.D dan teorema lingkaran-ke-garis Subbab 4.A. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa urutan titik $A, B, C, D$ pada keliling harus berurutan agar $B'$ berada tepat di antara $A'$ dan $C'$.</p>
  </details>
  <details>
  <summary><h3>D. Membuktikan sifat lingkaran sembilan titik (Feuerbach) dan kesejajaran melalui inversi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan aplikasi inversi dalam membuktikan persinggungan dan kesejajaran pada konfigurasi segitiga dan lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana inversi mengubah dua lingkaran terpisah menjadi sepusat dan membuktikan Teorema Feuerbach secara garis besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inversi dua lingkaran tak berpotongan menjadi sepusat: memilih pusat inversi di titik batas (limiting point) mengubah dua lingkaran saling lepas menjadi dua lingkaran konsentris.</li>
    <li>Sketsa ide bukti Teorema Feuerbach: memilih pusat inversi di titik tengah sisi $BC$ dan menginversi lingkaran dalam serta lingkaran singgung luar menghasilkan lingkaran sembilan titik yang menjadi garis lurus menyinggung keduanya.</li>
    <li>Membuktikan kesejajaran atau kesiklisitas empat titik dengan memeriksa apakah bayangannya segaris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik batas (limiting points) adalah dua titik yang memiliki kuasa nol dalam pensil lingkaran koaksial tak berpotongan; inversi dari titik ini membuat semua lingkaran pensil menjadi sepusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Empat titik $A, B, C, D$ ($D$ pusat inversi) adalah segilingkaran (konsiklik) $\iff$ ketiga bayangan $A', B', C'$ segaris (kolinear).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menguji apakah empat titik $D(0,0), A(2,0), B(1,1), C(0,2)$ terletak pada satu lingkaran: inversi terhadap $D(0,0), k=2$ ($k^2=4$) memberi $A'(2,0), B'(2,2), C'(0,2)$ yang tidak segaris (segitiga siku-siku di $(2,2)$), membuktikan $D,A,B,C$ tidak segilingkaran! (Sebaliknya $D(0,0), A(2,0), B(1,1), C(0,0)$? Tidak, titik $(2,0), (1,1), (0,2)$ sudah segaris, jika $D(0,0)$ dan $A(2,0), B(2,2), C(0,2)$ justru berinversi ke garis/lingkaran; cek: $A(2,0) \to (2,0)$, $B(2,2) \to (1,1)$, $C(0,2) \to (0,2)$ yang terletak pada garis $x+y=2$, membuktikan $(0,0), (2,0), (2,2), (0,2)$ segilingkaran!).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji kesiklisitas dan ide konseptual Feuerbach tanpa menurunkan seluruh aljabar segitiga.</p>
  <h4>Keterkaitan</h4>
  <p>Menggenapkan penguasaan teknik inversi pada masalah klasik geometri Euclidean. (Sumber: Coxeter & Greitzer, 1967; Cut-the-Knot).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap tiga titik yang bayangannya segaris selalu berasal dari lingkaran yang tidak melalui pusat inversi.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan perangkat inversi mekanik (Peaucellier-Lipkin linkage)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri inversi murni dengan rekayasa mekanik abad ke-19 yang memecahkan masalah mengubah gerak melingkar menjadi gerak lurus sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara kerja mekanisme batang Peaucellier-Lipkin sebagai perwujudan fisik transformasi inversi lingkaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah klasik teknik mesin (James Watt): bagaimana menghasilkan gerakan garis lurus eksak tanpa rel geser, hanya memakai engsel dan batang kaku?</li>
    <li>Struktur linkage Peaucellier (1864): terdiri atas 4 batang sama panjang $a$ membentuk belah ketupat $PAQB$, dan 2 batang sama panjang $b$ ($b > a$) dari pusat tetap $O$ ke $A$ dan $B$.</li>
    <li>Bukti inversi: karena simetri belah ketupat, $O, P, Q$ selalu segaris dan $OP \cdot OQ = b^2 - a^2 = k^2$ (konstan); bila $P$ diikat mengayun pada lingkaran yang melewati $O$, titik $Q$ otomatis bergerak pada GARIS LURUS sempurna!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Linkage Peaucellier-Lipkin adalah mekanisme 7-batang (termasuk batang penambat ke titik tetap) yang mewujudkan inversi mekanis $OP \cdot OQ = b^2 - a^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya inversi mekanik: $k^2 = b^2 - a^2$ dengan $b > a$ (bila $P$ berputar pada lingkaran berdiameter $OC$ melalui $O$, maka $Q$ menelusuri garis tegak lurus $OC$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika panjang dua batang jangkar $b = 10\text{ cm}$ dan empat batang belah ketupat $a = 6\text{ cm}$, daya inversinya $k^2 = 10^2 - 6^2 = 64\text{ cm}^2$ ($k = 8\text{ cm}$). Saat engsel $P$ digerakkan pada busur berdiameter $8\text{ cm}$ melalui $O$, ujung pena di $Q$ menggores garis lurus eksak sepanjang daerah geraknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip kinematika geometrisnya tanpa analisis gaya dan torsi mekanika.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan dampak nyata teorema Subbab 4.A (lingkaran melalui $O$ $\to$ garis lurus) di dunia rekayasa mesin. (Sumber: Coxeter & Greitzer, 1967).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat panjang batang jangkar $b \le a$, yang membuat belah ketupat terlipat atau $Q$ berada di sisi berlawanan dari $O$ tanpa memenuhi syarat gerak lurus yang diinginkan.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa kelengkapan langkah dan kehati-hatian pada kasus batas</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan daftar periksa validasi agar pembuktian berbasis inversi tidak gugur pada titik singular $O$ atau arah urutan titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kasus pengecualian pada bukti inversi (seperti bayangan jatuh di $\infty$ atau titik asal sama dengan pusat inversi) dan menanganinya dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan kasus batas 1: pastikan tidak ada pembagian oleh jarak $0$ (jika suatu titik berpeluang berimpit dengan $O$, pisahkan kasusnya).</li>
    <li>Pengecekan kasus batas 2: periksa apakah urutan titik $A, B, C$ pada lingkaran tetap menjamin titik tengah berada di antara kedua ujung setelah dipetakan ke garis.</li>
    <li>Pengecekan kembali pengembalian pernyataan dari ruang bayangan ke ruang asal (menggunakan sifat involusi dan konformal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah bukti (proof gap) sering terjadi saat penulis lupa menangani kondisi khusus ketika salah satu titik berimpit dengan pusat $O$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi bukti inversi: (1) definisi $(O, k)$ jelas, (2) pemetaan tiap objek lengkap, (3) sifat invarian/sudut sah, (4) kasus khusus $P = O$ aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pembuktian teorema Miquel atau Ptolemy, jika garis $A'B'$ tidak diperiksa urutannya, pertidaksamaan segitiga bisa terbalik tanda; pengecekan bahwa $D$ dan $B$ terpisah oleh $AC$ memastikan $B'$ selalu berada di segmen $A'C'$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup kajian lanjutan geometri inversi (Bab 15) sebelum beralih ke aplikasi proyeksi peta (Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketelitian pembuktian matematis sesuai standar Bidang 01 Matematika. (Sumber: Polya, How to Solve It).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan hasil di gambar bayangan otomatis berlaku untuk kasus degenerasi ketika dua lingkaran menjadi garis lurus.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Penerapan proyeksi pada peta</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemetaan permukaan bola bumi ke bidang datar, silinder, dan kerucut, proyeksi stereografik sebagai jembatan antara inversi dan proyeksi konformal, distorsi peta, serta latihan menggambar gratikul.</p>
  <details>
  <summary><h3>A. Memproyeksikan permukaan bola ke bidang datar, silinder, dan kerucut</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tiga keluarga proyeksi peta klasik berdasarkan bidang proyeksi bantu yang digunakan: azimutal (bidang datar), silinder, dan kerucut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mekanisme pemetaan titik di bola bumi (lintang $\phi$, bujur $\lambda$) ke permukaan proyeksi datar, silinder, dan kerucut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga permukaan proyeksi utama: bidang datar singgung (azimutal/planar), selimut silinder pembungkus (silindris), dan selimut kerucut pembungkus (konikal).</li>
    <li>Klasifikasi posisi titik/garis singgung: normal (kutub atau ekuator), transversal (meridian), dan miring (oblique).</li>
    <li>Hubungan garis singgung (standard parallel / tangent line) sebagai lokasi di mana skala peta paling akurat ($100\%$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jaringan garis lintang (paralel) dan bujur (meridian) pada peta disebut gratikul (graticule); garis atau titik tempat permukaan proyeksi menyinggung bola memiliki faktor skala $k = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada proyeksi silinder normal (seperti Mercator atau silinder sama luas), ekuator ($\phi = 0^\circ$) menjadi garis singgung berskala benar $x = R\lambda$; pada proyeksi azimutal kutub, kutub ($\phi = 90^\circ$) menjadi titik pusat simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memetakan negara kepulauan memanjang di sekitar ekuator seperti Indonesia ($6^\circ\text{ LU}$–$11^\circ\text{ LS}$), proyeksi silinder normal bersinggungan di ekuator memberikan distorsi sangat kecil ($\sec 11^\circ \approx 1{,}019$, kurang dari $2\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada klasifikasi geometris proyeksi peta tanpa membahas datum geodetik elipsoid WGS84 secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan proyeksi geometri ruang-ke-bidang dengan kartografi modern serta memperluas catatan pembentangan bola dari Buku 15. (Sumber: Snyder, Map Projections—A Working Manual).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira proyeksi peta hanya berarti memotret bola dunia dari satu arah tanpa memperhitungkan silinder dan kerucut pembungkus.</p>
  </details>
  <details>
  <summary><h3>B. Proyeksi stereografik: jembatan langsung antara inversi bola dan peta konformal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kaitan erat antara dua topik utama buku ini (inversi dan proyeksi) melalui proyeksi stereografik dari kutub bola ke bidang ekuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami definisi proyeksi stereografik dan membuktikan sifat konformal serta pengawetan lingkarannya sebagai inversi ruang 3D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi proyeksi stereografik dari Kutub Utara $N$ bola berjari-jari $R$ ke bidang ekuator (atau bidang singgung Kutub Selatan): bayangan $P'$ adalah titik tembus sinar $NP$ pada bidang gambar.</li>
    <li>Sifat inversi 3D: proyeksi stereografik ekuivalen dengan inversi bola terhadap bola berpusat di $N$ berjari-jari $\sqrt{2}R$ (atau $2R$ ke bidang singgung selatan).</li>
    <li>Akibat langsung dari Bab 4 dan Bab 7: proyeksi stereografik bersifat KONFORMAL (mengawetkan sudut arah kompas) dan memetakan lingkaran di bola menjadi lingkaran atau garis lurus di peta!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi stereografik adalah proyeksi sentral dari satu titik kutub bola $N$ ke bidang yang tegak lurus sumbu kutub.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada jarak lintang selatan ke kutub selatan bersudut $\psi = 90^\circ - \phi$ (kolintang dari kutub proyeksi $N$ adalah $\chi$), jarak radial peta ke bidang ekuator adalah $r = R \tan\left(\frac{90^\circ - \phi}{2}\right)$ (atau $2R\tan(\dots)$ ke bidang singgung).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Titik di ekuator ($\phi = 0^\circ$) dipetakan ke lingkaran berjari-jari $r = R \tan 45^\circ = R$ pada bidang ekuator; titik di lintang $60^\circ\text{ LU}$ dipetakan pada $r = R \tan 15^\circ \approx 0{,}268 R$, sedangkan Kutub Utara ($\phi = 90^\circ$) dipetakan ke titik tak hingga $\infty$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan proyeksi stereografik sebagai titik temu konseptual antara Bab 1–7 (Inversi) dan Bab 8–16 (Proyeksi).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kedua belahan buku (*Inversi* dan *Proyeksi*) dalam satu pemetaan klasik yang elegan. (Sumber: Coxeter, 1969; Snyder, Map Projections).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira proyeksi stereografik adalah proyeksi ortogonal dari atas, padahal sinar proyeksinya memancar dari satu titik kutub (proyeksi sentral khusus).</p>
  </details>
  <details>
  <summary><h3>C. Distorsi luas, bentuk, jarak, dan arah pada peta datar</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis empat jenis distorsi peta serta alasan tidak ada satu pun peta datar yang bebas dari seluruh distorsi sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi jenis distorsi (luas, sudut/bentuk, jarak, arah) yang terjadi di luar titik/garis singgung peta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat besaran metrik peta: Luas (area), Bentuk/Sudut lokal (shape/conformal), Jarak (distance/equidistant), dan Arah (direction/azimuthal).</li>
    <li>Konsekuensi Teorema Egregium: permukaan bola tidak dapat dipetakan ke bidang tanpa meregangkan jarak; paling banyak kita hanya bisa memilih mengawetkan luas (ekuivalen) ATAU sudut lokal (konformal), tidak keduanya.</li>
    <li>Contoh efek distorsi Mercator di lintang tinggi ($\text{faktor luas} = \sec^2\phi$): pada $\phi = 60^\circ$ luas tampak $4\times$ lipat, pada $\phi = 75^\circ$ tampak $15\times$ lipat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikatriks Tissot adalah elips kecil pada peta yang memvisualisasikan seberapa besar lingkaran kecil di bola terdistorsi bentuk dan luasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada proyeksi Mercator: faktor skala meridian $h = \sec\phi$ dan paralel $k = \sec\phi$ (sama besar $\implies$ konformal), sehingga faktor luas $= h \cdot k = \sec^2\phi$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada peta Mercator, Pulau Kalimantan di ekuator ($\phi \approx 0^\circ$, luas $\approx 743.000\text{ km}^2$) tampak jauh lebih kecil daripada Greenland di $\phi \approx 72^\circ\text{ LU}$ ($\sec^2 72^\circ \approx 10{,}5$, luas sebenarnya $\approx 2{,}16\text{ juta km}^2$, hanya $2{,}9\times$ Kalimantan).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi matematis faktor skala di berbagai lintang tanpa menurunkan persamaan diferensial Tissot.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan penjelasan kuantitatif mengapa peta dunia sering menipu intuisi luas pembaca. (Sumber: Snyder, Map Projections).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan luas wilayah dua negara di lintang berbeda langsung dari ukuran gambar pada peta Mercator.</p>
  </details>
  <details>
  <summary><h3>D. Memilih jenis proyeksi peta sesuai keperluan wilayah dan fungsi</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan praktis memilih proyeksi yang tepat untuk navigasi laut/udara, pemetaan tematik luas wilayah, maupun peta regional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan proyeksi peta yang paling sesuai untuk kebutuhan spesifik (navigasi, analisis luas hutan/penduduk, atau rute kutub).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keperluan navigasi laut & arah kompas (loxodrome menjadi garis lurus): pilih proyeksi konformal seperti Mercator.</li>
    <li>Keperluan perbandingan luas wilayah (peta kepadatan penduduk, tutupan hutan, distribusi iklim): pilih proyeksi sama-luas (ekuivalen) seperti Mollweide, Albers Equal-Area, atau Cylindrical Equal-Area.</li>
    <li>Keperluan wilayah lintang menengah memanjang timur-barat (seperti Amerika Serikat atau Eropa): pilih proyeksi kerucut (Lambert Conformal Conic atau Albers) dengan dua paralel standar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Paralel standar (standard parallel) adalah garis lintang tempat kerucut proyeksi memotong atau menyinggung bola bumi (skala tepat $1:1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pemilihan: Navigasi $\to$ Konformal; Statistik luas $\to$ Ekuivalen; Wilayah kutub $\to$ Azimutal; Rute terpendek (lingkaran besar) $\to$ Gnomonik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memetakan sebaran luas lahan gambut di seluruh provinsi Indonesia guna pelaporan iklim nasional, analis GIS memilih proyeksi ekuivalen (seperti Cylindrical Equal-Area) daripada Web Mercator agar luas provinsi di lintang berbeda tidak menyimpang.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan kategori proyeksi utama tanpa membahas kode koordinat EPSG perangkat lunak GIS.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep matematika proyeksi dengan literasi pemetaan modern. (Sumber: Snyder, Map Projections).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan proyeksi Web Mercator untuk menghitung atau membandingkan luas daratan antardua garis lintang berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung jarak di peta berskala dan mengoreksi faktor skala lokal</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan jarak sebenarnya dari pengukuran peta serta memahami batas akurasi skala tunggal pada peta cakupan luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi jarak terukur di peta berskala nominal menjadi jarak di permukaan bumi dengan memperhitungkan faktor skala lintang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada peta lokal/kota (cakupan $< 50\text{ km}$): kelengkungan bumi sangat kecil sehingga rumus skala datar $J_{\text{asli}} = J_{\text{peta}} \times \text{Penyebut Skala}$ akurat.</li>
    <li>Pada peta dunia Mercator berskala ekuator $1 : S_0$: di lintang $\phi$, penyebut skala efektif menjadi $\frac{S_0}{\sec\phi} = S_0 \cos\phi$ (1 cm di peta mewakili jarak bumi lebih pendek!).</li>
    <li>Perhitungan selisih jarak dan konversi sentimeter peta ke kilometer lapangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala nominal ($1:S_0$) hanya berlaku tepat pada garis/titik standar; skala lokal di titik lain adalah $k \cdot \frac{1}{S_0}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$d_{\text{bumi}} = \frac{d_{\text{peta}} \cdot S_0}{k(\phi)}$; pada Mercator $k(\phi) = \frac{1}{\cos\phi}$, sehingga $d_{\text{bumi}} = d_{\text{peta}} \cdot S_0 \cos\phi$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah peta Mercator memiliki skala ekuator $1 : 40.000.000$ ($1\text{ cm} = 400\text{ km}$ di ekuator). Di kota pada lintang $60^\circ\text{ LU}$, jarak peta $3\text{ cm}$ ke arah timur tidak mewakili $1.200\text{ km}$, melainkan $3 \times 400 \times \cos 60^\circ = 600\text{ km}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pengukuran jarak pendek sepanjang paralel atau di sekitar titik yang berdekatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep skala Bab 14 dengan faktor distorsi peta Subbab 16.C. (Sumber: Snyder, Map Projections).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batang skala (scale bar) ekuator untuk mengukur jarak di dekat daerah kutub pada peta Mercator.</p>
  </details>
  <details>
  <summary><h3>F. Latihan menggambar jaringan gratikul sederhana proyeksi silinder dan azimutal</h3></summary>
  <p><strong>Catatan:</strong> Membimbing pembaca membuat sketsa jaring lintang-bujur sederhana dengan penggaris dan jangka untuk memvisualisasikan perbedaan proyeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melukis jaringan gratikul (selang $30^\circ$) untuk proyeksi silinder sama-luas dan proyeksi azimutal kutub.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi silinder sama-luas (Lambert): garis bujur tegak berjarak sama ($\frac{2\pi R}{12}$ tiap $30^\circ$), garis lintang mendatar berjarak $R \sin\phi$ dari ekuator (makin rapat mendekati kutub).</li>
    <li>Proyeksi azimutal ekuivalen kutub: garis bujur berupa jari-jari bersudut $30^\circ$, lingkaran lintang berupa lingkaran sepusat berjari-jari $2R \sin\left(\frac{90^\circ - \phi}{2}\right)$.</li>
    <li>Perbandingan visual kerapatan kotak lintang-bujur di sekitar kutub pada kedua gambar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang gratikul $30^\circ$ membagi keliling bumi $360^\circ$ menjadi $12$ kolom bujur dan $6$ pita lintang dari kutub ke kutub.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinggi garis lintang $\phi$ dari ekuator pada proyeksi silinder sama-luas Lambert ($R$ skala peta): $y(\phi) = R \sin\phi$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bola peta berjari-jari $R = 5\text{ cm}$ pada proyeksi silinder sama-luas: lebar peta $2\pi(5) \approx 31{,}4\text{ cm}$ dibagi $12$ kolom selebar $2{,}62\text{ cm}$, tinggi total $2R = 10\text{ cm}$, dengan garis lintang $30^\circ$ berada di $y = 5 \sin 30^\circ = 2{,}5\text{ cm}$ dan $60^\circ$ di $y = 5 \sin 60^\circ \approx 4{,}33\text{ cm}$ dari tengah.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada latihan gambar manual sederhana agar pembaca merasakan langsung cara kerja proyeksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan beralih ke kajian kasus gambar teknik komponen mekanik di Bab 17. (Sumber: Snyder, Map Projections).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar jarak garis lintang selalu sama rata pada proyeksi silinder sama-luas, yang justru menghasilkan proyeksi Plate Carrée (bukan sama-luas).</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Kajian kasus gambar teknik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan studi kasus gambar kerja komponen mekanik nyata, meliputi pembacaan etiket dan potongan, toleransi manufaktur, proyeksi mur dan baut segi enam, serta pemeriksaan rakitan.</p>
  <details>
  <summary><h3>A. Membaca gambar tampak dan simbol etiket pada gambar kerja mekanik</h3></summary>
  <p><strong>Catatan:</strong> Membuka studi kasus gambar teknik dengan membedah elemen-elemen gambar kerja industri (etiket, proyeksi, satuan, garis potong, dan dimensi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi proyeksi yang digunakan (Amerika/Eropa), satuan baku, skala, serta makna jenis-jenis garis pada gambar kerja komponen mekanik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca blok etiket (title block): nama komponen, material (misal baja ST37 / kuningan), satuan baku (mm), skala utama, dan simbol proyeksi ISO.</li>
    <li>Mengenali jenis garis ISO 128: garis tebal utuh (tepi tampak), garis putus-putus (tepi tersembunyi), garis sumbu tipis titik-strip (centerline), garis ukur (dimension line).</li>
    <li>Membaca tanda irisan/potongan (section view A-A) dengan arsiran $45^\circ$ untuk memperlihatkan rongga dalam tanpa menumpuk garis putus-putus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar potongan (section view) adalah tampilan imajiner komponen setelah dibelah oleh bidang potong untuk memperjelas struktur internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan arsiran (hatching): permukaan padat yang terpotong diarsir garis sejajar miring $45^\circ$, sedangkan ruang kosong atau lubang tetap putih bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada gambar kerja sebuah flensa pipa bertuliskan `Skala 1:2 | Satuan: mm | Simbol Proyeksi Amerika`, lingkaran luar terukur diameter gambar $100\text{ mm}$ dengan teks dimensi $\varnothing 200$, dan arsiran $45^\circ$ pada tampak samping A-A langsung menunjukkan profil lubang bertingkat (counterbore) di bagian dalam.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan konvensi standar gambar teknik mekanik dasar (ISO 128).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan teori tampak Bab 12 dan skala Bab 14 ke dalam dokumen kerja industri nyata. (Sumber: ISO 128; SlideShare Proyeksi Orthogonal).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bagian yang diarsir $45^\circ$ pada gambar potongan adalah lubang udara, padahal justru bagian material padat yang terkena pisau potong.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan ukuran sebenarnya dan membaca toleransi geometris dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara membaca angka ukuran pada gambar teknik berskala serta memahami batas toleransi manufaktur (batas atas dan batas bawah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ukuran sebenarnya dari gambar berdimensi serta menentukan rentang ukuran sah komponen dari catatan toleransinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan ukuran nominal (angka dasar) dengan penyimpangan atas dan penyimpangan bawah (toleransi bilateral/unilateral).</li>
    <li>Menghitung batas ukuran maksimum ($D_{\max}$) dan batas ukuran minimum ($D_{\min}$) yang masih lolos kendali mutu.</li>
    <li>Konsep suaian (fit): suaian longgar (clearance fit) antara poros dan lubang agar komponen dapat dirakit mulus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi adalah selisih antara batas ukuran maksimum yang diizinkan dan batas ukuran minimum yang diizinkan ($T = D_{\max} - D_{\min}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dimensi bertulis $d^{+a}_{-b}$: $d_{\max} = d + a$, $d_{\min} = d - b$, dan lebar toleransi $T = a + b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Poros silinder pada gambar kerja tercantum berdiameter $25{,}00^{+0{,}00}_{-0{,}05}\text{ mm}$ dan lubang pasangannya tercantum $25{,}02^{+0{,}05}_{-0{,}00}\text{ mm}$. Maka ukuran poros yang lolos inspeksi adalah $24{,}95$–$25{,}00\text{ mm}$, ukuran lubang $25{,}02$–$25{,}07\text{ mm}$, sehingga kelonggaran (clearance) minimumnya $25{,}02 - 25{,}00 = 0{,}02\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada toleransi linear sederhana ($\pm$) tanpa masuk ke sistem kode huruf ISO H7/g6 secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa gambar teknik membutuhkan presisi angka dan batas kesalahan manufaktur. (Sumber: ISO 286; ISO 128).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira angka dimensi pada gambar berskala $1:2$ harus dikali $2$ lagi oleh pembaca (padahal angka dimensi sudah selalu ukuran asli).</p>
  </details>
  <details>
  <summary><h3>C. Kajian komponen 1: mur segi enam (hex nut) dalam tiga tampak</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis geometri mur segi enam beraturan pada gambar teknik, khususnya proyeksi lebar antarsisi sejajar vs lebar antarsudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar dan menghitung dimensi tampak depan, tampak atas, dan tampak samping sebuah mur segi enam standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter mur standar M12: diameter lubang ulir nominal $d = 12\text{ mm}$, tinggi mur $m \approx 0{,}8 d = 10\text{ mm}$, dan lebar kunci pas antarsisi sejajar (across flats) $s = 19\text{ mm}$.</li>
    <li>Hubungan geometri segi enam beraturan: lebar antarsudut (across corners) $e = \frac{2}{\sqrt{3}} s \approx 1{,}155\, s$.</li>
    <li>Perbedaan jumlah bidang tampak: pada orientasi menghadap sudut, tampak depan menampilkan 3 bidang sisi (lebar total $e$), sedangkan tampak samping menampilkan 2 bidang sisi (lebar total $s$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol ulir metrik $\text{M}d$ menyatakan ulir ISO berdiameter luar nominal $d\text{ mm}$; pada tampak atas, lingkaran ulir dalam digambar lingkaran penuh dan lingkaran luar ulir sebagai $\frac{3}{4}$ lingkaran tipis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$e = \frac{2s}{\sqrt{3}} \approx 1{,}1547\, s$; lebar bidang tengah tampak 3-sisi $= \frac{e}{2}$ dan masing-masing bidang miring samping tampak selebar $\frac{e}{4}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mur M12 memiliki $s = 19\text{ mm}$, sehingga lebar antarsudutnya $e = \frac{2 \times 19}{\sqrt{3}} \approx 21{,}94\text{ mm}$. Pada tampak depan (3 sisi terlihat), lebar totalnya $21{,}94\text{ mm}$ dengan garis vertikal pemisah di $\pm 5{,}48\text{ mm}$ dari sumbu; pada tampak samping (2 sisi terlihat), lebarnya tepat $19\text{ mm}$ dengan garis pemisah di tengah.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan representasi ulir konvensional (garis tipis $3/4$ lingkaran) sesuai standar ISO 6410, bukan menggambar heliks ulir nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan proyeksi ortogonal segi enam beraturan dari Bab 12 ke komponen mekanik paling umum. (Sumber: ISO 4032; ISO 6410).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar lebar mur tampak depan dan tampak samping sama-sama selebar kunci $s = 19\text{ mm}$, padahal salah satu arah menampilkan sudut diagonal selebar $21{,}94\text{ mm}$.</p>
  </details>
  <details>
  <summary><h3>D. Kajian komponen 2: baut kepala segi enam (hex bolt) dan batang berulir</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis proyeksi baut kepala segi enam beserta panjang batang tak berulir, panjang ulir, dan talang (chamfer) ujung baut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar dan memverifikasi kelengkapan fitur tampak depan, atas, dan samping baut kepala segi enam standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur baut M12 $\times$ 60: kepala segi enam ($s = 19\text{ mm}$, tinggi kepala $k \approx 0{,}7 d = 7{,}5\text{ mm}$), batang polos, batang berulir sepanjang $b$ (misal $30\text{ mm}$), dan talang ujung $45^\circ$.</li>
    <li>Representasi ulir luar pada tampak depan: garis luar ulir digambar garis tebal (diameter mayor $12\text{ mm}$), sedangkan akar ulir digambar garis tipis sejajar berjarak $\approx 0{,}85 d = 10{,}2\text{ mm}$ hingga batas akhir ulir.</li>
    <li>Lengkung talang (chamfer curves) pada kepala baut segi enam yang muncul sebagai busur hiperbola/lingkaran pada bidang muka kepala baut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter mayor ($d$) adalah diameter puncak ulir luar; diameter minor ($d_1 \approx 0{,}85 d$) adalah diameter dasar lembah ulir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang total nominal baut $L$ diukur dari bawah kepala baut hingga ujung batang (TIDAK termasuk tinggi kepala $k$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baut M12 $\times$ 60 bertinggi kepala $7{,}5\text{ mm}$ dan panjang ulir $30\text{ mm}$ memiliki panjang total dari ujung kepala ke ujung ulir $67{,}5\text{ mm}$, panjang batang polos $60 - 30 = 30\text{ mm}$, dan tampak depan menampilkan garis tebal selebar $12\text{ mm}$ serta garis tipis dalam selebar $10{,}2\text{ mm}$ di bagian berulir.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada baut kepala segi enam metrik standar tanpa membahas profil ulir trapesium atau persegi.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan kajian mur pada Subbab 17.C dan pemeriksaan rakitan pada Subbab 17.E. (Sumber: ISO 4014; ISO 6410).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur panjang baut $L$ termasuk tinggi kepala bautnya, atau menggambar garis akar ulir lebih lebar dari diameter batang polos.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kecocokan rakitan dan toleransi pasangan mur-baut</h3></summary>
  <p><strong>Catatan:</strong> Menguji kesesuaian geometris saat mur dan baut dirakit dalam gambar susunan (assembly drawing) serta mengecek ruang gerak kunci pas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kesesuaian ukuran nominal ulir, batas toleransi, panjang ulir tersisa, dan ruang putar kunci pas pada rakitan mur-baut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat rakitan ulir: diameter nominal dan kisar ulir (pitch) baut dan mur harus identik (misal sama-sama M12 $\times$ 1,75).</li>
    <li>Syarat panjang jepit (grip length): panjang batang tak berulir harus lebih pendek daripada tebal pelat yang dijepit agar mur masih memiliki sisa ulir penuh saat dikencangkan.</li>
    <li>Pengecekan ruang bebas kunci pas: jarak minimum pusat baut ke dinding penghalang harus melebihi setengah lebar antarsudut $e/2$ ditambah tebal kepala kunci.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar susunan (assembly drawing) menampilkan beberapa komponen yang sudah terpasang bersama; dalam gambar susunan, komponen pengikat pejal (seperti batang baut) biasanya tidak dipotong/diarsir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang ulir minimum yang menembus mur untuk keamanan mekanis umumnya minimal $2$–$3$ ulir penuh ($\approx 3$–$5\text{ mm}$ di luar mur).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua pelat baja masing-masing setebal $18\text{ mm}$ (total $36\text{ mm}$) ditambah ring setebal $2{,}5\text{ mm}$ (total tebal jepit $38{,}5\text{ mm}$) akan diikat dengan baut M12 $\times$ 60 (panjang polos $30\text{ mm} < 38{,}5\text{ mm}$, aman!) dan mur setinggi $10\text{ mm}$. Total pemakaian panjang baut $38{,}5 + 10 = 48{,}5\text{ mm}$, menyisakan $60 - 48{,}5 = 11{,}5\text{ mm}$ ulir bebas di ujung (lolos uji!).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan aturan geometris sederhana tanpa menghitung kekuatan tarik baut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan gambar komponen tunggal Subbab 17.C–D ke analisis sistem rakitan nyata. (Sumber: ISO 4014; ISO 4032).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih baut yang panjang batang polosnya ($40\text{ mm}$) lebih panjang daripada tebal pelat ($36\text{ mm}$), sehingga mur mentok sebelum pelat terjepit rapat.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa kelengkapan gambar kerja akhir sebelum produksi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum protokol inspeksi gambar teknik komponen mekanik agar siap diserahkan ke bengkel pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan audit akhir gambar kerja mekanik mencakup tampak proyeksi, ukuran, toleransi, ulir, dan etiket.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi proyeksi: pastikan ketiga tampak mengikuti satu standar (Amerika atau Eropa) dan sesuai simbol di etiket.</li>
    <li>Verifikasi ukuran & toleransi: tidak ada dimensi ganda (over-dimensioning) yang saling bertentangan dan semua fitur kritis memiliki toleransi.</li>
    <li>Verifikasi kelengkapan garis sumbu, simbol kekasaran permukaan dasar, dan catatan material.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Over-dimensioning terjadi bila suatu panjang total maupun seluruh bagian potongannya dicantumkan dengan toleransi terpisah yang bisa saling bertabrakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa gambar kerja: (1) etiket & skala lengkap, (2) tiga tampak selaras, (3) ulir & lubang ber-centerline, (4) semua ukuran asli lengkap tanpa duplikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit gambar baut M12 $\times$ 60 menemukan bahwa ukuran panjang total $60\text{ mm}$ dan panjang ulir $30\text{ mm}$ sudah tercantum, tetapi pencantuman panjang polos $30\text{ mm}$ secara penuh tanpa kurung referensi memicu over-dimensioning; panjang polos diubah menjadi dimensi referensi `(30)` atau dihapus.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup kajian kasus gambar teknik Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan standar mutu akhir yang akan ditiru pada proyek mini Bab 18. (Sumber: ISO 128).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan dimensi berulang pada beberapa tampak sekaligus sehingga saat ada revisi ukuran, satu tampak berubah dan tampak lain tertinggal.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Proyek mini tampak tiga arah</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu proyek mandiri dari pemilihan benda berfitur di sekitar, pengukuran berbasis datum, penggambaran tiga tampak ortogonal berskala dan tampilan isometri, hingga audit silang dan pelaporan.</p>
  <details>
  <summary><h3>A. Memilih benda nyata di sekitar yang memiliki lekukan dan lubang</h3></summary>
  <p><strong>Catatan:</strong> Memulai proyek mini penutup buku dengan memilih satu objek nyata sehari-hari yang cukup menantang untuk digambar dalam tiga tampak dan isometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih benda konkret berfitur bertingkat, coakan, atau lubang serta menetapkan orientasi tampak depan utamanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria pemilihan objek: memiliki minimal 3 fitur berbeda (misal undakan, lubang tembus/silinder, dan bidang miring atau coakan), berukuran sedang ($5$–$25\text{ cm}$) agar mudah diukur langsung.</li>
    <li>Contoh objek ideal: dudukan ponsel kayu, penjepit kertas besar, blok penyangga kamera, atau steker listrik sederhana.</li>
    <li>Penentuan tampak depan utama sesuai kaidah Subbab 12.A dan pemilihan standar proyeksi (Amerika atau Eropa).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Objek uji proyek mini harus memiliki bentuk tetap (kaku) agar hasil pengukuran konsisten sepanjang pengerjaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria kelayakan objek: $N_{\text{fitur}} \ge 3$ (minimal 1 undakan/coakan + 1 lubang atau bidang miring).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dipilih sebuah dudukan ponsel dari kayu berdimensi luar $10\text{ cm} \times 8\text{ cm} \times 6\text{ cm}$ yang memiliki alur miring tempat ponsel, lubang kabel pengisi daya berdiameter $1{,}6\text{ cm}$ di bagian belakang, dan coakan dasar di bagian depan; sisi samping yang memperlihatkan profil alur miring dipilih sebagai tampak depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari benda dengan permukaan organik melengkung bebas (seperti botol parfum ergonomis atau mouse komputer) yang sulit digambar manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip pemilihan tampak Bab 12.A ke proyek nyata mandiri. (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih benda terlalu sederhana seperti penghapus balok polos tanpa lubang atau lekukan sehingga proyek tidak menguji garis tersembunyi.</p>
  </details>
  <details>
  <summary><h3>B. Mengukur seluruh dimensi objek secara presisi dan membuat sketsa kasar</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan data ukuran lengkap objek nyata menggunakan penggaris milimeter atau jangka sorong serta mencatatnya pada sketsa tangan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur panjang, lebar, tinggi, kedalaman coakan, posisi pusat lubang, dan sudut kemiringan objek, lalu memindahkannya ke sketsa berdimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan penggaris baja/milimeter atau jangka sorong untuk mengukur dimensi luar total ($P, L, T$) dan tiap fitur.</li>
    <li>Menentukan koordinat pusat lubang dari dua tepi referensi (datum edges), bukan mengira-ngira posisi tengahnya.</li>
    <li>Mencatat seluruh angka hasil ukur dalam milimeter pada sketsa kasar (freehand sketch) sebelum menentukan skala gambar di kertas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tepi referensi (datum) adalah dua tepi lurus yang saling tegak lurus pada benda yang dijadikan titik nol ($0\text{ mm}$) pengukuran fitur lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap lubang berdiameter $D$ wajib dicatat oleh tiga angka: diameter $D$, jarak pusat dari tepi $x$, dan jarak pusat dari tepi $y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sketsa kasar dudukan ponsel mencatat panjang $100\text{ mm}$, lebar $80\text{ mm}$, tinggi $60\text{ mm}$, alur miring berawal $25\text{ mm}$ dari tepi depan dengan kedalaman vertikal $20\text{ mm}$ dan lebar $15\text{ mm}$, serta lubang kabel $\varnothing 16\text{ mm}$ berpusat di $x = 40\text{ mm}$ dari tepi kiri dan $z = 22\text{ mm}$ dari dasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi ketelitian pengukuran pada $0{,}5\text{ mm}$–$1\text{ mm}$ untuk alat ukur sekolah standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin pengukuran dan pencatatan dimensi Bab 14 dan Bab 17. (Sumber: ISO 128).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur posisi fitur dari tepi fitur tetangga secara berantai tanpa datum sehingga galat pengukuran menumpuk.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan skala, tata letak kertas A4, dan menggambar tiga tampak ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sketsa kasar menjadi gambar proyeksi tiga tampak yang presisi, berskala seragam, dan selaras garis proyektor pada kertas A4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tata letak ruang kertas A4 dan menggambar tampak depan, atas, serta samping lengkap dengan garis miter $45^\circ$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung skala agar ketiga tampak dan margin etiket ($15\text{ mm}$) muat nyaman di kertas A4 ($297 \times 210\text{ mm}$).</li>
    <li>Menggambar garis sumbu lipat, tampak depan terlebih dahulu, lalu menarik proyektor ke tampak atas dan garis miter $45^\circ$ ke tampak samping.</li>
    <li>Menebalkan garis tepi tampak, menggambar garis putus-putus untuk fitur tersembunyi, menambahkan garis sumbu lubang, serta menuliskan angka dimensi asli.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tata letak seimbang menempatkan jarak antar-tampak ($20$–$30\text{ mm}$) yang seragam antara depan-atas dan depan-samping.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan muat kertas A4 mendatar (area gambar efektif $260 \times 170\text{ mm}$): pastikan $s(P + L) + g \le 260$ dan $s(T + L) + g \le 170$ dengan $g = 25\text{ mm}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dudukan ponsel $100 \times 80 \times 60\text{ mm}$ pada kertas A4 mendatar dengan skala $1:1$ ($s=1$): lebar perlu $100 + 80 + 25 = 205\text{ mm} \le 260\text{ mm}$ dan tinggi perlu $60 + 80 + 25 = 165\text{ mm} \le 170\text{ mm}$. Karena sangat mepet, dipilih skala $1:1$ dengan jarak antartampak $20\text{ mm}$ (atau $1:2$ jika ingin ruang etiket dan isometri di lembar yang sama).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan alat gambar manual (penggaris, segitiga siku, jangka) pada kertas A4.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan seluruh prosedur Bab 12 dan Bab 14 dalam satu lembar gambar teknik terpadu. (Sumber: ISO 128; ISO 5455).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar tanpa menghitung tata letak di awal sehingga tampak samping menabrak blok etiket di sudut kanan bawah.</p>
  </details>
  <details>
  <summary><h3>D. Melengkapi gambar proyek dengan tampilan 3D isometri</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan satu gambar isometri 3D sebagai pendamping tiga tampak ortogonal agar pembaca non-teknis langsung memahami wujud utuh objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar tampilan isometri objek proyek mini dari ukuran yang telah dicatat pada Subbab 18.B.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih sudut pandang isometri yang memperlihatkan alur miring maupun lubang (atau sisi terpenting objek).</li>
    <li>Menerapkan metode kotak pembungkus $30^\circ$-$30^\circ$-$90^\circ$ dari Bab 13.B, memahat fitur alur miring dengan koordinat ujung (non-isometris), dan melukis lubang lingkaran memakai elips 4-pusat.</li>
    <li>Menempatkan gambar isometri di kuadran kanan atas lembar gambar atau pada lembar pendamping berlabel `Tampilan Isometri`.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tampilan isometri pada gambar proyek berfungsi sebagai alat bantu visualisasi cepat, bukan pengganti ukuran kerja pada tampak ortogonal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skala yang sama atau dicatat eksplisit di bawah gambar isometri (misal `Isometri Skala 1:2`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kotak isometri $100 \times 80 \times 60\text{ mm}$ (skala $1:2$ menjadi $50 \times 40 \times 30\text{ mm}$ di kertas), alur miring diplot dari koordinat $(25, 0, 60)$ dan $(10, 0, 40)$ pada kedua sisi lalu dihubungkan garis miring sejajar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan dimensi di gambar isometri agar gambar tidak penuh sesak.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan keterampilan gambar 3D Bab 13 dengan tiga tampak Bab 12 dalam satu portofolio utuh. (Sumber: ISO 5456-3).</p>
  <h4>Kesalahan umum</h4>
  <p>Memutar arah sumbu isometri secara tidak konsisten terhadap tampak depan sehingga orientasi gambar 3D dan 2D terasa berlawanan.</p>
  </details>
  <details>
  <summary><h3>E. Audit silang kesesuaian antara benda nyata, tiga tampak, dan isometri</h3></summary>
  <p><strong>Catatan:</strong> Melakukan verifikasi menyeluruh dengan membandingkan kembali benda fisik di tangan terhadap ketiga tampak ortogonal dan gambar isometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kesesuaian ukuran, jumlah garis, garis tersembunyi, dan kelurusan proyektor di seluruh lembar gambar proyek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji proyektor: tempelkan penggaris di setiap sudut tampak depan dan pastikan lurus tepat ke fitur pasangannya di tampak atas dan samping.</li>
    <li>Uji fitur tersembunyi: periksa benda fisik dari arah depan, atas, dan samping—setiap tepi yang tak terlihat dari arah itu harus muncul sebagai garis putus-putus.</li>
    <li>Uji rekonstruksi rekan: minta orang lain menebak bentuk benda hanya dari tiga tampak tanpa melihat bendanya atau gambar isometri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji buta (blind reconstruction check) adalah tes terkuat untuk membuktikan gambar tiga tampak sudah tidak ambigu dan lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa akhir proyek: 0 garis proyektor meleset, 0 garis tersembunyi tertinggal, skala & simbol proyeksi sesuai etiket.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji tampak samping dudukan ponsel, rekan penguji menyadari garis bawah alur miring yang tertutup dinding depan belum digambar putus-putus; penambahan garis putus-putus pada ketinggian $40\text{ mm}$ memperbaiki gambar sepenuhnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penjaminan mutu gambar akhir sebelum penyusunan laporan proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan protokol inspeksi Bab 12.F dan Bab 17.F pada karya sendiri. (Sumber: ISO 128).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan garis tersembunyi karena menganggap pembaca sudah bisa melihatnya dari gambar isometri.</p>
  </details>
  <details>
  <summary><h3>F. Menyusun laporan ringkas dan refleksi proyek tampak tiga arah</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan panduan menyusun dokumentasi proyek mini yang merangkum proses pengukuran, pemilihan skala, gambar kerja, dan refleksi konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun laporan akhir proyek mini 1–2 halaman yang memadukan foto/sketsa objek, tabel pengukuran, gambar tiga tampak & isometri, serta catatan evaluasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan: (1) deskripsi objek dan alasan pemilihan tampak depan, (2) tabel data ukuran datum, (3) perhitungan tata letak & skala, (4) lembar gambar 3 tampak + isometri beretiket lengkap, (5) hasil uji rekonstruksi dan perbaikan.</li>
    <li>Menghubungkan kembali praktik menggambar dengan konsep teoritis buku: bagaimana proyeksi sejajar mengawetkan kesejajaran di isometri dan rasio ukuran di tampak ortogonal.</li>
    <li>Refleksi penutup rumpun: merangkum peran Inversi (transformasi konformal pelurus lingkaran) dan Proyeksi (pemetaan ruang 3D ke 2D) sebagai dua sisi pelengkap geometri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Portofolio proyek mini adalah bukti penguasaan utuh atas konsep teoretis dan keterampilan teknis buku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria ketuntasan proyek: data ukur lengkap, skala ISO konsisten, 3 tampak + isometri bebas cacat proyektor, dan laporan reflektif terstruktur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan akhir dudukan ponsel $100 \times 80 \times 60\text{ mm}$ melampirkan tabel 8 ukuran datum, perhitungan ruang A4 ($1:2$), lembar gambar Proyeksi Amerika beretiket lengkap dengan tampak depan-atas-samping dan isometri, serta catatan revisi garis putus-putus alur miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup keseluruhan perjalanan pembelajaran Buku 21 dari Bab 1 hingga Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri Buku 21 (*Inversi dan Proyeksi*) sekaligus menutup rangkaian rumpun 05 (*Transformasi, Inversi & Proyeksi*) menuju rumpun 06 (*Geometri Modern*). (Sumber: Kemendikdasmen, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumpulkan lembar gambar tanpa blok etiket, tanpa simbol standar proyeksi, dan tanpa catatan skala yang jelas.</p>
  </details>
</details>
