<h1>Homologi Singular dan Simplicial: Konsep dan Sifat</h1>
<h2>Daftar Bab Buku 31</h2>
<p><strong>Batas Cakupan:</strong> siklus, batas, homologi singular dan simplicial, sifat homotopi-invarian, serta deret tepat pasangan; homologi atas modul seperti Tor dan Ext menjadi milik cabang Aljabar Buku 26, dan alat deret tepat serta eksisi lanjutan menjadi milik Buku 32.</p>
<details>
<summary><h2>Bab 1: Gagasan homologi</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan homologi sebagai cara aljabar abelian untuk mendeteksi lubang berdimensi n (H_0 komponen, H_1 loop, H_2 rongga).</p>
  <details>
  <summary><h3>A. Menghitung lubang dengan alat aljabar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Menghitung lubang dengan alat aljabar pada gagasan homologi: Motivasi menggantikan grup pokok tak abelian π_1 dengan grup abelian H_n yang mudah dihitung</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi motivasi menggantikan grup pokok tak abelian π_1 dengan grup abelian h_n yang mudah dihitung secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Motivasi menggantikan grup pokok tak abelian π_1 dengan grup abelian H_n yang mudah dihitung Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>H_n(X) = ker(∂_n) / im(∂_{n+1}) adalah grup abelian yang merepresentasikan lubang n-dimensi yang bukan batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat: π_1 non-abelian dan hanya 1D; H_n abelian dan bekerja di semua dimensi n ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada torus T^2: H_0 ≅ Z (1 komponen), H_1 ≅ Z^2 (2 jenis loop bebas), H_2 ≅ Z (1 rongga tertutup). Latihan: Apa makna geometris peringkat H_0(X) = 3? Kunci: ruang X memiliki 3 komponen terhubung lintasan.</p>
  <h4>Batas Cakupan</h4><p>Homologi atas modul seperti Tor dan Ext menjadi milik cabang Aljabar Buku 26.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: grup abelian dan grup pokok (Rumpun 06). Membuka Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap loop tertutup (siklus) otomatis mewakili lubang sejati (padahal bisa menjadi batas.).</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Contoh kasus pada gagasan homologi: Membandingkan lubang pada cakram D^2, lingkaran S^1, dan bola S^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi membandingkan lubang pada cakram d^2, lingkaran s^1, dan bola s^2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Membandingkan lubang pada cakram D^2, lingkaran S^1, dan bola S^2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>D^2 tanpa lubang (H_1=0, H_2=0); S^1 punya 1 lubang 1D (H_1=Z); S^2 punya 1 rongga 2D (H_2=Z, H_1=0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dimensi lubang tertinggi yang terdeteksi pada masing-masing ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gelang karet (S^1) tidak mengurung rongga 2D (H_2=0) tetapi punya 1 loop tak dapat diciutkan (H_1=Z). Latihan: Bagaimana dengan bola berongga S^2? Kunci: H_1 = 0 (semua loop bisa diciutkan) dan H_2 = Z.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi geometris awal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1A.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan H_1(S^2) = Z karena bingung antara lubang 1D dan rongga 2D.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Memeriksa hasil pada gagasan homologi: Verifikasi sifat abelian H_n(X) terhadap struktur matriks integer</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi verifikasi sifat abelian h_n(x) terhadap struktur matriks integer secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Verifikasi sifat abelian H_n(X) terhadap struktur matriks integer Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Semua grup rantai C_n(X) adalah grup abelian bebas sehingga subgrup dan hasil baginya otomatis abelian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji operasi penjumlahan rantai: a + b = b + a (berbeda dari perkalian loop π_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada torus, loop a diikuti b di homologi ditulis a + b = b + a (komutatif). Latihan: Apakah grup rantai C_1(X) selalu abelian? Kunci: ya, didefinisikan sebagai grup abelian bebas.</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1A–B.</p>
  <h4>Kesalahan umum</h4><p>Menulis penjumlahan rantai secara tak komutatif seperti di grup pokok.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Menyimpulkan pada gagasan homologi: Peran urutan kompleks rantai ... → C_2 → C_1 → C_0 → 0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi peran urutan kompleks rantai ... → c_2 → c_1 → c_0 → 0 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Peran urutan kompleks rantai ... → C_2 → C_1 → C_0 → 0 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator batas ∂_n memetakan rantai n-dimensi ke rantai (n-1)-dimensi dengan syarat mutlak ∂_{n-1} ∘ ∂_n = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat hubungan inklusi im(∂_{n+1}) ⊆ ker(∂_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Rantai 2D (segitiga) berbatas 1D (tiga rusuk); rantai 1D (rusuk) berbatas 0D (titik sudut). Latihan: Mengapa ujung kanan barisan berakhir di 0? Kunci: titik (0-simpleks) memiliki batas kosong (∂_0 = 0).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan arsitektur kompleks rantai.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 2–5.</p>
  <h4>Kesalahan umum</h4><p>Membalik arah panah operator batas (n → n+1 adalah kobatas kohomologi, bukan homologi).</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan menyusun rantai pada gagasan homologi: Latihan menulis kombinasi linear berorientasi dari 3 rusuk segitiga e_1, e_2, e_3</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan menulis kombinasi linear berorientasi dari 3 rusuk segitiga e_1, e_2, e_3 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan menulis kombinasi linear berorientasi dari 3 rusuk segitiga e_1, e_2, e_3 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>1-rantai adalah jumlah formal n_1 e_1 + n_2 e_2 + n_3 e_3 dengan n_i ∈ Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan tanda negatif berarti membalik arah rusuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Lintasan keliling segitiga penuh: c = e_1 + e_2 + e_3; melintasi mundur e_2: e_1 - e_2 + e_3. Latihan: Apa hasil penjumlahan e_1 + (-e_1)? Kunci: rantai nol 0.</p>
  <h4>Batas Cakupan</h4><p>Latihan aljabar formal.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira koefisien rantai harus positif (padahal boleh sebarang bilangan bulat ∈ Z).</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa batas pada gagasan homologi: Uji intuitif: batas sebuah segitiga tertutup selalu kembali ke titik awal (batas = 0)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi uji intuitif: batas sebuah segitiga tertutup selalu kembali ke titik awal (batas = 0) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Uji intuitif: batas sebuah segitiga tertutup selalu kembali ke titik awal (batas = 0) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk segitiga [v_0, v_1, v_2], jumlah batas ketiga rusuk saling meniadakan semua titik sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung titik akhir dikurangi titik awal tiap rusuk lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>(v_1 - v_0) + (v_2 - v_1) + (v_0 - v_2) = 0 (nol tepat.). Latihan: Apakah hal sama berlaku pada satu rusuk tunggal [v_0, v_1]? Kunci: tidak, batasnya v_1 - v_0 ≠ 0.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan sifat ∂^2 = 0 (Bab 4).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 menuju Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan v_1 + v_0 alih-alih v_1 - v_0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Simpleks dan rantai</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan n-simpleks standar Δ^n, simpleks singular σ: Δ^n → X, dan grup rantai C_n(X).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada simpleks dan rantai: Geometri 0-, 1-, 2-, dan 3-simpleks standar (titik, segmen, segitiga, tetrahedron)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi geometri 0-, 1-, 2-, dan 3-simpleks standar (titik, segmen, segitiga, tetrahedron) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Geometri 0-, 1-, 2-, dan 3-simpleks standar (titik, segmen, segitiga, tetrahedron) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Δ^n = {(t_0, ..., t_n) ∈ R^{n+1} : sum t_i = 1, t_i ≥ 0} adalah selubung konveks n+1 titik independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyak titik sudut (n+1) dan banyak muka (n-1)-dimensi (juga n+1).</p>
  <h4>Contoh &amp; latihan</h4><p>Δ^0 = titik (1 sudut); Δ^1 = segmen (2 sudut); Δ^2 = segitiga (3 sudut, 3 rusuk); Δ^3 = tetrahedron (4 sudut, 6 rusuk, 4 muka). Latihan: Berapa banyak rusuk 1D pada Δ^4 (4-simpleks)? Kunci: C(5,2) = 10 rusuk.</p>
  <h4>Batas Cakupan</h4><p>Simpleks standar euklid.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira sebuah kubus atau persegi adalah 2-simpleks (padahal 2-simpleks wajib segitiga).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada simpleks dan rantai: Perbedaan simpleks simplicial (tertanam kaku) vs simpleks singular (peta kontinu σ: Δ^n → X)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi perbedaan simpleks simplicial (tertanam kaku) vs simpleks singular (peta kontinu σ: δ^n → x) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Perbedaan simpleks simplicial (tertanam kaku) vs simpleks singular (peta kontinu σ: Δ^n → X) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada homologi singular, σ boleh melipat, menyusut, atau memetakan seluruh Δ^n ke satu titik (simpleks konstan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kekontinuan σ tanpa memaksakan sifat injektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang X = {p} (satu titik), tetap ada tepat 1 simpleks singular σ_n: Δ^n → {p} untuk setiap dimensi n ≥ 0. Latihan: Berapa banyak 1-simpleks simplicial pada ruang satu titik? Kunci: nol (karena titik tidak bisa membentuk segmen injektif).</p>
  <h4>Batas Cakupan</h4><p>Kunci keunggulan singular.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 6 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira simpleks singular harus bersifat injektif.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada simpleks dan rantai: Konstruksi grup rantai C_n(X) sebagai grup abelian bebas yang dibangun oleh n-simpleks</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi konstruksi grup rantai c_n(x) sebagai grup abelian bebas yang dibangun oleh n-simpleks secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Konstruksi grup rantai C_n(X) sebagai grup abelian bebas yang dibangun oleh n-simpleks Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>C_n(X) = {sum k_i σ_i : k_i ∈ Z, jumlah suku berhingga}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah suku dalam setiap elemen rantai wajib berhingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu segitiga tunggal berisi 3 rusuk, C_1 memiliki peringkat 3 (isomorfik Z^3). Latihan: Apakah deret tak hingga sum_{i=1}^∞ σ_i termasuk elemen C_n(X)? Kunci: tidak (wajib berhingga).</p>
  <h4>Batas Cakupan</h4><p>Definisi grup rantai standar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan operator batas Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kombinasi linear tak berhingga ke dalam C_n(X).</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada simpleks dan rantai: Format notasi berorientasi [v_0, v_1, ..., v_n] untuk simpleks dan tanda permutasinya</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi format notasi berorientasi [v_0, v_1, ..., v_n] untuk simpleks dan tanda permutasinya secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Format notasi berorientasi [v_0, v_1, ..., v_n] untuk simpleks dan tanda permutasinya Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Menukar dua titik sudut yang bersebelahan membalik tanda orientasi: [v_1, v_0] = -[v_0, v_1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat urutan titik sudut secara tegas karena urutan menentukan tanda batas.</p>
  <h4>Contoh &amp; latihan</h4><p>[v_0, v_2, v_1] = -[v_0, v_1, v_2]; [v_1, v_2, v_0] = +[v_0, v_1, v_2] (permutasi genap). Latihan: Tanda dari [v_2, v_0, v_1] dibanding [v_0, v_1, v_2]? Kunci: positif (siklik genap).</p>
  <h4>Batas Cakupan</h4><p>Notasi baku simplicial.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 3 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap [v_0, v_1] sama dengan [v_1, v_0] di rantai berorientasi.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa batas pada simpleks dan rantai: Penghitungan jumlah generator C_n pada kompleks Δ sederhana</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi penghitungan jumlah generator c_n pada kompleks δ sederhana secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Penghitungan jumlah generator C_n pada kompleks Δ sederhana Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Peringkat C_n = banyak n-simpleks yang ada pada struktur kompleks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung masing-masing jumlah titik (V), rusuk (E), dan segitiga (F).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada torus Δ-kompleks minimal Hatcher (persegi dibagi 1 diagonal): V=1, E=3, F=2 → C_0 ≅ Z, C_1 ≅ Z^3, C_2 ≅ Z^2. Latihan: Cek χ = 1 - 3 + 2. Kunci: 0 (tepat torus).</p>
  <h4>Batas Cakupan</h4><p>Contoh Hatcher Ch. 2.1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 9 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan dua segitiga pada persegi yang dibagi diagonal.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Operator batas</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan homomorfisme batas ∂_n: C_n(X) → C_{n-1}(X) dengan tanda berganti (-1)^i.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada operator batas: Rumus eksplisit ∂_n [v_0, ..., v_n] = sum_{i=0}^n (-1)^i [v_0, ..., v̂_i, ..., v_n]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi rumus eksplisit ∂_n [v_0, ..., v_n] = sum_{i=0}^n (-1)^i [v_0, ..., v̂_i, ..., v_n] secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Rumus eksplisit ∂_n [v_0, ..., v_n] = sum_{i=0}^n (-1)^i [v_0, ..., v̂_i, ..., v_n] Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol v̂_i berarti titik sudut ke-i dihapus dari daftar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung untuk n=1 (∂_1 [v_0,v_1] = [v_1]-[v_0]) dan n=2 (∂_2 [v_0,v_1,v_2] = [v_1,v_2]-[v_0,v_2]+[v_0,v_1]).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Δ^2 [0,1,2]: ∂_2 = [1,2] - [0,2] + [0,1] = [0,1] + [1,2] + [2,0] (mengelilingi segitiga.). Latihan: Tuliskan suku pertama dan terakhir ∂_3 [0,1,2,3]. Kunci: +[1,2,3] dan -[0,1,2].</p>
  <h4>Batas Cakupan</h4><p>Rumus inti seluruh buku.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor tanda berganti (-1)^i sehingga seluruh suku bertanda plus.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada operator batas: Perluasan linear ∂_n pada kombinasi linear rantai c = sum k_j σ_j</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi perluasan linear ∂_n pada kombinasi linear rantai c = sum k_j σ_j secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Perluasan linear ∂_n pada kombinasi linear rantai c = sum k_j σ_j Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>∂_n(a σ_1 + b σ_2) = a ∂_n(σ_1) + b ∂_n(σ_2) (sifat homomorfisme grup).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas masing-masing simpleks lalu jumlahkan suku-suku sejenis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika c = 2[0,1] - [1,2], maka ∂_1(c) = 2([1]-[0]) - ([2]-[1]) = -2[0] + 3[1] - [2]. Latihan: Hitung ∂_1([0,1] + [1,2] + [2,3]). Kunci: [3] - [0] (teleskopis.).</p>
  <h4>Batas Cakupan</h4><p>Aljabar linear atas Z.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 3A.</p>
  <h4>Kesalahan umum</h4><p>Hanya menerapkan ∂ pada simpleks tunggal dan melupakan koefisien pengali.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada operator batas: Mengubah operator batas ∂_n menjadi matriks bilangan bulat saat kompleks berhingga</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi mengubah operator batas ∂_n menjadi matriks bilangan bulat saat kompleks berhingga secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Mengubah operator batas ∂_n menjadi matriks bilangan bulat saat kompleks berhingga Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom ke-j matriks [∂_n] berisi koefisien batas dari basis n-simpleks ke-j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukuran matriks adalah (banyak (n-1)-simpleks) × (banyak n-simpleks).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk segitiga (V=3, E=3, F=1): [∂_1] berukuran 3×3 dan [∂_2] berukuran 3×1 berisi entri (1, -1, 1)^T. Latihan: Apa syarat matriks agar ∂_1 ∘ ∂_2 = 0? Kunci: hasil kali matriks [∂_1][∂_2] = 0.</p>
  <h4>Batas Cakupan</h4><p>Alat komputasi praktis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 13–14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi baris dan kolom matriks batas (itu matriks kobatas).</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada operator batas: Format tabel pemetaan basis ∂_n tiap simpleks sebelum menyusun matriks</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi format tabel pemetaan basis ∂_n tiap simpleks sebelum menyusun matriks secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Format tabel pemetaan basis ∂_n tiap simpleks sebelum menyusun matriks Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom: Simpleks σ | Rumus batas ∂_n(σ) | Bentuk sederhana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seragamkan urutan titik sudut basis (misal indeks menaik).</p>
  <h4>Contoh &amp; latihan</h4><p>Tulis [0,2] (bukan -[2,0]) saat membandingkan dengan kolom basis [0,2]. Latihan: Sederhanakan [1,2] + [2,1]. Kunci: 0.</p>
  <h4>Batas Cakupan</h4><p>Disiplin notasi.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencampur basis [0,2] dan [2,0] sebagai dua kolom berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan menyusun rantai pada operator batas: Latihan menghitung ∂_2 dari dua segitiga yang berbagi satu rusuk diagonal [0,2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan menghitung ∂_2 dari dua segitiga yang berbagi satu rusuk diagonal [0,2] secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan menghitung ∂_2 dari dua segitiga yang berbagi satu rusuk diagonal [0,2] Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua segitiga: T_1 = [0,1,2] dan T_2 = [0,2,3] dengan orientasi CCW selaras.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan ∂_2(T_1) + ∂_2(T_2) dan amati rusuk diagonal saling meniadakan!</p>
  <h4>Contoh &amp; latihan</h4><p>∂_2(T_1) = [1,2]-[0,2]+[0,1]; ∂_2(T_2) = [2,3]-[0,3]+[0,2]. Jumlah = [0,1]+[1,2]+[2,3]-[0,3] (rusuk [0,2] lenyap.). Latihan: Apa yang terjadi bila T_2 dihitung sebagai [0,3,2] (orientasi berlawanan)? Kunci: rusuk diagonal malah berganda jadi -2[0,2].</p>
  <h4>Batas Cakupan</h4><p>Intuisi pembatalan batas dalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 4 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih orientasi kedua segitiga tidak konsisten sehingga diagonal tak saling hapus.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Sifat batas berbatas nol</h2></summary>
<p><strong>Catatan:</strong> Membuktikan identitas fundamental ∂_{n-1} ∘ ∂_n = 0 yang menjamin grup homologi terdefinisi.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada sifat batas berbatas nol: Bukti aljabar langsung ∂_{n-1}(∂_n [v_0, ..., v_n]) = 0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi bukti aljabar langsung ∂_{n-1}(∂_n [v_0, ..., v_n]) = 0 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Bukti aljabar langsung ∂_{n-1}(∂_n [v_0, ..., v_n]) = 0 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pasangan penghapusan (v_i, v_j) dengan i kurang dari j muncul tepat 2 kali dengan tanda berlawanan: (-1)^{i+j} dan (-1)^{i+j-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis penjumlahan ganda i ≠ j lalu pisahkan i kurang dari j dan i lebih dari j; seluruh suku saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n=2: ∂_1(∂_2 [0,1,2]) = ∂_1([1,2]-[0,2]+[0,1]) = ([2]-[1])-([2]-[0])+([1]-[0]) = 0. Latihan: Mengapa j turun indeks menjadi j-1 saat i kurang dari j dihapus lebih dulu? Kunci: panjang daftar berkurang 1.</p>
  <h4>Batas Cakupan</h4><p>Bukti terpenting dalam teori homologi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Mengira ∂^2 = 0 hanya berlaku untuk segitiga datar (berlaku untuk semua dimensi.).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada sifat batas berbatas nol: Verifikasi ∂_1 ∘ ∂_2 = 0 pada matriks contoh segitiga</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi verifikasi ∂_1 ∘ ∂_2 = 0 pada matriks contoh segitiga secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Verifikasi ∂_1 ∘ ∂_2 = 0 pada matriks contoh segitiga Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kalikan matriks [∂_1] (3×3) dengan [∂_2] (3×1) dan pastikan vektor hasil adalah (0, 0, 0)^T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perkalian matriks baris-kali-kolom biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris titik 0: (-1)(1) + (-1)(-1) + (0)(1) = -1 + 1 = 0 (dan serupa baris 1 serta 2). Latihan: Jika suatu entri hasil kali ≠ 0, kesalahan apa yang terjadi? Kunci: salah tanda pada salah satu entri [∂_1] atau [∂_2].</p>
  <h4>Batas Cakupan</h4><p>Cek numerik matriks.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 4A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemeriksaan [∂_1][∂_2] = 0 sebelum menghitung ker/im.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada sifat batas berbatas nol: Konsekuensi im(∂_{n+1}) ⊆ ker(∂_n) (setiap batas pasti siklus)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi konsekuensi im(∂_{n+1}) ⊆ ker(∂_n) (setiap batas pasti siklus) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Konsekuensi im(∂_{n+1}) ⊆ ker(∂_n) (setiap batas pasti siklus) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika b = ∂_{n+1}(c), maka ∂_n(b) = ∂_n(∂_{n+1}(c)) = 0 sehingga b ∈ ker(∂_n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan Z_n = ker(∂_n) (siklus) dan B_n = im(∂_{n+1}) (batas), maka B_n ⊆ Z_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Keliling segitiga adalah batas (∈ B_1) sehingga otomatis siklus (∈ Z_1), akibatnya terpetakan ke 0 di H_1. Latihan: Apakah kebalikannya (Z_n ⊆ B_n) selalu benar? Kunci: tidak, selisihnya justru adalah grup homologi H_n!</p>
  <h4>Batas Cakupan</h4><p>Inti definisi homologi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menukar inklusi menjadi Z_n ⊆ B_n.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada sifat batas berbatas nol: Format dokumentasi uji verifikasi ∂^2 = 0 pada setiap dimensi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi format dokumentasi uji verifikasi ∂^2 = 0 pada setiap dimensi secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Format dokumentasi uji verifikasi ∂^2 = 0 pada setiap dimensi Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Catat hasil ∂_0 ∘ ∂_1, ∂_1 ∘ ∂_2, dan dimensi tertinggi yang diuji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri tanda 'terverifikasi 0' untuk tiap komposisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dimensi 1: ∂_0 ∘ ∂_1 = 0 (karena ∂_0 = 0). Dimensi 2: [∂_1][∂_2] = 0. Latihan: Untuk ruang berdimensi 2 (torus), berapa matriks batas tak-nol yang ada? Kunci: tepat dua (∂_1 dan ∂_2).</p>
  <h4>Batas Cakupan</h4><p>Checklist pra-homologi.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi ∂_1 ∘ ∂_2 = 0 pada torus.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan menyusun rantai pada sifat batas berbatas nol: Latihan membuktikan ∂_2(∂_3 [0,1,2,3]) = 0 dengan mencoret 12 suku rusuk berpasangan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan membuktikan ∂_2(∂_3 [0,1,2,3]) = 0 dengan mencoret 12 suku rusuk berpasangan secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan membuktikan ∂_2(∂_3 [0,1,2,3]) = 0 dengan mencoret 12 suku rusuk berpasangan Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Tetrahedron memiliki 4 muka; batas masing-masing 3 rusuk menghasilkan 12 suku yang berpasangan saling hapus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan berdasarkan rusuk yang sama ([0,1], [0,2], [0,3], [1,2], [1,3], [2,3]).</p>
  <h4>Contoh &amp; latihan</h4><p>Rusuk [1,2] muncul +[1,2] dari +[1,2,3] dan -[1,2] dari +[0,1,2] → 0. Kelima rusuk lain sama-sama lenyap. Latihan: Ada berapa rusuk unik pada Δ^3? Kunci: C(4,2) = 6 rusuk (masing-masing muncul 2 kali berlawanan tanda).</p>
  <h4>Batas Cakupan</h4><p>Latihan n = 3.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Subbab 4A.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda muka kedua -[0,2,3].</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa batas pada sifat batas berbatas nol: Pengingat bahwa batas rantai tak-nol bisa nol tanpa harus menjadi batas dari dimensi lebih tinggi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi pengingat bahwa batas rantai tak-nol bisa nol tanpa harus menjadi batas dari dimensi lebih tinggi secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Pengingat bahwa batas rantai tak-nol bisa nol tanpa harus menjadi batas dari dimensi lebih tinggi Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus sejati: c ∈ Z_n namun c ∉ B_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan pengujian '∂_n(c) = 0' dari pengujian 'apakah ada d dengan ∂_{n+1}(d) = c'.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada keliling segitiga kosong (S^1, tanpa muka isi), c = [0,1]+[1,2]+[2,0] memenuhi ∂_1(c)=0 tetapi C_2=0 sehingga tak ada d dengan ∂_2(d)=c (mewakili generator H_1(S^1) ≅ Z). Latihan: Bila muka segitiga diisi penuh (D^2), status c? Kunci: c ∈ B_1 sehingga [c] = 0 di H_1(D^2).</p>
  <h4>Batas Cakupan</h4><p>Pembeda siklus vs batas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 menuju Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira ∂_1(c)=0 berarti c pasti sama dengan 0 di H_1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Membentuk grup homologi</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan H_n(X) = Z_n / B_n beserta kelas homologi [c] dan bilangan Betti β_n.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada membentuk grup homologi: Menghitung H_n = ker(∂_n) / im(∂_{n+1}) pada kompleks segitiga kosong (S^1) vs penuh (D^2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menghitung h_n = ker(∂_n) / im(∂_{n+1}) pada kompleks segitiga kosong (s^1) vs penuh (d^2) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menghitung H_n = ker(∂_n) / im(∂_{n+1}) pada kompleks segitiga kosong (S^1) vs penuh (D^2) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua siklus z_1, z_2 bersifat homolog (z_1 ~ z_2) jika z_1 - z_2 ∈ B_n (selisihnya adalah batas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ker(∂_n), hitung im(∂_{n+1}), lalu ambil grup hasil bagi abeliannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Segitiga kosong: Z_1 ≅ Z, B_1 = 0 → H_1 = Z/0 ≅ Z. Segitiga penuh: Z_1 ≅ Z, B_1 ≅ Z → H_1 = Z/Z = 0. Latihan: Hitung H_0 segitiga kosong (V=3 terhubung). Kunci: Z_0 = Z^3, B_0 ≅ Z^2 → H_0 ≅ Z.</p>
  <h4>Batas Cakupan</h4><p>Contoh paling jernih untuk H_n.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan dimensi/peringkat tanpa memeriksa kemungkinan torsi (seperti Z/2Z pada RP^2!).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada membentuk grup homologi: Hubungan dengan torsi: contoh H_1(RP^2) ≅ Z/2Z (batas berupa 2 kali siklus.)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi hubungan dengan torsi: contoh h_1(rp^2) ≅ z/2z (batas berupa 2 kali siklus.) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Hubungan dengan torsi: contoh H_1(RP^2) ≅ Z/2Z (batas berupa 2 kali siklus.) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §75).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Z_1 = ⟨a⟩ ≅ Z dan B_1 = ⟨2a⟩ ≅ 2Z, maka hasil bagi H_1 = Z/2Z (grup siklik orde 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengasumsikan seluruh H_n bebas torsi; selalu periksa faktor pembagi bilangan bulat (Smith Normal Form sederhana).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bidang projektif RP^2 (kata aa), batas muka adalah ∂_2(F) = 2a sehingga Z_1 = Z a dan B_1 = 2Z a → H_1(RP^2) ≅ Z/2Z. Latihan: Berapa H_2(RP^2)? Kunci: 0 (karena ∂_2(F) = 2a ≠ 0 sehingga ker(∂_2) = 0).</p>
  <h4>Batas Cakupan</h4><p>Pengantar torsi dasar.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan ke Buku 29 (RP^2).</p>
  <h4>Kesalahan umum</h4><p>Mengira H_1(RP^2) = 0 karena peringkat bebasnya 0 (mengabaikan torsi Z/2Z.).</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada membentuk grup homologi: Teorema Euler-Poincaré: χ(X) = sum (-1)^n β_n (peringkat bebas H_n)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi teorema euler-poincaré: χ(x) = sum (-1)^n β_n (peringkat bebas h_n) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Teorema Euler-Poincaré: χ(X) = sum (-1)^n β_n (peringkat bebas H_n) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kompleks berhingga, sum (-1)^n rank(C_n) = sum (-1)^n rank(H_n) = χ(X).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Euler-Poincaré sebagai uji silang global perhitungan homologi.</p>
  <h4>Contoh &amp; latihan</h4><p>Torus T^2: β_0=1, β_1=2, β_2=1 → χ = 1 - 2 + 1 = 0 (cocok dengan V-E+F = 0!). RP^2: β_0=1, β_1=0, β_2=0 → χ = 1 - 0 + 0 = 1 (cocok!). Latihan: Cek χ untuk S^2 (β_0=1, β_1=0, β_2=1). Kunci: 1 - 0 + 1 = 2.</p>
  <h4>Batas Cakupan</h4><p>Torsi tidak memengaruhi χ.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 29 (χ) langsung ke Buku 31 (H_n).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan orde torsi (misal 2 dari Z/2Z) ke dalam bilangan Betti β_1.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada membentuk grup homologi: Format tabel perhitungan homologi: Dimensi n | C_n | Z_n | B_n | H_n | β_n</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi format tabel perhitungan homologi: dimensi n | c_n | z_n | b_n | h_n | β_n secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Format tabel perhitungan homologi: Dimensi n | C_n | Z_n | B_n | H_n | β_n Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Sertakan semua dimensi dari n=0 hingga dimensi tertinggi kompleks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan uji balik Euler-Poincaré ditulis di baris bawah tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Segitiga kosong: n=0 (Z^3, Z^3, Z^2, Z, 1); n=1 (Z^3, Z, 0, Z, 1). Cek χ = 3-3 = 1-1 = 0. Latihan: Mengapa χ(S^1) = 0? Kunci: β_0 - β_1 = 1 - 1 = 0.</p>
  <h4>Batas Cakupan</h4><p>Format standar.</p>
  <h4>Keterkaitan</h4><p>Dipakai di Bab 11 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melupakan baris n=0 saat mengecek Euler-Poincaré.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa batas pada membentuk grup homologi: Uji keabsahan pembagian Z_n / B_n: pastikan rank(B_n) ≤ rank(Z_n)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi uji keabsahan pembagian z_n / b_n: pastikan rank(b_n) ≤ rank(z_n) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Uji keabsahan pembagian Z_n / B_n: pastikan rank(B_n) ≤ rank(Z_n) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>rank(Z_n) = rank(C_n) - rank(im ∂_n) (teorema rank-nullity).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kesesuaian dimensi aljabar pada setiap langkah n.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada torus (C_0=Z, C_1=Z^3, C_2=Z^2): rank(∂_1)=0, rank(∂_2)=1 → Z_1=Z^3, B_1=Z → rank(H_1) = 3-1 = 2 (tepat.). Latihan: Cek rank(H_2) pada torus. Kunci: Z_2 = ker(∂_2) = Z^{2-1} = Z, B_2 = 0 → H_2 ≅ Z.</p>
  <h4>Batas Cakupan</h4><p>Validasi aljabar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 menuju Bab 6 (homologi titik).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rank(im ∂_n) yang salah sehingga memperoleh rank(H_n) negatif.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Homologi ruang titik</h2></summary>
<p><strong>Catatan:</strong> Menghitung homologi singular ruang satu titik X = {p} secara penuh dari definisi.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada homologi ruang titik: Barisan kompleks rantai singular pada X = {p}: tiap C_n({p}) ≅ Z</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi barisan kompleks rantai singular pada x = {p}: tiap c_n({p}) ≅ z secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Barisan kompleks rantai singular pada X = {p}: tiap C_n({p}) ≅ Z Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tiap n ≥ 0 hanya ada satu peta konstan σ_n: Δ^n → {p}, sehingga C_n ≅ Z ⟨σ_n⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ∂_n(σ_n) = sum_{i=0}^n (-1)^i σ_{n-1} berdasarkan paritas n.</p>
  <h4>Contoh &amp; latihan</h4><p>n ganjil (n=1,3,5,...): jumlah suku genap (n+1) sehingga (-1)^i saling habis → ∂_n = 0. n genap (n=2,4,...): sisa 1 suku → ∂_n(σ_n) = σ_{n-1} (isomorfisme.). Latihan: Hitung ∂_3(σ_3). Kunci: σ_2 - σ_2 + σ_2 - σ_2 = 0.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan singular paling fundamental.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2B dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menebak ∂_n = 0 untuk semua dimensi n pada ruang titik.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada homologi ruang titik: Hasil akhir H_0({p}) ≅ Z dan H_n({p}) = 0 untuk semua n ≥ 1</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi hasil akhir h_0({p}) ≅ z dan h_n({p}) = 0 untuk semua n ≥ 1 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Hasil akhir H_0({p}) ≅ Z dan H_n({p}) = 0 untuk semua n ≥ 1 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>... → Z →^1 Z →^0 Z →^1 Z →^0 Z → 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan ker dan im pada tiap posisi n.</p>
  <h4>Contoh &amp; latihan</h4><p>n=0: Z_0=Z, B_0=0 → H_0=Z. n=1: Z_1=Z, B_1=Z (dari ∂_2=1) → H_1=0. n=2: Z_2=0, B_2=0 → H_2=0. Latihan: Hitung H_4({p}). Kunci: 0 (ker ∂_4 = 0).</p>
  <h4>Batas Cakupan</h4><p>Uji konsistensi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 6A.</p>
  <h4>Kesalahan umum</h4><p>Mengira H_1({p}) = Z karena ∂_1 = 0 (lupa bahwa im ∂_2 = Z.).</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada homologi ruang titik: Perluasan ke ruang dapat dikerutkan (contractible) akibat sifat homotopi-invarian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi perluasan ke ruang dapat dikerutkan (contractible) akibat sifat homotopi-invarian secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Perluasan ke ruang dapat dikerutkan (contractible) akibat sifat homotopi-invarian Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X ≃ {p} (seperti R^n dan D^n), maka H_0(X) ≅ Z dan H_n(X) = 0 untuk semua n ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kesetaraan homotopi untuk menghindari perhitungan rantai panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Cakram D^2, ruang R^3, dan pohon graf terhubung semuanya memiliki H_0 ≅ Z dan H_n = 0 (n ≥ 1). Latihan: Hitung H_2(R^3). Kunci: 0 (karena R^3 contractible).</p>
  <h4>Batas Cakupan</h4><p>Akibat sifat homotopi-invarian.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 7–8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap H_n(R^3) ≠ 0 hanya karena ruangnya berdimensi 3.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada homologi ruang titik: Notasi homologi tereduksi H̃_n(X) (membuat H̃_0({p}) = 0)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi notasi homologi tereduksi h̃_n(x) (membuat h̃_0({p}) = 0) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Notasi homologi tereduksi H̃_n(X) (membuat H̃_0({p}) = 0) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Augmentasi ε: C_0 → Z (sum k_i ↦ sum k_i) menghilangkan satu salinan Z dari H_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>H_0(X) ≅ H̃_0(X) ⊕ Z; untuk n ≥ 1, H̃_n(X) = H_n(X).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ruang satu titik, H̃_n({p}) = 0 untuk SELURUH n ≥ 0. Latihan: Apa H̃_0 dari ruang dengan 2 komponen terhubung? Kunci: Z (bukan Z^2).</p>
  <h4>Batas Cakupan</h4><p>Notasi ringkas standar Hatcher.</p>
  <h4>Keterkaitan</h4><p>Dipakai di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap H̃_1 berbeda dari H_1.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan menyusun rantai pada homologi ruang titik: Latihan menghitung H_0 dari ruang diskret berisi k titik terpisah</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan menghitung h_0 dari ruang diskret berisi k titik terpisah secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan menghitung H_0 dari ruang diskret berisi k titik terpisah Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>C_n(∐ X_α) = ⊕ C_n(X_α) sehingga homologi gabungan adalah jumlah langsung komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan H_0 setiap titik terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ruang 4 titik diskret: H_0 ≅ Z^4 dan H_n = 0 (n ≥ 1). Latihan: Berapa H̃_0 dari 4 titik diskret? Kunci: Z^3.</p>
  <h4>Batas Cakupan</h4><p>Sifat aditivitas komponen.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 menuju Bab 7 (lingkaran).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan H_0 dari ruang diskret 4 titik sebagai Z/4Z (keliru.).</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Homologi lingkaran</h2></summary>
<p><strong>Catatan:</strong> Menghitung homologi lingkaran S^1 dan mengaitkannya ke angka lilit serta derajat peta.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada homologi lingkaran: Homologi S^1 dari Δ-kompleks minimal: V=1 titik (v), E=1 loop (e), F=0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi homologi s^1 dari δ-kompleks minimal: v=1 titik (v), e=1 loop (e), f=0 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Homologi S^1 dari Δ-kompleks minimal: V=1 titik (v), E=1 loop (e), F=0 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleks rantai: 0 → Z ⟨e⟩ →^0 Z ⟨v⟩ → 0 karena ∂_1(e) = v - v = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langsung baca H_0 = Z dan H_1 = Z, serta H_n = 0 untuk n ≥ 2.</p>
  <h4>Contoh &amp; latihan</h4><p>H_0(S^1) ≅ Z, H_1(S^1) ≅ Z, H_n(S^1) = 0 (n ≥ 2). Latihan: Cek Euler-Poincaré pada S^1. Kunci: 1 - 1 + 0 = 0.</p>
  <h4>Batas Cakupan</h4><p>Contoh Δ-kompleks paling sederhana.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan muka cakram F=1 saat menghitung S^1 (itu jadi D^2!).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada homologi lingkaran: Bandingkan hasil Δ-kompleks (1 titik, 1 rusuk) dengan segitiga kosong (3 titik, 3 rusuk)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi bandingkan hasil δ-kompleks (1 titik, 1 rusuk) dengan segitiga kosong (3 titik, 3 rusuk) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Bandingkan hasil Δ-kompleks (1 titik, 1 rusuk) dengan segitiga kosong (3 titik, 3 rusuk) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua model menghasilkan tepat H_0 ≅ Z dan H_1 ≅ Z (bukti invariansi triangulasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan Z_1 sama-sama dibangun oleh satu siklus keliling penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segitiga kosong, generator H_1 adalah [e_1 + e_2 + e_3]; pada Δ-kompleks minimal, generatornya [e]. Latihan: Berapa β_1 keduanya? Kunci: sama-sama β_1 = 1.</p>
  <h4>Batas Cakupan</h4><p>Konsistensi dua model.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Mengira banyak generator H_1 bergantung pada banyak rusuk segitiga.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada homologi lingkaran: Peran generator H_1(S^1) ≅ Z dalam membaca derajat peta f: S^1 → S^1</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi peran generator h_1(s^1) ≅ z dalam membaca derajat peta f: s^1 → s^1 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Peran generator H_1(S^1) ≅ Z dalam membaca derajat peta f: S^1 → S^1 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap peta f: S^1 → S^1 menginduksi f_*: H_1(S^1) → H_1(S^1) berupa perkalian dengan bilangan bulat deg(f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan deg(f) pada z ↦ z^k dengan angka lilit W = k dari Buku 30.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta f(z) = z^3 pada lingkaran satuan menginduksi perkalian ×3 pada Z (deg(f) = 3). Latihan: Berapa derajat peta konstan f(z) = 1? Kunci: deg(f) = 0.</p>
  <h4>Batas Cakupan</h4><p>Jembatan ke Buku 30.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Buku 30 dan Buku 31.</p>
  <h4>Kesalahan umum</h4><p>Mengira f_* pada H_1 selalu berupa identitas.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada homologi lingkaran: Catatan standar homologi S^1 dan ruang homotopi setara (silinder, anulus, R^2\{0})</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi catatan standar homologi s^1 dan ruang homotopi setara (silinder, anulus, r^2\{0}) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Catatan standar homologi S^1 dan ruang homotopi setara (silinder, anulus, R^2\{0}) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Silinder S^1 × I, anulus, pita Möbius, dan R^2\{0} semuanya retrak deformasi ke S^1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat homotopi-invarian untuk menulis homologi keempatnya sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Keempat ruang memiliki H_0 ≅ Z, H_1 ≅ Z, dan H_n = 0 (n ≥ 2). Latihan: Mengapa pita Möbius punya H_1 = Z sama seperti silinder? Kunci: keduanya retrak deformasi ke lingkaran tengahnya S^1.</p>
  <h4>Batas Cakupan</h4><p>Daftar ruang setara S^1.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira pita Möbius memiliki H_1 = Z/2Z (itu RP^2, bukan pita Möbius.).</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan menyusun rantai pada homologi lingkaran: Latihan memeriksa dua lintasan berbeda yang membentuk kelas homologi sama di S^1</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan memeriksa dua lintasan berbeda yang membentuk kelas homologi sama di s^1 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan memeriksa dua lintasan berbeda yang membentuk kelas homologi sama di S^1 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Di S^1, keliling penuh dua kali menghasilkan kelas 2[e] ∈ H_1(S^1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis rantai gabungan dan faktorkan terhadap generator [e].</p>
  <h4>Contoh &amp; latihan</h4><p>3[e] - [e] = 2[e] (sama kelas dengan mengelilingi dua kali CCW). Latihan: Kelas dari [e] - [e]? Kunci: 0 (homolog dengan titik).</p>
  <h4>Batas Cakupan</h4><p>Aljabar generator.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Subbab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menulis 2[e] = 0 di S^1 (salah, H_1(S^1) = Z bebas torsi.).</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa batas pada homologi lingkaran: Uji mengapa tidak ada batas 2D pada S^1 (C_2 = 0 ⇒ B_1 = 0)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi uji mengapa tidak ada batas 2d pada s^1 (c_2 = 0 ⇒ b_1 = 0) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Uji mengapa tidak ada batas 2D pada S^1 (C_2 = 0 ⇒ B_1 = 0) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Tanpa 2-simpleks tak-degenerasi, tak ada loop tak-nol di S^1 yang menjadi batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfirmasi B_1 = 0 sehingga H_1 = Z_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Ini alasan matematis mengapa lubang 1D lingkaran tidak pernah dapat 'diisi' tanpa menambah muka 2D. Latihan: Apa yang berubah bila cakram D^2 ditempelkan ke S^1? Kunci: B_1 menjadi Z sehingga H_1 turun menjadi 0.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 menuju Bab 8 (bola).</p>
  <h4>Keterkaitan</h4><p>Kunci pembeda S^1 vs D^2.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengklaim [e] adalah batas pada S^1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Homologi bola</h2></summary>
<p><strong>Catatan:</strong> Menentukan homologi bola berdimensi k (S^k) menggunakan Δ-kompleks dan induksi dimensi.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada homologi bola: Homologi bola S^2 dari dua segitiga 2D yang direkatkan di sepanjang batasnya (atau tetrahedron berongga)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi homologi bola s^2 dari dua segitiga 2d yang direkatkan di sepanjang batasnya (atau tetrahedron berongga) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Homologi bola S^2 dari dua segitiga 2D yang direkatkan di sepanjang batasnya (atau tetrahedron berongga) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bola S^k (k ≥ 1): H̃_k(S^k) ≅ Z dan H̃_n(S^k) = 0 untuk n ≠ k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pada tetrahedron berongga: V=4, E=6, F=4 → H_0=Z, H_1=0, H_2=Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Jumlah keempat muka tetrahedron berongga dengan orientasi luar membentuk 2-siklus sejati (∂_2 = 0) tanpa ada 3-simpleks isi (C_3=0) → H_2(S^2) ≅ Z. Latihan: Berapa χ(S^2) dari Euler-Poincaré? Kunci: 1 - 0 + 1 = 2.</p>
  <h4>Batas Cakupan</h4><p>Untuk pembuktian penuh via Mayer-Vietoris / deret tepat pasangan, dirujuk ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira H_1(S^2) = Z.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada homologi bola: Cek paritas Euler pada bola berdimensi k: χ(S^k) = 1 + (-1)^k</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi cek paritas euler pada bola berdimensi k: χ(s^k) = 1 + (-1)^k secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Cek paritas Euler pada bola berdimensi k: χ(S^k) = 1 + (-1)^k Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>k genap (S^0, S^2, S^4, ...): χ = 2. k ganjil (S^1, S^3, S^5, ...): χ = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Euler-Poincaré dari H_0 = Z dan H_k = Z.</p>
  <h4>Contoh &amp; latihan</h4><p>S^3 memiliki H_0 = Z, H_3 = Z, sisanya 0 → χ(S^3) = 1 - 1 = 0. Latihan: Hitung χ(S^4). Kunci: 1 + (-1)^4 = 2.</p>
  <h4>Batas Cakupan</h4><p>Pola dimensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menulis χ(S^3) = 2 karena mengira semua bola ber-χ = 2.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada homologi bola: Perbedaan topologis tajam R^m vs R^n melalui homologi S^{m-1} vs S^{n-1}</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi perbedaan topologis tajam r^m vs r^n melalui homologi s^{m-1} vs s^{n-1} secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Perbedaan topologis tajam R^m vs R^n melalui homologi S^{m-1} vs S^{n-1} Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Menghapus satu titik dari R^n menghasilkan R^n\{0} ≃ S^{n-1}, yang memiliki H_{n-1} ≅ Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan homologi bola untuk membuktikan R^m ≇ R^n (sejalan dengan Invarian Domain Buku 30).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika R^2 ≅ R^3, maka R^2\{0} ≅ R^3\{0} sehingga H_1(S^1) ≅ H_1(S^2), yaitu Z ≅ 0 (kontradiksi.). Latihan: Buktikan R^3 ≇ R^4 dengan cara sama. Kunci: H_2(S^2) = Z ≠ 0 = H_2(S^3).</p>
  <h4>Batas Cakupan</h4><p>Aplikasi langsung paling terkenal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Buku 30 Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menghapus titik asal tanpa mencatat kesetaraan homotopi ke S^{n-1}.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada homologi bola: Tabel homologi bola S^0, S^1, S^2, S^3 beserta χ-nya</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi tabel homologi bola s^0, s^1, s^2, s^3 beserta χ-nya secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Tabel homologi bola S^0, S^1, S^2, S^3 beserta χ-nya Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>S^0: H_0=Z^2, χ=2; S^1: H_0=H_1=Z, χ=0; S^2: H_0=H_2=Z, χ=2; S^3: H_0=H_3=Z, χ=0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tegas H_n = 0 untuk seluruh dimensi lain.</p>
  <h4>Contoh &amp; latihan</h4><p>S^k selalu hanya memiliki paling banyak 2 grup homologi tak nol (n=0 dan n=k). Latihan: Sebutkan semua grup homologi tak nol dari S^5. Kunci: H_0 ≅ Z dan H_5 ≅ Z.</p>
  <h4>Batas Cakupan</h4><p>Tabel referensi.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa S^0 = {-1, +1} memiliki H_0 = Z^2 (bukan Z.).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa batas pada homologi bola: Bukti tak adanya retraksi bola tertutup D^{n+1} → S^n (Brouwer dimensi umum)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi bukti tak adanya retraksi bola tertutup d^{n+1} → s^n (brouwer dimensi umum) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Bukti tak adanya retraksi bola tertutup D^{n+1} → S^n (Brouwer dimensi umum) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ada retraksi r: D^{n+1} → S^n, komposisi S^n ↪ D^{n+1} → S^n memaksa id: Z → 0 → Z (kontradiksi.).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fungtorialitas H_n untuk mendapatkan kontradiksi satu baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n=1 ini membuktikan tidak ada retraksi D^2 → S^1 (sejalan Buku 30 Bab 10E); untuk n=2 membuktikan D^3 → S^2 juga mustahil. Latihan: Mengapa kontradiksi muncul di H_n? Kunci: identitas pada Z tak mungkin memfaktor melalui grup nol 0.</p>
  <h4>Batas Cakupan</h4><p>Bukti fungtorial elegan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 menuju Bab 9 (simplicial).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari kontradiksi di H_0 alih-alih H_n.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Homologi simplicial</h2></summary>
<p><strong>Catatan:</strong> Menghitung homologi secara efisien memakai kompleks simplicial / Δ-kompleks berhingga.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada homologi simplicial: Pembangunan Δ-kompleks minimal pada torus T^2 (1 titik, 3 rusuk, 2 segitiga)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi pembangunan δ-kompleks minimal pada torus t^2 (1 titik, 3 rusuk, 2 segitiga) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Pembangunan Δ-kompleks minimal pada torus T^2 (1 titik, 3 rusuk, 2 segitiga) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Δ-kompleks memperbolehkan titik sudut yang sama dipakai berulang pada satu simpleks selama urutan orientasi terjaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persegi torus dibagi 1 diagonal c: T_1 (batas a+b-c) dan T_2 (batas b+a-c).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada torus Δ-kompleks: C_0=Z, C_1=Z^3, C_2=Z^2 (jauh lebih ringkas dibanding simplicial sejati yang butuh V=7, E=21, F=14!). Latihan: Berapa perbandingan jumlah segitiga kedua model torus? Kunci: 2 vs 14.</p>
  <h4>Batas Cakupan</h4><p>Metode komputasi pilihan utama.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengira Δ-kompleks boleh mengabaikan arah panah diagonal c.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada homologi simplicial: Perbedaan syarat simplicial sejati vs Δ-kompleks</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi perbedaan syarat simplicial sejati vs δ-kompleks secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Perbedaan syarat simplicial sejati vs Δ-kompleks Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kompleks simplicial sejati, setiap simpleks ditentukan secara unik oleh himpunan titik sudutnya yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah ada dua rusuk berbagi pasangan ujung titik yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Δ-kompleks torus, ketiga rusuk a, b, c semuanya menghubungkan v ke v sehingga bukan kompleks simplicial sejati, tetapi sangat sah sebagai Δ-kompleks. Latihan: Apakah tetrahedron berongga termasuk kompleks simplicial sejati? Kunci: ya (4 titik berbeda).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan istilah tepat.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menyebut persegi torus berdiagonal sebagai kompleks simplicial sejati.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada homologi simplicial: Keunggulan praktis homologi simplicial: matriks berdimensi kecil dapat dihitung tangan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi keunggulan praktis homologi simplicial: matriks berdimensi kecil dapat dihitung tangan secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Keunggulan praktis homologi simplicial: matriks berdimensi kecil dapat dihitung tangan Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Dibanding C_n singular yang tak terhingga besar, C_n simplicial/Δ berhingga dan langsung dapat dihitung dengan aljabar linear atas Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bangun Δ-kompleks minimal bila ruang adalah permukaan poligonal.</p>
  <h4>Contoh &amp; latihan</h4><p>Hanya butuh 2 persamaan ∂_2 pada torus untuk memperoleh H_0=Z, H_1=Z^2, H_2=Z (dibahas penuh di Bab 18). Latihan: Sebutkan 1 ruang yang mudah dibuat Δ-kompleks 1 titik, 2 rusuk, 1 muka. Kunci: bola (digon?) atau RP^2 (dengan 2 titik, 2 rusuk, 1 muka?).</p>
  <h4>Batas Cakupan</h4><p>Alasan komputasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 10 (kesetaraan).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendaftar seluruh simpleks singular torus secara manual.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada homologi simplicial: Format inventaris Δ-kompleks (daftar n-simpleks dan orientasi)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi format inventaris δ-kompleks (daftar n-simpleks dan orientasi) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Format inventaris Δ-kompleks (daftar n-simpleks dan orientasi) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Tulis himpunan V, daftar E beserta ujung awal-akhir, dan daftar F beserta tiga sisi berurutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap sisi berbatas jelas sebelum menulis rumus ∂_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Torus minimal: V={v}; E={a, b, c} (semua v→v); F={U, L} dengan ∂_2(U)=a+b-c, ∂_2(L)=a+b-c. Latihan: Hitung ∂_2(U - L). Kunci: 0 (generator H_2(T^2) ≅ Z.).</p>
  <h4>Batas Cakupan</h4><p>Format inventaris.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencatat orientasi muka U dan L.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan menyusun rantai pada homologi simplicial: Latihan mencari 2-siklus pada model Δ-kompleks torus U dan L</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan mencari 2-siklus pada model δ-kompleks torus u dan l secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan mencari 2-siklus pada model Δ-kompleks torus U dan L Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Cari kombinasi αU + βL sehingga ∂_2(αU + βL) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan ∂_2(U) = a+b-c dan ∂_2(L) = a+b-c lalu samakan tiap koefisien rusuk ke nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena ∂_2(U) = ∂_2(L) = a+b-c (dengan orientasi konsisten), ∂_2(αU + βL) = (α+β)(a+b-c) = 0 ⇔ β = -α. Jadi Z_2 = Z(U - L). Latihan: Mengapa U - L berorientasi keluar penuh? Kunci: karena orientasi kedua segitiga di dalam persegi telah dibuat berlawanan pada arah c sehingga c saling hapus.</p>
  <h4>Batas Cakupan</h4><p>Latihan inti torus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis U + L sebagai 2-siklus padahal ∂_2(U + L) = 2(a+b-c) ≠ 0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Kesetaraan dengan homologi singular</h2></summary>
<p><strong>Catatan:</strong> Menyatakan Teorema Kesetaraan H_n^Δ(X) ≅ H_n(X) dan makna teoretisnya.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh pembanding pada kesetaraan dengan homologi singular: Mengapa homologi Δ-kompleks (mudah dihitung) selalu isomorfik dengan homologi singular (invarian topologis)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi mengapa homologi δ-kompleks (mudah dihitung) selalu isomorfik dengan homologi singular (invarian topologis) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Mengapa homologi Δ-kompleks (mudah dihitung) selalu isomorfik dengan homologi singular (invarian topologis) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta inklusi ι: Δ_n(X) → C_n(X) menginduksi isomorfisme ι_*: H_n^Δ(X) →≅ H_n(X) untuk semua n (Hatcher Thm 2.27).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai dua peran berbeda: Δ untuk hitung, singular untuk bukti invariansi homeomorfisme/homotopi.</p>
  <h4>Contoh &amp; latihan</h4><p>Berkat teorema ini, perhitungan Δ pada torus (H_1=Z^2) langsung sah sebagai homologi topologis sejati yang tidak berubah oleh homeomorfisme apa pun. Latihan: Mengapa kita tidak cukup memakai homologi simplicial saja sejak awal? Kunci: sulit membuktikan secara langsung bahwa hasil tak bergantung pada pilihan triangulasi.</p>
  <h4>Batas Cakupan</h4><p>Bukti teknis panjang memakai lema lima (Five Lemma) dan eksisi diserahkan ke Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 6–8 (singular) dan Bab 9 (simplicial).</p>
  <h4>Kesalahan umum</h4><p>Mengira H_n^Δ dapat memberikan hasil berbeda bila cara membagi segitiga diubah.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada kesetaraan dengan homologi singular: Verifikasi bahwa peta inklusi ι adalah chain map (komutatif dengan ∂)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi verifikasi bahwa peta inklusi ι adalah chain map (komutatif dengan ∂) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Verifikasi bahwa peta inklusi ι adalah chain map (komutatif dengan ∂) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>ι_{n-1} ∘ ∂_n^Δ = ∂_n ∘ ι_n sehingga ia memetakan siklus ke siklus dan batas ke batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap simpleks Δ dipandang langsung sebagai peta kontinu Δ^n → X.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk setiap segitiga [v_0, v_1, v_2], rumus batasnya identik baik sebagai simpleks Δ maupun sebagai simpleks singular. Latihan: Mengapa ι_n bersifat injektif? Kunci: tiap Δ-simpleks adalah satu peta singular berbeda.</p>
  <h4>Batas Cakupan</h4><p>Sifat dasar chain map.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 10A.</p>
  <h4>Kesalahan umum</h4><p>Mengira ι perlu menjadi isomorfisme pada level rantai C_n (tidak! hanya pada level homologi H_n).</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada kesetaraan dengan homologi singular: Implikasi bagi komputasi praktis: cukup cari 1 Δ-kompleks paling sederhana</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi implikasi bagi komputasi praktis: cukup cari 1 δ-kompleks paling sederhana secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Implikasi bagi komputasi praktis: cukup cari 1 Δ-kompleks paling sederhana Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak perlu membuat triangulasi halus berjuta titik untuk mengetahui grup homologi permukaan kompak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih selalu struktur sel/Δ dengan jumlah V, E, F sekecil mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S^2, cukup 2 muka segitiga (bukan 1000); untuk T^2, cukup 2 muka segitiga (bukan 14). Latihan: Apakah ruang tak bisa ditriangulasi (bukan Δ-kompleks) masih punya homologi singular? Kunci: ya, homologi singular terdefinisi untuk sembarang ruang topologis.</p>
  <h4>Batas Cakupan</h4><p>Sintesis metodologis.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori Bab 1–10.</p>
  <h4>Kesalahan umum</h4><p>Membuat triangulasi rumit tanpa perlu saat menghitung H_n.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada kesetaraan dengan homologi singular: Format catatan sumber komputasi (Δ-kompleks vs homotopi vs singular langsung)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi format catatan sumber komputasi (δ-kompleks vs homotopi vs singular langsung) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Format catatan sumber komputasi (Δ-kompleks vs homotopi vs singular langsung) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu sebutkan model mana yang digunakan untuk menghitung H_n(X).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan rujukan ke Teorema Kesetaraan bila memakai model Δ.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan: 'H_*(T^2) dihitung melalui Δ-kompleks minimal (V=1, E=3, F=2) yang isomorfik terhadap homologi singular (Hatcher, 2002, Ch. 2.1).' Latihan: Alat mana yang lebih tepat untuk R^n? Kunci: sifat homotopi-invarian (R^n ≃ {p}).</p>
  <h4>Batas Cakupan</h4><p>Standar pelaporan.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Tidak membedakan model Δ dari definisi singular.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan menyusun rantai pada kesetaraan dengan homologi singular: Latihan memverifikasi H_1(S^1) cocok dari dua struktur Δ-kompleks berbeda</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan memverifikasi h_1(s^1) cocok dari dua struktur δ-kompleks berbeda secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan memverifikasi H_1(S^1) cocok dari dua struktur Δ-kompleks berbeda Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Model A: 1 titik, 1 rusuk. Model B: 2 titik, 2 rusuk (setengah lingkaran atas dan bawah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Z_1 dan B_1 pada Model B untuk memastikan hasilnya tetap Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Model B: V=2 (p,q), E=2 (a: p→q, b: q→p), ∂_1(a+b)=0 → Z_1 = Z⟨a+b⟩ ≅ Z, B_1=0 → H_1 ≅ Z (cocok Model A.). Latihan: Berapa H_0 Model B? Kunci: Z^2 / Z(q-p) ≅ Z.</p>
  <h4>Batas Cakupan</h4><p>Latihan dua model.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Subbab 10A.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira Model B menghasilkan H_0 = Z^2.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa batas pada kesetaraan dengan homologi singular: Cek kekekalan karakteristik Euler V - E + F di semua Δ-kompleks ruang sama</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi cek kekekalan karakteristik euler v - e + f di semua δ-kompleks ruang sama secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Cek kekekalan karakteristik Euler V - E + F di semua Δ-kompleks ruang sama Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Model A (S^1): 1 - 1 = 0. Model B (S^1): 2 - 2 = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi χ dari hitungan Δ-kompleks selalu cocok dengan Euler-Poincaré dari H_*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T^2: Δ minimal (1-3+2=0) dan simplicial sejati (7-21+14=0) sama-sama cocok dengan β_0-β_1+β_2 = 1-2+1 = 0. Latihan: Cek χ model 3-titik 3-rusuk lingkaran. Kunci: 3 - 3 = 0.</p>
  <h4>Batas Cakupan</h4><p>Validasi lintas model.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 menuju tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda minus pada E dalam χ = V - E + F.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Tabel ruang dan grup homologinya</h2></summary>
<p><strong>Catatan:</strong> Merangkum grup homologi H_0, H_1, H_2 beserta χ untuk ruang-ruang klasik.</p>
  <details>
  <summary><h3>A. Kolom ruang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Kolom ruang pada tabel ruang dan grup homologinya: Daftar ruang acuan: {p}, D^2, S^1, S^2, T^2, RP^2, K, Σ_2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi daftar ruang acuan: {p}, d^2, s^1, s^2, t^2, rp^2, k, σ_2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Daftar ruang acuan: {p}, D^2, S^1, S^2, T^2, RP^2, K, Σ_2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelompokkan menjadi: contractible, bola, permukaan orientabel, dan permukaan tak orientabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan agar perbandingan torsi dan β_1 terlihat jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sertakan pula perbandingan RP^2 (torsi Z/2Z) terhadap T^2 (bebas torsi Z^2). Latihan: Sebutkan 1 ruang di daftar yang punya H_2 = 0 padahal berupa permukaan tertutup. Kunci: RP^2 dan Botol Klein K (seluruh permukaan tertutup tak orientabel punya H_2 = 0!).</p>
  <h4>Batas Cakupan</h4><p>Tabel referensi.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 6–9.</p>
  <h4>Kesalahan umum</h4><p>Mengisi H_2(RP^2) = Z seperti bola.</p>
  </details>
  <details>
  <summary><h3>B. Kolom H0, H1, H2</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Kolom H0, H1, H2 pada tabel ruang dan grup homologinya: Struktur kolom standar H_0, H_1, H_2 beserta penanda torsi dan χ</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi struktur kolom standar h_0, h_1, h_2 beserta penanda torsi dan χ secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Struktur kolom standar H_0, H_1, H_2 beserta penanda torsi dan χ Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §75).</p>
  <h4>Definisi &amp; notasi</h4><p>Tulis Z^r untuk bagian bebas dan Z/mZ untuk bagian torsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan kolom tambahan χ = β_0 - β_1 + β_2 sebagai uji silang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk permukaan tertutup orientabel Σ_g: H_0=Z, H_1=Z^{2g}, H_2=Z. Untuk tak orientabel N_k: H_0=Z, H_1=Z^{k-1} ⊕ Z/2Z, H_2=0. Latihan: Tulis H_1 dari N_3 (T^2 # RP^2). Kunci: Z^2 ⊕ Z/2Z.</p>
  <h4>Batas Cakupan</h4><p>Rumus umum permukaan kompak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Lupa membedakan H_1(N_k) yang selalu memuat torsi Z/2Z dari H_1(Σ_g).</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Contoh pengisian pada tabel ruang dan grup homologinya: Tabel lengkap 8 ruang klasik dengan H_0, H_1, H_2, dan χ</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi tabel lengkap 8 ruang klasik dengan h_0, h_1, h_2, dan χ secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Tabel lengkap 8 ruang klasik dengan H_0, H_1, H_2, dan χ Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>{p}: (Z,0,0,χ=1); D^2: (Z,0,0,χ=1); S^1: (Z,Z,0,χ=0); S^2: (Z,0,Z,χ=2); T^2: (Z,Z^2,Z,χ=0); Σ_2: (Z,Z^4,Z,χ=-2); RP^2: (Z,Z/2Z,0,χ=1); K: (Z,Z⊕Z/2Z,0,χ=0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa χ = β_0 - β_1 + β_2 pada setiap baris (abaikan torsi Z/2Z.).</p>
  <h4>Contoh &amp; latihan</h4><p>Cek Botol Klein K: β_0=1, β_1=1 (dari Z), β_2=0 → χ = 1 - 1 + 0 = 0 (tepat.). Latihan: Tambahkan baris N_3. Kunci: (Z, Z^2⊕Z/2Z, 0, χ=-1).</p>
  <h4>Batas Cakupan</h4><p>Tabel referensi utama buku.</p>
  <h4>Keterkaitan</h4><p>Acuan Bab 14–18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan Z/2Z sebagai +1 pada β_1 saat menghitung χ.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Memeriksa hasil pada tabel ruang dan grup homologinya: Audit pembedaan kelas permukaan melalui tabel homologi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi audit pembedaan kelas permukaan melalui tabel homologi secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Audit pembedaan kelas permukaan melalui tabel homologi Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §75).</p>
  <h4>Definisi &amp; notasi</h4><p>H_1 dan H_2 memisahkan secara sempurna seluruh permukaan kompak terhubung tertutup (bahkan tanpa perlu cek orientabilitas terpisah.).</p>
  <h4>Rumus &amp; prosedur</h4><p>H_2 = Z ⇔ orientabel; H_2 = 0 ⇔ tak orientabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Torus (H_2=Z) dan Botol Klein (H_2=0) langsung terpisahkan oleh homologi meski χ = 0. Latihan: Apa yang membedakan RP^2 (χ=1) dari D^2 (χ=1) pada tabel? Kunci: H_1(RP^2) = Z/2Z ≠ 0 = H_1(D^2).</p>
  <h4>Batas Cakupan</h4><p>Audit ketajaman invarian.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan homologi.</p>
  <h4>Kesalahan umum</h4><p>Mengira homologi tidak bisa membedakan permukaan orientabel dan tak orientabel.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa batas pada tabel ruang dan grup homologinya: Pengingat bahwa H_n = 0 untuk semua n lebih dari dimensi kompleks</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi pengingat bahwa h_n = 0 untuk semua n lebih dari dimensi kompleks secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Pengingat bahwa H_n = 0 untuk semua n lebih dari dimensi kompleks Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika kompleks Δ hanya berdimensi maksimum d, maka H_n = 0 untuk seluruh n lebih dari d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas dimensi ini saat memeriksa tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh permukaan 2D dalam tabel memiliki H_n = 0 untuk seluruh n ≥ 3. Latihan: Apakah H_3(S^2) mungkin tak nol? Kunci: tidak mungkin (0).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 menuju Bab 12.</p>
  <h4>Keterkaitan</h4><p>Batas dimensi.</p>
  <h4>Kesalahan umum</h4><p>Mencari lubang 3D pada permukaan 2D.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum homologi</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi tiga kesalahan utama saat menghitung homologi beserta cara memperbaikinya.</p>
  <details>
  <summary><h3>A. Lupa memeriksa batas berbatas nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Lupa memeriksa batas berbatas nol pada kesalahan umum homologi: Dampak salah tanda di ∂_n sehingga B_n tidak termuat di Z_n</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi dampak salah tanda di ∂_n sehingga b_n tidak termuat di z_n secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Dampak salah tanda di ∂_n sehingga B_n tidak termuat di Z_n Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika satu entri matriks [∂_2] salah tanda, [∂_1][∂_2] ≠ 0 sehingga pembagian Z_1 / B_1 menjadi tak sah secara matematis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu jalankan cek [∂_{n-1}][∂_n] = 0 sebelum menghitung grup hasil bagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segitiga, jika ditulis ∂_2 = [0,1]+[1,2]+[0,2] (tanda [0,2] salah), batasnya menjadi 2[2]-2[0] ≠ 0. Latihan: Koreksi tanda [0,2] tersebut. Kunci: ubah menjadi -[0,2] (atau +[2,0]).</p>
  <h4>Batas Cakupan</h4><p>Koreksi wajib pertama.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengurangkan rank im tanpa memeriksa ∂^2 = 0.</p>
  </details>
  <details>
  <summary><h3>B. Mencampur rantai dan siklus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Mencampur rantai dan siklus pada kesalahan umum homologi: Membedakan elemen umum C_n dari siklus sejati Z_n = ker(∂_n)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi membedakan elemen umum c_n dari siklus sejati z_n = ker(∂_n) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Membedakan elemen umum C_n dari siklus sejati Z_n = ker(∂_n) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Membagi C_1 / B_1 menghasilkan grup yang salah (terlalu besar); yang benar adalah Z_1 / B_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan mencari kernel ∂_n dulu sebelum membagi dengan im ∂_{n+1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segitiga penuh: C_1=Z^3, Z_1=Z, B_1=Z → Z_1/B_1 = 0 (benar), sementara C_1/B_1 = Z^2 (salah.). Latihan: Apa syarat agar suatu 1-rantai c termasuk Z_1? Kunci: ∂_1(c) = 0.</p>
  <h4>Batas Cakupan</h4><p>Koreksi konsep.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung H_1 = C_1 / B_1 alih-alih ker(∂_1) / im(∂_2).</p>
  </details>
  <details>
  <summary><h3>C. Salah menentukan peringkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Salah menentukan peringkat pada kesalahan umum homologi: Mengoreksi lupa torsi (Z/2Z) dan salah menghitung rank matriks batas</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi mengoreksi lupa torsi (z/2z) dan salah menghitung rank matriks batas secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Mengoreksi lupa torsi (Z/2Z) dan salah menghitung rank matriks batas Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada permukaan tak orientabel, membagi Z oleh 2Z memberi Z/2Z (bukan 0!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan operasi baris/kolom elementer bilangan bulat (Smith Normal Form), bukan pembagian pecahan atas Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hanya memakai pecahan atas Q, 2a = 0 langsung dianggap a = 0 sehingga torsi Z/2Z di H_1(RP^2) lenyap. Latihan: Mengapa Z/2Z tetap penting dicatat? Kunci: ia yang membedakan RP^2 dari ruang titik/cakram.</p>
  <h4>Batas Cakupan</h4><p>Koreksi aljabar integer.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Membagi persamaan 2a = 0 dengan 2 ketika bekerja di atas ring integer Z.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Cara memperbaiki pada kesalahan umum homologi: Prosedur audit 4 langkah setiap perhitungan homologi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi prosedur audit 4 langkah setiap perhitungan homologi secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Prosedur audit 4 langkah setiap perhitungan homologi Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>1) Cek orientasi tiap simpleks; 2) Cek ∂^2 = 0; 3) Pisahkan Z_n = ker dan B_n = im (atas Z, jaga torsi); 4) Cek balik Euler-Poincaré.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika χ dari tabel H_* ≠ V - E + F, pasti ada salah hitung di salah satu matriks.</p>
  <h4>Contoh &amp; latihan</h4><p>Checklist 4 langkah langsung menangkap salah tanda ∂_2, lupa kernel, maupun salah hitung rank. Latihan: Cek mana yang paling cepat mendeteksi salah peringkat bebas? Kunci: Euler-Poincaré.</p>
  <h4>Batas Cakupan</h4><p>Prosedur audit.</p>
  <h4>Keterkaitan</h4><p>Menyatukan perbaikan Bab 12 untuk Bab 13–18.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah uji balik Euler-Poincaré.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Mencatat hasil pada kesalahan umum homologi: Log audit koreksi kesalahan matriks batas dan torsi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi log audit koreksi kesalahan matriks batas dan torsi secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Log audit koreksi kesalahan matriks batas dan torsi Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Format: Ruang | Kesalahan Awal | Koreksi | H_* Final.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan nilai cek χ akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Log: RP^2 | H_1=0 (pembagian atas Q) | Hitung atas Z (Z/2Z) | H_1=Z/2Z, χ=1. Latihan: Mengapa catatan 'atas Z' wajib? Kunci: menegaskan keberadaan informasi torsi.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 menuju latihan Bab 13–18.</p>
  <h4>Keterkaitan</h4><p>Keterlacakan kerja.</p>
  <h4>Kesalahan umum</h4><p>Menghapus catatan koreksi tanda.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Latihan operator batas</h2></summary>
<p><strong>Catatan:</strong> Latihan terhitung menerapkan ∂_1 dan ∂_2 pada berbagai rantai 1D dan 2D.</p>
  <details>
  <summary><h3>A. Soal satu simpleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Soal satu simpleks pada latihan operator batas: Menghitung ∂_1([v_1, v_3]) dan ∂_1(3[v_0, v_2] - 2[v_2, v_1])</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menghitung ∂_1([v_1, v_3]) dan ∂_1(3[v_0, v_2] - 2[v_2, v_1]) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menghitung ∂_1([v_1, v_3]) dan ∂_1(3[v_0, v_2] - 2[v_2, v_1]) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan ∂_1[a,b] = [b] - [a] secara linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan koefisien tiap titik sudut v_0, v_1, v_2, v_3.</p>
  <h4>Contoh &amp; latihan</h4><p>∂_1(3[v_0,v_2] - 2[v_2,v_1]) = 3([v_2]-[v_0]) - 2([v_1]-[v_2]) = -3[v_0] - 2[v_1] + 5[v_2]. Latihan: Cek jumlah koefisien hasil. Kunci: -3 - 2 + 5 = 0 (selalu nol untuk ∂_1!).</p>
  <h4>Batas Cakupan</h4><p>Latihan 1-simpleks.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3A–B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mendistribusikan tanda minus pada -2([v_1] - [v_2]).</p>
  </details>
  <details>
  <summary><h3>B. Soal dua simpleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Soal dua simpleks pada latihan operator batas: Menghitung ∂_2([0,1,3] - [1,2,3])</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menghitung ∂_2([0,1,3] - [1,2,3]) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menghitung ∂_2([0,1,3] - [1,2,3]) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung ∂_2 masing-masing lalu kurangkan suku sejenis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan apakah ada rusuk bersama yang saling hapus atau berlipat.</p>
  <h4>Contoh &amp; latihan</h4><p>∂_2([0,1,3]) = [1,3]-[0,3]+[0,1]; ∂_2([1,2,3]) = [2,3]-[1,3]+[1,2]. Selisih = [0,1]-[1,2]-[2,3]-[0,3]+2[1,3]. Latihan: Cek ∂_1 dari hasil tersebut. Kunci: wajib tepat 0.</p>
  <h4>Batas Cakupan</h4><p>Latihan 2-simpleks.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada suku kedua -[0,3].</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Soal campuran pada latihan operator batas: Uji apakah c = [0,1] + [1,2] + [2,3] + [3,0] merupakan 1-siklus</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi uji apakah c = [0,1] + [1,2] + [2,3] + [3,0] merupakan 1-siklus secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Uji apakah c = [0,1] + [1,2] + [2,3] + [3,0] merupakan 1-siklus Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung ∂_1(c) dan periksa apakah hasilnya sama dengan 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buka tiap ∂_1[a,b] = [b] - [a].</p>
  <h4>Contoh &amp; latihan</h4><p>([1]-[0]) + ([2]-[1]) + ([3]-[2]) + ([0]-[3]) = 0 → ya, c adalah 1-siklus (∈ Z_1). Latihan: Ubah [3,0] menjadi [0,3]; apakah masih siklus? Kunci: tidak, ∂_1 = 2[3] - 2[0] ≠ 0.</p>
  <h4>Batas Cakupan</h4><p>Latihan identifikasi siklus.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4F.</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan titik tertutup tanpa memeriksa arah panah tetap siklus.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Pembahasan pada latihan operator batas: Cek silang jumlah koefisien = 0 pada semua hasil ∂_1 Subbab A–C</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi cek silang jumlah koefisien = 0 pada semua hasil ∂_1 subbab a–c secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Cek silang jumlah koefisien = 0 pada semua hasil ∂_1 Subbab A–C Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang 1-rantai c, jumlah semua koefisien integer pada ∂_1(c) wajib sama dengan 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan cek cepat ini setiap selesai menghitung ∂_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab A (-3-2+5=0) dan Subbab C (0) seluruhnya lolos. Latihan: Jika ada hasil ∂_1 = 2[0] - [1] + [2], apakah mungkin benar? Kunci: tidak (2 - 1 + 1 = 2 ≠ 0).</p>
  <h4>Batas Cakupan</h4><p>Audit aritmetika cepat.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi Bab 13A–C.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan cek jumlah koefisien = 0.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan menyusun rantai pada latihan operator batas: Latihan menyusun 1-rantai non-siklus dari titik A ke titik B yang berbatas [B] - [A]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan menyusun 1-rantai non-siklus dari titik a ke titik b yang berbatas [b] - [a] secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan menyusun 1-rantai non-siklus dari titik A ke titik B yang berbatas [B] - [A] Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai jalan dari A ke B melalui C adalah [A,C] + [C,B].</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan batasnya tepat [B] - [A].</p>
  <h4>Contoh &amp; latihan</h4><p>∂_1([A,C]+[C,B]) = ([C]-[A])+([B]-[C]) = [B]-[A]. Latihan: Bagaimana membuat batas menjadi 2[B] - 2[A]? Kunci: kalikan rantai dengan 2.</p>
  <h4>Batas Cakupan</h4><p>Latihan konstruksi rantai.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Menulis [A,C] + [B,C] (arah kedua terbalik).</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa batas pada latihan operator batas: Uji balik ∂_1 ∘ ∂_2 = 0 pada soal Subbab 13B</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi uji balik ∂_1 ∘ ∂_2 = 0 pada soal subbab 13b secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Uji balik ∂_1 ∘ ∂_2 = 0 pada soal Subbab 13B Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi ∂_1([0,1]-[1,2]-[2,3]-[0,3]+2[1,3]).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung koefisien masing-masing titik 0, 1, 2, 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik 0: -1-1 = -2? Cek ulang: ∂_1([0,1])=[1]-[0], ∂_1(-[1,2])=[1]-[2], ∂_1(-[2,3])=[2]-[3], ∂_1(-[0,3])=[0]-[3], ∂_1(2[1,3])=2[3]-2[1]. Total: [0]:-1+1=0; [1]:1+1-2=0; [2]:-1+1=0; [3]:-1-1+2=0 (tepat 0!). Latihan: Mengapa satu tanda salah saja langsung membatalkan nol? Kunci: melanggar ∂^2 = 0.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 menuju Bab 14.</p>
  <h4>Keterkaitan</h4><p>Validasi penuh.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor 2 pada rusuk [1,3].</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan menghitung homologi</h2></summary>
<p><strong>Catatan:</strong> Latihan penuh menghitung H_0, H_1, H_2 pada lingkaran, torus, dan ruang campuran.</p>
  <details>
  <summary><h3>A. Soal lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Soal lingkaran pada latihan menghitung homologi: Menghitung H_* dari Δ-kompleks lingkaran 2 titik (p,q) dan 2 rusuk (a: p→q, b: q→p)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menghitung h_* dari δ-kompleks lingkaran 2 titik (p,q) dan 2 rusuk (a: p→q, b: q→p) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menghitung H_* dari Δ-kompleks lingkaran 2 titik (p,q) dan 2 rusuk (a: p→q, b: q→p) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>C_0=Z^2, C_1=Z^2, C_2=0; matriks [∂_1] memiliki kolom (-1, 1)^T dan (1, -1)^T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari kernel dan image [∂_1] atas Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Z_1 = Z(a+b) ≅ Z, B_1 = 0 → H_1 ≅ Z. B_0 = Z(q-p) ≅ Z, Z_0 = Z^2 → H_0 ≅ Z. Latihan: Cek Euler-Poincaré. Kunci: 1 - 1 = 0 (cocok V-E = 2-2 = 0).</p>
  <h4>Batas Cakupan</h4><p>Latihan lingkaran.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 7 & 10E.</p>
  <h4>Kesalahan umum</h4><p>Mengira H_0 = Z^2 karena ada 2 titik.</p>
  </details>
  <details>
  <summary><h3>B. Soal torus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Soal torus pada latihan menghitung homologi: Menentukan peringkat dan basis H_1 dari Δ-kompleks torus (1 titik, 3 rusuk a,b,c, 2 muka U,L)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menentukan peringkat dan basis h_1 dari δ-kompleks torus (1 titik, 3 rusuk a,b,c, 2 muka u,l) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menentukan peringkat dan basis H_1 dari Δ-kompleks torus (1 titik, 3 rusuk a,b,c, 2 muka U,L) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>∂_1 = 0 sehingga Z_1 = Z⟨a,b,c⟩ ≅ Z^3; ∂_2(U)=∂_2(L)=a+b-c sehingga B_1 = Z⟨a+b-c⟩ ≅ Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan c = a + b di grup hasil bagi Z_1 / B_1.</p>
  <h4>Contoh &amp; latihan</h4><p>H_1 = ⟨a, b, c | a+b-c = 0⟩ = ⟨a, b⟩ ≅ Z^2 (dua generator bebas.). Latihan: Apa dua generator geometrisnya? Kunci: loop meridian [a] dan loop longitudinal [b].</p>
  <h4>Batas Cakupan</h4><p>Inti perhitungan torus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira c menjadi generator ketiga yang independen (padahal c ~ a + b.).</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Soal campuran pada latihan menghitung homologi: Menghitung H_* dari gabungan S^2 ∨ S^1 (bola menempel satu titik dengan lingkaran)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menghitung h_* dari gabungan s^2 ∨ s^1 (bola menempel satu titik dengan lingkaran) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menghitung H_* dari gabungan S^2 ∨ S^1 (bola menempel satu titik dengan lingkaran) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Di luar n=0, homologi wedge sum terpecah menjadi jumlah langsung: H̃_n(S^2 ∨ S^1) ≅ H̃_n(S^2) ⊕ H̃_n(S^1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan masing-masing H_1 dan H_2.</p>
  <h4>Contoh &amp; latihan</h4><p>H_0 = Z, H_1 = Z (dari S^1), H_2 = Z (dari S^2). Cek χ = 1 - 1 + 1 = 1. Latihan: Hitung χ dari S^2 ∨ S^1 via Δ-kompleks (1 titik, 1 rusuk, 1 muka 2D)? Kunci: V=1, E=1, F=1 → χ = 1 (cocok tepat.).</p>
  <h4>Batas Cakupan</h4><p>Contoh gabungan ruang.</p>
  <h4>Keterkaitan</h4><p>Memperkaya intuisi aditif.</p>
  <h4>Kesalahan umum</h4><p>Menulis H_0(S^2 ∨ S^1) = Z^2 (lupa keduanya menempel di 1 titik!).</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Pembahasan pada latihan menghitung homologi: Verifikasi Euler-Poincaré pada ketiga soal Subbab A–C</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi verifikasi euler-poincaré pada ketiga soal subbab a–c secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Verifikasi Euler-Poincaré pada ketiga soal Subbab A–C Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran: 1-1=0; Torus: 1-2+1=0; S^2∨S^1: 1-1+1=1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan terhadap V - E + F masing-masing Δ-kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh 3 perhitungan lolos cek χ dua arah. Latihan: Cek ulang B_0 pada S^2 ∨ S^1 (V=1). Kunci: ∂_1 = 0 sehingga B_0 = 0 dan H_0 = Z/0 = Z.</p>
  <h4>Batas Cakupan</h4><p>Audit latihan.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi Bab 14A–C.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis H_2 = 0 untuk S^2 ∨ S^1.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa batas pada latihan menghitung homologi: Uji perbedaan siklus tak-nol di S^2 ∨ S^1 vs di T^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi uji perbedaan siklus tak-nol di s^2 ∨ s^1 vs di t^2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Uji perbedaan siklus tak-nol di S^2 ∨ S^1 vs di T^2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Meski sama-sama punya H_0=Z, H_2=Z, kedua ruang berbeda di H_1 (Z vs Z^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan bilangan Betti β_1 keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>S^2 ∨ S^1 (β_1=1, χ=1) tidak mungkin homeomorfik dengan torus T^2 (β_1=2, χ=0). Latihan: Sebutkan 1 ruang lain ber-H_1 = Z^2 dan H_2 = 0. Kunci: figur angka delapan S^1 ∨ S^1.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 menuju Bab 15.</p>
  <h4>Keterkaitan</h4><p>Pembedaan ruang.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua ruang sama hanya karena H_2 keduanya Z.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita menghitung lubang</h2></summary>
<p><strong>Catatan:</strong> Menerapkan homologi untuk menginterpretasikan lubang pada model objek berongga sederhana.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Membaca data pada soal cerita menghitung lubang: Menganalisis model ruang tertutup berbentuk bola berlubang satu pegangan (cangkir kopi)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menganalisis model ruang tertutup berbentuk bola berlubang satu pegangan (cangkir kopi) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menganalisis model ruang tertutup berbentuk bola berlubang satu pegangan (cangkir kopi) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Secara topologis cangkir kopi bertangkai 1 homeomorfik dengan torus T^2; cangkir 2 tangkai dengan Σ_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi jumlah komponen (β_0), loop tak terisi (β_1), dan rongga tertutup (β_2).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bola 2D dengan 2 pegangan (Σ_2): β_0=1, β_1=4, β_2=1. Latihan: Bagaimana dengan bola pejal 3D dengan 1 rongga udara tertutup di dalamnya (tanpa terowongan tembus)? Kunci: retrak ke S^2 → β_0=1, β_1=0, β_2=1.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi praktis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 29 & 31.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pegangan 1 sebagai β_1 = 1 (pada permukaan tertutup torus, 1 pegangan menyumbang β_1 = 2!).</p>
  </details>
  <details>
  <summary><h3>B. Menyusun rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Menyusun rantai pada soal cerita menghitung lubang: Menyusun generator loop dan rongga pada bola pejal bertembus 1 terowongan (torus padat)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menyusun generator loop dan rongga pada bola pejal bertembus 1 terowongan (torus padat) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menyusun generator loop dan rongga pada bola pejal bertembus 1 terowongan (torus padat) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Torus padat S^1 × D^2 retrak deformasi ke lingkaran S^1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan H_n memakai sifat homotopi-invarian Bab 6C.</p>
  <h4>Contoh &amp; latihan</h4><p>Torus padat: H_0=Z, H_1=Z, H_2=0 (berbeda dari permukaan torus berongga T^2 yang punya H_1=Z^2 dan H_2=Z.). Latihan: Mengapa H_2 torus padat adalah 0? Kunci: ruangnya terisi penuh sehingga tak ada rongga tertutup.</p>
  <h4>Batas Cakupan</h4><p>Pembedaan padat vs berongga.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan torus berongga T^2 dengan donat padat S^1 × D^2.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada soal cerita menghitung lubang: Menyimpulkan hasil klasifikasi lubang kedua objek</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menyimpulkan hasil klasifikasi lubang kedua objek secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menyimpulkan hasil klasifikasi lubang kedua objek Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan torus T^2: (1, 2, 1), χ=0. Donat padat S^1×D^2: (1, 1, 0), χ=0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebutkan selalu apakah objek adalah permukaan 2D berongga atau benda 3D padat.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski sama-sama memiliki χ = 0, profil homologinya berbeda jelas di H_1 dan H_2. Latihan: Profil (β_0, β_1, β_2) untuk bola padat B^3? Kunci: (1, 0, 0) dengan χ = 1.</p>
  <h4>Batas Cakupan</h4><p>Simpulan tajam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 15A–B.</p>
  <h4>Kesalahan umum</h4><p>Hanya melapor χ = 0 untuk membedakan donat padat dari permukaan torus.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Memeriksa pada soal cerita menghitung lubang: Uji balik Euler-Poincaré pada ketiga benda (T^2, S^1×D^2, B^3)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi uji balik euler-poincaré pada ketiga benda (t^2, s^1×d^2, b^3) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Uji balik Euler-Poincaré pada ketiga benda (T^2, S^1×D^2, B^3) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>T^2: 1-2+1=0; S^1×D^2: 1-1+0=0; B^3: 1-0+0=1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan dengan intuisi topologis masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Semua tiga benda memenuhi rumus Euler-Poincaré dengan tepat. Latihan: Jika ada 2 bola berongga S^2 terpisah, berapa (β_0, β_1, β_2)? Kunci: (2, 0, 2) dengan χ = 4.</p>
  <h4>Batas Cakupan</h4><p>Cek konsistensi.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketepatan Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa objek padat tak punya H_2 selama tanpa rongga internal.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Mencatat hasil pada soal cerita menghitung lubang: Mendokumentasikan tabel perbandingan (β_0, β_1, β_2, χ) objek berongga vs padat</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi mendokumentasikan tabel perbandingan (β_0, β_1, β_2, χ) objek berongga vs padat secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Mendokumentasikan tabel perbandingan (β_0, β_1, β_2, χ) objek berongga vs padat Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom: Objek | Berongga/Padat | β_0 | β_1 | β_2 | χ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis keterangan homotopi penyederhanaan (misal '≃ S^1').</p>
  <h4>Contoh &amp; latihan</h4><p>Donat padat | Padat | 1 | 1 | 0 | 0 (≃ S^1). Latihan: Lengkapi baris untuk bola berongga 2D. Kunci: Berongga | 1 | 0 | 1 | 2 (S^2).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 menuju Bab 16.</p>
  <h4>Keterkaitan</h4><p>Format catatan.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencantumkan keterangan padat vs berongga.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Menaksir banyak lubang</h2></summary>
<p><strong>Catatan:</strong> Melatih estimasi cepat bilangan Betti β_0, β_1, β_2 dari deskripsi ruang tanpa menghitung matriks.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh pembanding pada menaksir banyak lubang: Membandingkan bilangan Betti pada S^1 ∨ S^1 (angka 8), S^2, dan T^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi membandingkan bilangan betti pada s^1 ∨ s^1 (angka 8), s^2, dan t^2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Membandingkan bilangan Betti pada S^1 ∨ S^1 (angka 8), S^2, dan T^2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Angka 8: (1, 2, 0), χ=-1; S^2: (1, 0, 1), χ=2; T^2: (1, 2, 1), χ=0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tafsirkan setiap β_n secara langsung: komponen, loop bebas, rongga.</p>
  <h4>Contoh &amp; latihan</h4><p>Menutup satu rongga pada T^2 tidak menghapus 2 loopnya; sebaliknya pada S^2 hanya ada 1 rongga tanpa loop bebas. Latihan: Berapa β_1 untuk wedge sum 3 lingkaran (bunga 3 kelopak)? Kunci: β_1 = 3 (χ = 1 - 3 = -2).</p>
  <h4>Batas Cakupan</h4><p>Latihan intuisi visual.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka 8 punya β_2 = 2 (dua lobus datar bukan rongga 2D tertutup.).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa kewajaran pada menaksir banyak lubang: Cek batas β_0 ≥ 1 untuk setiap ruang tak kosong dan β_n = 0 di atas dimensi ruang</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi cek batas β_0 ≥ 1 untuk setiap ruang tak kosong dan β_n = 0 di atas dimensi ruang secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Cek batas β_0 ≥ 1 untuk setiap ruang tak kosong dan β_n = 0 di atas dimensi ruang Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang terhubung selalu memiliki β_0 = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tidak ada bilangan Betti negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap graf terhubung hanya punya β_0 = 1, β_1 = E - V + 1, dan β_n = 0 untuk n ≥ 2. Latihan: Graf pohon (tree) punya E = V - 1; berapa β_1? Kunci: 0 (tidak punya siklus).</p>
  <h4>Batas Cakupan</h4><p>Uji batas cepat.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 16A.</p>
  <h4>Kesalahan umum</h4><p>Menulis β_1 = 1 pada graf pohon bercabang banyak.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada menaksir banyak lubang: Rumus cepat β_1 = 2g untuk permukaan orientabel tertutup Σ_g dan k-1 untuk N_k</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi rumus cepat β_1 = 2g untuk permukaan orientabel tertutup σ_g dan k-1 untuk n_k secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Rumus cepat β_1 = 2g untuk permukaan orientabel tertutup Σ_g dan k-1 untuk N_k Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §75).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Σ_g: (β_0, β_1, β_2) = (1, 2g, 1). Pada N_k: (1, k-1, 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kembali menggunakan Euler-Poincaré.</p>
  <h4>Contoh &amp; latihan</h4><p>Σ_3: (1, 6, 1) → χ = 1-6+1 = -4. N_4: (1, 3, 0) → χ = 1-3+0 = -2. Latihan: Tulis (β_0, β_1, β_2) untuk Σ_5. Kunci: (1, 10, 1) dengan χ = -8.</p>
  <h4>Batas Cakupan</h4><p>Rumus ringkas permukaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10 (Buku 29) ke Buku 31.</p>
  <h4>Kesalahan umum</h4><p>Menulis β_1(Σ_3) = 3 alih-alih 2(3) = 6.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada menaksir banyak lubang: Format kartu taksiran Betti beserta keterangan torsi potensial</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi format kartu taksiran betti beserta keterangan torsi potensial secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Format kartu taksiran Betti beserta keterangan torsi potensial Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu beri catatan 'bebas torsi' atau 'torsi Z/2Z di H_1' bila berurusan dengan N_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengandalkan Betti saja bila ruang tak orientabel.</p>
  <h4>Contoh &amp; latihan</h4><p>N_1 (RP^2): β=(1,0,0), torsi H_1 = Z/2Z. Latihan: Mengapa β=(1,0,0) mirip D^2 tetapi ruangnya berbeda? Kunci: dibedakan oleh torsi Z/2Z.</p>
  <h4>Batas Cakupan</h4><p>Disiplin pencatatan.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan catatan torsi saat menaksir permukaan tak orientabel.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan menyusun rantai pada menaksir banyak lubang: Latihan mencari β_1 = E - V + 1 pada kerangka kawat kubus (12 rusuk, 8 titik)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan mencari β_1 = e - v + 1 pada kerangka kawat kubus (12 rusuk, 8 titik) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan mencari β_1 = E - V + 1 pada kerangka kawat kubus (12 rusuk, 8 titik) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Graf terhubung dengan V=8, E=12.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan χ = V - E = β_0 - β_1 dengan β_0 = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>β_1 = 12 - 8 + 1 = 5 (ada 5 siklus independen pada kerangka kawat kubus; 6 muka dikurangi 1 karena yang ke-6 adalah jumlah kelimanya.). Latihan: Berapa β_1 kerangka tetrahedron (V=4, E=6)? Kunci: 6 - 4 + 1 = 3.</p>
  <h4>Batas Cakupan</h4><p>Latihan graf 3D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke cabang Matematika Diskrit.</p>
  <h4>Kesalahan umum</h4><p>Menulis β_1 kubus = 6 karena melihat 6 muka.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa batas pada menaksir banyak lubang: Audit balik β_0 - β_1 + β_2 = χ pada hasil Subbab E</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi audit balik β_0 - β_1 + β_2 = χ pada hasil subbab e secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Audit balik β_0 - β_1 + β_2 = χ pada hasil Subbab E Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerangka kubus (1D, F=0): V-E = 8-12 = -4; β_0-β_1 = 1-5 = -4 (cocok!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek juga pada tetrahedron (V=4, E=6, F=0).</p>
  <h4>Contoh &amp; latihan</h4><p>Tetrahedron: V-E = -2; β_0-β_1 = 1-3 = -2 (cocok!). Latihan: Apa yang terjadi pada kerangka kubus jika 1 rusuk dihapus? Kunci: E=11 → β_1 turun menjadi 4.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 menuju Bab 17.</p>
  <h4>Keterkaitan</h4><p>Validasi Euler-Poincaré.</p>
  <h4>Kesalahan umum</h4><p>Mengisi β_2 = 1 pada kerangka kawat kubus (padahal muka kosong F=0!).</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Homologi dan grup pokok</h2></summary>
<p><strong>Catatan:</strong> Menyatakan Teorema Hurewicz dimensi 1: H_1(X) adalah abelianisasi dari grup pokok π_1(X).</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh pembanding pada homologi dan grup pokok: Membandingkan π_1 dan H_1 pada S^1, T^2, angka 8 (S^1∨S^1), dan RP^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi membandingkan π_1 dan h_1 pada s^1, t^2, angka 8 (s^1∨s^1), dan rp^2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Membandingkan π_1 dan H_1 pada S^1, T^2, angka 8 (S^1∨S^1), dan RP^2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Hurewicz (n=1): jika X terhubung lintasan, maka H_1(X) ≅ π_1(X)^{ab} = π_1(X) / [π_1(X), π_1(X)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Abeliankan relasi presentasi grup pokok (ubah semua komutator aba^{-1}b^{-1} menjadi 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Angka 8: π_1 = F_2 (bebas non-abelian), H_1 = Z^2 (abelianisasi F_2). Torus: π_1 = Z^2 (sudah abelian), H_1 = Z^2. RP^2: π_1 = Z/2Z, H_1 = Z/2Z. Latihan: Apa H_1 dari ruang dengan π_1 = ⟨a, b | a^2 = b^3⟩? Kunci: abelianisasinya adalah ⟨a, b | 2a = 3b⟩ ≅ Z.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian penuh Teorema Hurewicz dimensi tinggi dirujuk ke Hatcher Ch. 4.2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Rumpun 06 (π_1) langsung ke Rumpun 07 (H_1).</p>
  <h4>Kesalahan umum</h4><p>Mengira H_1 selalu isomorfik dengan π_1 (gagal pada angka 8 dan Σ_2!).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada homologi dan grup pokok: Verifikasi abelianisasi presentasi permukaan orientabel Σ_2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi verifikasi abelianisasi presentasi permukaan orientabel σ_2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Verifikasi abelianisasi presentasi permukaan orientabel Σ_2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>π_1(Σ_2) = ⟨a, b, c, d | [a,b][c,d] = 1⟩; saat diabeliankan, setiap komutator [a,b] = aba^{-1}b^{-1} menjadi identitas 0!</p>
  <h4>Rumus &amp; prosedur</h4><p>Hapus seluruh suku komutator dari relasi presentasi untuk membaca H_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil abelianisasi Σ_2: ⟨a, b, c, d | 0 = 0⟩ ≅ Z^4 = H_1(Σ_2). Latihan: Lakukan hal sama pada Botol Klein π_1(K) = ⟨a, b | abab^{-1} = 1⟩. Kunci: secara aditif 2a + b - b = 0 ⇒ 2a = 0 → H_1(K) = Z ⊕ Z/2Z.</p>
  <h4>Batas Cakupan</h4><p>Trik aljabar super cepat.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 17A.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghapus b dan -b saat mengabeliankan abab^{-1}.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada homologi dan grup pokok: Kapan H_1 kehilangan informasi dibanding π_1 (dan kapan H_n lebih unggul)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi kapan h_1 kehilangan informasi dibanding π_1 (dan kapan h_n lebih unggul) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Kapan H_1 kehilangan informasi dibanding π_1 (dan kapan H_n lebih unggul) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>H_1 kehilangan informasi non-abelian (misal tak bisa membedakan grup kuaternion/non-abelian tertentu), tetapi H_n bekerja di dimensi n ≥ 2 di mana π_n sangat sulit dihitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih π_1 untuk analisis selubung/loop non-komutatif; pilih H_n untuk dimensi tinggi dan perhitungan matriks.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S^2, H_2 = Z langsung terhitung dari tetrahedron, sementara π_n(S^2) sangat kompleks bahkan untuk n lebih dari 3. Latihan: Ruang mana yang punya π_1 = H_1 = Z? Kunci: S^1.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan strategis dua alat.</p>
  <h4>Keterkaitan</h4><p>Menutup teori perbandingan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap H_1 sepenuhnya menggantikan π_1 di semua masalah topologi.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada homologi dan grup pokok: Tabel berdampingan π_1 vs H_1 = π_1^{ab} untuk 5 ruang utama</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi tabel berdampingan π_1 vs h_1 = π_1^{ab} untuk 5 ruang utama secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Tabel berdampingan π_1 vs H_1 = π_1^{ab} untuk 5 ruang utama Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>S^1: Z vs Z; T^2: Z^2 vs Z^2; S^1∨S^1: F_2 vs Z^2; RP^2: Z/2Z vs Z/2Z; K: ⟨a,b|aba^{-1}b=1⟩ vs Z⊕Z/2Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis catatan singkat bahwa keduanya sama persis bila π_1 sudah abelian.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari kelima ruang, hanya S^1∨S^1 dan K yang π_1-nya non-abelian. Latihan: Bagaimana dengan π_1 dan H_1 dari Σ_2? Kunci: π_1 non-abelian, H_1 = Z^4.</p>
  <h4>Batas Cakupan</h4><p>Tabel perbandingan.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis H_1(S^1 ∨ S^1) = F_2.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa batas pada homologi dan grup pokok: Cek syarat terhubung lintasan pada Teorema Hurewicz dimensi 1</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi cek syarat terhubung lintasan pada teorema hurewicz dimensi 1 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Cek syarat terhubung lintasan pada Teorema Hurewicz dimensi 1 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema H_1 ≅ π_1^{ab} membutuhkan ruang X terhubung lintasan (bila tidak, H_1 adalah jumlah langsung abelianisasi tiap komponen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi β_0 = 1 sebelum membandingkan dengan satu grup pokok π_1(X, x_0).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang dua lingkaran terpisah S^1 ∐ S^1, π_1 di satu titik hanya Z, sedangkan H_1 = Z^2. Latihan: Mengapa demikian? Kunci: π_1 hanya 'melihat' komponen tempat basepoint berada, sedangkan H_1 melihat seluruh ruang.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 menuju kajian kasus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Syarat hipotesis penting.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan H_1 = π_1^{ab} pada ruang tak terhubung.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus homologi torus via model poligon</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus lengkap menghitung H_0(T^2), H_1(T^2), dan H_2(T^2) menggunakan Δ-kompleks minimal.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Membaca data pada kajian kasus homologi torus via model poligon: Mendefinisikan Δ-kompleks minimal torus T^2 dari persegi berdiagonal c</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi mendefinisikan δ-kompleks minimal torus t^2 dari persegi berdiagonal c secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan Δ-kompleks minimal torus T^2 dari persegi berdiagonal c Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>V = {v} (1 titik); E = {a, b, c} (3 rusuk, semua dari v ke v); F = {U, L} (2 segitiga).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan orientasi: U punya rusuk (a, b, -c) dan L punya rusuk (b, a, -c) sehingga ∂_2(U) = ∂_2(L) = a + b - c.</p>
  <h4>Contoh &amp; latihan</h4><p>Struktur grup rantai: 0 → Z^2 ⟨U,L⟩ →^{∂_2} Z^3 ⟨a,b,c⟩ →^{∂_1} Z ⟨v⟩ → 0. Latihan: Hitung χ dari ukuran grup rantai. Kunci: 1 - 3 + 2 = 0.</p>
  <h4>Batas Cakupan</h4><p>Kajian kasus pamungkas Buku 31 (Hatcher, 2002, Ch. 2.1, Ex. 2.3).</p>
  <h4>Keterkaitan</h4><p>Memakai kembali Bab 2E, 9A, 9D–E, dan 14B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyamakan arah orientasi diagonal c pada segitiga U dan L.</p>
  </details>
  <details>
  <summary><h3>B. Menganalisis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Menganalisis pada kajian kasus homologi torus via model poligon: Menyusun matriks [∂_1] dan [∂_2], memverifikasi ∂_1 ∘ ∂_2 = 0, lalu mencari Z_n dan B_n</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menyusun matriks [∂_1] dan [∂_2], memverifikasi ∂_1 ∘ ∂_2 = 0, lalu mencari z_n dan b_n secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menyusun matriks [∂_1] dan [∂_2], memverifikasi ∂_1 ∘ ∂_2 = 0, lalu mencari Z_n dan B_n Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena hanya ada 1 titik v, setiap rusuk adalah loop: ∂_1(a)=∂_1(b)=∂_1(c)=v-v=0 ⇒ [∂_1] = [0, 0, 0]. Matriks [∂_2] berukuran 3×2 dengan kedua kolom identik (1, 1, -1)^T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek ∂_1 ∘ ∂_2 = 0 (otomatis karena ∂_1 = 0). Hitung ker dan im masing-masing matriks atas Z.</p>
  <h4>Contoh &amp; latihan</h4><p>n=0: Z_0=Z, B_0=0 → H_0 = Z. n=1: Z_1=Z^3, B_1=Z⟨a+b-c⟩ → H_1 = Z^3/Z⟨a+b-c⟩ ≅ Z^2. n=2: Z_2=ker(∂_2)=Z⟨U-L⟩ ≅ Z, B_2=0 → H_2 = Z. Latihan: Mengapa basis {a, b, a+b-c} sah menggantikan {a, b, c} atas Z? Kunci: determinan matriks perubahan basis = -1 (invertibel atas Z.).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan matriks atas Z lengkap.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 3–5, 9, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Menulis H_2(T^2) = 0 karena salah mengira kolom identik tidak punya kernel.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada kajian kasus homologi torus via model poligon: Merangkum hasil akhir H_*(T^2) beserta verifikasi Euler-Poincaré dan Hurewicz</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi merangkum hasil akhir h_*(t^2) beserta verifikasi euler-poincaré dan hurewicz secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Merangkum hasil akhir H_*(T^2) beserta verifikasi Euler-Poincaré dan Hurewicz Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>H_0(T^2) ≅ Z, H_1(T^2) ≅ Z^2, H_2(T^2) ≅ Z, H_n(T^2) = 0 (n ≥ 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek 1 (Euler-Poincaré): 1 - 2 + 1 = 0 = V-E+F. Cek 2 (Hurewicz): H_1 = Z^2 = π_1(T^2)^{ab}. Cek 3 (Orientabilitas): H_2 = Z (tepat orientabel.).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga uji silang cocok sempurna tanpa torsi. Latihan: Apa yang berubah di H_2 jika segitiga L dibalik menjadi Botol Klein? Kunci: ∂_2(U - L) menjadi 2b (tak nol) sehingga H_2(K) = 0 dan muncul torsi Z/2Z di H_1(K).</p>
  <h4>Batas Cakupan</h4><p>Simpulan definitif.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan penuh Buku 29, 30, dan 31.</p>
  <h4>Kesalahan umum</h4><p>Melupakan salah satu dari tiga uji silang akhir.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Menyusun laporan pada kajian kasus homologi torus via model poligon: Menyusun ringkasan teknis satu halaman kajian kasus homologi torus</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menyusun ringkasan teknis satu halaman kajian kasus homologi torus secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menyusun ringkasan teknis satu halaman kajian kasus homologi torus Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Isi laporan: struktur Δ-kompleks (1,3,2), matriks [∂_1] dan [∂_2], bukti ∂^2=0, tabel (n, C_n, Z_n, B_n, H_n, β_n), dan 3 cek silang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan alasan perubahan basis Z^3 menggunakan {a, b, a+b-c}.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan membuktikan secara aljabar penuh keberadaan 1 komponen, 2 loop independen (meridian & longitudinal), dan 1 rongga tertutup pada torus. Latihan: Mengapa Δ-kompleks lebih disukai untuk laporan tangan dibanding simplicial 14 segitiga? Kunci: matriks 3×2 jauh lebih transparan dan minim galat hitung.</p>
  <h4>Batas Cakupan</h4><p>Struktur laporan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18A–C.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan bukti bahwa B_1 adalah subgrup langsung dari Z_1.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Mencatat hasil pada kajian kasus homologi torus via model poligon: Menutup Blueprint Buku 31 dengan arsip lengkap dan jembatan ke Buku 32</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menutup blueprint buku 31 dengan arsip lengkap dan jembatan ke buku 32 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menutup Blueprint Buku 31 dengan arsip lengkap dan jembatan ke Buku 32 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Arsip: 18 bab, 96 subbab, seluruh perhitungan homologi singular & Δ-kompleks terverifikasi, rujukan Hatcher (2002, Ch. 2.1) dan Munkres (2000, Ch. 12 §75).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelanjutan Rumpun 07: Buku 32 (Deret Tepat, Eksisi, dan Mayer-Vietoris).</p>
  <h4>Contoh &amp; latihan</h4><p>Blueprint Buku 31 tuntas dan menjadi fondasi langsung bagi alat komputasi lanjut (deret tepat panjang pasangan, eksisi, dan Mayer-Vietoris) di Buku 32. Latihan: Sebutkan 1 ruang di Buku 31 yang memuat torsi Z/2Z di H_1. Kunci: RP^2 (dan Botol Klein K).</p>
  <h4>Batas Cakupan</h4><p>Penutup buku.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Buku 32 pada Rumpun 07.</p>
  <h4>Kesalahan umum</h4><p>Menutup arsip tanpa mencantumkan rujukan utama Hatcher (2002).</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 2.1: Simplicial and Singular Homology). Cambridge University Press. ISBN 978-0-521-79540-1.</li>
<li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed., Ch. 12 §75: Homology of Surfaces). Prentice Hall. ISBN 978-0-13-181629-9.</li>
</ul>
