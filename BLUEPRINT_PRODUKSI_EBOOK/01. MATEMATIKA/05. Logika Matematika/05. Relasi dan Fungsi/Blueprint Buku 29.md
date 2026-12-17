<h1>Fungsi: Injektif, Surjektif, dan Bijektif</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas pengertian fungsi sebagai pemetaan khusus, notasi fungsi, domain/kodomain/range, representasi fungsi, sifat <strong>injektif</strong> (satu-ke-satu), <strong>surjektif</strong> (pada), dan <strong>bijektif</strong> beserta pembuktiannya, uji garis horizontal/vertikal, fungsi pada himpunan berhingga dan penghitungan banyak fungsi, fungsi khusus (identitas, konstan, lantai, atap), audit kesalahan umum, serta kajian kasus konversi satuan. Komposisi dan invers fungsi menjadi milik <em>Buku 30</em>; operasi aljabar fungsi menjadi milik cabang <em>Aljabar Buku 06</em>; transformasi grafik fungsi menjadi milik cabang <em>Calculus Buku 02</em>.</p>

<p><strong>Konvensi Notasi:</strong> Fungsi ditulis $f : A \to B$ dengan $A$ domain dan $B$ kodomain; bayangan $x \in A$ ditulis $f(x)$; daerah hasil (range) ditulis $f(A) \subseteq B$; kardinalitas himpunan berhingga ditulis $|A|$.</p>

<p><strong>Daftar Sumber Utama:</strong></p>
<ul>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.), Ch. 2.3. McGraw-Hill. (<a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">PDF</a>)</li>
  <li>Hammack, R. (2018). <em>Book of Proof</em> (3rd ed.), Ch. 12: Functions. Virginia Commonwealth University. (<a href="https://richardhammack.github.io/BookOfProof/Main.pdf">PDF</a>)</li>
  <li>University of Hawaiʻi, ICS 141. <em>Section 2.3: Functions</em>. (<a href="http://courses.ics.hawaii.edu/ReviewICS141/morea/functions/Functions-QA.pdf">PDF</a>)</li>
  <li>Open Logic Project. <em>Sets, Logic, Computation</em>. (<a href="https://slc.openlogicproject.org/slc-print.pdf">PDF</a>)</li>
</ul>

<details>
<summary><h2>Bab 1: Pengertian fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini mendefinisikan fungsi sebagai aturan pemasangan yang memasangkan setiap elemen domain ke tepat satu elemen kodomain, beserta contoh relasi yang bukan fungsi.</p>
  <details>
  <summary><h3>A. Aturan pemasangan dari himpunan $A$ ke $B$</h3></summary>
  <p><strong>Catatan:</strong> Memahami fungsi sebagai pemetaan terarah dari masukan (domain) ke keluaran (kodomain).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua syarat wajib sebuah pemetaan agar disebut fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat total: setiap $a \in A$ harus memiliki pasangan di $B$.</li>
    <li>Syarat tunggal: tidak ada $a \in A$ yang memiliki lebih dari satu pasangan di $B$.</li>
    <li>Membolehkan dua masukan berbeda menuju keluaran yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $f : A \to B$ adalah penetapan tepat satu elemen $f(a) \in B$ bagi setiap elemen $a \in A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa seluruh anggota domain $A$: hitung banyak panah keluar dari tiap titik — wajib tepat $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A = \{1, 2, 3\}, B = \{x, y\}$, pemasangan $1 \mapsto x, 2 \mapsto x, 3 \mapsto y$ adalah fungsi (tiap masukan punya tepat 1 panah keluar). Latihan: Apakah aturan 'setiap mahasiswa dipasangkan ke nomor induk mahasiswanya' merupakan fungsi?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan relasi umum berada di Bab 12 dan buku relasi sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi seluruh Buku 29. (Sumber: Rosen 2019, Ch. 2.3; Hammack 2018, Ch. 12.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua masukan berbeda tidak boleh menghasilkan keluaran yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Syarat 'satu masukan, tepat satu keluaran'</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan syarat fungsi secara simbolik memakai kuantor logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi ketunggalan keluaran $a_1 = a_2 \implies f(a_1) = f(a_2)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ketunggalan: $\forall a_1, a_2 \in A\,(a_1 = a_2 \to f(a_1) = f(a_2))$.</li>
    <li>Bentuk setara (terdefinisi baik / <em>well-defined</em>).</li>
    <li>Perbedaan dengan sifat injektif ($f(a_1) = f(a_2) \to a_1 = a_2$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu aturan dikatakan terdefinisi baik (<em>well-defined</em>) bila keluaran tidak bergantung pada cara penulisan elemen masukan yang bernilai sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua representasi berbeda dari masukan yang sama (misal $\frac{1}{2}$ dan $\frac{2}{4}$): keduanya wajib menghasilkan keluaran identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan $g(p/q) = p + q$ pada $\mathbb{Q}$ tidak terdefinisi baik karena $\frac{1}{2} = \frac{2}{4}$ tetapi $g(1/2) = 3 \neq 6 = g(2/4)$ (bukan fungsi!). Latihan: Apakah $h(p/q) = \frac{p^2}{q^2}$ terdefinisi baik pada $\mathbb{Q}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang hasil bagi abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 10 (kuantor) dengan definisi fungsi. (Sumber: Hammack 2018, Ch. 12.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar syarat fungsi ($a_1=a_2 \to f(a_1)=f(a_2)$) dengan syarat injektif ($f(a_1)=f(a_2) \to a_1=a_2$).</p>
  </details>
  <details>
  <summary><h3>C. Contoh dua relasi yang bukan fungsi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali dua jenis kegagalan: masukan tanpa pasangan dan masukan bercabang dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak pemetaan yang bukan fungsi dan menyebutkan tepat alasan gagalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gagal 1 (tak terdefinisi): ada $a_0 \in A$ tanpa panah keluar (misal $f(x) = \frac{1}{x}$ di $A = \mathbb{R}$).</li>
    <li>Gagal 2 (bercabang dua): ada $a_0 \in A$ dengan dua keluaran berbeda (misal $x \mapsto \pm\sqrt{x}$).</li>
    <li>Menulis satu contoh penyangkal yang tegas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi $R \subseteq A \times B$ gagal menjadi fungsi bila $\exists a \in A$ tanpa pasangan di $B$, atau $\exists a \in A\,\exists b_1 \neq b_2 \in B$ dengan $(a, b_1), (a, b_2) \in R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik masalah $a_0 \in A$ (pembagi nol, akar negatif di $\mathbb{R}$, atau nilai ganda $\pm$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $R = \{(1, a), (2, b)\}$ dari $A = \{1, 2, 3\}$ ke $B = \{a, b\}$ bukan fungsi karena $3 \in A$ tak punya keluaran. $S = \{(1, a), (1, b), (2, b)\}$ bukan fungsi karena $1$ punya dua keluaran. Latihan: Mengapa relasi '$x^2 + y^2 = 25$' pada $\mathbb{R}$ bukan fungsi $y = f(x)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi parsial secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan uji garis vertikal di Bab 8 dan Bab 12. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut relasi bercabang dua masih fungsi karena 'semua elemen $A$ sudah punya pasangan'.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil: kapan satu anggota kodomain boleh kosong atau ganda</h3></summary>
  <p><strong>Catatan:</strong> Membedakan syarat wajib fungsi (di sisi domain) dari sifat opsional (di sisi kodomain).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa kodomain boleh memiliki anggota tanpa prapeta atau dengan banyak prapeta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Anggota $b \in B$ tanpa panah masuk tetap sah sebagai fungsi (hanya tidak surjektif).</li>
    <li>Anggota $b \in B$ dengan dua panah masuk tetap sah sebagai fungsi (hanya tidak injektif).</li>
    <li>Hanya domain $A$ yang ketat harus tepat 1 panah keluar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi fungsi membatasi sisi domain $A$; pembatasan pada sisi kodomain $B$ melahirkan klasifikasi injektif, surjektif, dan bijektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengecek apakah $f$ sebuah fungsi, tutup mata terhadap elemen $B$ yang kosong atau dobel; fokuskan seluruh perhatian pada elemen $A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f : \{1, 2\} \to \{a, b, c\}$ dengan $f(1) = a, f(2) = a$ tetap merupakan fungsi yang sah meski $b, c$ kosong dan $a$ menerima 2 panah. Latihan: Beri alasan mengapa fungsi konstan $f(x) = 5$ dari $\mathbb{R}$ ke $\mathbb{R}$ adalah fungsi sah!</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat injektif dan surjektif diuraikan di Bab 5 dan Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembeda visual untuk Bab 5–7. (Sumber: UH ICS 141, Section 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak sebuah fungsi sah hanya karena ada anggota kodomain yang tidak terkena panah.</p>
  </details>
  <details>
  <summary><h3>E. Uji kesamaan dua fungsi ($f = g$)</h3></summary>
  <p><strong>Catatan:</strong> Dua fungsi sama jika dan hanya jika domain, kodomain, dan seluruh nilai keluarannya identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah dua fungsi bernilai sama atau berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: domain sama ($A_f = A_g$).</li>
    <li>Syarat 2: kodomain sama ($B_f = B_g$).</li>
    <li>Syarat 3: $\forall x \in A\,(f(x) = g(x))$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua fungsi $f : A \to B$ dan $g : C \to D$ dinyatakan sama ($f = g$) jika dan hanya jika $A = C$, $B = D$, dan $\forall x \in A\,(f(x) = g(x))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga syarat secara berurutan: domain $\to$ kodomain $\to$ aturan keluaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f : \mathbb{R} \to \mathbb{R}, f(x) = x^2$ dan $g : \mathbb{R} \to [0, \infty), g(x) = x^2$ memiliki rumus identik tetapi <em>berbeda</em> sebagai fungsi karena kodomainnya berbeda ($f$ tak surjektif, $g$ surjektif!). Latihan: Apakah $f(x) = \frac{x^2-1}{x-1}$ ($x \in \mathbb{R}\setminus\{1\}$) sama dengan $g(x) = x + 1$ ($x \in \mathbb{R}$)?</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan peran kodomain dalam definisi modern.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung berpengaruh pada Bab 6 (*Fungsi surjektif*). (Sumber: Hammack 2018, Ch. 12.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua fungsi otomatis sama asal rumus aljabarnya sama, tanpa mengecek domain dan kodomain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Notasi fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membiasakan notasi standar fungsi $f : A \to B$, $x \mapsto f(x)$, istilah bayangan (<em>image</em>) dan prapeta (<em>preimage</em>), serta penulisan fungsi sepotong-sepotong.</p>
  <details>
  <summary><h3>A. Membaca notasi $f : A \to B$ dan $x \mapsto f(x)$</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua jenis panah: panah himpunan ($\to$) dan panah elemen ($\mapsto$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis spesifikasi lengkap sebuah fungsi memakai dua notasi panah baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$f : A \to B$ menyatakan nama, domain, dan kodomain.</li>
    <li>$x \mapsto f(x)$ menyatakan aturan pemasangan per elemen.</li>
    <li>Membedakan nama fungsi ($f$) dari nilai keluaran di titik $x$ ($f(x)$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $f : A \to B$ berarti $f$ adalah fungsi dari himpunan $A$ ke $B$; $f(x) = y$ berarti elemen $x \in A$ dipetakan ke $y \in B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sertakan ketiga komponen saat mendefinisikan fungsi dalam bukti sifat: nama, domain $\to$ kodomain, dan aturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f : \mathbb{Z} \to \mathbb{Z}$ dengan $x \mapsto 2x + 1$ memetakan $3 \mapsto 7$ dan $-1 \mapsto -1$. Latihan: Tulis spesifikasi lengkap fungsi pengkuadratan dari $\mathbb{R}$ ke $[0, \infty)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas notasi lambda calculus.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.A. (Sumber: Rosen 2019, Ch. 2.3; Hammack 2018, Ch. 12.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan '$f$' (objek fungsi) dengan '$f(x)$' (nilai elemen di $B$).</p>
  </details>
  <details>
  <summary><h3>B. Istilah bayangan (<em>image</em>) dan prapeta (<em>preimage</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali arah penamaan: jika $f(a) = b$, maka $b$ adalah bayangan dari $a$ dan $a$ adalah prapeta dari $b$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan bayangan maupun seluruh prapeta sebuah nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bayangan elemen $a$ bersifat tunggal ($f(a)$).</li>
    <li>Prapeta elemen $b$ bisa nol, satu, atau banyak.</li>
    <li>Notasi himpunan bayangan $f(S) = \{f(s) \mid s \in S\}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $f : A \to B$ dan $b \in B$, himpunan prapeta dari $b$ adalah $\{a \in A \mid f(a) = b\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencari bayangan: substitusikan $a$ ke rumus. Untuk mencari prapeta: selesaikan persamaan $f(x) = b$ untuk $x \in A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f : \mathbb{R} \to \mathbb{R}, f(x) = x^2$: bayangan dari $-3$ adalah $f(-3) = 9$. Prapeta dari $9$ adalah $\{-3, 3\}$, sedangkan prapeta dari $-4$ adalah $\emptyset$. Latihan: Tentukan bayangan dari $2$ dan seluruh prapeta dari $1$ untuk $g : \mathbb{Z} \to \mathbb{Z}, g(n) = n^2 - 3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Himpunan prapeta $f^{-1}(T)$ berbeda dari fungsi invers $f^{-1}$ (dibahas di Buku 30).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung ke definisi injektif (prapeta paling banyak 1) dan surjektif (prapeta minimal 1). (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'prapeta dari $9$ adalah $3$' dan melupakan $-3$.</p>
  </details>
  <details>
  <summary><h3>C. Penulisan fungsi sepotong-sepotong (<em>piecewise</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan cabang-cabang aturan saling lepas dan mencakup seluruh domain $A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dan memeriksa keabsahan fungsi bercabang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat lengkap: gabungan seluruh interval cabang sama dengan $A$.</li>
    <li>Syarat tak bertabrakan: dua cabang berbeda tidak memberi keluaran berbeda di titik batas.</li>
    <li>Contoh nilai mutlak $|x|$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi <em>piecewise</em> didefinisikan melalui beberapa rumus berbeda pada subhimpunan domain yang mempartisi $A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa titik sambung (batas cabang) terlebih dahulu: pastikan masuk ke tepat satu cabang atau kedua cabang memberi nilai sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $h(x) = 2x$ bila $x \ge 0$, dan $h(x) = -x$ bila $x < 0$ pada $\mathbb{R}$. Saat $x = -3$, masuk cabang bawah: $h(-3) = 3$. Saat $x = 0$, masuk cabang atas: $h(0) = 0$. Latihan: Evaluasi $h(-5), h(0), h(4)$ dan cek apakah $h$ injektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kekontinuan kalkulus pada titik sambung.</p>
  <h4>Keterkaitan</h4>
  <p>Sering dipakai pada contoh penyangkal Bab 5–7. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis dua cabang yang keduanya memuat tanda $\le 0$ dan $\ge 0$ dengan rumus berbeda di $x = 0$.</p>
  </details>
  <details>
  <summary><h3>D. Penulisan fungsi dengan pasangan terurut</h3></summary>
  <p><strong>Catatan:</strong> Mewakili fungsi berdomain kecil sebagai himpunan pasangan $(a, f(a)) \in A \times B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca sifat fungsi langsung dari himpunan pasangan terurut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek fungsi: semua komponen pertama berbeda dan mencakup seluruh $A$.</li>
    <li>Cek injektif: semua komponen kedua berbeda.</li>
    <li>Cek surjektif: himpunan komponen kedua sama dengan $B$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Representasi grafik relasional fungsi $f : A \to B$ adalah $\{(a, f(a)) \mid a \in A\} \subseteq A \times B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar seluruh komponen pertama (bandingkan dengan $A$) dan komponen kedua (cek duplikat dan bandingkan dengan $B$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A = \{1, 2, 3\}, B = \{p, q, r\}$, $f = \{(1, q), (2, r), (3, p)\}$. Komponen pertama $= \{1,2,3\} = A$ (fungsi), komponen kedua $= \{p,q,r\} = B$ tanpa duplikat (bijektif!). Latihan: Tentukan sifat $g = \{(1, p), (2, p), (3, q)\}$ pada $A, B$ yang sama!</p>
  <h4>Batas Cakupan</h4>
  <p>Praktis untuk domain hingga kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 dan Bab 12. (Sumber: Hammack 2018, Ch. 12.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen kedua yang memuat semua $B$ otomatis menjamin injektif.</p>
  </details>
  <details>
  <summary><h3>E. Membaca nama fungsi multi-variabel secara sepintas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bahwa $f(x, y)$ sebenarnya adalah fungsi dengan domain produk Kartesius $A \times B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan domain dan kodomain operasi seperti penjumlahan bilangan sebagai fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan: $+ : \mathbb{R} \times \mathbb{R} \to \mathbb{R}$ dengan $(x, y) \mapsto x + y$.</li>
    <li>Memahami keluaran tetap tunggal untuk tiap pasangan $(x, y)$.</li>
    <li>Contoh uji injektif pada fungsi dua variabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi biner adalah pemetaan $f : A_1 \times A_2 \to B$ yang memasangkan tiap pasangan $(a_1, a_2)$ ke tepat satu elemen $B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perlakukan pasangan $(a_1, a_2)$ sebagai satu masukan tunggal saat memeriksa injektif atau surjektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $s : \mathbb{Z} \times \mathbb{Z} \to \mathbb{Z}$ dengan $s(x, y) = x + y$ bersifat <em>surjektif</em> (untuk tiap $z \in \mathbb{Z}$ pilih $(z, 0)$), tetapi <em>tidak injektif</em> karena $s(1, 2) = 3 = s(2, 1)$. Latihan: Apakah fungsi $d(x, y) = x - y$ dari $\mathbb{N} \times \mathbb{N}$ ke $\mathbb{Z}$ bersifat surjektif?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus utama Buku 29 tetap fungsi satu variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas wawasan pembaca pada Bab 16–17. (Sumber: Hammack 2018, Ch. 12.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi dengan dua argumen melanggar syarat 'satu masukan satu keluaran'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Domain kodomain dan range</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan secara tegas antara <strong>domain</strong> ($A$), <strong>kodomain</strong> ($B$), dan <strong>range / daerah hasil</strong> ($f(A) \subseteq B$) serta dampaknya terhadap sifat fungsi.</p>
  <details>
  <summary><h3>A. Perbedaan tajam antara kodomain ($B$) dan range ($f(A)$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kodomain adalah 'target yang diizinkan', sedangkan range adalah 'nilai yang benar-benar tercapai'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $f(A)$ dan memeriksa apakah $f(A) = B$ atau $f(A) \subsetneq B$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Range selalu merupakan himpunan bagian kodomain: $f(A) \subseteq B$.</li>
    <li>Range dapat diketahui dari aturan dan domain; kodomain ditentukan oleh definisi fungsi.</li>
    <li>Surjektif $\iff f(A) = B$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Range (daerah hasil) dari $f : A \to B$ adalah $f(A) = \{b \in B \mid \exists a \in A\,(f(a) = b)\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dulu seluruh kandidat di $B$, lalu saring elemen $b \in B$ yang benar-benar memiliki prapeta $a \in A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi nilai ujian memetakan siswa ke kodomain $\{A, B, C, D, E\}$. Jika hasil aktual kelas hanya nilai $A$ dan $B$, maka kodomain tetap $\{A, B, C, D, E\}$, sedangkan range adalah $\{A, B\}$. Latihan: Tentukan range dari $f : \mathbb{R} \to \mathbb{R}, f(x) = x^2 + 1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencarian domain alami fungsi rasional kompleks (Aljabar Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Kunci langsung Bab 6 (*Fungsi surjektif*). (Sumber: Rosen 2019, Ch. 2.3; UH ICS 141).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kodomain dan range sehingga mengira setiap fungsi selalu surjektif.</p>
  </details>
  <details>
  <summary><h3>B. Dampak mempersempit domain terhadap sifat injektif</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana fungsi tak injektif ($x^2$ di $\mathbb{R}$) berubah menjadi injektif bila domainnya dibatasi ($[0, \infty)$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pembatasan domain agar suatu fungsi menjadi injektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$f(x) = x^2$ pada $\mathbb{R}$ tidak injektif ($f(-2) = f(2) = 4$).</li>
    <li>$f(x) = x^2$ pada $[0, \infty)$ menjadi injektif.</li>
    <li>Aplikasi: syarat agar fungsi memiliki invers di Buku 30.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembatasan (<em>restriction</em>) fungsi $f : A \to B$ ke subhimpunan $S \subseteq A$ ditulis $f|_S : S \to B$ dengan $f|_S(x) = f(x)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eliminasi salah satu dari tiap pasangan titik yang memiliki keluaran sama (misal buang $x < 0$ pada $x^2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $f(x) = |x|$ pada $\mathbb{R}$, batasi domain menjadi $(-\infty, 0]$ sehingga $f(x_1) = f(x_2) \implies -x_1 = -x_2 \implies x_1 = x_2$ (injektif!). Latihan: Sebutkan satu pembatasan domain agar $g(x) = (x - 3)^2$ menjadi injektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Invers trigonometri di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju Buku 30 (invers fungsi). (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mengubah domain tidak mengubah sifat injektif suatu rumus.</p>
  </details>
  <details>
  <summary><h3>C. Dampak mempersempit kodomain terhadap sifat surjektif</h3></summary>
  <p><strong>Catatan:</strong> Mengubah fungsi tak surjektif menjadi surjektif dengan mengganti kodomain menjadi tepat rangenya $f(A)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan kodomain agar pemetaan berubah menjadi surjektif atau bijektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$f : \mathbb{R} \to \mathbb{R}, f(x) = x^2$ tak surjektif.</li>
    <li>$g : \mathbb{R} \to [0, \infty), g(x) = x^2$ menjadi surjektif.</li>
    <li>$h : [0, \infty) \to [0, \infty), h(x) = x^2$ menjadi bijektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi $f : A \to B$ dapat diubah menjadi fungsi surjektif dengan mengganti kodomainnya menjadi daerah hasil $f(A)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung range $f(A)$ secara eksak, lalu tetapkan kodomain baru $B' = f(A)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $f : \mathbb{Z} \to \mathbb{Z}, f(n) = 2n$, range adalah himpunan bilangan bulat genap $2\mathbb{Z}$. Dengan mengubah kodomain menjadi $2\mathbb{Z}$, fungsi $f : \mathbb{Z} \to 2\mathbb{Z}$ menjadi bijektif! Latihan: Tentukan kodomain baru $B'$ agar $h : \mathbb{R} \to B', h(x) = \frac{x^2}{x^2+1}$ menjadi surjektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi aljabar fungsi berada di Aljabar Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3.A–B dan menyiapkan Bab 7 (*Bijektif*). (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menulis rumus $f(x) = x^2$ saat ditanya apakah ia surjektif tanpa menyebut kodomainnya.</p>
  </details>
  <details>
  <summary><h3>D. Domain dan kodomain bilangan diskret ($\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa rumus yang sama ($f(x) = 2x$) memiliki sifat berbeda pada $\mathbb{R}$ vs. $\mathbb{Z}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi perubahan sifat fungsi saat domain/kodomain berganti himpunan bilangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$f(x) = 2x$ dari $\mathbb{R} \to \mathbb{R}$: bijektif.</li>
    <li>$f(n) = 2n$ dari $\mathbb{Z} \to \mathbb{Z}$: injektif, tidak surjektif ($3$ tak punya prapeta bulat).</li>
    <li>$f(x) = x^3$ dari $\mathbb{R} \to \mathbb{R}$: bijektif; dari $\mathbb{Z} \to \mathbb{Z}$: injektif, tidak surjektif ($2$ tak punya akar pangkat tiga bulat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat injektif dan surjektif adalah sifat pasangan (rumus, domain, kodomain), bukan sifat rumus semata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menguji prapeta $f(x) = y$, selalu periksa apakah solusi $x$ benar-benar jatuh di dalam domain $A$ yang diminta!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $f(x) = 3x - 1$: pada $\mathbb{Q} \to \mathbb{Q}$, $x = \frac{y+1}{3} \in \mathbb{Q}$ (surjektif!). Pada $\mathbb{Z} \to \mathbb{Z}$, ambil $y = 0 \implies x = \frac{1}{3} \notin \mathbb{Z}$ (tidak surjektif!). Latihan: Tentukan sifat $g(n) = n - 5$ pada $\mathbb{N} \to \mathbb{N}$ vs. $\mathbb{Z} \to \mathbb{Z}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi $\mathbb{R}$.</p>
  <h4>Keterkaitan</h4>
  <p>Poin kunci latihan Bab 14. (Sumber: UH ICS 141, Section 2.3, p. 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan $y = 2x \implies x = y/2$ lalu menyimpulkan surjektif padahal domainnya $\mathbb{Z}$.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung bayangan himpunan $f(S)$ dan prapeta himpunan $f^{-1}(T)$</h3></summary>
  <p><strong>Catatan:</strong> Memperluas notasi bayangan dan prapeta dari satu titik ke himpunan bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $f(S)$ untuk $S \subseteq A$ dan $f^{-1}(T)$ untuk $T \subseteq B$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$f(S) = \{f(s) \mid s \in S\} \subseteq B$.</li>
    <li>$f^{-1}(T) = \{a \in A \mid f(a) \in T\} \subseteq A$.</li>
    <li>Catatan tegas: $f^{-1}(T)$ tetap ada meskipun $f$ tidak punya fungsi invers.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $f(S)$ selalu terdefinisi untuk $S \subseteq A$, dan prapeta $f^{-1}(T)$ selalu terdefinisi untuk $T \subseteq B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $f^{-1}(T)$, cari semua $a \in A$ yang hasil $f(a)$-nya mendarat di dalam $T$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f : \mathbb{R} \to \mathbb{R}, f(x) = x^2$: $f([-1, 2]) = [0, 4]$ (bukan $[1, 4]$ karena $0 \in [-1, 2]$!). Prapeta $f^{-1}([1, 9]) = [-3, -1] \cup [1, 3]$. Latihan: Untuk $g(n) = \lfloor n/2 \rfloor$ pada $\mathbb{Z}$, tentukan $g^{-1}(\{0, 1\})$!</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat lanjutan prapeta dengan irisan/gabungan dibahas di Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan awal menuju Buku 30. (Sumber: Hammack 2018, Ch. 12.6; Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $f([-1, 2])$ cukup dihitung di ujung-ujungnya saja ($f(-1)=1$ dan $f(2)=4$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menyajikan fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan empat cara menyajikan fungsi — diagram panah, tabel nilai, rumus aljabar, dan grafik Kartesius — serta cara membaca sifat fungsi pada masing-masing representasi.</p>
  <details>
  <summary><h3>A. Diagram panah untuk domain dan kodomain berhingga</h3></summary>
  <p><strong>Catatan:</strong> Membaca sifat fungsi langsung dari banyak panah keluar (domain) dan masuk (kodomain).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan fungsi, injektif, surjektif, dan bijektif dari diagram panah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi: setiap titik di $A$ punya tepat 1 panah keluar.</li>
    <li>Injektif: setiap titik di $B$ menerima paling banyak 1 panah masuk.</li>
    <li>Surjektif: setiap titik di $B$ menerima minimal 1 panah masuk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada diagram panah $f : A \to B$, sifat bijektif ditandai oleh setiap titik di $A$ mengeluarkan tepat 1 panah dan setiap titik di $B$ menerima tepat 1 panah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung derajat keluar tiap titik di $A$ (cek fungsi), lalu hitung derajat masuk tiap titik di $B$ (cek injektif/surjektif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A = \{1,2,3\}, B = \{a,b,c\}$ dengan $1 \to b, 2 \to a, 3 \to c$: tiap titik $B$ menerima tepat 1 panah (bijektif!). Jika $3 \to a$ (dan $c$ kosong), maka tidak injektif dan tidak surjektif. Latihan: Gambar diagram panah untuk fungsi injektif tetapi tidak surjektif dari $\{1, 2\}$ ke $\{a, b, c\}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Praktis untuk himpunan berhingga kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Visualisasi dasar Bab 5–7. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar aturan panah keluar (syarat fungsi) dengan panah masuk (syarat injektif/surjektif).</p>
  </details>
  <details>
  <summary><h3>B. Tabel nilai dan matriks relasi biner</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tabel 2 kolom $(x, f(x))$ untuk memeriksa duplikat keluaran dan kelengkapan kodomain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji sifat fungsi dari tabel data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek duplikat di kolom $x$ (harus unik dan lengkap memuat $A$).</li>
    <li>Cek duplikat di kolom $f(x)$ (bila tak ada duplikat $\implies$ injektif).</li>
    <li>Cek apakah seluruh elemen $B$ muncul di kolom $f(x)$ ($\implies$ surjektif).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam tabel nilai fungsi berdomain hingga, sifat injektif ekuivalen dengan seluruh baris di kolom keluaran bersifat berbeda (<em>distinct</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan kolom keluaran untuk segera melihat apakah ada nilai kembar atau nilai kodomain yang hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel $x: 1, 2, 3, 4$ dan $f(x): 5, 2, 5, 8$ pada kodomain $\{2, 5, 8\}$. Nilai $5$ muncul dua kali (tidak injektif), dan seluruh kodomain $\{2, 5, 8\}$ muncul (surjektif!). Latihan: Tambah satu nilai $9$ ke kodomain menjadi $\{2, 5, 8, 9\}$; bagaimana status surjektifnya?</p>
  <h4>Batas Cakupan</h4>
  <p>Matriks relasi penuh dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.D dan Bab 9. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat semua elemen $A$ terisi lalu langsung menyimpulkan tabel pasti injektif.</p>
  </details>
  <details>
  <summary><h3>C. Rumus aljabar eksplisit dan batasannya</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aturan aljabar dengan domain dan kodomain agar sifatnya dapat dibuktikan umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola aljabar dasar (linear, kuadrat, kubik, rasional) sebelum membuktikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi linear $ax + b$ ($a \neq 0$) pada $\mathbb{R} \to \mathbb{R}$ selalu bijektif.</li>
    <li>Polinomial genap ($x^2, x^4$) pada $\mathbb{R} \to \mathbb{R}$ tak injektif dan tak surjektif.</li>
    <li>Rumus saja tidak cukup tanpa domain/kodomain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Representasi aljabar mendefinisikan keluaran melalui ekspresi tertutup $f(x)$ yang berlaku seragam atas domain $A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek simetri genap ($f(-x) = f(x)$) sebagai detektor cepat ketidak-injektifan, dan cek batas minimum/maksimum sebagai detektor ketidak-surjektifan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f : \mathbb{R} \to \mathbb{R}, f(x) = x^4 - 2x^2$, karena $f(-1) = -1 = f(1)$, langsung terbukti tidak injektif. Karena $x^4 - 2x^2 = (x^2-1)^2 - 1 \ge -1$, nilai $-2$ tak tercapai (tidak surjektif!). Latihan: Cek sifat cepat untuk $g : \mathbb{R} \to \mathbb{R}, g(x) = 5x - 7$!</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi aljabar dan inversi rumus berada di Aljabar Buku 06 dan Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan bukti aljabar Bab 5–7. (Sumber: UH ICS 141, Section 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap rumus aljabar berderajat ganjil (seperti $x^3 - x$) pasti injektif.</p>
  </details>
  <details>
  <summary><h3>D. Grafik Kartesius pada fungsi real</h3></summary>
  <p><strong>Catatan:</strong> Memetakan pasangan $(x, f(x))$ ke bidang koordinat $\mathbb{R}^2$ untuk membaca sifat secara geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca domain (proyeksi sumbu-$x$) dan range (proyeksi sumbu-$y$) dari grafik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu horizontal mewakili domain; sumbu vertikal mewakili kodomain.</li>
    <li>Proyeksi titik grafik ke sumbu-$y$ menghasilkan range $f(A)$.</li>
    <li>Deteksi visual loncatan dan batas asimtot.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik fungsi $f : A \to B$ ($A, B \subseteq \mathbb{R}$) adalah himpunan titik $\{(x, f(x)) \mid x \in A\} \subseteq \mathbb{R}^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik bayangan grafik tegak lurus ke sumbu-$x$ untuk domain dan mendatar ke sumbu-$y$ untuk range.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grafik parabola $f(x) = x^2 - 1$ membuka ke atas dari titik puncak $(0, -1)$; proyeksi ke sumbu-$y$ adalah $[-1, \infty)$ sehingga range $= [-1, \infty)$. Jika kodomain $\mathbb{R}$, maka tidak surjektif. Latihan: Tentukan range visual fungsi $g(x) = \sqrt{x + 2}$ ($x \ge -2$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Transformasi pergeseran/pencerminan grafik menjadi milik cabang Calculus Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju uji garis vertikal dan horizontal di Bab 8. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung proyeksi ujung grafik saja tanpa melihat titik puncak atau lembah.</p>
  </details>
  <details>
  <summary><h3>E. Konversi antar-representasi tanpa kehilangan sifat</h3></summary>
  <p><strong>Catatan:</strong> Melatih berpindah dari rumus $\to$ tabel $\to$ diagram panah / grafik secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah penyajian fungsi sambil mempertahankan domain, kodomain, dan rangenya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: $f : \{-1, 0, 1\} \to \{0, 1, 2\}, f(x) = x^2 + 1$.</li>
    <li>Bentuk tabel: $(-1, 2), (0, 1), (1, 2)$.</li>
    <li>Sifat (tidak injektif, tidak surjektif) tetap identik di semua representasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Representasi berbeda dari fungsi yang sama adalah objek matematis identik sehingga wajib menghasilkan klasifikasi sifat yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat ragu dengan suatu rumus berdomain kecil, gambarlah diagram panah atau tabelnya terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi $f : \{0, 1, 2\} \to \{0, 1, 2\}, f(n) = (n + 1) \bmod 3$ berbentuk $\{0 \mapsto 1, 1 \mapsto 2, 2 \mapsto 0\}$; dari tabel maupun diagram panah terlihat bijektif! Latihan: Ubah $g : \{0, 1, 2, 3\} \to \{0, 1, 2, 3\}, g(n) = n^2 \bmod 4$ ke himpunan pasangan terurut dan tentukan sifatnya!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan grafik berbantuan perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.A–D. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong domain secara diam-diam saat menggambar tabel sehingga sifat injektif terlihat berbeda dari aslinya.</p>
  </details>
  <details>
  <summary><h3>F. Memilih representasi paling tepat untuk membuktikan vs. membantah</h3></summary>
  <p><strong>Catatan:</strong> Aturan praktis: pakai rumus/aljabar untuk membuktikan sifat umum; pakai tabel/diagram/angka untuk membantah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat penyajian tercepat sesuai tujuan analisis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain tak hingga ($\mathbb{R}, \mathbb{Z}$): wajib pembuktian aljabar umum.</li>
    <li>Membantah injektif/surjektif: cukup satu contoh pasangan atau nilai $y_0$ di tabel/grafik.</li>
    <li>Domain hingga kecil ($|A| \le 5$): diagram panah atau tabel lengkap sudah merupakan bukti sah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain hingga, pemeriksaan seluruh baris tabel adalah bukti deduktif sah; pada domain tak hingga, grafik atau tabel hanya alat bantu intuisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek ukuran domain sebelum memilih alat bukti: $|A|$ kecil $\to$ tabel; $|A|$ tak hingga $\to$ aljabar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membantah $f : \mathbb{R} \to \mathbb{R}, f(x) = x^3 - x$ injektif, cukup sebut $f(0) = 0 = f(1)$ dengan $0 \neq 1$. Untuk membuktikan $g(x) = 2x + 3$ injektif di $\mathbb{R}$, wajib pakai bukti aljabar $2x_1+3 = 2x_2+3 \implies x_1 = x_2$. Latihan: Alat mana yang Anda pilih untuk membuktikan $h : \{1,2,3\} \to \{1,2,3\}, h(n)=4-n$ bijektif?</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 4 sebelum masuk inti sifat fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Peta strategi bagi Bab 5, 6, 7, dan 14. (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar 4 titik pada grafik lalu mengklaim telah membuktikan fungsi injektif di seluruh $\mathbb{R}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Fungsi injektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mendalam fungsi injektif (satu-ke-satu / <em>one-to-one</em>): definisi simbolik, kontraposisinya, template pembuktian langsung, dan cara membantah dengan satu pasang contoh penyangkal.</p>
  <details>
  <summary><h3>A. Definisi formal fungsi injektif dan bentuk kontraposisinya</h3></summary>
  <p><strong>Catatan:</strong> Memahami kesetaraan $\forall x_1, x_2\,(f(x_1) = f(x_2) \to x_1 = x_2)$ dan $\forall x_1, x_2\,(x_1 \neq x_2 \to f(x_1) \neq f(x_2))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi injektif dalam dua bentuk logis yang ekuivalen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk langsung (paling enak dibuktikan): $f(x_1) = f(x_2) \to x_1 = x_2$.</li>
    <li>Bentuk kontraposisi (paling enak dibaca): $x_1 \neq x_2 \to f(x_1) \neq f(x_2)$.</li>
    <li>Negasi (tidak injektif): $\exists x_1, x_2 \in A\,(x_1 \neq x_2 \land f(x_1) = f(x_2))$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $f : A \to B$ disebut <strong>injektif</strong> (satu-ke-satu) jika dan hanya jika untuk setiap $x_1, x_2 \in A$, $f(x_1) = f(x_2) \implies x_1 = x_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan injektif, hampir selalu gunakan bentuk langsung $f(x_1) = f(x_2) \implies x_1 = x_2$ karena persamaan lebih mudah dimanipulasi daripada ketaksamaan $\neq$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f : \mathbb{R} \to \mathbb{R}, f(x) = 4x - 5$: misal $f(x_1) = f(x_2)$, maka $4x_1 - 5 = 4x_2 - 5 \implies 4x_1 = 4x_2 \implies x_1 = x_2$ (injektif!). Latihan: Tuliskan bentuk kontraposisi dan negasi definisi injektif untuk $g : \mathbb{Z} \to \mathbb{Z}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sifat satu-ke-satu; invers fungsi di Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 04 (kontraposisi) dan Buku 10 (kuantor). (Sumber: Rosen 2019, Ch. 2.3; Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan $x_1 \neq x_2 \implies f(x_1) \neq f(x_2)$ langsung pada rumus rumit padahal bentuk langsung lebih rapi.</p>
  </details>
  <details>
  <summary><h3>B. Template bukti langsung fungsi injektif</h3></summary>
  <p><strong>Catatan:</strong> Menyusun 3 langkah baku bukti injektif: ambil sembarang $x_1, x_2 \in A$, asumsikan $f(x_1) = f(x_2)$, turunkan $x_1 = x_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis bukti injektif lengkap untuk fungsi linear, kubik, dan pecahan rasional sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1: 'Ambil sembarang $x_1, x_2 \in A$ dengan $f(x_1) = f(x_2)$.'</li>
    <li>Baris 2: manipulasi aljabar sah (hindari bagi nol dan jaga akar!).</li>
    <li>Baris 3: simpulkan $x_1 = x_2$, sehingga $f$ injektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti injektif yang sah tidak boleh mengambil nilai numerik khusus untuk $x_1, x_2$ melainkan harus berlaku bagi sembarang pasangan di domain $A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada fungsi rasional $\frac{ax+b}{cx+d}$, kali silang kedua sisi lalu kelompokkan suku $x_1$ dan $x_2$ hingga muncul $(ad-bc)(x_1 - x_2) = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $f : \mathbb{R} \setminus \{2\} \to \mathbb{R}, f(x) = \frac{x+1}{x-2}$ injektif. Asumsikan $\frac{x_1+1}{x_1-2} = \frac{x_2+1}{x_2-2}$. Kali silang: $(x_1+1)(x_2-2) = (x_2+1)(x_1-2) \implies x_1 x_2 - 2x_1 + x_2 - 2 = x_1 x_2 - 2x_2 + x_1 - 2 \implies -3x_1 = -3x_2 \implies x_1 = x_2$ (injektif!). Latihan: Buktikan $g : \mathbb{R} \to \mathbb{R}, g(x) = x^3 + 2$ injektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti turunan $f'(x) > 0$ (ranah Kalkulus).</p>
  <h4>Keterkaitan</h4>
  <p>Standar bukti bagi Bab 7 dan Bab 14. (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik akar kuadrat kedua sisi $x_1^2 = x_2^2$ menjadi $x_1 = x_2$ tanpa memeriksa tanda negatif ($x_1 = \pm x_2$!).</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan tidak injektif dengan satu pasang penyangkal</h3></summary>
  <p><strong>Catatan:</strong> Menemukan tepat dua nilai berbeda $x_1 \neq x_2$ di $A$ yang menghasilkan keluaran identik $f(x_1) = f(x_2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membantah klaim injektif dengan contoh angka lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis eksplisit nilai $x_1$ dan $x_2$, pastikan keduanya $\in A$ dan $x_1 \neq x_2$.</li>
    <li>Hitung $f(x_1)$ dan $f(x_2)$ hingga tampak persis sama.</li>
    <li>Simpulkan $f$ tidak injektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan $f$ tidak injektif, cukup tunjukkan satu pasangan $(x_1, x_2) \in A \times A$ dengan $x_1 \neq x_2$ dan $f(x_1) = f(x_2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coba pasangan simetris ($-1$ dan $1$, atau $0$ dan $a$ akar polinomial) sebagai kandidat pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $f : \mathbb{R} \to \mathbb{R}, f(x) = x^2 - 4x + 7$ tak injektif. Pilih $x_1 = 0$ dan $x_2 = 4$ ($0 \neq 4$). Hitung $f(0) = 7$ dan $f(4) = 16 - 16 + 7 = 7$. Karena $f(0) = f(4)$ tetapi $0 \neq 4$, $f$ tak injektif. Latihan: Cari satu pasang penyangkal untuk $g : \mathbb{Z} \to \mathbb{Z}, g(n) = n^2 + n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada bukti penyangkal diskret dan real.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan Bab 5.B. (Sumber: UH ICS 141, Section 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'tidak injektif karena grafik berbentuk parabola' tanpa menyebut satu pasang angka konkret.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi monoton tegas selalu injektif</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat naik tegas ($x_1 < x_2 \implies f(x_1) < f(x_2)$) dan turun tegas dengan sifat injektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan injektivitas tanpa menyelesaikan persamaan aljabar rumit menggunakan kemonotonan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Naik tegas: $x_1 < x_2 \implies f(x_1) < f(x_2)$.</li>
    <li>Turun tegas: $x_1 < x_2 \implies f(x_1) > f(x_2)$.</li>
    <li>Jika $x_1 \neq x_2$, maka $x_1 < x_2$ atau $x_2 < x_1$, sehingga pasti $f(x_1) \neq f(x_2)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi $f : A \to B$ ($A, B \subseteq \mathbb{R}$) yang naik tegas atau turun tegas pasti bersifat injektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menunjukkan $f(x) = x^3 + x$ injektif pada $\mathbb{R}$, tunjukkan bila $x_1 < x_2$ maka $x_1^3 < x_2^3$ dan $x_1 < x_2$, sehingga jumlahnya memenuhi $x_1^3 + x_1 < x_2^3 + x_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi $f : \mathbb{R} \to \mathbb{R}, f(x) = 2^x$ naik tegas sehingga pasti injektif (tanpa perlu logaritma). Fungsi $g : \mathbb{R} \to \mathbb{R}, g(x) = x^3 + x$ juga injektif meski $x_1^3+x_1 = x_2^3+x_2$ sulit difaktorkan langsung. Latihan: Tunjukkan bahwa $h(x) = -x^3 - 5x$ turun tegas sehingga injektif di $\mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa menggunakan uji turunan $f'(x)$ (ranah Kalkulus).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan konseptual menuju Bab 8 (*Uji injektif dengan grafik*). (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap fungsi injektif wajib monoton (padahal fungsi tak kontinu atau loncat bisa injektif tanpa monoton!).</p>
  </details>
  <details>
  <summary><h3>E. Uji cepat sifat injektif pada fungsi sepotong-sepotong</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa tiga hal: injektif di cabang 1, injektif di cabang 2, dan range cabang 1 saling lepas dengan range cabang 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan atau membantah injektivitas fungsi bercabang dua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: cabang pertama injektif pada domainnya.</li>
    <li>Cek 2: cabang kedua injektif pada domainnya.</li>
    <li>Cek 3: $f(A_1) \cap f(A_2) = \emptyset$ (keluaran kedua cabang tidak bertabrakan!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi <em>piecewise</em> $f$ pada partisi $A = A_1 \cup A_2$ bersifat injektif jika dan hanya jika $f|_{A_1}$ injektif, $f|_{A_2}$ injektif, dan $f(A_1) \cap f(A_2) = \emptyset$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung range tiap cabang secara terpisah, lalu periksa apakah ada satu nilai $y$ yang muncul di kedua range sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f(x) = x + 1$ bila $x \ge 0$ (range $[1, \infty)$), dan $f(x) = x$ bila $x < 0$ (range $(-\infty, 0)$). Kedua cabang injektif dan $[1, \infty) \cap (-\infty, 0) = \emptyset$ $\implies$ injektif! Latihan: Cek apakah $g(x) = 2x$ ($x \ge 0$) dan $g(x) = -x$ ($x < 0$) injektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada 2–3 cabang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2.C dan Bab 5.B. (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek masing-masing cabang injektif tetapi lupa memeriksa apakah dua cabang berbeda menghasilkan keluaran yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Fungsi surjektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mendalam fungsi surjektif (pada / <em>onto</em>): definisi simbolik $\forall y \in B\,\exists x \in A\,(f(x) = y)$, template pembuktian konstruktif, dan cara membantah dengan satu elemen kodomain tanpa prapeta.</p>
  <details>
  <summary><h3>A. Definisi formal fungsi surjektif ($\forall y \in B\,\exists x \in A\,(f(x)=y)$)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap elemen kodomain $B$ memiliki minimal satu prapeta di domain $A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi dan negasi surjektif dengan notasi kuantor baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: $\forall y \in B\,\exists x \in A\,(f(x) = y)$.</li>
    <li>Bentuk setara himpunan: range = kodomain ($f(A) = B$).</li>
    <li>Negasi (tidak surjektif): $\exists y_0 \in B\,\forall x \in A\,(f(x) \neq y_0)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $f : A \to B$ disebut <strong>surjektif</strong> (pada / <em>onto</em>) jika dan hanya jika untuk setiap $y \in B$, terdapat minimal satu $x \in A$ sehingga $f(x) = y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan urutan kuantor: ambil $y \in B$ lebih dahulu (sembarang), baru cari $x \in A$ yang boleh bergantung pada $y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f : \mathbb{Z} \to \mathbb{Z}, f(n) = n - 1$: untuk sembarang $y \in \mathbb{Z}$, pilih $x = y + 1 \in \mathbb{Z}$ sehingga $f(x) = (y+1)-1 = y$ (surjektif!). Latihan: Tulis negasi formal definisi surjektif untuk $g : \mathbb{N} \to \mathbb{N}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan peran wajib kodomain $B$.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan Bab 5.A dan aplikasi Buku 10. (Sumber: Rosen 2019, Ch. 2.3; Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira definisi surjektif berbunyi $\forall x \in A\,\exists y \in B\,(f(x)=y)$ (itu hanya syarat fungsi biasa!).</p>
  </details>
  <details>
  <summary><h3>B. Template bukti langsung fungsi surjektif (membangun saksi $x$)</h3></summary>
  <p><strong>Catatan:</strong> Menulis bukti 3 langkah: ambil sembarang $y \in B$, bangun kandidat $x$ dari $y$, verifikasi $x \in A$ dan $f(x) = y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis bukti surjektif yang bersih dan memverifikasi keanggotaan domain $x \in A$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah coretan: pecahkan persamaan $f(x) = y$ untuk menyatakan $x$ dalam $y$.</li>
    <li>Langkah bukti final: tulis 'Pilih $x = \dots$'.</li>
    <li>Wajib buktikan dua hal: (1) $x \in A$, (2) $f(x) = y$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah coretan (memecahkan $f(x)=y$) berbeda dari bukti final (menetapkan $x$ lalu menyubstitusikan ke $f(x)$ hingga menghasilkan $y$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keanggotaan $x \in A$ tepat setelah menulis 'Pilih $x = \dots$' (terutama bila $A = \mathbb{Z}$, $\mathbb{N}$, atau ada penyebut!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $f : \mathbb{R} \to \mathbb{R}, f(x) = 3x + 4$ surjektif. Ambil sembarang $y \in \mathbb{R}$. Pilih $x = \frac{y-4}{3}$. Karena $y, 4 \in \mathbb{R}$ dan $3 \neq 0$, jelas $x \in \mathbb{R}$. Substitusi: $f(x) = 3\left(\frac{y-4}{3}\right) + 4 = (y - 4) + 4 = y$ (B). Jadi $f$ surjektif. Latihan: Buktikan $g : \mathbb{R} \to \mathbb{R}, g(x) = x^3 - 1$ surjektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai rumus invers $f^{-1}$ sebelum Bab 7/Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Standar bukti bagi Bab 7 dan Bab 14. (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah menulis '$x = \frac{y-4}{3}$' tanpa memverifikasi $x \in A$ dan menyubstitusikan balik ke $f(x)$.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan tidak surjektif dengan satu $y_0 \in B$ tanpa prapeta</h3></summary>
  <p><strong>Catatan:</strong> Menemukan tepat satu anggota kodomain $y_0$ dan membuktikan $f(x) = y_0$ tak punya solusi di $A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membantah sifat surjektif dengan argumen domain yang tegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tentukan $y_0 \in B$ yang berada di luar range (misal bilangan negatif, ganjil, atau pecahan).</li>
    <li>Tulis persamaan $f(x) = y_0$ dan tunjukkan mustahil dipenuhi oleh $x \in A$ mana pun.</li>
    <li>Simpulkan $f$ tidak surjektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membantah surjektif, tidak cukup menguji 2–3 nilai $x$; kita wajib membuktikan tidak ada <em>satu pun</em> $x \in A$ yang memberi $f(x) = y_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat dasar seperti $x^2 \ge 0$, paritas genap/ganjil, atau ketiadaan akar bulat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f : \mathbb{Z} \to \mathbb{Z}, f(n) = n^2 + 1$ tak surjektif. Pilih $y_0 = 0 \in \mathbb{Z}$. Andaikan $n^2 + 1 = 0$, maka $n^2 = -1$, mustahil karena $n^2 \ge 0$ untuk semua $n \in \mathbb{Z}$. Latihan: Buktikan $g : \mathbb{Z} \to \mathbb{Z}, g(n) = 2n + 4$ tidak surjektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada bukti penyangkal satu nilai kodomain.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan Bab 6.B. (Sumber: UH ICS 141, Section 2.3, p. 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $y_0$ yang bukan anggota kodomain $B$ (misal memilih $y_0 = -1$ padahal kodomainnya $[0, \infty)$!).</p>
  </details>
  <details>
  <summary><h3>D. Kasus fungsi rasional dengan satu titik bolong di kodomain</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis $f(x) = \frac{x+1}{x-2}$ untuk menemukan nilai asimtot $y = 1$ yang tidak punya prapeta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan nilai kodomain yang harus dibuang agar fungsi rasional menjadi surjektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selesaikan $y = \frac{x+1}{x-2}$ untuk $x$: diperoleh $x = \frac{2y+1}{y-1}$.</li>
    <li>Amati pembagi nol di $y = 1$.</li>
    <li>Jika kodomain $\mathbb{R}$: tidak surjektif ($y_0=1$ gagal); jika $\mathbb{R}\setminus\{1\}$: surjektif!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $y_0$ yang membuat penyebut rumus $x(y)$ bernilai nol merupakan kandidat utama nilai di luar range.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa balik: untuk $y \neq 1$, apakah $x = \frac{2y+1}{y-1}$ tidak pernah jatuh di titik terlarang domain $x = 2$?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f : \mathbb{R}\setminus\{2\} \to \mathbb{R}\setminus\{1\}, f(x) = \frac{x+1}{x-2}$, untuk sembarang $y \neq 1$, pilih $x = \frac{2y+1}{y-1}$. Cek domain: jika $x = 2$ maka $2y+1 = 2y-2 \implies 1 = -2$ (kontradiksi!), jadi $x \neq 2$. Substitusi memberi $f(x) = y$ (surjektif!). Latihan: Tentukan nilai $y_0$ yang gagal dicapai oleh $g(x) = \frac{3x}{x+4}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori limit asimtot horizontal (ranah Kalkulus).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3.C dengan Bab 6.B. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah saksi $x(y)$ kebetulan jatuh di titik yang dikecualikan dari domain.</p>
  </details>
  <details>
  <summary><h3>E. Fungsi surjektif yang tidak injektif (prapeta ganda)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa banyak saksi $x$ yang berbeda untuk satu $y$ tetap sah dan membuat fungsi surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan contoh fungsi surjektif tetapi tidak injektif pada domain tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$f : \mathbb{Z} \to \mathbb{N}_0, f(n) = |n|$ (tiap $y$ punya $x = y$, dan $y > 0$ punya 2 prapeta $\pm y$).</li>
    <li>$g : \mathbb{R} \to [0, \infty), g(x) = x^2$.</li>
    <li>$h : \mathbb{Z} \to \mathbb{Z}, h(n) = \lfloor n/2 \rfloor$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pembuktian surjektif, kita hanya perlu menyebutkan <em>satu</em> saksi $x$ yang sah, meski terdapat banyak saksi lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih rumus saksi paling sederhana (misal $x = 2y$ untuk $\lfloor n/2 \rfloor = y$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $h : \mathbb{Z} \to \mathbb{Z}, h(n) = \lfloor n/2 \rfloor$ surjektif. Untuk sembarang $y \in \mathbb{Z}$, pilih $x = 2y \in \mathbb{Z}$; maka $h(2y) = \lfloor 2y/2 \rfloor = \lfloor y \rfloor = y$ (B). Ia tak injektif karena $h(0) = h(1) = 0$. Latihan: Berikan satu contoh fungsi surjektif tak injektif dari $\mathbb{R}$ ke $\mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fungsi lantai/atap diulas lebih lanjut di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Pembeda tegas sebelum masuk Bab 7 (*Fungsi bijektif*). (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menunjukkan keunikan saksi $x$ saat soal hanya meminta bukti surjektif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fungsi bijektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan injektif dan surjektif menjadi <strong>bijektif</strong> (korespondensi satu-ke-satu): definisi formal, template bukti dua bagian, makna prapeta tepat satu, dan alasan bijektif menjadi syarat fungsi invers di Buku 30.</p>
  <details>
  <summary><h3>A. Definisi fungsi bijektif: injektif sekaligus surjektif</h3></summary>
  <p><strong>Catatan:</strong> Memahami empat kemungkinan klasifikasi fungsi ($2 \times 2$): bijektif, hanya injektif, hanya surjektif, tidak keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan suatu fungsi ke dalam tepat satu dari empat kuadran sifat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bijektif = injektif $\land$ surjektif.</li>
    <li>Artinya setiap $y \in B$ memiliki <em>tepat satu</em> prapeta $x \in A$: $\forall y \in B\,\exists! x \in A\,(f(x) = y)$.</li>
    <li>Kuadran $2 \times 2$ lengkap dengan contoh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $f : A \to B$ disebut <strong>bijektif</strong> (korespondensi satu-ke-satu) jika dan hanya jika ia sekaligus injektif dan surjektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji injektif dan surjektif secara terpisah; jangan menyimpulkan salah satu dari lainnya pada domain tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh 4 kuadran pada $\mathbb{R} \to \mathbb{R}$: bijektif ($2x+1$); hanya injektif ($2^x$); hanya surjektif ($x^3 - x$); tidak keduanya ($x^2$). Latihan: Tentukan kuadran sifat $f : \mathbb{Z} \to \mathbb{Z}, f(n) = n + 3$ dan $g : \mathbb{N} \to \mathbb{N}, g(n) = n + 3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fungsi invers dibahas lengkap di Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 5 dan Bab 6. (Sumber: Rosen 2019, Ch. 2.3; Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut fungsi 'injektif' seolah sama dengan 'bijektif'.</p>
  </details>
  <details>
  <summary><h3>B. Template bukti dua bagian untuk fungsi bijektif</h3></summary>
  <p><strong>Catatan:</strong> Menulis bukti bijektif yang bersih dengan dua sub-bagian berlabel: (1) Injektif, (2) Surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bukti bijektif lengkap untuk fungsi linear, kubik, dan pecahan rasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: misal $f(x_1) = f(x_2)$, turunkan $x_1 = x_2$.</li>
    <li>Bagian 2: ambil sembarang $y \in B$, bangun $x \in A$, verifikasi $f(x) = y$.</li>
    <li>Penutup: 'Karena injektif dan surjektif, maka $f$ bijektif.'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian bijektif dinyatakan tuntas jika dan hanya jika kedua bukti (injektif dan surjektif) lengkap dan valid.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan Bagian 1 dan Bagian 2 secara independen agar pembaca mudah memeriksa masing-masing syarat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $f : \mathbb{R} \to \mathbb{R}, f(x) = 2x + 1$ bijektif. (1) Injektif: $2x_1+1 = 2x_2+1 \implies 2x_1 = 2x_2 \implies x_1 = x_2$. (2) Surjektif: ambil sembarang $y \in \mathbb{R}$, pilih $x = \frac{y-1}{2} \in \mathbb{R}$; maka $f(x) = 2\left(\frac{y-1}{2}\right) + 1 = y$. Jadi $f$ bijektif. Latihan: Buktikan $g : \mathbb{R} \to \mathbb{R}, g(x) = x^3 + 1$ bijektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai rumus invers sebagai pintasan sebelum Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Standar bukti bagi Bab 14. (Sumber: UH ICS 141, Section 2.3, p. 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan salah satu bagian (misal hanya membuktikan injektif lalu menulis 'jelas bijektif').</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan tidak bijektif (cukup menggagalkan salah satu)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum De Morgan: $\neg(\text{injektif} \land \text{surjektif}) \equiv (\neg\text{injektif}) \lor (\neg\text{surjektif})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membantah klaim bijektif secara cepat dan tegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cukup beri 1 penyangkal injektif ATAU 1 penyangkal surjektif.</li>
    <li>Pilih yang paling mudah ditemukan (biasanya $f(-1)=f(1)$ atau nilai negatif di luar range).</li>
    <li>Simpulkan $f$ tidak bijektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah fungsi gagal bijektif segera setelah salah satu dari injektif atau surjektif terbukti bernilai S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa terlebih dahulu apakah ada pasangan simetris ($f(-1)=f(1)$) atau batas minimum ($f(x) \ge 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $f : \mathbb{R} \to \mathbb{R}, f(x) = x^2 + 1$ tidak bijektif. Cukup tunjukkan $f(-2) = 5 = f(2)$ dengan $-2 \neq 2$ (tidak injektif), maka otomatis tidak bijektif. Latihan: Bantah klaim bijektif pada $g : \mathbb{Z} \to \mathbb{Z}, g(n) = 3n$ dengan menggagalkan sifat surjektifnya!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak perlu menggagalkan keduanya sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hukum De Morgan Buku 03 dengan Bab 7.A. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Berusaha membuktikan gagal kedua-duanya padahal gagal satu saja sudah cukup.</p>
  </details>
  <details>
  <summary><h3>D. Makna korespondensi satu-ke-satu dan perbandingan ukuran himpunan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keberadaan bijeksi $f : A \to B$ dengan kesamaan ukuran (kardinalitas) himpunan $|A| = |B|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa bijeksi menjadi alat membandingkan banyak elemen dua himpunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika ada injeksi $f : A \to B$, maka $|A| \le |B|$.</li>
    <li>Jika ada surjeksi $f : A \to B$, maka $|A| \ge |B|$.</li>
    <li>Jika ada bijeksi $f : A \to B$, maka $|A| = |B|$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua himpunan $A$ dan $B$ memiliki kardinalitas sama ($|A| = |B|$) jika dan hanya jika terdapat suatu fungsi bijektif $f : A \to B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menunjukkan dua himpunan sama banyak tanpa menghitung satu-satu, bangun satu pasangan bijeksi di antara keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan $\mathbb{N} = \{1, 2, 3, \dots\}$ dan himpunan bilangan genap positif $2\mathbb{N} = \{2, 4, 6, \dots\}$ memiliki kardinalitas sama karena $f(n) = 2n$ adalah bijeksi dari $\mathbb{N}$ ke $2\mathbb{N}$. Latihan: Bangun satu bijeksi antara $\{1, 2, 3, 4\}$ dan $\{10, 20, 30, 40\}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Teori kardinalitas tak hingga Cantor penuh dibahas di rumpun Teori Himpunan.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan konseptual menuju Bab 9 (*Himpunan berhingga*). (Sumber: Hammack 2018, Ch. 14; Open Logic Project).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira aturan '$|A| = |B| \implies$ semua fungsi $A \to B$ bijektif' benar (padahal hanya <em>ada</em> bijeksi!).</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Buku 30: mengapa bijektif menjamin fungsi dapat dibalik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat mengapa membalik panah $f : A \to B$ menjadi $B \to A$ baru menghasilkan fungsi bila $f$ bijektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan tepat kegagalan pembalikan panah bila $f$ tidak injektif atau tidak surjektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika tak surjektif: ada $b \in B$ tanpa panah masuk $\to$ setelah dibalik, $b$ tak punya keluaran (bukan fungsi!).</li>
    <li>Jika tak injektif: ada $b \in B$ menerima 2 panah $\to$ setelah dibalik, $b$ bercabang dua (bukan fungsi!).</li>
    <li>Bila bijektif: setiap $b \in B$ punya tepat 1 panah balik $\to$ invers sah!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan balik $f^{-1} : B \to A$ memenuhi syarat fungsi (total dan tunggal) jika dan hanya jika $f : A \to B$ bersifat bijektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji bayangan panah terbalik: tidak boleh ada titik di $B$ yang kosong (butuh surjektif) maupun bercabang (butuh injektif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f : \{1, 2\} \to \{a, b\}, f(1)=a, f(2)=a$ bila dibalik menghasilkan $a \mapsto \{1, 2\}$ (bercabang) dan $b \mapsto \emptyset$ (kosong), sehingga bukan fungsi. Latihan: Mengapa $g : \mathbb{R} \to \mathbb{R}, g(x) = x^3 + 1$ pasti dapat dibalik pada $\mathbb{R}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur mencari rumus invers dan sifat komposisi $f^{-1} \circ f = \text{id}$ menjadi milik penuh <em>Buku 30</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup jembatan menuju Buku 30. (Sumber: Rosen 2019, Ch. 2.3; Buku 30).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membalik fungsi yang hanya injektif tanpa mengecek kodomainnya terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Uji injektif dengan grafik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua uji visual pada bidang Kartesius untuk fungsi real: <strong>uji garis vertikal</strong> (memeriksa apakah suatu kurva adalah fungsi) dan <strong>uji garis horizontal</strong> (memeriksa injektif, surjektif, dan bijektif).</p>
  <details>
  <summary><h3>A. Uji garis vertikal: memastikan kurva adalah sebuah fungsi</h3></summary>
  <p><strong>Catatan:</strong> Setiap garis tegak $x = c$ ($c \in A$) wajib memotong grafik di tepat satu titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan uji garis vertikal untuk membedakan kurva fungsi dari bukan fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potong $> 1$ titik: melanggar ketunggalan (bukan fungsi, contoh lingkaran $x^2+y^2=r^2$).</li>
    <li>Potong $0$ titik pada $c \in A$: tak terdefinisi di $c$ (bukan fungsi pada domain $A$).</li>
    <li>Potong tepat $1$ titik untuk semua $c \in A$: lulus uji fungsi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik $G \subseteq \mathbb{R}^2$ merepresentasikan fungsi atas domain $A$ jika dan hanya jika setiap garis vertikal $x = c$ ($c \in A$) beririsan dengan $G$ di tepat satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Geser penggaris vertikal dari kiri ke kanan melintasi seluruh domain $A$ sambil menghitung titik potong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Parabola tegak $y = x^2$ memotong setiap garis vertikal $x = c$ tepat sekali (fungsi!). Parabola tidur $x = y^2$ memotong garis $x = 4$ di $(4, 2)$ dan $(4, -2)$ (2 titik $\implies$ bukan fungsi $y = f(x)$!). Latihan: Apakah grafik $|y| = x$ merupakan fungsi $y = f(x)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva parametrik atau koordinat kutub.</p>
  <h4>Keterkaitan</h4>
  <p>Visualisasi Bab 1.B–C. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira garis vertikal hanya perlu dicek pada $x = 0$ saja.</p>
  </details>
  <details>
  <summary><h3>B. Uji garis horizontal untuk sifat injektif (maksimal 1 titik potong)</h3></summary>
  <p><strong>Catatan:</strong> Jika ada satu garis mendatar $y = d$ memotong grafik di $\ge 2$ titik, maka fungsi tidak injektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi ketidak-injektifan secara cepat dari grafik fungsi real.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap garis mendatar $y = d$ memotong grafik di paling banyak 1 titik $\iff$ injektif.</li>
    <li>Dua titik potong $(x_1, d)$ dan $(x_2, d)$ langsung menjadi bukti penyangkal $f(x_1)=f(x_2)$.</li>
    <li>Contoh: $y = x^2$ gagal di garis $y = 4$; $y = x^3$ lulus di semua garis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi real $f : A \to B$ bersifat injektif jika dan hanya jika setiap garis horizontal $y = d$ ($d \in B$) memotong grafik $f$ di <em>paling banyak</em> satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Geser penggaris horizontal dari bawah ke atas; berhenti dan nyatakan 'tidak injektif' begitu ada dua titik potong sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada grafik $f(x) = x^3 - x$, garis horizontal $y = 0$ memotong di tiga titik: $(-1, 0), (0, 0), (1, 0)$. Karena $> 1$ titik potong, $f$ tidak injektif. Latihan: Cek grafik $g(x) = |x - 2|$ terhadap garis horizontal $y = 3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Transformasi pergeseran grafik berada di cabang Calculus Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan visual Bab 5.A–C. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara uji garis vertikal (syarat fungsi) dan uji garis horizontal (syarat injektif).</p>
  </details>
  <details>
  <summary><h3>C. Uji garis horizontal untuk sifat surjektif (minimal 1 titik potong)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas uji garis horizontal: setiap garis mendatar di dalam kodomain $B$ wajib memotong grafik minimal 1 kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan makna 'paling banyak 1' (injektif) dari 'minimal 1' (surjektif) dan 'tepat 1' (bijektif).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Injektif: paling banyak $1$ titik potong ($\le 1$).</li>
    <li>Surjektif: minimal $1$ titik potong ($\ge 1$) untuk seluruh $d \in B$.</li>
    <li>Bijektif: tepat $1$ titik potong ($= 1$) untuk seluruh $d \in B$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi real $f : A \to B$, garis horizontal $y = d$ ($d \in B$) meleset tanpa memotong grafik berarti $d \notin f(A)$, sehingga $f$ tidak surjektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa seluruh rentang kodomain $B$ pada sumbu-$y$: adakah celah kosong atau asimtot mendatar yang tak pernah tersentuh?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f : \mathbb{R} \to \mathbb{R}, f(x) = 2^x$, seluruh garis $y = d$ dengan $d \le 0$ tidak memotong grafik (0 titik $\implies$ tidak surjektif). Namun tiap $y = d$ ($d > 0$) memotong tepat 1 kali (injektif!). Latihan: Jika kodomain diubah menjadi $(0, \infty)$, apakah $2^x$ lulus uji garis horizontal bijektif?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kekontinuan atau teorema nilai antara.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan uji visual Bab 5, 6, dan 7. (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek garis horizontal di $y > 0$ padahal kodomainnya adalah seluruh $\mathbb{R}$.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan uji grafik pada domain diskret dan loncatan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa grafik sebagai kurva utuh tidak berlaku bila domainnya $\mathbb{Z}$, serta titik berlubang mudah terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengetahui kapan uji grafik cukup sebagai intuisi dan kapan wajib kembali ke bukti aljabar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada $\mathbb{Z} \to \mathbb{Z}$, grafik berupa titik-titik terpisah, bukan kurva tersambung.</li>
    <li>Asimtot atau lubang tunggal (seperti $y=1$ pada $\frac{x+1}{x-2}$) sulit terlihat dengan mata telanjang.</li>
    <li>Skala grafik terbatas tidak memperlihatkan perilaku di $x$ sangat besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji garis horizontal memberikan bukti visual yang baik hanya untuk sketsa lengkap kurva; bukti matematis formal tetap bertumpu pada definisi aljabar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kembali titik ujung, titik lubang, dan perilaku $|x| \to \infty$ secara aljabar setelah melihat grafik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi $f : \mathbb{Z} \to \mathbb{Z}, f(n) = 2n$ tampak seperti garis lurus miring bila digambar menyambung, padahal untuk $d = 3$ (ganjil) tidak ada titik bulat $(n, 3)$ yang tersentuh! Latihan: Mengapa grafik komputer $g(x) = x + 0{,}001\sin(100x)$ bisa tampak injektif meski sebenarnya tidak?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis numerik perangkat lunak grafik.</p>
  <h4>Keterkaitan</h4>
  <p>Pengingat kehati-hatian menuju Bab 13 dan Bab 14. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan titik-titik fungsi berdomain $\mathbb{Z}$ menjadi garis utuh sehingga salah mengira surjektif.</p>
  </details>
  <details>
  <summary><h3>E. Membaca grafik fungsi sepotong-sepotong dan menentukan pembatasan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan grafik bercabang untuk melihat tepat di mana irisan horizontal mulai memotong dua cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pemotongan domain agar grafik fungsi bercabang lulus uji garis horizontal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tandai titik potong garis horizontal pada dua cabang berbeda.</li>
    <li>Pilih interval domain yang menghilangkan tumpang tindih sumbu-$y$.</li>
    <li>Cek titik bulat penuh ($\bullet$) vs. bulat kosong ($\circ$) pada batas cabang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik bulat penuh ($\bullet$) menyatakan nilai termasuk di dalam grafik dan dihitung sebagai titik potong garis horizontal; titik kosong ($\circ$) tidak dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri perhatian khusus pada garis mendatar yang tepat melewati batas sambungan cabang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f(x) = x$ ($x \le 1$) dan $f(x) = x + 1$ ($x > 1$). Garis $y = 1$ memotong $(1, 1)$ (penuh); garis $y = 1{,}5$ tidak memotong mana pun (loncat!). Jadi injektif, tetapi tidak surjektif pada $\mathbb{R}$. Latihan: Tentukan apakah grafik $g(x) = x^2$ ($x \ge 0$) dan $g(x) = -x^2$ ($x < 0$) lulus uji bijektif pada $\mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi Bab 5.E dan Bab 8.B–C.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 8 sebelum masuk himpunan berhingga. (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung titik bulat kosong ($\circ$) sebagai titik potong sah pada uji garis horizontal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Fungsi pada himpunan berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji perilaku khusus fungsi $f : A \to B$ ketika $A$ dan $B$ himpunan berhingga: syarat ukuran $|A|$ dan $|B|$, prinsip sarang merpati (<em>pigeonhole</em>), serta kesetaraan injektif, surjektif, dan bijektif saat $|A| = |B|$.</p>
  <details>
  <summary><h3>A. Hubungan ukuran $|A|$ dan $|B|$ terhadap keberadaan fungsi injektif/surjektif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kardinalitas domain dan kodomain sebagai filter cepat sebelum memeriksa rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu langsung menolak klaim injektif atau surjektif hanya dari perbandingan $|A|$ dan $|B|$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Agar ada fungsi injektif $A \to B$, wajib $|A| \le |B|$.</li>
    <li>Agar ada fungsi surjektif $A \to B$, wajib $|A| \ge |B|$.</li>
    <li>Agar ada fungsi bijektif $A \to B$, wajib $|A| = |B|$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan berhingga $A$ dan $B$: jika $|A| > |B|$ tidak ada fungsi injektif $A \to B$; jika $|A| < |B|$ tidak ada fungsi surjektif $A \to B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $|A|$ dan $|B|$ lebih dulu pada setiap soal himpunan berhingga!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mungkinkah ada fungsi injektif dari $A = \{1, 2, 3, 4\}$ ke $B = \{a, b, c\}$? Karena $|A| = 4 > 3 = |B|$, mustahil ada fungsi injektif! Mungkinkah ada fungsi surjektif dari $B$ ke $A$? Mustahil karena $|B| = 3 < 4 = |A|$. Latihan: Jika $|A| = 5$ dan $|B| = 8$, jenis sifat apa yang masih mungkin dimiliki $f : A \to B$?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk himpunan berhingga (tidak berlaku di himpunan tak hingga seperti $\mathbb{N}$!).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7.D ke Bab 10 (*Banyaknya fungsi*). (Sumber: Rosen 2019, Ch. 2.3; Ch. 6.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan ini pada himpunan tak hingga (mengira $f(n) = 2n$ di $\mathbb{N}$ tak bisa injektif tanpa surjektif).</p>
  </details>
  <details>
  <summary><h3>B. Prinsip sarang merpati (<em>pigeonhole principle</em>) dan non-injektif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan langsung antara $|A| > |B|$ dan jaminan minimal dua elemen domain berbagi keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai prinsip sarang merpati untuk membuktikan suatu fungsi berhingga tidak injektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen $A$ berperan sebagai merpati; elemen $B$ berperan sebagai sarang.</li>
    <li>Bila merpati lebih banyak daripada sarang ($|A| > |B|$), minimal satu sarang menampung $\ge 2$ merpati.</li>
    <li>Artinya terdapat $x_1 \neq x_2 \in A$ dengan $f(x_1) = f(x_2)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip Sarang Merpati: tidak ada fungsi injektif dari himpunan berhingga berunsur $m$ ke himpunan berhingga berunsur $n$ apabila $m > n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi siapa domain ($m$, objek) dan siapa kodomain ($n$, kategori); tunjukkan $m > n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kelompok 13 orang, pasti ada minimal 2 orang yang lahir di bulan yang sama ($f : \text{orang} \to \text{bulan}$, $|A|=13 > 12=|B|$). Latihan: Berapa minimal mahasiswa dalam satu kelas agar pasti ada 2 orang dengan huruf pertama nama yang sama (26 huruf)?</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip sarang merpati tergeneralisasi penuh berada di cabang Kombinatorika.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 9.A. (Sumber: Hammack 2018, Ch. 12.3; Rosen 2019, Ch. 6.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Terbalik menentukan mana objek ($A$) dan mana kategori/sarang ($B$).</p>
  </details>
  <details>
  <summary><h3>C. Teorema emas saat $|A| = |B|$ berhingga: injektif $\iff$ surjektif $\iff$ bijektif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa ketika domain dan kodomain berhingga berukuran sama, membuktikan injektif saja sudah menjamin surjektif!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan kesetaraan ini untuk menghemat separuh pekerjaan pembuktian pada himpunan berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $f$ injektif, maka $|f(A)| = |A| = |B|$; karena $f(A) \subseteq B$ berhingga, wajib $f(A) = B$ (surjektif!).</li>
    <li>Jika $f$ surjektif, $|B|$ elemen diisi oleh tepat $|A| = |B|$ panah $\implies$ tak mungkin ada yang ganda (injektif!).</li>
    <li>Peringatan: teorema ini <em>gagal</em> pada himpunan tak hingga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $A$ dan $B$ adalah himpunan berhingga dengan $|A| = |B|$, maka untuk setiap fungsi $f : A \to B$ berlaku: $f$ injektif $\iff$ $f$ surjektif $\iff$ $f$ bijektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dulu $|A| = |B| < \infty$; bila benar, cukup buktikan injektif (atau surjektif) lalu rujuk teorema ini untuk menyimpulkan bijektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f : \{0,1,2,3,4\} \to \{0,1,2,3,4\}, f(n) = (2n+1) \bmod 5$. Karena $|A| = |B| = 5$, cukup cek tak ada nilai kembar: $f(0)=1, f(1)=3, f(2)=0, f(3)=2, f(4)=4$ (injektif) $\implies$ otomatis surjektif dan bijektif! Latihan: Mengapa teorema ini gagal untuk $f : \mathbb{N} \to \mathbb{N}, f(n) = n + 1$?</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan khusus pada domain berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan permutasi/bijeksi di Bab 10. (Sumber: Hammack 2018, Ch. 12.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema ini pada $\mathbb{Z} \to \mathbb{Z}$ atau $\mathbb{R} \to \mathbb{R}$.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi permutasi pada satu himpunan berhingga ($f : A \to A$)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bijeksi dari himpunan berhingga ke dirinya sendiri sebagai pengacakan urutan (<em>permutasi</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca notasi pemetaan ulang elemen $A$ ke $A$ dan memverifikasi bijektivitasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permutasi $A$ = fungsi bijektif $f : A \to A$.</li>
    <li>Jumlah permutasi himpunan berunsur $n$ adalah $n!$.</li>
    <li>Contoh pergeseran siklik (Caesar cipher sederhana).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah <strong>permutasi</strong> dari himpunan berhingga $A$ adalah suatu fungsi bijektif $\sigma : A \to A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua baris: baris atas elemen asal $A$, baris bawah hasil $\sigma(a)$; pastikan baris bawah berisi tepat seluruh elemen $A$ tanpa ulangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $A = \{1, 2, 3\}$, pergeseran siklik $1 \mapsto 2, 2 \mapsto 3, 3 \mapsto 1$ adalah salah satu dari $3! = 6$ permutasi. Latihan: Tuliskan seluruh 6 permutasi dari $\{a, b, c\}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Teori grup simetri $S_n$ berada di cabang Aljabar Abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan Bab 10 (*Banyaknya fungsi bijektif*). (Sumber: Rosen 2019, Ch. 2.3; Ch. 6.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap fungsi $f : A \to A$ otomatis merupakan permutasi.</p>
  </details>
  <details>
  <summary><h3>E. Uji sifat pada fungsi aritmetika modulo ($n \mapsto an + b \bmod m$)</h3></summary>
  <p><strong>Catatan:</strong> Mengecek sifat fungsi linear pada himpunan $\mathbb{Z}_m = \{0, 1, \dots, m-1\}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan $an + b \bmod m$ menjadi bijeksi pada $\mathbb{Z}_m$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh $f(n) = 2n \bmod 4$ pada $\mathbb{Z}_4$: $0, 2, 0, 2$ (gagal!).</li>
    <li>Contoh $g(n) = 3n \bmod 4$ pada $\mathbb{Z}_4$: $0, 3, 2, 1$ (bijektif!).</li>
    <li>Pengamatan kunci: bijektif terjadi saat $a$ tidak berbagi faktor $>1$ dengan $m$ ($\gcd(a, m) = 1$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan linear $f(n) = (an + b) \bmod m$ pada $\mathbb{Z}_m$ bersifat bijektif jika dan hanya jika $\gcd(a, m) = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $m$ kecil, susun tabel nilai $n = 0, \dots, m-1$ lalu cek duplikat keluaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{Z}_6 = \{0,1,2,3,4,5\}$, $f(n) = (5n + 1) \bmod 6$ memberi keluaran $1, 0, 5, 4, 3, 2$ (semua unik $\implies$ bijektif karena $\gcd(5,6)=1$). Sebaliknya $g(n) = 2n \bmod 6$ memberi $0, 2, 4, 0, 2, 4$ (gagal karena $\gcd(2,6)=2$). Latihan: Uji apakah $h(n) = (3n + 2) \bmod 7$ bijektif pada $\mathbb{Z}_7$!</p>
  <h4>Batas Cakupan</h4>
  <p>Teori kongruensi dan algoritma Euclid penuh berada di cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi konkret Bab 9.C dan Bab 15. (Sumber: Rosen 2019, Ch. 4.1; Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap fungsi linear $an + b$ ($a \neq 0$) selalu bijektif pada $\mathbb{Z}_m$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Banyaknya fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung banyaknya fungsi $f : A \to B$ ketika $|A| = m$ dan $|B| = n$ untuk keempat jenis: seluruh fungsi ($n^m$), fungsi injektif ($P(n, m)$), fungsi bijektif ($n!$), dan pengantar fungsi surjektif.</p>
  <details>
  <summary><h3>A. Menghitung seluruh fungsi dari $A$ ke $B$ ($n^m$)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aturan perkalian untuk $m$ elemen domain yang masing-masing bebas memilih $n$ target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total fungsi $f : A \to B$ tanpa tertukar antara basis $n$ dan pangkat $m$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap elemen $a_1, \dots, a_m \in A$ punya tepat $n = |B|$ pilihan independen.</li>
    <li>Total fungsi $= \underbrace{n \cdot n \cdots n}_{m \text{ kali}} = n^m = |B|^{|A|}$.</li>
    <li>Hati-hati: $|A|$ ada di pangkat, $|B|$ ada di basis!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $|A| = m$ dan $|B| = n$, maka banyaknya seluruh fungsi $f : A \to B$ adalah $n^m = |B|^{|A|}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dulu siapa domain ($m$) dan siapa kodomain ($n$), lalu baca: 'tiap dari $m$ elemen punya $n$ pilihan' $\implies n^m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $|A| = 3, |B| = 2 \implies$ total fungsi $= 2^3 = 8$ (bukan $3^2 = 9$!). Uji kasus $A=\{1\}, B=\{a,b\}$: ada 2 fungsi ($1 \mapsto a$, $1 \mapsto b$), tepat $2^1 = 2$. Latihan: Berapa banyak fungsi dari $\{1, 2, 3, 4\}$ ke $\{x, y, z\}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prinsip perkalian umum secara mendalam (cabang Kombinatorika).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar seluruh Bab 10 dan Bab 15. (Sumber: Rosen 2019, Ch. 6.1; Hammack 2018, Ch. 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menghitung $m^n$ alih-alih $n^m$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung banyaknya fungsi injektif ($P(n, m) = \frac{n!}{(n-m)!}$)</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi jumlah pilihan target sebanyak $1$ untuk setiap elemen domain berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak fungsi injektif untuk $m \le n$ dan menyatakan $0$ untuk $m > n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen ke-1 punya $n$ pilihan; ke-2 punya $n-1$; ...; ke-$m$ punya $n-m+1$.</li>
    <li>Total $= n(n-1)\cdots(n-m+1) = \frac{n!}{(n-m)!}$ untuk $m \le n$.</li>
    <li>Jika $m > n$, banyak fungsi injektif $= 0$ (sesuai prinsip sarang merpati!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya fungsi injektif dari $A$ ($|A| = m$) ke $B$ ($|B| = n$) adalah $P(n, m) = \frac{n!}{(n-m)!}$ bila $m \le n$, dan $0$ bila $m > n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa lebih dulu apakah $m \le n$; jika ya, kalikan $m$ bilangan bulat menurun dimulai dari $n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $|A| = 3, |B| = 5 \implies$ banyak fungsi injektif $= 5 \cdot 4 \cdot 3 = 60$ dari total $5^3 = 125$ fungsi. Latihan: Berapa banyak fungsi injektif dari $\{a, b, c, d\}$ ke $\{1, 2, 3\}$ dan dari $\{1, 2, 3\}$ ke $\{a, b, c, d\}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Kombinatorika permutasi penuh ada di cabang Kombinatorika.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.A–B. (Sumber: Rosen 2019, Ch. 6.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $n(n-1)\cdots$ saat $m > n$ tanpa menyadari salah satu faktor menjadi $0$.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung banyaknya fungsi bijektif ($n!$ saat $m = n$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa fungsi bijektif adalah kasus khusus fungsi injektif ketika $|A| = |B| = n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total korespondensi satu-ke-satu antara dua himpunan berukuran sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $m \neq n$: banyak fungsi bijektif $= 0$.</li>
    <li>Jika $m = n$: banyak fungsi bijektif $= P(n, n) = n!$.</li>
    <li>Membandingkan $n!$ dengan $n^n$ untuk $n = 2, 3, 4$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya fungsi bijektif dari $A$ ($|A| = m$) ke $B$ ($|B| = n$) adalah $n!$ apabila $m = n$, dan $0$ apabila $m \neq n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $|A|$ dan $|B|$: bila berbeda langsung tulis $0$; bila sama hitung $n! = n(n-1)\cdots 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $|A| = |B| = 4$: total fungsi $= 4^4 = 256$; banyak bijeksi $= 4! = 24$ (hanya $9{,}375\%$ dari seluruh fungsi!). Latihan: Berapa banyak fungsi bijektif antara 5 kursi bernomor dan 5 peserta?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derangement (permutasi tanpa titik tetap).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9.C–D dengan Bab 10.B. (Sumber: Rosen 2019, Ch. 6.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira banyak bijeksi dari $A$ ke $B$ saat $|A|=|B|=4$ adalah $4^4$.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung fungsi surjektif untuk kasus kecil ($n = 2$ dan inklusi-eksklusi ringan)</h3></summary>
  <p><strong>Catatan:</strong> Mengurangkan fungsi yang melewatkan elemen kodomain dari total fungsi $n^m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak fungsi surjektif ke kodomain berukuran $2$ ($2^m - 2$) dan berukuran $3$ ($3^m - 3\cdot 2^m + 3$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kodomain $|B| = 2$: dari $2^m$ fungsi, buang $2$ fungsi konstan $\implies 2^m - 2$.</li>
    <li>Kodomain $|B| = 3$: pakai inklusi-eksklusi: $3^m - 3\cdot 2^m + 3$.</li>
    <li>Untuk $m < n$: banyak fungsi surjektif $= 0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $|A| = m \ge 2$ dan $|B| = 2$, banyaknya fungsi surjektif $A \to B$ adalah $2^m - 2$; untuk $|B| = 3$ adalah $3^m - 3\cdot 2^m + 3$ ($m \ge 3$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip komplemen: total fungsi $-$ fungsi yang gagal mencapai minimal 1 elemen kodomain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $|A| = 4, |B| = 2$: total $= 2^4 = 16$; buang 2 fungsi konstan $\implies 14$ fungsi surjektif. Untuk $|A| = 4, |B| = 3$: $3^4 - 3\cdot 2^4 + 3 = 81 - 48 + 3 = 36$ fungsi surjektif. Latihan: Hitung banyak fungsi surjektif untuk $|A| = 5, |B| = 2$ dan $|A| = 3, |B| = 3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus umum bilangan Stirling jenis kedua $n!\,S(m, n)$ dibahas penuh di cabang Kombinatorika.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar terukur tanpa melampaui batas cabang. (Sumber: Rosen 2019, Ch. 8.5–8.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Untuk $|B|=3$, menghitung $3^m - 3\cdot 2^m$ lalu lupa menambahkan kembali $+3$ fungsi konstan yang terkurangkan dua kali.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung kasus batas: domain kosong ($A = \emptyset$) dan kodomain kosong ($B = \emptyset$)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau aturan konsisten $n^0 = 1$ dan $0^m = 0$ ($m \ge 1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah fungsi pada himpunan kosong tanpa bingung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$f : \emptyset \to B$ (dengan $B$ apa pun): tepat $1$ fungsi (fungsi kosong $\emptyset$), bersifat injektif; surjektif hanya bila $B = \emptyset$.</li>
    <li>$f : A \to \emptyset$ dengan $A \neq \emptyset$: $0$ fungsi ($0^m = 0$).</li>
    <li>Keselarasan dengan $0^0 = 1$ di kombinatorika.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat tepat satu fungsi kosong $\emptyset : \emptyset \to B$ untuk setiap himpunan $B$, yang benar secara hampa sebagai fungsi injektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan kasus kosong langsung dengan aturan $n^m$: jika $m=0$ hasilnya $1$; jika $n=0$ dan $m > 0$ hasilnya $0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $A = \emptyset, B = \{1, 2\}$, ada tepat $2^0 = 1$ fungsi (yaitu $\emptyset$), ia injektif secara hampa dan tidak surjektif karena $1$ tak punya prapeta. Untuk $A = \{1\}, B = \emptyset$, ada $0^1 = 0$ fungsi. Latihan: Berapa banyak fungsi bijektif dari $\emptyset$ ke $\emptyset$?</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian batas logis sesuai tradisi teori himpunan klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep benar hampa Buku 11 dengan fungsi. (Sumber: Open Logic Project; Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis banyak fungsi $\emptyset \to \{1, 2\}$ adalah $0$.</p>
  </details>
  <details>
  <summary><h3>F. Tabel ringkasan penghitungan keempat jenis fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan satu tabel komparatif $m = |A|, n = |B|$ untuk rujukan cepat Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rumus hitung yang tepat dalam hitungan detik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua fungsi: $n^m$.</li>
    <li>Injektif: $\frac{n!}{(n-m)!}$ ($m \le n$), $0$ ($m > n$).</li>
    <li>Bijektif: $n!$ ($m = n$), $0$ ($m \neq n$). Surjektif: $0$ ($m < n$), $n!$ ($m = n$), $2^m-2$ ($n=2$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu berlaku ketaksamaan jumlah: $\text{bijektif} \le \min(\text{injektif}, \text{surjektif}) \le \text{total}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek hubungan $|A|$ dan $|B|$ dahulu: bila $m > n$ coret injektif & bijektif; bila $m < n$ coret surjektif & bijektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $|A| = 3, |B| = 3$: total $= 27$, injektif $= 6$, surjektif $= 6$, bijektif $= 6$. Latihan: Lengkapi keempat angka tersebut untuk $|A| = 4, |B| = 3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10 sebelum masuk fungsi khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama latihan Bab 15. (Sumber: Rosen 2019, Ch. 2.3; Ch. 6.1–6.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus saat $|A| = 3, |B| = 2$ sehingga menulis jumlah injektif $> 0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Fungsi khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sifat injektif, surjektif, dan bijektif pada lima fungsi khusus paling sering dipakai di logika dan ilmu komputer: fungsi identitas, fungsi konstan, nilai mutlak, fungsi lantai ($\lfloor x \rfloor$), dan fungsi atap ($\lceil x \rceil$).</p>
  <details>
  <summary><h3>A. Fungsi identitas ($\text{id}_A(x) = x$)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pemetaan paling sederhana dari $A$ ke $A$ yang selalu bijektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan fungsi identitas selalu bijektif pada himpunan apa pun (hingga maupun tak hingga).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: $\text{id}_A : A \to A, \text{id}_A(x) = x$.</li>
    <li>Injektif: $\text{id}_A(x_1) = \text{id}_A(x_2) \implies x_1 = x_2$.</li>
    <li>Surjektif: untuk tiap $y \in A$, pilih $x = y$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi identitas $\text{id}_A : A \to A$ memetakan setiap elemen $x \in A$ ke dirinya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah domain dan kodomain benar-benar identik (jika $f : A \to B$ dengan $A \subsetneq B$, itu disebut fungsi inklusi — injektif tetapi tak surjektif!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\text{id}_{\mathbb{R}}(x) = x$ adalah bijektif. Bandingkan dengan inklusi $\iota : \mathbb{Z} \to \mathbb{R}, \iota(n) = n$ yang injektif tetapi tidak surjektif karena $\frac{1}{2}$ tak punya prapeta bulat. Latihan: Apakah $\iota : \{1, 2\} \to \{1, 2, 3\}, \iota(x) = x$ bijektif?</p>
  <h4>Batas Cakupan</h4>
  <p>Peran identitas dalam komposisi $f \circ \text{id} = f$ berada di Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung Buku 30. (Sumber: Rosen 2019, Ch. 2.3; Hammack 2018, Ch. 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap fungsi berumus $f(x) = x$ pasti bijektif tanpa mengecek apakah domain = kodomain.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi konstan ($f(x) = c$)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kapan fungsi konstan bisa bersifat injektif atau surjektif (hanya pada domain/kodomain 1 elemen!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan sifat fungsi konstan pada berbagai ukuran domain dan kodomain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $|A| \ge 2$: pasti tidak injektif ($a_1 \neq a_2 \implies f(a_1) = c = f(a_2)$).</li>
    <li>Jika $|B| \ge 2$: pasti tidak surjektif (ada $b \neq c$ tanpa prapeta).</li>
    <li>Bila $|A| = 1$ dan $|B| = 1$: justru bijektif!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi konstan $f : A \to B$ dengan aturan $f(x) = c$ ($c \in B$ tetap) memetakan seluruh anggota domain ke satu titik tunggal $c$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ukuran $|A|$ dan $|B|$: bila keduanya $= 1$, bijektif; bila $> 1$, masing-masing sifat gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f : \mathbb{R} \to \{5\}, f(x) = 5$ bersifat <em>surjektif</em> tetapi tidak injektif! Sebaliknya $g : \{2\} \to \mathbb{R}, g(x) = 5$ bersifat <em>injektif</em> tetapi tidak surjektif! Latihan: Tentukan sifat $h : \{1\} \to \{7\}, h(1) = 7$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat pemetaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman tajam definisi Bab 5–7. (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal 'fungsi konstan selalu tidak injektif dan tidak surjektif' tanpa melihat ukuran $|A|$ dan $|B|$.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi nilai mutlak ($f(x) = |x|$) dan fungsi tanda</h3></summary>
  <p><strong>Catatan:</strong> Mengulas sifat pemetaan $|x|$ pada $\mathbb{R} \to \mathbb{R}$, $\mathbb{R} \to [0, \infty)$, dan $[0, \infty) \to [0, \infty)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis nilai mutlak pada berbagai pilihan domain dan kodomain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$|x| = x$ untuk $x \ge 0$, dan $|x| = -x$ untuk $x < 0$.</li>
    <li>Simetri $|-x| = |x|$ merusak injektivitas bila domain memuat $a$ dan $-a$ ($a \neq 0$).</li>
    <li>Range pada $\mathbb{R}$ adalah $[0, \infty)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi nilai mutlak adalah contoh utama fungsi genap ($f(-x) = f(x)$) yang berbentuk V pada grafik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keberadaan pasangan $(a, -a)$ di domain (untuk injektif) dan cek apakah kodomain memuat bilangan negatif (untuk surjektif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f : \mathbb{Z} \to \mathbb{N}_0, f(n) = |n|$ bersifat surjektif (untuk $y \ge 0$, pilih $x = y$) tetapi tidak injektif ($f(-3) = f(3) = 3$). Latihan: Tentukan sifat $g : (-\infty, 0] \to [0, \infty), g(x) = |x|$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pertidaksamaan nilai mutlak lanjutan dibahas di Aljabar Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh konkret Bab 3.B–C. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $|x|$ tidak pernah bisa menjadi bijektif pada domain mana pun.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi lantai ($\lfloor x \rfloor$) dan fungsi atap ($\lceil x \rceil$)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali dua fungsi tangga penting dari $\mathbb{R}$ ke $\mathbb{Z}$ dan memeriksa sifat injektif/surjektifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi $\lfloor x \rfloor$ dan $\lceil x \rceil$ (termasuk bilangan negatif!) serta membuktikan keduanya surjektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\lfloor x \rfloor$: bilangan bulat terbesar yang $\le x$ (contoh $\lfloor -2{,}3 \rfloor = -3$, bukan $-2$!).</li>
    <li>$\lceil x \rceil$: bilangan bulat terkecil yang $\ge x$ (contoh $\lceil -2{,}3 \rceil = -2$).</li>
    <li>Keduanya $\mathbb{R} \to \mathbb{Z}$ bersifat surjektif (pilih $x = y \in \mathbb{Z}$) tetapi tidak injektif ($\lfloor 1{,}2 \rfloor = \lfloor 1{,}8 \rfloor = 1$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi lantai memenuhi $\lfloor x \rfloor = n \iff n \le x < n + 1$; fungsi atap memenuhi $\lceil x \rceil = n \iff n - 1 < x \le n$ ($n \in \mathbb{Z}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bayangkan garis bilangan: lantai = geser ke <em>kiri</em> menuju bulat terdekat; atap = geser ke <em>kanan</em> menuju bulat terdekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\lfloor 3{,}7 \rfloor = 3$, $\lfloor -3{,}7 \rfloor = -4$, $\lceil 3{,}1 \rceil = 4$, $\lceil -3{,}1 \rceil = -3$. Prapeta $\lfloor \cdot \rfloor^{-1}(\{2\}) = [2, 3)$. Latihan: Tentukan sifat $f : \mathbb{R} \to \mathbb{R}, f(x) = \lfloor x \rfloor$ (perhatikan kodomainnya $\mathbb{R}$!)!</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas aljabar lanjut fungsi lantai/atap di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh kunci di Rosen Ch. 2.3. (Sumber: Rosen 2019, Ch. 2.3; UH ICS 141).</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $\lfloor -2{,}3 \rfloor$ menjadi $-2$ (salah: $-2 > -2{,}3$, seharusnya $-3$!).</p>
  </details>
  <details>
  <summary><h3>E. Fungsi karakteristik (indikator) suatu subhimpunan</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan $\chi_S : U \to \{0, 1\}$ sebagai jembatan antara teori himpunan dan fungsi biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan fungsi indikator bersifat surjektif atau injektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\chi_S(x) = 1$ jika $x \in S$, dan $0$ jika $x \notin S$.</li>
    <li>Surjektif $\iff S \neq \emptyset$ dan $S \neq U$.</li>
    <li>Menghubungkan konsep $2^{|U|}$ fungsi $U \to \{0, 1\}$ dengan banyak subhimpunan $U$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $S \subseteq U$, fungsi karakteristik $\chi_S : U \to \{0, 1\}$ bernilai $1$ pada anggota $S$ dan $0$ di luar $S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah $S$ kosong (selalu $0$) atau sama dengan semesta $U$ (selalu $1$); selain itu keduanya tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $U = \{1, 2, 3, 4\}, S = \{2, 4\}$. Maka $\chi_S(1)=0, \chi_S(2)=1, \chi_S(3)=0, \chi_S(4)=1$. Surjektif (0 dan 1 tercapai), tidak injektif ($|U|=4 > 2$). Latihan: Kapan $\chi_S$ pada $U = \{a, b\}$ bersifat bijektif?</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan kembali di rumpun Teori Himpunan dan Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 11 menghubungkan Bab 10.A ($2^m$) dengan himpunan bagian. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi indikator selalu surjektif untuk sembarang $S \subseteq U$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Fungsi dan relasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menegaskan posisi fungsi sebagai kasus khusus relasi biner $R \subseteq A \times B$: apa syarat tambahannya, bagaimana melihat fungsi pada matriks nol-satu, serta beda fungsi dari relasi ekuivalen.</p>
  <details>
  <summary><h3>A. Fungsi sebagai himpunan bagian khusus $A \times B$</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan relasi bebas $R \subseteq A \times B$ dengan relasi fungsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan tepat dua syarat relasi $R$ agar menjadi fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Total di kiri: $\forall a \in A\,\exists b \in B\,((a, b) \in R)$.</li>
    <li>Unik di kanan: $\forall a \in A\,\forall b_1, b_2 \in B\,(((a, b_1) \in R \land (a, b_2) \in R) \to b_1 = b_2)$.</li>
    <li>Banyak relasi $= 2^{mn}$ jauh lebih besar dari banyak fungsi $= n^m$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi $f : A \to B$ adalah relasi biner $R_f = \{(a, f(a)) \mid a \in A\} \subseteq A \times B$ yang memenuhi syarat total dan tunggal di domain $A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa seluruh pasangan $(a, b) \in R$: setiap $a \in A$ harus muncul tepat satu kali sebagai koordinat pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $|A|=2, |B|=2$, total relasi $= 2^{2\cdot 2} = 16$, sedangkan total fungsi hanya $2^2 = 4$, dan bijeksi hanya $2! = 2$. Latihan: Dari relasi $R = \{(1, x), (2, y), (3, x)\}$ pada $\{1,2,3\} \times \{x, y\}$, apakah $R$ sebuah fungsi?</p>
  <h4>Batas Cakupan</h4>
  <p>Teori relasi ekuivalen dan urutan parsial berada di buku relasi sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan rumpun relasi dengan Bab 1 dan Bab 10. (Sumber: Rosen 2019, Ch. 2.3; Ch. 9.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap relasi adalah fungsi atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>B. Mendeteksi fungsi, injektif, dan surjektif pada matriks relasi $0$–$1$</h3></summary>
  <p><strong>Catatan:</strong> Aturan baca baris dan kolom matriks ukuran $|A| \times |B|$ secara instan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan relasi langsung dari jumlah angka $1$ di tiap baris dan kolom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi: setiap <em>baris</em> memuat <strong>tepat satu</strong> angka $1$.</li>
    <li>Injektif: setiap <em>kolom</em> memuat <strong>paling banyak satu</strong> angka $1$.</li>
    <li>Surjektif: setiap <em>kolom</em> memuat <strong>minimal satu</strong> angka $1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada matriks relasi $M_R$ berukuran $m \times n$, $R$ adalah fungsi bijektif jika dan hanya jika $m = n$ dan $M_R$ adalah matriks permutasi (tepat satu angka $1$ di tiap baris dan kolom).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan baris demi baris (harus semua $= 1$ untuk fungsi), lalu jumlahkan kolom demi kolom (cek $\le 1$ atau $\ge 1$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks $2 \times 3$: baris 1 = `[0, 1, 0]`, baris 2 = `[1, 0, 0]`. Jumlah baris = `[1, 1]` (fungsi!). Jumlah kolom = `[1, 1, 0]` (semua $\le 1 \implies$ injektif; ada $0 \implies$ tidak surjektif!). Latihan: Tulis matriks $3 \times 3$ yang mewakili fungsi surjektif tetapi tidak injektif — mungkinkah?</p>
  <h4>Batas Cakupan</h4>
  <p>Aljabar matriks penuh berada di cabang Aljabar Linier.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan visual Bab 4.A–B. (Sumber: Rosen 2019, Ch. 9.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar memeriksa jumlah baris (syarat fungsi) dengan jumlah kolom (syarat injektif/surjektif).</p>
  </details>
  <details>
  <summary><h3>C. Relasi kebalikan ($R^{-1}$) vs. fungsi invers</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap relasi selalu memiliki relasi kebalikan $R^{-1}$, tetapi tidak selalu berupa fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek apakah $R^{-1}$ dari sebuah fungsi $f$ juga merupakan fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$R^{-1} = \{(b, a) \mid (a, b) \in R\} \subseteq B \times A$.</li>
    <li>Membalik matriks $M_R$ berarti melakukan transpos $M_R^T$.</li>
    <li>$R_f^{-1}$ menjadi fungsi jika dan hanya jika $f$ bijektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi kebalikan $R^{-1}$ selalu terdefinisi bagi setiap relasi $R$, sedangkan fungsi invers $f^{-1}$ hanya terdefinisi bila $R_f^{-1}$ memenuhi syarat total dan tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tukar posisi $(a, b) \mapsto (b, a)$ pada seluruh pasangan, lalu uji syarat fungsi terhadap himpunan $B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f = \{(1, a), (2, a)\}$ dari $\{1, 2\} \to \{a, b\}$. Relasi kebalikannya $R_f^{-1} = \{(a, 1), (a, 2)\}$ tetap sah sebagai relasi, tetapi gagal sebagai fungsi ($a$ bercabang dua dan $b$ kosong). Latihan: Tuliskan $R_g^{-1}$ untuk $g = \{(1, x), (2, y)\}$ dari $\{1,2\} \to \{x, y\}$ dan cek apakah ia fungsi!</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur aljabar fungsi invers menjadi milik penuh Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang Bab 7.E. (Sumber: Hammack 2018, Ch. 12.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap invers dari relasi fungsi selalu otomatis merupakan fungsi.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan sifat fungsi dari sifat relasi (refleksif, simetris, transitif)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu fungsi $f : A \to A$ dapat diperiksa sebagai relasi, tetapi sifat fungsi dan relasi berbeda makna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan 'fungsi identitas' dari 'relasi refleksif' serta mengenali kapan fungsi bersifat simetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi refleksif pada $A$ hanya mungkin satu: fungsi identitas $\text{id}_A$.</li>
    <li>Fungsi simetris ($f(a)=b \implies f(b)=a$) ekuivalen dengan $f(f(a))=a$ (involusi!).</li>
    <li>Fungsi transitif ($f(a)=b, f(b)=c \implies f(a)=c$) berarti $f(f(a))=f(a)$ (idempoten).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika fungsi $f : A \to A$ dipandang sebagai relasi $R_f$, syarat refleksif memaksa $(a, a) \in R_f$ untuk semua $a \in A$, yang berarti $f = \text{id}_A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan setiap sifat relasi menggunakan $(a, b) \in R_f \iff f(a) = b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f : \mathbb{R} \to \mathbb{R}, f(x) = -x$ bersifat simetris sebagai relasi karena jika $y = -x$, maka $x = -y$ (juga $f(y) = x$). Sebaliknya $g(x) = x + 1$ tidak simetris karena $g(1) = 2$ tetapi $g(2) = 3 \neq 1$. Latihan: Tunjukkan bahwa satu-satunya fungsi refleksif pada $A = \{1, 2, 3\}$ adalah $\text{id}_A$!</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis ringan pembanding relasi dan fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 12 (relasi) ke Buku 29. (Sumber: Hammack 2018, Ch. 11–12).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap fungsi injektif otomatis simetris sebagai relasi.</p>
  </details>
  <details>
  <summary><h3>E. Membaca relasi '$x$ berpasangan dengan $y$' dalam soal kontekstual</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah relasi sehari-hari (orang–tanggal lahir, orang–nomor telepon, buku–penulis) merupakan fungsi dan apa sifatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan relasi kehidupan nyata dengan alasan yang tegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orang $\to$ tanggal lahir: fungsi (setiap orang punya tepat 1 tanggal lahir), tak injektif (bisa sama).</li>
    <li>Orang $\to$ nomor telepon: belum tentu fungsi (bisa punya 0 atau 2 nomor).</li>
    <li>Buku tunggal ber-ISBN $\to$ ISBN: bijektif pada daftar buku terdaftar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menjadi model fungsi yang sah, sebuah aturan dunia nyata harus menjamin ketiadaan kasus '0 keluaran' dan '2 keluaran sekaligus'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan dua pertanyaan uji: (1) adakah anggota domain yang tak punya? (2) adakah yang punya lebih dari satu?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemetaan dari warga dewasa Indonesia ke NIK (nomor induk kependudukan) dirancang sebagai fungsi <em>injektif</em> (tidak ada dua warga berbagi NIK sama) dan tidak surjektif ke seluruh 16-digit angka. Latihan: Tentukan apakah pemetaan dari 'buku' ke 'pengarang' selalu merupakan fungsi!</p>
  <h4>Batas Cakupan</h4>
  <p>Jembatan menuju Bab 16 (*Fungsi dalam kehidupan*).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum audit kesalahan Bab 13. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai relasi 'orang $\to$ nomor telepon' pasti fungsi tanpa memperhitungkan orang tanpa ponsel atau pemilik dua nomor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan paling sering muncul saat mempelajari sifat fungsi: tertukar injektif vs. fungsi, melupakan kodomain saat menguji surjektif, mengabaikan akar $\pm$, salah arah uji garis, dan salah basis pangkat saat menghitung banyak fungsi.</p>
  <details>
  <summary><h3>A. Tertukar definisi fungsi dengan definisi injektif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan '$a_1 = a_2 \to f(a_1) = f(a_2)$' (syarat fungsi) dari '$f(a_1) = f(a_2) \to a_1 = a_2$' (syarat injektif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu langsung mengenali penukaran kedua implikasi tersebut dalam bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi: 1 masukan $\implies$ tepat 1 keluaran (arah $x \to y$).</li>
    <li>Injektif: 1 keluaran $\implies$ paling banyak 1 masukan (arah $y \to x$).</li>
    <li>Keduanya adalah konvers satu sama lain!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat <em>well-defined</em> (fungsi) dan syarat injektif merupakan konvers satu sama lain: $(x_1 = x_2 \to f(x_1) = f(x_2))$ vs. $(f(x_1) = f(x_2) \to x_1 = x_2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dulu arah panah implikasi di kertas: mulai dari $x_1 = x_2$ berarti sedang menguji fungsi; mulai dari $f(x_1) = f(x_2)$ berarti sedang menguji injektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seseorang 'membuktikan' $f(x) = x^2$ injektif dengan menulis 'jika $x_1 = x_2$, maka $x_1^2 = x_2^2$, jadi injektif' — itu salah! Ia hanya membuktikan $f$ terdefinisi baik, bukan injektif. Latihan: Perbaiki pernyataan tersebut menjadi uji injektif yang benar lalu tunjukkan di mana gagalnya!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang seluruh Buku 04 tentang konvers.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 04 dengan Bab 1.B dan Bab 5.A. (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai bukti injektif dengan kalimat 'Misalkan $x_1 = x_2$'.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan domain/kodomain saat menguji sifat surjektif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu rumus aljabar bisa surjektif di $\mathbb{R}$ tetapi gagal di $\mathbb{Z}$ atau $\mathbb{N}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi langkah surjektif yang lupa memeriksa $x \in A$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $x = \frac{y+1}{2}$ tidak selalu bulat ketika $A = \mathbb{Z}$.</li>
    <li>Rumus $x = \sqrt{y}$ tidak terdefinisi real ketika $y < 0$.</li>
    <li>Rumus $f(x) = x^2$ gagal surjektif bila kodomain $\mathbb{R}$, lulus bila $[0, \infty)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti surjektif wajib memverifikasi baik persamaan $f(x) = y$ <em>maupun</em> keanggotaan saksi $x \in A$ untuk setiap $y \in B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan tanda cek ganda setiap kali selesai memilih saksi $x$: (1) apakah $x \in A$? (2) apakah $f(x) = y$?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f : \mathbb{N} \to \mathbb{N}, f(n) = n + 1$, menulis 'pilih $x = y - 1$' gagal saat $y = 1$ karena $x = 0 \notin \mathbb{N}$ (dengan $\mathbb{N} = \{1, 2, \dots\}$). Jadi tidak surjektif! Latihan: Temukan cacat pada klaim '$g : \mathbb{Z} \to \mathbb{Z}, g(n) = 2n$ surjektif karena $x = y/2$ memenuhi $2(y/2) = y$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi Bab 3.D dan Bab 6.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari kesalahan fatal pada Bab 14. (Sumber: Rosen 2019, Ch. 2.3; UH ICS 141).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah melakukan substitusi aljabar $f(x(y)) = y$ tanpa memeriksa apakah $x(y)$ berada di dalam domain $A$.</p>
  </details>
  <details>
  <summary><h3>C. Menarik akar genap atau membagi nol saat membuktikan injektif</h3></summary>
  <p><strong>Catatan:</strong> Menangkap kesalahan aljabar halus seperti $x_1^2 = x_2^2 \implies x_1 = x_2$ dan pencoretan faktor $(x_1 - x_2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki langkah aljabar yang menyembunyikan akar negatif atau solusi tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$x_1^2 = x_2^2 \implies |x_1| = |x_2| \implies x_1 = \pm x_2$ (bukan hanya $x_1 = x_2$!).</li>
    <li>Mencoret $(x_1 - x_2)$ tanpa alasan gagal bila $x_1 = x_2$ belum dijamin.</li>
    <li>Pada $x_1^2 - x_2^2 = 0$, faktorkan menjadi $(x_1 - x_2)(x_1 + x_2) = 0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah $x_1^2 = x_2^2 \implies x_1 = x_2$ sah hanya jika seluruh domain $A$ bertanda seragam (semuanya $\ge 0$ atau semuanya $\le 0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan membagi dengan $(x_1 - x_2)$; pindahkan semua suku ke satu sisi lalu faktorkan menjadi $= 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f(x) = x^2 - 2x$: dari $x_1^2 - 2x_1 = x_2^2 - 2x_2$, pindahkan ke kiri: $(x_1^2 - x_2^2) - 2(x_1 - x_2) = 0 \implies (x_1 - x_2)(x_1 + x_2 - 2) = 0$. Muncul cabang kedua $x_1 + x_2 = 2$ (misal $x_1=0, x_2=2$) yang langsung memberi penyangkal ketidak-injektifan! Latihan: Faktorkan $f(x_1) = f(x_2)$ untuk $f(x) = x^3 - x$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketelitian manipulasi persamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 5.B–C. (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $x_1^2 = x_2^2$ otomatis menghasilkan $x_1 = x_2$ di seluruh $\mathbb{R}$.</p>
  </details>
  <details>
  <summary><h3>D. Mengira $|A| = |B|$ menjamin bijektif atau domain tak hingga berlaku sama</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit dua kesalahan terkait kardinalitas himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan aturan himpunan berhingga dari perilaku himpunan tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan 1: '$|A| = |B| = 3$, maka $f : A \to B$ pasti bijektif' (salah: fungsi konstan $f(x) = b_1$ bukan bijektif!).</li>
    <li>Kesalahan 2: 'karena $f : \mathbb{N} \to \mathbb{N}$ injektif, maka otomatis surjektif' (salah: $f(n) = n + 1$ injektif tetapi tidak surjektif!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema kesetaraan injektif $\iff$ surjektif $\iff$ bijektif mensyaratkan sekaligus $|A| = |B|$ <em>dan</em> $A, B$ berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum memakai teorema Bab 9.C, pastikan tiga syarat tertulis: (1) $A$ berhingga, (2) $B$ berhingga, (3) $|A| = |B|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f : \mathbb{N} \to \mathbb{N}, f(n) = n^2$ adalah injektif (pada $\mathbb{N}=\{1,2,\dots\}$) tetapi tidak surjektif (misal $2, 3, 5$ tak punya akar asli). Latihan: Berikan satu contoh fungsi dari $\{1, 2, 3\}$ ke $\{1, 2, 3\}$ yang tidak injektif maupun surjektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dedekind-infinite secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang syarat Bab 9.C. (Sumber: Hammack 2018, Ch. 12.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamaratakan sifat himpunan berhingga ke $\mathbb{N}$ atau $\mathbb{Z}$.</p>
  </details>
  <details>
  <summary><h3>E. Salah basis pangkat saat menghitung banyak fungsi ($m^n$ vs. $n^m$)</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kesalahan paling klasik pada soal kombinatorika fungsi berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu langsung mengecek rumus memakai uji cepat $|A| = 1, |B| = 2$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji cepat: $A = \{1\}, B = \{a, b\}$. Jelas ada $2$ fungsi ($1 \mapsto a, 1 \mapsto b$).</li>
    <li>Rumus benar $|B|^{|A|} = 2^1 = 2$ (bukan $1^2 = 1$).</li>
    <li>Cara ingat: '<strong>Kodomain pangkat Domain</strong>'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak fungsi $f : A \to B$ adalah $|B|^{|A|}$ karena setiap anggota domain memilih bebas satu anggota kodomain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila ragu di tengah ujian, uji dengan $|A| = 1$ dan $|B| = 3$ — harus keluar angka $3$, bukan $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak fungsi dari 2 tombol ke 5 warna lampu adalah $5^2 = 25$ (bukan $2^5 = 32$!). Latihan: Gunakan uji cepat untuk memastikan banyak fungsi dari $\{a, b, c\}$ ke $\{0, 1\}$ adalah $8$, bukan $9$!</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi Bab 10.A.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup audit kesalahan sebelum Bab 14–15. (Sumber: Rosen 2019, Ch. 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira domain selalu menjadi basis pangkat karena disebut lebih dahulu di kalimat '$A$ ke $B$'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan menentukan sifat fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab latihan bertahap ini menguji kemampuan membuktikan atau membantah sifat injektif, surjektif, dan bijektif pada fungsi himpunan berhingga, $\mathbb{Z}$, $\mathbb{R}$, fungsi rasional, dan fungsi lantai/mutlak.</p>
  <details>
  <summary><h3>A. Latihan fungsi linear pada $\mathbb{R}$, $\mathbb{Q}$, dan $\mathbb{Z}$</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan fungsi berbentuk $ax + b$ di tiga himpunan bilangan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kuadran sifat dengan bukti aljabar atau contoh penyangkal yang tegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $f : \mathbb{R} \to \mathbb{R}, f(x) = 5x - 3$.</li>
    <li>Soal 2: $g : \mathbb{Z} \to \mathbb{Z}, g(n) = 5n - 3$.</li>
    <li>Soal 3: $h : \mathbb{Z} \to \mathbb{Z}, h(n) = 1 - n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi linear $an + b$ pada $\mathbb{Z} \to \mathbb{Z}$ bersifat bijektif jika dan hanya jika $a = 1$ atau $a = -1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek injektif terlebih dahulu (selalu ya untuk $a \neq 0$), lalu cek apakah $\frac{y - b}{a}$ selalu berada di domain $A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 2: Injektif ($5n_1-3 = 5n_2-3 \implies n_1 = n_2$), tetapi tidak surjektif karena untuk $y = 0 \in \mathbb{Z}$, $5n - 3 = 0 \implies n = \frac{3}{5} \notin \mathbb{Z}$. Latihan: Buktikan Soal 1 dan Soal 3 sama-sama bijektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang vektor.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 3.D, 5, 6, dan 7. (Sumber: UH ICS 141, Section 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan Soal 2 surjektif hanya karena koefisien $5 \neq 0$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan fungsi kuadrat dan kubik pada berbagai domain</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengaruh pembatasan domain dan kodomain terhadap sifat $x^2$ dan $x^3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan klasifikasi lengkap untuk 4 variasi polinomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $f : \mathbb{R} \to \mathbb{R}, f(x) = x^3 + 2$.</li>
    <li>Soal 2: $g : \mathbb{Z} \to \mathbb{Z}, g(n) = n^3 + 2$.</li>
    <li>Soal 3: $h : [0, \infty) \to [1, \infty), h(x) = x^2 + 1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $x^3$ selalu injektif pada seluruh $\mathbb{R}$ maupun $\mathbb{Z}$, tetapi hanya surjektif ketika domain mencakup akar pangkat tiga (seperti $\mathbb{R}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $x^3 + c$ injektif: $x_1^3 = x_2^3 \implies x_1 = x_2$ (pangkat ganjil menjaga tanda!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 2: Injektif, tetapi tidak surjektif karena untuk $y = 4 \in \mathbb{Z}$, $n^3 = 2$ tidak memiliki solusi bulat. Contoh Soal 3: bijektif (untuk $y \ge 1$, pilih $x = \sqrt{y-1} \ge 0$). Latihan: Tentukan sifat $p : \mathbb{R} \to \mathbb{R}, p(x) = x^3 - x$!</p>
  <h4>Batas Cakupan</h4>
  <p>Polinomial derajat $\ge 4$ tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 3.B–C dan Bab 5–7. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $n^3 + 2$ pada $\mathbb{Z}$ surjektif karena $x^3 + 2$ pada $\mathbb{R}$ bijektif.</p>
  </details>
  <details>
  <summary><h3>C. Latihan fungsi rasional dan penyesuaian domain/kodomain</h3></summary>
  <p><strong>Catatan:</strong> Mencari titik terlarang domain dan titik bolong kodomain pada fungsi pecahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah fungsi rasional menjadi bijektif lewat penghapusan tepat dua titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $f(x) = \frac{2x+3}{x-1}$.</li>
    <li>Soal 2: $g(x) = \frac{x}{x^2+1}$ pada $\mathbb{R} \to \mathbb{R}$.</li>
    <li>Soal 3: $h(x) = \frac{x^2+1}{x^2+2}$ pada $\mathbb{R} \to \mathbb{R}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi homografis $f(x) = \frac{ax+b}{cx+d}$ ($ad - bc \neq 0, c \neq 0$), domain maksimal adalah $\mathbb{R}\setminus\{-d/c\}$ dan range adalah $\mathbb{R}\setminus\{a/c\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada Soal 2–3, uji pasangan $x$ dan $1/x$ atau $x$ dan $-x$ untuk mendeteksi ketidak-injektifan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 3: Tidak injektif ($h(-1) = \frac{2}{3} = h(1)$). Tidak surjektif karena $h(x) = 1 - \frac{1}{x^2+2} \in [\frac{1}{2}, 1)$ sehingga $y_0 = 0$ tak tercapai. Latihan: Tentukan domain & kodomain agar Soal 1 bijektif, lalu buktikan!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas limit asimtot secara kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 6.D dan Bab 5.B. (Sumber: UH ICS 141, Section 2.3, p. 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah $ad - bc = 0$ (bila $0$, fungsi menjadi konstan!).</p>
  </details>
  <details>
  <summary><h3>D. Latihan fungsi lantai, atap, mutlak, dan <em>piecewise</em></h3></summary>
  <p><strong>Catatan:</strong> Menguji kepekaan pada fungsi non-linear dan fungsi tangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan fungsi lantai, atap, dan fungsi bercabang dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $f : \mathbb{R} \to \mathbb{Z}, f(x) = \lceil x \rceil$.</li>
    <li>Soal 2: $g : \mathbb{R} \to \mathbb{R}, g(x) = \lfloor x \rfloor$.</li>
    <li>Soal 3: $h : \mathbb{Z} \to \mathbb{Z}, h(n) = n + 1$ ($n$ genap) dan $n - 1$ ($n$ ganjil).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi bercabang yang memetakan dua himpunan saling lepas secara bijektif ke dua himpunan saling lepas akan menghasilkan fungsi bijektif global.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada Soal 3, cek hasil untuk $n = 0, 1, 2, 3, -1, -2$ untuk melihat pola tukar pasangan $(2k, 2k+1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 3: Genap dipetakan ke ganjil ($2k \mapsto 2k+1$), ganjil ke genap ($2k+1 \mapsto 2k$). Tidak ada tabrakan dan tiap bilangan bulat punya prapeta unik $\implies$ bijektif! Latihan: Tentukan sifat Soal 1 dan Soal 2!</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan langsung Bab 5.E dan Bab 11.C–D.</p>
  <h4>Keterkaitan</h4>
  <p>Sumber: Rosen 2019, Ch. 2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut $g : \mathbb{R} \to \mathbb{R}, g(x) = \lfloor x \rfloor$ surjektif karena lupa kodomainnya $\mathbb{R}$ (bukan $\mathbb{Z}$!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan fungsi pada himpunan berhingga dan aritmetika modulo</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teorema Bab 9.C dan tabel modulo untuk membuktikan bijektif secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan sifat fungsi pada $\mathbb{Z}_m$ tanpa salah hitung sisa bagi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $f : \mathbb{Z}_5 \to \mathbb{Z}_5, f(n) = (3n + 1) \bmod 5$.</li>
    <li>Soal 2: $g : \mathbb{Z}_6 \to \mathbb{Z}_6, g(n) = (4n + 2) \bmod 6$.</li>
    <li>Soal 3: $h : \mathbb{Z}_5 \to \mathbb{Z}_5, h(n) = n^2 \bmod 5$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan berhingga berukuran sama $\mathbb{Z}_m$, cukup temukan satu pasangan kembar untuk menyimpulkan gagal bijektif, atau pastikan semua nilai unik untuk menyimpulkan bijektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris keluaran untuk $n = 0, 1, \dots, m-1$ secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 3: $h(0)=0, h(1)=1, h(2)=4, h(3)=4, h(4)=1$. Karena $h(1)=h(4)=1$, tidak injektif dan otomatis tidak surjektif (angka $2, 3$ tak tercapai!). Latihan: Kerjakan Soal 1 dan Soal 2!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas residu kuadratik lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 14. (Sumber: Rosen 2019, Ch. 2.3; Ch. 4.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sisa bagi $3(2)+1 \bmod 5$ tanpa memeriksa duplikat seluruh baris.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan menghitung banyak fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab latihan ini memantapkan penghitungan banyaknya total fungsi, fungsi injektif, fungsi bijektif, dan fungsi surjektif pada himpunan berhingga, termasuk soal bersyarat khusus.</p>
  <details>
  <summary><h3>A. Latihan dasar: menghitung keempat jumlah untuk pasangan $(m, n)$</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan langsung tabel rumus Bab 10.F tanpa tertukar basis dan pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi keempat nilai (total, injektif, surjektif, bijektif) secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: $|A| = 3, |B| = 4$.</li>
    <li>Kasus 2: $|A| = 4, |B| = 2$.</li>
    <li>Kasus 3: $|A| = 4, |B| = 4$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $|A| = m, |B| = n$: total $= n^m$, injektif $= P(n, m)$ (atau $0$), bijektif $= n!$ (jika $m=n$, selain itu $0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $m = \dots, n = \dots$ di baris pertama setiap jawaban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Kasus 1 ($m=3, n=4$): total $= 4^3 = 64$; injektif $= 4\cdot 3\cdot 2 = 24$; surjektif $= 0$ ($m < n$); bijektif $= 0$. Latihan: Lengkapi keempat angka untuk Kasus 2 dan Kasus 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya himpunan berhingga kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 10.A–F. (Sumber: Rosen 2019, Ch. 6.1–6.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menghitung $3^4 = 81$ pada Kasus 1.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menghitung fungsi surjektif untuk $|B| = 2$ dan $|B| = 3$</h3></summary>
  <p><strong>Catatan:</strong> Melatih rumus komplemen $2^m - 2$ dan inklusi-eksklusi $3^m - 3\cdot 2^m + 3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak surjeksi ke 2 atau 3 elemen kodomain dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $|A| = 5, |B| = 2$.</li>
    <li>Soal 2: $|A| = 5, |B| = 3$.</li>
    <li>Soal 3: $|A| = 6, |B| = 2$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $m \ge 3$ dan $n = 3$, banyak surjeksi adalah $3^m - \binom{3}{1}2^m + \binom{3}{2}1^m = 3^m - 3\cdot 2^m + 3$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek hasil dengan kasus uji kecil $m = 3, n = 3$: $27 - 24 + 3 = 6 = 3!$ (cocok!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 2 ($m=5, n=3$): $3^5 - 3\cdot 2^5 + 3 = 243 - 96 + 3 = 150$ fungsi surjektif (dari total $243$ fungsi!). Latihan: Hitung Soal 1 dan Soal 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus umum inklusi-eksklusi untuk $n \ge 4$.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 10.D. (Sumber: Rosen 2019, Ch. 8.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambah kembali $+3$ di akhir rumus inklusi-eksklusi $|B| = 3$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan fungsi dengan satu nilai tetap ($f(a_1) = b_1$)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aturan perkalian untuk fungsi yang sebagian keluarannya sudah dikunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurangi ukuran domain (dan kodomain jika injektif/bijektif) sesuai syarat yang dikunci.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Total fungsi $A \to B$ dengan $f(a_1) = b_1$: $n^{m-1}$.</li>
    <li>Injektif dengan $f(a_1) = b_1$: $P(n-1, m-1)$ (karena $b_1$ tak boleh dipilih lagi!).</li>
    <li>Bijektif ($m=n$) dengan $f(a_1) = b_1$: $(n-1)!$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap penetapan tetap $f(a_1) = b_1$ menurunkan jumlah elemen domain bebas sebesar $1$; pada fungsi injektif/bijektif, ia juga menurunkan jumlah target tersedia sebesar $1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan elemen yang sudah dikunci, lalu hitung banyak fungsi pada sisa himpunan $A' = A \setminus \{a_1\}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A = \{1, 2, 3, 4\}, B = \{a, b, c, d, e\}$ ($m=4, n=5$) dengan syarat $f(1) = a$. Total fungsi $= 5^3 = 125$. Injektif $= 4 \cdot 3 \cdot 2 = 24$. Latihan: Jika $A = B = \{1, 2, 3, 4, 5\}$ dengan syarat $f(1) = 1$ dan $f(2) = 2$, berapa banyak bijeksi yang mungkin?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya syarat nilai tetap sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.B–C. (Sumber: Rosen 2019, Ch. 6.1–6.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Pada fungsi injektif dengan $f(a_1) = b_1$, tetap memakai $n$ sebagai pilihan pertama untuk $a_2$ padahal $b_1$ sudah terpakai.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menghitung fungsi naik tegas $f : \{1, \dots, m\} \to \{1, \dots, n\}$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fungsi naik tegas dengan pemilihan $m$ angka berbeda dari $n$ angka ($\binom{n}{m}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak fungsi naik tegas tanpa mengurutkan manual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap pilihan subhimpunan $m$ elemen dari $B$ menentukan <em>tepat satu</em> urutan naik tegas!</li>
    <li>Banyak fungsi naik tegas $= \binom{n}{m}$ (untuk $m \le n$).</li>
    <li>Bandingkan dengan injektif: $P(n, m) = m! \cdot \binom{n}{m}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena urutan keluaran sudah terkunci naik tegas ($f(1) < f(2) < \dots < f(m)$), banyak fungsi naik tegas sama dengan banyak cara memilih $m$ elemen berbeda dari $n$ elemen kodomain tanpa memperhatikan urutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dulu $m \le n$; lalu hitung $\binom{n}{m} = \frac{n!}{m!(n-m)!}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A = \{1, 2, 3\}, B = \{1, 2, 3, 4, 5\}$: banyak fungsi injektif $= 60$, sedangkan banyak fungsi naik tegas hanya $\binom{5}{3} = 10$. (Tepat $60 / 3! = 10$!). Latihan: Berapa banyak fungsi naik tegas dari $\{1, 2\}$ ke $\{1, 2, 3, 4\}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar ringan kombinatorika fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5.D (monoton tegas) dengan Bab 10.B. (Sumber: Rosen 2019, Ch. 6.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap fungsi injektif otomatis naik tegas sehingga menjawab $P(n, m)$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeriksa konsistensi jumlah dan kasus nol</h3></summary>
  <p><strong>Catatan:</strong> Uji kewajaran akhir: memastikan tidak ada angka mustahil (seperti jumlah bijeksi $>$ jumlah injektif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit hasil hitungan kombinatorika fungsi secara cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: $0 \le \text{injektif} \le \text{total}$.</li>
    <li>Cek 2: $0 \le \text{surjektif} \le \text{total}$.</li>
    <li>Cek 3: bila $m \neq n$, bijektif wajib $= 0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi bijektif adalah irisan dari himpunan fungsi injektif dan himpunan fungsi surjektif, sehingga jumlahnya tidak pernah melampaui keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip cek batas ini setiap selesai menjawab soal hitung Bab 15.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jawaban seorang siswa '$|A|=3, |B|=4$: injektif $= 64$, total $= 24$' langsung terdeteksi salah karena injektif tak mungkin melebihi total! Latihan: Tentukan berapa banyak fungsi bijektif dari $\{1,2,3\}$ ke $\{a,b\}$ dan jelaskan dalam 1 kalimat!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 16 (*Fungsi dalam kehidupan*). (Sumber: Rosen 2019, Ch. 6.1–6.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah jawaban sesuai dengan ketaksamaan $\text{bijektif} \le \min(\text{injektif}, \text{surjektif}) \le \text{total}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Fungsi dalam kehidupan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengidentifikasi fungsi injektif, surjektif, dan bijektif di dalam sistem sehari-hari: identitas unik, penyandian pesan, penomoran kursi, tarif parkir bertingkat, dan fungsi ringkasan (<em>hash</em>).</p>
  <details>
  <summary><h3>A. Identitas unik (NIK, NIM, nomor paspor) sebagai fungsi injektif</h3></summary>
  <p><strong>Catatan:</strong> Alasan sistem administrasi wajib menjamin tidak ada dua orang berbagi satu nomor identitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa nomor identitas bersifat injektif tetapi tidak surjektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Injektif: $p_1 \neq p_2 \implies \text{ID}(p_1) \neq \text{ID}(p_2)$ (anti-duplikasi!).</li>
    <li>Tidak surjektif: tidak semua kombinasi digit angka sudah dipakai oleh orang nyata.</li>
    <li>Dampak jika gagal injektif: tabrakan data dua warga berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci primer (<em>primary key</em>) dalam pendataan adalah pemetaan injektif dari himpunan entitas ke himpunan kode pengenal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua arah: (1) mungkinkah dua orang bernomor sama? (tidak $\implies$ injektif), (2) apakah semua kode valid terpakai? (tidak $\implies$ bukan surjektif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem NIM 8 digit pada 2.000 mahasiswa bersifat injektif (2.000 mahasiswa mendapat 2.000 NIM berbeda) tetapi jauh dari surjektif karena kapasitas $10^8$ kode tak mungkin penuh. Latihan: Mengapa nomor loker gym untuk 100 anggota pada 100 loker yang seluruhnya terisi merupakan fungsi bijektif?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan basis data SQL.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12.E. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut sistem NIK sebagai fungsi bijektif ke seluruh angka 16 digit.</p>
  </details>
  <details>
  <summary><h3>B. Penyandian huruf (<em>cipher</em>) sebagai fungsi bijektif</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sandi substitusi agar dapat didekripsi tanpa ambigu wajib berupa bijeksi (permutasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah aturan sandi pergeseran atau linear dapat dibaca kembali dengan unik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sandi Caesar $E(n) = (n + k) \bmod 26$ bersifat bijektif pada $\mathbb{Z}_{26}$.</li>
    <li>Jika sandi tidak injektif (dua huruf menjadi satu sandi), pesan tak dapat dikembalikan dengan pasti.</li>
    <li>Kaitan dengan jembatan invers Buku 30.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah fungsi enkripsi $E : \Sigma \to \Sigma$ pada alfabet berhingga $\Sigma$ dapat didekripsi unik jika dan hanya jika $E$ bersifat bijektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji $\gcd(a, 26) = 1$ (Bab 9.E) untuk sandi afin $E(n) = (an + b) \bmod 26$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sandi Caesar $E(n) = (n + 3) \bmod 26$ memetakan $A(0) \mapsto D(3)$, $B(1) \mapsto E(4)$, ..., $Z(25) \mapsto C(2)$ — bijektif! Sebaliknya $F(n) = 2n \bmod 26$ gagal karena $F(0) = 0 = F(13)$ (A dan N sama-sama menjadi A!). Latihan: Apakah sandi afin $G(n) = (5n + 2) \bmod 26$ bersifat bijektif?</p>
  <h4>Batas Cakupan</h4>
  <p>Kriptografi modern (RSA/AES) berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 9.D–E. (Sumber: Rosen 2019, Ch. 4.6; Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap rumus modulo $26$ otomatis dapat didekripsi balik.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan tarif parkir/ongkos kirim (fungsi tangga, tak injektif)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan aturan 'pembulatan ke atas per jam' menggunakan fungsi atap $\lceil t \rceil$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa tarif parkir bertingkat merupakan fungsi sah tetapi tidak injektif maupun surjektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan: biaya Rp3.000 per jam atau bagian dari jam: $C(t) = 3.000 \lceil t \rceil$ ($t > 0$).</li>
    <li>Tidak injektif: $t = 1{,}2$ jam dan $t = 1{,}9$ jam sama-sama membayar Rp6.000.</li>
    <li>Tidak surjektif ke $\mathbb{R}$: biaya selalu kelipatan bulat Rp3.000.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tangga yang menggunakan $\lfloor \cdot \rfloor$ atau $\lceil \cdot \rceil$ memampatkan seluruh interval kontinu menjadi satu nilai diskret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua titik dalam satu interval pembulatan ($1{,}1$ dan $1{,}8$) untuk menunjukkan gagal injektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tarif $C(t) = 3.000\lceil t \rceil$ ($t > 0$ jam), parkir $2{,}1$ jam dikenai $3.000\lceil 2{,}1 \rceil = 3.000 \times 3 = \text{Rp9.000}$. Latihan: Tentukan apakah $C : (0, \infty) \to \{3.000k \mid k \in \mathbb{Z}^+\}$ bersifat surjektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pajak atau promo khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi nyata Bab 11.D. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $C(2{,}1)$ memakai pembulatan terdekat ($2$) alih-alih pembulatan ke atas ($3$).</p>
  </details>
  <details>
  <summary><h3>D. Fungsi ringkasan / <em>hash</em> (sengaja tidak injektif)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa fungsi sisa bagi $h(k) = k \bmod m$ dalam penyimpanan data memanfaatkan sifat surjektif tetapi pasti mengalami tabrakan (<em>collision</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan munculnya tabrakan pada fungsi <em>hash</em> memakai prinsip sarang merpati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain jauh lebih besar daripada kodomain ($|A| \gg m$).</li>
    <li>Surjektif: seluruh slot $0, 1, \dots, m-1$ dapat terpakai.</li>
    <li>Tabrakan: dua kunci berbeda menghasilkan indeks slot sama ($h(k_1) = h(k_2)$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi <em>hash</em> memetakan domain besar ke kodomain berhingga berukuran $m$, sehingga berdasarkan prinsip sarang merpati ia mustahil injektif bila $|A| > m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan contoh sisa bagi $h(k) = k \bmod 10$ untuk menguji pasangan tabrakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $h(k) = k \bmod 10$, kunci $142$ dan $582$ sama-sama masuk ke slot $2$ (tabrakan!). Ia surjektif pada $\{0, \dots, 9\}$ karena kunci $0, 1, \dots, 9$ mengisi semua slot. Latihan: Jika ada 15 berkas disimpan ke 10 slot memori, apa yang dijamin prinsip sarang merpati?</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi tabel hash lanjutan berada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9.B dan Bab 9.E ke konteks modern. (Sumber: Rosen 2019, Ch. 4.5; Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi <em>hash</em> yang baik tidak pernah memiliki dua masukan berbeda dengan keluaran sama.</p>
  </details>
  <details>
  <summary><h3>E. Konversi berkala: zona waktu dan kode warna</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi contoh pemetaan bijektif lain yang lazim ditemui sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pemetaan bijektif sejati dari pemetaan kehilangan informasi (banyak-ke-satu).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi waktu WIB (UTC+7) ke WITA (UTC+8): $t \mapsto (t + 1) \bmod 24$ (bijektif!).</li>
    <li>Mengubah foto berwarna RGB ke hitam-putih (grayscale): tidak injektif (banyak warna menjadi abu-abu sama).</li>
    <li>Dampak: foto grayscale tidak dapat dikembalikan ke warna asli secara pasti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan yang tidak kehilangan informasi selalu bersifat injektif; begitu dua keadaan berbeda dipetakan ke keluaran identik, informasi asal tidak dapat dipulihkan unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan satu kalimat: 'Dapatkah saya memulihkan masukan asal 100% pasti dari keluarannya?' Jika tidak, ia tak injektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Waktu pukul 23:00 WIB dipetakan ke $(23 + 1) \bmod 24 = 00:00$ WITA — bijektif karena dari jam WITA kita selalu tahu tepat jam WIB-nya. Latihan: Klasifikasikan konversi '$x$ (jam 24-jam) $\to x \bmod 12$ (jam 12-jam tanpa AM/PM)': injektif, surjektif, atau keduanya?</p>
  <h4>Batas Cakupan</h4>
  <p>Jembatan langsung menuju Bab 18 (*Kajian kasus konversi satuan*).</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 16 sebelum soal cerita Bab 17. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jam 12-jam tanpa label AM/PM bersifat bijektif dengan jam 24-jam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal cerita fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji pemodelan soal cerita menjadi fungsi lengkap (domain, kodomain, aturan), penentuan sifat injektif/surjektif/bijektif, dan penghitungan banyak konfigurasi yang valid.</p>
  <details>
  <summary><h3>A. Soal cerita penempatan peserta ke ruangan atau kursi</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan aturan 'setiap peserta mendapat satu kursi dan tidak boleh ada dua peserta di satu kursi'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan syarat kapasitas ruangan menjadi injektif, surjektif, atau bijektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 'tidak boleh ada dua peserta berbagi kursi' $\equiv$ injektif.</li>
    <li>Syarat 'tidak ada kursi yang kosong' $\equiv$ surjektif.</li>
    <li>Syarat 'tepat 1 peserta per kursi dan semua terisi' $\equiv$ bijektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Terjemahan baku soal penugasan: tanpa berbagi = injektif; tanpa sisa kosong = surjektif; pas tanpa sisa = bijektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan domain = peserta ($m$), kodomain = kursi/ruang ($n$), lalu cocokkan kata kunci aturan ke Bab 10.F.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ada 4 pembicara dan 6 ruang seminar berbeda; tiap pembicara mengisi tepat 1 ruang dan tidak boleh ada 2 pembicara di 1 ruang. Ini fungsi <em>injektif</em> dari 4 ke 6: banyak cara $= 6\cdot 5\cdot 4\cdot 3 = 360$. Latihan: Jika ada 5 pembicara dan 5 ruang dengan syarat sama, berapa banyak penempatan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penugasan berbobot (masalah optimasi).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 10.B–C dan Bab 15. (Sumber: Rosen 2019, Ch. 6.1–6.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menetapkan domain = ruang dan kodomain = peserta.</p>
  </details>
  <details>
  <summary><h3>B. Soal cerita pemberian nilai atau kategori huruf</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan aturan konversi skor numerik ($[0, 100]$) menjadi nilai huruf $\{A, B, C, D, E\}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ketidak-injektifan serta syarat agar distribusi nilai bersifat surjektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi $G : [0, 100] \to \{A, B, C, D, E\}$ tidak injektif (skor $85$ dan $92$ sama-sama $A$).</li>
    <li>Pada satu kelas berisi 3 siswa, $G$ mustahil surjektif ke 5 huruf ($|A|=3 < 5$).</li>
    <li>Pada kelas berisi 30 siswa, $G$ surjektif hanya jika setiap huruf $A$–$E$ diraih minimal 1 siswa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi penilaian skor-ke-huruf memartisi interval kontinu $[0, 100]$ menjadi 5 subinterval saling lepas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek perbandingan banyak siswa dengan banyak kategori nilai untuk uji surjektif cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 40 siswa mengikuti ujian dan nilai terendah di kelas adalah $C$, maka $G(\text{kelas}) = \{A, B, C\} \subsetneq \{A, B, C, D, E\}$ (tidak surjektif!). Latihan: Berapa minimal jumlah siswa di kelas agar fungsi nilai huruf $\{A, B, C, D, E\}$ mungkin bersifat surjektif?</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemodelan logika fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.A dan Bab 9.A. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut fungsi nilai huruf pasti surjektif karena di pedoman tertulis 5 kategori $A$–$E$.</p>
  </details>
  <details>
  <summary><h3>C. Soal cerita pemesanan dan aturan pembagian hadiah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak cara membagikan $m$ hadiah berbeda kepada $n$ anak dengan syarat tiap anak mendapat minimal satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pembagian 'tiap anak minimal satu hadiah' sebagai fungsi surjektif dari hadiah ke anak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain = hadiah ($m$); kodomain = anak ($n$).</li>
    <li>Tanpa syarat: $n^m$ cara.</li>
    <li>Tiap anak maksimal 1 hadiah ($m \le n$): injektif $P(n, m)$. Tiap anak minimal 1 hadiah: surjektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam soal distribusi objek <em>berbeda</em> ke penerima <em>berbeda</em>: bebas = total fungsi; maksimal 1 = injektif; minimal 1 = surjektif; tepat 1 = bijektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan objek yang menjadi domain adalah benda yang masing-masing wajib diberikan ke tepat satu penerima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 hadiah berbeda dibagikan kepada 2 anak sehingga tiap anak mendapat minimal 1 hadiah. Banyak cara $= 2^4 - 2 = 14$ (fungsi surjektif $4 \to 2$). Latihan: Hitung banyak cara jika 5 hadiah berbeda dibagikan kepada 3 anak dengan tiap anak mendapat minimal 1 hadiah!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagian hadiah <em>identik</em> (stars and bars) berada di cabang Kombinatorika.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 10.D dan Bab 15.B. (Sumber: Rosen 2019, Ch. 8.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan 'anak' sebagai domain padahal satu anak boleh menerima lebih dari 1 hadiah (melanggar syarat fungsi!).</p>
  </details>
  <details>
  <summary><h3>D. Soal cerita fungsi biaya berjenjang (<em>tier</em> air/listrik)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan tarif progresif 2 jenjang sebagai fungsi sepotong-sepotong dan memeriksa sifatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rumus <em>piecewise</em> dari soal cerita tarif serta membuktikan injektivitasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: 10 m$^3$ pertama Rp2.000/m$^3$; di atas 10 m$^3$ dikenai Rp3.000/m$^3$.</li>
    <li>Rumus: $B(x) = 2.000x$ ($0 \le x \le 10$) dan $B(x) = 20.000 + 3.000(x - 10)$ ($x > 10$).</li>
    <li>Cek kontinuitas di titik sambung $x = 10$ dan sifat naik tegas ($\implies$ injektif!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tarif progresif kontinu selalu naik tegas pada $[0, \infty)$ sehingga setiap nilai tagihan menentukan pemakaian air $x$ secara unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai di titik batas ($x=10$) pada kedua cabang untuk memastikan tidak ada loncatan maupun tumpang tindih range.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cabang 1 ($0 \le x \le 10$) menghasilkan range $[0, 20.000]$; cabang 2 ($x > 10$) menghasilkan $(20.000, \infty)$. Keduanya naik tegas dan saling lepas $\implies$ bijektif dari $[0, \infty)$ ke $[0, \infty)$! Latihan: Jika tagihan Rp35.000, berapa m$^3$ air yang digunakan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai turunan.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 5.D–E dan Bab 8.E. (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Pada cabang kedua, mengalikan seluruh $x$ dengan Rp3.000 alih-alih $(x - 10)$.</p>
  </details>
  <details>
  <summary><h3>E. Merancang satu soal cerita fungsi lengkap beserta kuncinya</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemahaman menyeluruh dengan menyusun satu skenario berdomain tegas, aturan, klasifikasi sifat, dan verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat soal cerita orisinal bebas ambigu yang dapat diselesaikan secara deterministik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebutkan domain $A$ dan kodomain $B$ secara eksplisit.</li>
    <li>Rumuskan aturan pemasangan yang memenuhi syarat fungsi.</li>
    <li>Sertakan kunci jawaban untuk injektif, surjektif, bijektif (dan banyak fungsi bila berhingga).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal cerita fungsi yang baik tidak meninggalkan interpretasi ganda terhadap batas domain maupun kodomain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih konteks $\to$ tulis $A, B$ $\to$ tulis aturan $\to$ uji apakah benar fungsi $\to$ uji injektif & surjektif $\to$ tulis kunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Sebuah toko memberikan kode promo 1 huruf dari $\{P, Q, R\}$ untuk 3 pelanggan $\{A, B, C\}$ berdasarkan nomor urut.' Jika semua berbeda, sifat bijektif ($3! = 6$ cara); jika boleh sama ($3^3 = 27$ cara). Latihan: Rancang 1 soal cerita yang menghasilkan fungsi <em>injektif tetapi tidak surjektif</em>!</p>
  <h4>Batas Cakupan</h4>
  <p>Persiapan menuju kajian kasus penuh Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 17. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyebutkan kodomain $B$ sehingga pertanyaan surjektif tak dapat dijawab tegas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus konversi satuan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh konsep Buku 29 — domain/kodomain fisik, notasi fungsi, bukti injektif/surjektif/bijektif, pembatasan domain, pembulatan tangga, serta fungsi multi-variabel — ke dalam kajian kasus utuh: fungsi konversi satuan suhu, panjang, waktu, dan mata uang.</p>
  <details>
  <summary><h3>A. Konversi panjang dan massa (fungsi skala murni $f(x) = cx$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa konversi proporsional ($c > 0$) seperti meter $\to$ sentimeter ($100x$) dan kilogram $\to$ gram ($1000x$) bersifat bijektif pada $[0, \infty)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat bijektif konversi satuan skala murni dan memperhatikan domain fisik $x \ge 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain fisik panjang/massa: $[0, \infty)$ (tidak negatif!).</li>
    <li>Injektif: $c x_1 = c x_2 \implies x_1 = x_2$ (karena $c > 0 \neq 0$).</li>
    <li>Surjektif: untuk tiap $y \ge 0$, pilih $x = y/c \ge 0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi skala murni $f : [0, \infty) \to [0, \infty), f(x) = cx$ ($c > 0$) selalu bijektif karena pengali positif mempertahankan ketidaksamaan dan tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan domain dan kodomain fisik $[0, \infty)$ lebih dulu, lalu jalankan template bukti bijektif Bab 7.B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Konversi kilometer ke mil ($f(x) \approx 0{,}621371x$ pada $[0, \infty) \to [0, \infty)$). Untuk $x_1 = 10\text{ km}$, $f(10) \approx 6{,}214\text{ mil}$. Bukti bijektif langsung berlaku karena $c = 0{,}621371 > 0$. Latihan: Buktikan bahwa konversi jam ke menit $m(t) = 60t$ pada $[0, \infty) \to [0, \infty)$ bijektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketidakpastian pengukuran laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 5.B, 6.B, dan 7.B. (Sumber: Hammack 2018, Ch. 12.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai domain seluruh $\mathbb{R}$ tanpa catatan bahwa panjang/massa fisik bernilai $\ge 0$.</p>
  </details>
  <details>
  <summary><h3>B. Konversi suhu Celsius ke Fahrenheit (fungsi linear geser $ax + b$)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis $F(C) = \frac{9}{5}C + 32$ dengan domain fisik di atas nol mutlak ($[-273{,}15, \infty)$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat bijektif konversi suhu beserta penyesuaian kodomain nol mutlak Fahrenheit ($[-459{,}67, \infty)$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain fisik Celsius: $C \ge -273{,}15^\circ\text{C}$.</li>
    <li>Hitung batas bawah Fahrenheit: $F(-273{,}15) = \frac{9}{5}(-273{,}15) + 32 = -459{,}67^\circ\text{F}$.</li>
    <li>Jika kodomain dibiarkan $\mathbb{R}$, maka tidak surjektif; jika kodomain $[-459{,}67, \infty)$, bijektif!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi linear menaik $f(x) = ax + b$ ($a > 0$), domain $[x_0, \infty)$ dipetakan secara bijektif tepat ke kodomain $[ax_0 + b, \infty)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan titik ujung domain nol mutlak ke rumus untuk menentukan kodomain fisik yang tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $F(0) = 32^\circ\text{F}$ (titik beku air), $F(100) = 212^\circ\text{F}$ (titik didih), dan $F(-40) = -40^\circ\text{F}$. Bukti injektif: $\frac{9}{5}C_1+32 = \frac{9}{5}C_2+32 \implies C_1 = C_2$. Latihan: Tentukan domain dan kodomain fisik agar konversi Celsius ke Kelvin $K(C) = C + 273{,}15$ bijektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rumus invers $C(F) = \frac{5}{9}(F-32)$ menjadi jembatan langsung ke Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3.C dan Bab 7.B dalam konteks fisika. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu Celsius dapat mengambil seluruh $\mathbb{R}$ tanpa batas nol mutlak fisika.</p>
  </details>
  <details>
  <summary><h3>C. Konversi dengan pembulatan ke bilangan bulat (kehilangan injektivitas)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek fungsi lantai/pembulatan pada aplikasi konversi praktis (misal tinggi cm ke inci bulat atau pembulatan harga).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa penambahan pembulatan mengubah fungsi bijektif menjadi tidak injektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: $h(x) = \lfloor x / 2{,}54 \rfloor$ dari $[0, \infty)$ ke $\mathbb{N}_0$ (cm ke inci bulat ke bawah).</li>
    <li>Dua tinggi berbeda ($170\text{ cm}$ dan $171\text{ cm}$) sama-sama memberi $\lfloor 66{,}93 \rfloor = 66$ dan $\lfloor 67{,}32 \rfloor = 67$; uji $170\text{ cm}$ dan $170{,}5\text{ cm}$ sama-sama $66$ inci!</li>
    <li>Akibat: surjektif ke $\mathbb{N}_0$, tetapi tidak injektif (tak bisa dikonversi balik tepat!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi fungsi kontinu skala dengan fungsi lantai/atap membuang informasi pecahan sehingga sifat injektif hilang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari dua angka berbeda dalam satu selang pembulatan untuk membuktikan kegagalan injektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $x_1 = 10\text{ cm}$ dan $x_2 = 10{,}1\text{ cm}$, keduanya menghasilkan $\lfloor 10/2{,}54 \rfloor = 3$ dan $\lfloor 10{,}1/2{,}54 \rfloor = 3$. Tidak mungkin memulihkan cm asli dari angka $3$ inci. Latihan: Tunjukkan bahwa pembulatan rupiah ke kelipatan Rp100 terdekat juga tidak injektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Komposisi fungsi formal dibahas di Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11.D dan Bab 16.C ke kasus satuan. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil konversi yang sudah dibulatkan tetap bisa dikonversi balik tanpa galat.</p>
  </details>
  <details>
  <summary><h3>D. Konversi waktu terstruktur (detik $\to$ jam:menit:detik)</h3></summary>
  <p><strong>Catatan:</strong> Melihat pemetaan dari total detik $t \in \mathbb{N}_0$ ke tripel $(j, m, d) \in \mathbb{N}_0 \times \{0..59\} \times \{0..59\}$ sebagai fungsi bijektif!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa dekomposisi pembagian dengan sisa menjaga ketunggalan dan kebijektifan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan: $d = t \bmod 60$, $m = \lfloor t/60 \rfloor \bmod 60$, $j = \lfloor t/3600 \rfloor$.</li>
    <li>Injektif: dua nilai $t_1, t_2$ berbeda pasti berbeda di salah satu komponen $(j, m, d)$.</li>
    <li>Surjektif: setiap tripel sah $(j, m, d)$ berasal dari $t = 3600j + 60m + d$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $W : \mathbb{N}_0 \to \mathbb{N}_0 \times \{0..59\} \times \{0..59\}$ bersifat bijektif karena representasi bilangan bulat dengan basis campur $(60, 60)$ bersifat unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji maju (total detik $\to$ jam:menit:detik) dan cek apakah tiap tripel sah memiliki tepat satu total detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $t = 3.725\text{ detik}$: $j = \lfloor 3725/3600 \rfloor = 1$, sisa $125$; $m = \lfloor 125/60 \rfloor = 2$, $d = 5 \implies (1, 2, 5)$. Uji balik: $3600(1) + 60(2) + 5 = 3.725$! Latihan: Jika komponen detik dibuang (hanya $(j, m)$), apakah fungsi tetap injektif?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas zona waktu DST (<em>daylight saving time</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.E, Bab 7.D, dan Bab 11.D. (Sumber: Rosen 2019, Ch. 4.1; Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan $m$ atau $d$ bernilai $\ge 60$ sehingga representasinya menjadi tidak unik (merusak injektif!).</p>
  </details>
  <details>
  <summary><h3>E. Konversi mata uang dan batas asumsi fungsi tetap</h3></summary>
  <p><strong>Catatan:</strong> Memahami kapan kurs tetap ($y = k \cdot x$) bersifat bijektif vs. kapan kurs beli/jual dan biaya tetap membuat dua arah tidak simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan fungsi tukar mata uang dengan biaya admin tetap dan membedakan dari fungsi bijektif ideal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurs ideal tetap ($k > 0$): $f(x) = k x$ bijektif pada $[0, \infty) \to [0, \infty)$.</li>
    <li>Kurs nyata dengan selisih (<em>spread</em>) dan biaya admin: tidak berlaku $g(f(x)) = x$ meski $f$ tetap injektif.</li>
    <li>Keterbatasan model: kurs berubah terhadap waktu $t$ (bukan fungsi 1 variabel saja!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kurs tetap $k > 0$ dengan biaya tetap $c > 0$, fungsi $f(x) = \max(0, kx - c)$ tidak injektif untuk $kx \le c$ karena semua nilai kecil dipetakan ke $0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa titik potong $kx - c = 0$: bila $x \in [0, c/k]$, keluaran sama-sama $0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila kurs Rp15.000/USD dan biaya admin Rp15.000, maka menukar USD 0,5 maupun USD 1 sama-sama menghasilkan Rp0 (gagal injektif di domain $[0, \infty)$). Untuk domain $(1, \infty)$, ia kembali injektif dan naik tegas! Latihan: Tentukan batas domain agar $f(x) = 15.000x - 15.000$ bijektif ke $(0, \infty)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Model edukasi; bukan data kurs pasar aktual.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3.B dan Bab 18.A–B. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas nol (keluaran negatif) saat memodelkan biaya admin tetap.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa penutup Buku 29 dan jembatan ke Buku 30</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh kompetensi injektif, surjektif, dan bijektif serta membuka pintu ke Buku 30 (komposisi dan invers fungsi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan evaluasi mandiri atas 18 bab Buku 29 dan memetakan kesiapan menuju Buku 30.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: Membedakan domain, kodomain, dan range serta syarat fungsi vs. injektif.</li>
    <li>Cek 2: Mampu membuktikan atau membantah injektif, surjektif, bijektif di $\mathbb{R}$, $\mathbb{Z}$, dan himpunan berhingga.</li>
    <li>Cek 3: Mampu menghitung total, injektif, bijektif, dan surjektif kecil; siap melanjutkan ke <em>Buku 30 (Komposisi dan Invers Fungsi)</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan Buku 29 tuntas apabila pembaca selalu memeriksa domain dan kodomain sebelum memutuskan sifat fungsi, serta mampu menjelaskan mengapa bijektif adalah prasyarat fungsi invers.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji diagnostik 3 nomor: (1) sifat $f : \mathbb{Z} \to \mathbb{Z}, f(n) = 2n+1$, (2) banyak fungsi injektif $\{1,2,3\} \to \{a,b,c,d\}$, (3) apakah $g : \mathbb{R} \to \mathbb{R}, g(x) = \lfloor x \rfloor$ surjektif?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci diagnostik: (1) Injektif, tidak surjektif ($0$ tak punya prapeta bulat); (2) $4 \cdot 3 \cdot 2 = 24$; (3) Tidak surjektif ($0{,}5 \in \mathbb{R}$ tak punya prapeta). Latihan: Tulis satu fungsi konversi satuan buatan sendiri, lengkapi domain dan kodomain fisiknya, lalu buktikan ia bijektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup cakupan Buku 29; komposisi dan invers fungsi menjadi milik <em>Buku 30</em>, operasi aljabar fungsi di <em>Aljabar Buku 06</em>, dan transformasi grafik di <em>Calculus Buku 02</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 29; merangkum Bab 1–17 serta jembatan langsung ke Buku 30. (Sumber: Rosen 2019, Ch. 2.3; Hammack 2018, Ch. 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Lanjut ke pencarian rumus invers di Buku 30 saat masih ragu menentukan apakah suatu fungsi benar-benar bijektif.</p>
  </details>
</details>

