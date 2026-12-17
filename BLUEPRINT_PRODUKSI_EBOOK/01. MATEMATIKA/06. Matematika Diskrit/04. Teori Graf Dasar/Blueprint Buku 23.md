<h1>Pewarnaan Graf</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA — Cabang 06. Matematika Diskrit — Rumpun 04. Teori Graf Dasar — <strong>Buku 23</strong> (18 Bab, 96 Subbab).</p>

<p><strong>Batas Cakupan:</strong> pewarnaan simpul, nomor kromatik, dan algoritma Welsh-Powell beserta peringatan bahwa pewarnaan berwarna k tidak berarti nomor kromatik tepat k; graf planar menjadi milik Buku 22, kecocokan serta pewarnaan sisi menjadi milik Buku 30, penjadwalan terapan menjadi milik cabang Matematika Terapan.</p>

<h2>Daftar Bab Buku 23</h2>

<details>
<summary><h2>Bab 1: Gagasan pewarnaan simpul</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka buku Pewarnaan Graf dengan memperkenalkan konsep pewarnaan simpul sejati (proper vertex coloring) sebagai pemetaan dari himpunan simpul ke himpunan warna sehingga tidak ada dua simpul bertetangga yang berbagi warna. Pembaca diajak membangun intuisi melalui analogi peta wilayah, memisahkan pewarnaan simpul dari pewarnaan sisi, serta membiasakan audit keabsahan pewarnaan.</p>

  <details>
  <summary><h3>A. Warna berbeda untuk bertetangga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerangkan syarat dasar pewarnaan simpul sejati pada graf sederhana G = (V, E).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pewarnaan c: V(G) → {1, 2, …, k}</li>
    <li>Syarat larangan konflik c(u) ≠ c(v) untuk setiap sisi uv ∈ E(G)</li>
    <li>Pembedaan pewarnaan sah (proper) dan pewarnaan sembarang yang melanggar ketetanggaan</li>
    <li>Peran graf berkalang (loop) yang memustahilkan pewarnaan sejati</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pewarnaan simpul k-warna adalah fungsi c: V(G) → {1, …, k} sehingga untuk setiap sisi e = {u, v} ∈ E(G) berlaku c(u) ≠ c(v). Jika c memetakan seluruh simpul dengan syarat itu, G disebut dapat diwarnai dengan k warna (k-colorable). Sumber: Diestel (2017, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keabsahan: periksa seluruh |E(G)| sisi satu per satu; apabila ditemukan satu sisi uv dengan c(u) = c(v), pewarnaan gagal dan harus diperbaiki.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lintasan P_4 dengan sisi 1-2, 2-3, 3-4, penetapan c(1)=1, c(2)=2, c(3)=1, c(4)=2 sah karena ketiga sisi menghubungkan warna berbeda (1≠2, 2≠1, 1≠2). Latihan: uji apakah c(1)=1, c(2)=2, c(3)=2, c(4)=1 sah pada P_4.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas definisi dasar pewarnaan simpul; konsep nomor kromatik minimum dibahas pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar wajib untuk seluruh bab 2–18 Buku 23; prasyarat graf sederhana dan ketetanggaan berasal dari Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua simpul tak bertetangga wajib berbeda warna; padahal simpul tak bertetangga justru boleh berbagi warna.</p>

  </details>

  <details>
  <summary><h3>B. Kelas warna dan himpunan bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan setiap kelompok simpul sewarna dalam pewarnaan sah dengan konsep himpunan bebas (independent set).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kelas warna V_i = c⁻¹(i)</li>
    <li>Sifat bahwa setiap kelas warna merupakan himpunan bebas simpul</li>
    <li>Partisi himpunan simpul V(G) = V_1 ⊔ V_2 ⊔ … ⊔ V_k</li>
    <li>Hubungan jumlah kelas warna tak kosong dengan banyaknya warna terpakai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pewarnaan sejati c: V(G) → {1, …, k}, kelas warna ke-i adalah V_i = {v ∈ V(G) : c(v) = i}. Karena tak ada dua simpul bertetangga yang sewarna, V_i adalah himpunan bebas (tidak ada sisi di dalam subgraf terinduksi G[V_i]). Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah pewarnaan menjadi partisi: kelompokkan simpul menurut label warnanya, lalu pastikan jumlah ukuran seluruh kelas sama dengan |V(G)| dan tak ada sisi antaranggota kelas yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada siklus C_4 (1-2-3-4-1) dengan c(1)=c(3)=1 dan c(2)=c(4)=2, diperoleh dua kelas warna V_1={1,3} dan V_2={2,4}; keduanya himpunan bebas berukuran 2. Latihan: tuliskan kelas warna untuk pewarnaan 3-warna pada C_5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung bilangan independensi maksimum α(G) secara umum; hanya menafsirkannya sebagai batas ukuran kelas warna.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai ulang pada Bab 11 saat menurunkan batas bawah χ(G) ≥ |V(G)| / α(G).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kemungkinan kelas warna kosong bila pewarnaan hanya menggunakan sebagian palet yang tersedia.</p>

  </details>

  <details>
  <summary><h3>C. Contoh peta wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan persoalan pewarnaan peta batas wilayah menjadi model pewarnaan simpul graf.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi wilayah menjadi simpul graf</li>
    <li>Konversi perbatasan sepanjang segmen (bukan sekadar satu titik sudut) menjadi sisi</li>
    <li>Contoh peta 4 provinsi sederhana berbentuk rantai dan pertemuan 3 wilayah</li>
    <li>Alasan dua wilayah yang hanya bertemu di satu sudut tidak diberi sisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemodelan peta wilayah, setiap wilayah dinyatakan sebagai satu simpul v ∈ V(G); dua simpul dihubungkan sisi jika dan hanya jika kedua wilayah berbagi batas berupa kurva/segmen berpanjang positif. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: (1) daftar semua wilayah sebagai simpul, (2) periksa setiap pasangan wilayah apakah berbagi segmen batas, (3) gambar sisi hanya untuk batas bersama tersebut, (4) warnai simpul graf hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: empat wilayah tersusun seperti papan catur 2×2 (A kiri atas, B kanan atas, C kiri bawah, D kanan bawah) membentuk siklus C_4 sehingga cukup 2 warna (A=D=Merah, B=C=Biru) karena A dan D hanya bertemu di satu titik tengah. Latihan: modelkan 3 wilayah melingkar yang saling bertetangga menjadi K_3.</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek dualitas planar formal menjadi milik Buku 22; di sini peta hanya dipakai sebagai motivasi intuitif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi bagi Bab 7 (Pewarnaan peta) dan Bab 8 (Teorema empat warna pengenalan).</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik sisi antara dua wilayah yang hanya bersentuhan di satu sudut sehingga menambah konflik palsu.</p>

  </details>

  <details>
  <summary><h3>D. Membedakan pewarnaan simpul dan sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan secara tegas pewarnaan simpul dari pewarnaan sisi agar pembaca tidak mencampuradukkan objek maupun batasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Objek yang diwarnai: simpul bertetangga versus sisi bersisian (adjacent edges)</li>
    <li>Notasi nomor kromatik χ(G) versus indeks kromatik χ'(G)</li>
    <li>Contoh perbandingan pada bintang K_{1,4} dan siklus C_5</li>
    <li>Posisi buku ini dalam rumpun Teori Graf Dasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pewarnaan simpul mewarnai elemen V(G) dengan syarat simpul ujung sisi berbeda warna (invarian χ(G)). Pewarnaan sisi mewarnai elemen E(G) dengan syarat dua sisi yang berbagi simpul ujung berbeda warna (invarian χ'(G)). Sumber: Bondy &amp; Murty (2008, Bab 14 &amp; 17).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menyelesaikan soal, lingkari kata kunci 'simpul/wilayah/mata kuliah' (pewarnaan simpul) atau 'sisi/jadwal pertandingan tim' (pewarnaan sisi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf bintang K_{1,4} (1 pusat, 4 daun), pewarnaan simpul hanya butuh χ(K_{1,4}) = 2 warna (pusat=1, semua daun=2), sedangkan pewarnaan sisi butuh χ'(K_{1,4}) = 4 warna karena keempat sisi bertemu di pusat. Latihan: bandingkan χ(C_4) dan χ'(C_4).</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Vizing dan pewarnaan sisi lengkap berada di Buku 30, bukan di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan terhadap Buku 30 sesuai ketetapan Daftar Bab Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai χ(G) dengan χ'(G) atau menerapkan teorema pewarnaan sisi pada simpul.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa hasil pewarnaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih prosedur verifikasi sistematis untuk memeriksa keabsahan pewarnaan graf yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit daftar sisi terhadap peta warna</li>
    <li>Format tabel verifikasi (sisi, warna u, warna v, status sah/konflik)</li>
    <li>Verifikasi cakupan seluruh simpul (tidak ada simpul tanpa warna)</li>
    <li>Identifikasi pewarnaan sah tetapi boros warna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu pewarnaan c dinyatakan sah jika dan hanya jika domain(c) = V(G) dan himpunan konflik K(c) = {uv ∈ E(G) : c(u) = c(v)} bersifat kosong (|K(c)| = 0). Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar semua sisi secara berurutan, tuliskan pasangan (c(u), c(v)), tandai OK bila berbeda atau KONFLIK bila sama, lalu hitung banyak warna berbeda yang benar-benar terpakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada K_3 dengan sisi ab, bc, ac dan warna c(a)=1, c(b)=2, c(c)=3, tabel memeriksa (1,2) OK, (2,3) OK, (1,3) OK, tanpa simpul terlewat. Pada P_3 (1-2-3) dengan c(1)=1, c(2)=2, c(3)=3, hasilnya sah tetapi boros karena 2 warna sudah cukup. Latihan: temukan konflik pada C_5 jika c(v_1)=c(v_3)=c(v_5)=1 dan c(v_2)=c(v_4)=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit di sini berhenti pada validitas dan jumlah warna terpakai; optimasi warna dibahas pada Bab 2, 5, dan 6.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai sebagai daftar periksa wajib pada latihan Bab 13–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa simpul berderajat tinggi dan melewatkan sisi antarsimpul berderajat kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Nomor kromatik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan nomor kromatik χ(G) sebagai jumlah warna minimum yang diperlukan untuk pewarnaan simpul sejati. Fokus utamanya adalah membedakan pernyataan batas atas (pewarnaan k-warna yang sah) dari pembuktian tepat χ(G) = k yang menuntut batas atas sekaligus batas bawah.</p>

  <details>
  <summary><h3>A. Definisi nomor kromatik χ(G)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan nomor kromatik χ(G) secara presisi sebagai nilai minimum bilangan warna sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti kata minimum pada definisi χ(G)</li>
    <li>Kaitan graf k-kromatik (χ(G)=k) dan k-dapat diwarnai (χ(G)≤k)</li>
    <li>Nilai χ(G) untuk graf kosong E_n (χ=1) dan graf dengan minimal 1 sisi (χ≥2)</li>
    <li>Peran graf tak terhubung melalui maksimum antar komponen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nomor kromatik χ(G) adalah bilangan bulat positif terkecil k sehingga G memiliki pewarnaan simpul sejati dengan k warna. Graf G disebut k-kromatik bila χ(G) = k, dan dapat diwarnai k warna bila χ(G) ≤ k. Sumber: Diestel (2017, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk graf tak terhubung dengan komponen G_1, …, G_r, hitung χ(G_j) masing-masing komponen lalu ambil χ(G) = max_j χ(G_j).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf kosong 5 simpul E_5 memiliki χ(E_5) = 1; graf terdiri atas satu komponen K_3 dan satu komponen P_4 memiliki χ = max(3, 2) = 3. Latihan: tentukan χ(G) untuk gabungan lepas K_2 dan C_4.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus pewarnaan sisi dan pewarnaan list (choosability) tidak dibahas pada bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti definisi untuk Bab 3–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis χ(G) = k semata-mata karena berhasil mewarnai G dengan k warna tanpa bukti kemustahilan k − 1 warna.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan k-dapat diwarnai dan k-kromatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan peringatan utama buku bahwa pewarnaan berwarna k tidak otomatis berarti nomor kromatik tepat k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Logika implikasi searah: χ(G) = k ⇒ G dapat diwarnai k warna</li>
    <li>Kegagalan konversi balik tanpa batas bawah</li>
    <li>Ilustrasi graf P_5 atau C_4 yang dapat diwarnai 4 warna tetapi hanya 2-kromatik</li>
    <li>Kalimat bukti yang aman secara matematis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara logika berlaku χ(G) ≤ k jika dan hanya jika ada pewarnaan sah k-warna. Sebaliknya, pernyataan χ(G) = k ekuivalen dengan konjungsi dua hal: (1) χ(G) ≤ k dan (2) χ(G) ≥ k. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menilai klaim 'nomor kromatik graf ini adalah k', pecah menjadi dua kotak periksa: ada konstruksi k-warna sah (batas atas) dan ada argumen larangan k−1 warna (batas bawah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seseorang mewarnai C_4 dengan 3 warna (1, 2, 3, 2). Ini sah dan membuktikan χ(C_4) ≤ 3, tetapi keliru bila disimpulkan χ(C_4) = 3 karena C_4 dapat diwarnai 2 warna (1, 2, 1, 2), sehingga χ(C_4) = 2. Latihan: periksa klaim bahwa χ(P_4) = 4 dari pewarnaan empat warna berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendalaman batas bawah struktural dibahas lengkap pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti peringatan utama pada Batas Cakupan Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap output algoritme Welsh-Powell atau rakus selalu sama dengan χ(G).</p>

  </details>

  <details>
  <summary><h3>C. Pola bukti dua arah χ(G) = k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membakukan kerangka pembuktian dua tahap (konstruksi atas dan penghalang bawah) untuk menentukan χ(G) secara sahih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: konstruksi eksplisit pewarnaan k-warna (menunjukkan χ(G) ≤ k)</li>
    <li>Tahap 2: bukti kontradiksi bahwa k−1 warna mustahil (menunjukkan χ(G) ≥ k)</li>
    <li>Sumber argumen bawah paling umum: subgraf K_m dan siklus ganjil C_{2r+1}</li>
    <li>Kesesuaian kedua tahap dalam satu kesimpulan χ(G) = k</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema bukti tepat: χ(G) = k dibuktikan dengan menyajikan c: V(G) → {1, …, k} yang sah (⇒ χ(G) ≤ k), ditambah bukti bahwa setiap pemetaan c': V(G) → {1, …, k−1} menghasilkan minimal satu sisi konflik (⇒ χ(G) ≥ k). Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tulis: (1) tulis 'Batas atas' lalu cantumkan tabel warna tiap simpul dan cek konflik nol; (2) tulis 'Batas bawah' lalu tunjukkan klik K_k, siklus ganjil, atau argumen sarang merpati; (3) simpulkan χ(G) = k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk siklus C_5 (1-2-3-4-5-1), batas atas diberi warna (1, 2, 1, 2, 3) sehingga χ(C_5) ≤ 3; batas bawah: jika hanya 2 warna {1,2}, warna harus bergantian 1-2-1-2-1 sehingga simpul 1 dan 5 sama-sama berwarna 1 padahal bertetangga (kontradiksi), jadi χ(C_5) ≥ 3. Kesimpulan χ(C_5) = 3. Latihan: susun bukti dua arah untuk χ(C_7) = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode pembuktian lanjut seperti polinom kromatik atau dualitas planar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pola wajib bagi seluruh soal penentuan nomor kromatik di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis batas bawah hanya secara intuitif ('terlihat padat') tanpa argumen kontradiksi atau subgraf penghalang.</p>

  </details>

  <details>
  <summary><h3>D. Nomor kromatik keluarga siklus dan roda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum dan memverifikasi nilai χ untuk lintasan P_n, siklus C_n, dan graf roda W_n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>χ(P_n) = 2 untuk n ≥ 2 dan χ(P_1) = 1</li>
    <li>χ(C_n) = 2 bila n genap, 3 bila n ganjil (n ≥ 3)</li>
    <li>Graf roda W_n (pusat terhubung ke C_n): χ(W_n) = 3 untuk n genap, 4 untuk n ganjil</li>
    <li>Pola paritas yang langsung menentukan lompatan warna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 3: χ(C_n) = 2 jika n genap, dan χ(C_n) = 3 jika n ganjil. Untuk graf roda W_n = K_1 + C_n (1 simpul pusat terhubung ke semua simpul C_n), berlaku χ(W_n) = 1 + χ(C_n), yakni 3 jika n genap dan 4 jika n ganjil. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas panjang siklus luar n: genap memberi C_n = 2 warna dan W_n = 3 warna; ganjil memberi C_n = 3 warna dan W_n = 4 warna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: W_4 (pusat + C_4) membutuhkan 3 warna karena C_4 butuh 2 warna dan pusat wajib memakai warna ke-3; W_5 (pusat + C_5) membutuhkan 4 warna karena C_5 butuh 3 warna dan pusat wajib memakai warna ke-4. Latihan: tentukan χ(W_6) dan χ(W_7).</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi gabungan graf umum (join/Cartesian product) dirangkum lebih jauh di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh uji cepat untuk memverifikasi algoritme pada Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung konvensi indeks W_n (sebagian buku menulis n sebagai jumlah simpul total n+1; di sini ditegaskan W_n memiliki n+1 simpul: 1 pusat + siklus n simpul).</p>

  </details>

  <details>
  <summary><h3>E. Sifat monoton terhadap subgraf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip bahwa menghapus simpul atau sisi tidak pernah menaikkan nomor kromatik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan χ(H) ≤ χ(G) untuk setiap subgraf H ⊆ G</li>
    <li>Pemanfaatan untuk batas bawah dari subgraf terkenal</li>
    <li>Pengaruh penambahan satu sisi: χ(G + e) ∈ {χ(G), χ(G) + 1}</li>
    <li>Contoh penerapan pada graf yang memuat K_4 atau C_5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika H adalah subgraf dari G (H ⊆ G), maka pembatasan pewarnaan sejati G pada V(H) adalah pewarnaan sejati H, sehingga χ(H) ≤ χ(G). Selain itu, menambah satu sisi e meningkatkan χ paling banyak 1. Sumber: Bondy &amp; Murty (2008, Bab 14.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari subgraf sederhana H yang nilai χ(H)-nya sudah diketahui (misalnya K_4 atau C_3), lalu simpulkan χ(G) ≥ χ(H).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika graf G berorde 10 memuat subgraf C_5, maka χ(G) ≥ χ(C_5) = 3; bila sisi ditambahkan antara dua simpul yang warna sebelumnya sama, cukup ubah warna salah satu simpul ke warna baru sehingga χ naik paling banyak 1. Latihan: buktikan χ(G − v) ≥ χ(G) − 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Struktur graf kritis (k-critical graph) hanya disentuh ringan pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan argumen subgraf pada Bab 3, Bab 4, dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menghapus sebuah sisi selalu menurunkan nomor kromatik (padahal χ(K_4 − e) = 3 turun, tetapi χ(W_4 − e) pada sisi pinggir tetap 3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pewarnaan graf lengkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah kasus ekstrem graf lengkap K_n ketika setiap pasang simpul saling bertetangga. Hasil χ(K_n) = n dan sifat keunikan pewarnaan hingga permutasi warna menjadi tolok ukur batas bawah nomor kromatik bagi seluruh graf lain.</p>

  <details>
  <summary><h3>A. Nilai χ(K_n) = n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara singkat dan tuntas bahwa graf lengkap berorde n memiliki nomor kromatik tepat n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi K_n dengan |E(K_n)| = n(n−1)/2</li>
    <li>Argumen prinsip sarang merpati untuk batas bawah χ(K_n) ≥ n</li>
    <li>Konstruksi satu simpul satu warna untuk batas atas χ(K_n) ≤ n</li>
    <li>Tabel nilai K_1 sampai K_6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat n ≥ 1, graf lengkap K_n memiliki χ(K_n) = n. Semua pasangan simpul berbeda saling bertetangga sehingga setiap simpul wajib memperoleh warna unik. Sumber: Diestel (2017, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika hanya tersedia n−1 warna untuk n simpul, menurut prinsip sarang merpati ada minimal dua simpul berbeda yang mendapat warna sama; karena keduanya bertetangga di K_n, terjadi konflik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_1 butuh 1 warna, K_2 butuh 2 warna, K_3 (segitiga) butuh 3 warna, K_4 butuh 4 warna, dan K_5 butuh 5 warna. Latihan: hitung berapa sisi konflik minimum jika 5 simpul K_5 diwarnai hanya dengan 2 warna (jawaban: minimal C(3,2)+C(2,2) = 4 sisi).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan graf lengkap berbobot dan TSP tidak relevan dengan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batas bawah utama (bilangan klik ω(G)) pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim χ(G) = Δ(G) hanya berdasarkan K_n tanpa memeriksa graf lain.</p>

  </details>

  <details>
  <summary><h3>B. Bilangan klik ω(G) sebagai penghalang bawah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan klik dan bilangan klik ω(G) serta menerapkannya untuk menjamin χ(G) ≥ ω(G).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi klik sebagai subgraf lengkap</li>
    <li>Definisi ω(G) = ukuran klik terbesar dalam G</li>
    <li>Bukti χ(G) ≥ ω(G) dari sifat monoton subgraf</li>
    <li>Contoh graf dengan ω(G) = χ(G) versus ω(G) lebih kecil dari χ(G)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan klik ω(G) adalah orde terbesar subgraf lengkap yang terkandung di G. Karena setiap klik K_m memerlukan m warna berbeda, selalu berlaku χ(G) ≥ ω(G). Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa secara sistematis adanya segitiga (ω≥3), lalu coba periksa apakah ada 4 simpul yang semua 6 pasangannya terhubung (ω≥4), dan seterusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada K_4 dikurangi satu sisi (graf berlian/diamond), ω = 3 karena ada K_3 tetapi tidak ada K_4, dan pewarnaan (1,2,3,1) menunjukkan χ = 3 = ω. Sebaliknya pada C_5, ω = 2 tetapi χ = 3 lebih besar dari ω. Latihan: hitung ω(W_5) dan bandingkan dengan χ(W_5).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendalaman graf bebas segitiga ber-χ besar dibahas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke Bab 11 (Batas bawah nomor kromatik) dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira χ(G) selalu sama dengan ω(G) untuk semua graf.</p>

  </details>

  <details>
  <summary><h3>C. Keunikan pewarnaan K_n hingga permutasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa pewarnaan optimal K_n hanya memiliki satu struktur partisi warna dengan n! cara pelabelan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti pelabelan warna berurut c(v_1), …, c(v_n)</li>
    <li>Banyaknya pewarnaan k-warna berlabel untuk K_n adalah k(k−1)…(k−n+1)</li>
    <li>Kasus k = n menghasilkan n! permutasi</li>
    <li>Arti partisi kelas warna tunggal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya pewarnaan sejati K_n memakai palet {1, …, k} (dengan k ≥ n) adalah faktorial jatuh P(k, n) = k(k−1)…(k−n+1). Untuk k = n, semua n! pewarnaan menghasilkan partisi yang sama: {{v_1}, {v_2}, …, {v_n}}. Sumber: Bondy &amp; Murty (2008, Bab 14.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kaidah perkalian: simpul pertama punya k pilihan warna, simpul kedua punya k−1 pilihan warna, hingga simpul ke-n punya k−n+1 pilihan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_3 dengan palet 3 warna memiliki 3×2×1 = 6 pewarnaan berlabel; dengan palet 4 warna memiliki 4×3×2 = 24 pewarnaan berlabel. Latihan: hitung banyak pewarnaan berlabel K_4 memakai 5 warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus ini menjadi pengantar konkret sebelum polinom kromatik umum pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 langsung ke Bab 10 (Polinom kromatik awal).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap K_n memiliki 1 pewarnaan berlabel saja ketika melupakan permutasi nama warna.</p>

  </details>

  <details>
  <summary><h3>D. Menghapus satu sisi dari K_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis dampak penghapusan satu sisi e dari K_n sehingga muncul tepat satu pasang simpul tak bertetangga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul u dan v ujung sisi yang dihapus kini boleh sewarna</li>
    <li>Seluruh n−2 simpul lain tetap wajib warna unik</li>
    <li>Hasil χ(K_n − e) = n − 1 untuk n ≥ 2</li>
    <li>Generalisasi menghapus r sisi membentuk klik yang menyusut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf K_n − e (dengan e = uv, n ≥ 2), simpul u dan v tidak lagi bertetangga sehingga dapat diberi warna 1 bersamaan; n−2 simpul lainnya membutuhkan n−2 warna tambahan berbeda, menghasilkan χ(K_n − e) = n − 1. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung χ(K_n − e) dengan memeriksa subgraf K_{n-1} yang tersisa (memberi batas bawah n−1) dan menyamakan warna kedua ujung e (memberi batas atas n−1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_4 − e (4 simpul, 5 sisi) memiliki ω = 3 dan χ = 3; K_5 − e (5 simpul, 9 sisi) memiliki ω = 4 dan χ = 4. Latihan: berapa χ(K_5 − e_1 − e_2) bila e_1 dan e_2 tidak berbagi simpul ujung?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung polinom kromatik K_n − e di sini; hal itu diselesaikan pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna pada Bab 11 dan Bab 14 saat mengenali graf hampir lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menghapus 2 sisi selalu menurunkan χ sebanyak 2 (bila kedua sisi berbagi simpul ujung, χ masih bisa n−1).</p>

  </details>

  <details>
  <summary><h3>E. Graf hampir lengkap dan perbandingan dengan Δ(G)+1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kebutuhan warna K_n terhadap batas derajat maksimum Δ(G) + 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada K_n berlaku Δ(K_n) = n − 1 sehingga Δ + 1 = n = χ(K_n)</li>
    <li>Bukti bahwa K_n dan siklus ganjil adalah graf yang mencapai batas Brooks</li>
    <li>Kontras terhadap K_n − e yang sudah memiliki χ ≤ Δ</li>
    <li>Pengantar intuitif Teorema Brooks (1941)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf lengkap K_n memenuhi Δ(K_n) = n − 1 dan χ(K_n) = n = Δ(K_n) + 1. Menurut Teorema Brooks (1941), untuk graf terhubung selain K_n dan siklus ganjil C_{2r+1}, berlaku χ(G) ≤ Δ(G). Sumber: Brooks (1941).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menaksir batas atas dengan Δ(G) + 1, periksa apakah graf terhubung tersebut adalah K_n atau siklus ganjil; bila bukan, batas dapat diperketat menjadi Δ(G).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_4 memiliki Δ = 3 dan χ = 4 = Δ + 1; K_4 − e memiliki Δ = 3 dan χ = 3 = Δ; C_5 memiliki Δ = 2 dan χ = 3 = Δ + 1; C_6 memiliki Δ = 2 dan χ = 2 = Δ. Latihan: tentukan Δ dan χ untuk graf Petersen.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap Teorema Brooks tidak diuraikan penuh di buku pengantar ini, hanya pernyataannya dan verifikasi kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas atas algoritme rakus pada Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan χ(G) ≤ Δ(G) pada graf lengkap K_n atau siklus ganjil C_3, C_5, C_7.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pewarnaan graf dua sisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas graf dua sisi (bipartit) yang ekuivalen dengan graf 2-dapat diwarnai (χ(G) ≤ 2). Pembaca dilatih mengenali graf bipartit menggunakan pewarnaan dua warna bergantian, membuktikan ketiadaan siklus ganjil, serta menerapkan kriteria tersebut pada pohon dan kisi.</p>

  <details>
  <summary><h3>A. Karakterisasi χ(G) ≤ 2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa sebuah graf dapat diwarnai dengan dua warna jika dan hanya jika graf tersebut bipartit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi partisi bipartit V = X ⊔ Y tanpa sisi internal</li>
    <li>Korespondensi langsung X = kelas warna 1 dan Y = kelas warna 2</li>
    <li>Kasus χ = 1 (bipartit tanpa sisi) versus χ = 2 (bipartit dengan minimal 1 sisi)</li>
    <li>Contoh K_{m,n} sebagai graf bipartit lengkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf G adalah bipartit jika dan hanya jika χ(G) ≤ 2. Bila G memiliki sekurang-kurangnya satu sisi, maka G bipartit jika dan hanya jika χ(G) = 2. Sumber: Diestel (2017, Bab 1.6).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Coba partisi himpunan simpul ke dalam dua kelompok X dan Y; jika setiap sisi mempunyai satu ujung di X dan satu ujung di Y, graf 2-dapat diwarnai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_{2,3} (5 simpul, 6 sisi) memiliki X berukuran 2 (warna 1) dan Y berukuran 3 (warna 2), sehingga χ(K_{2,3}) = 2. Latihan: tentukan χ(K_{3,3}) dan χ(E_4).</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah pencocokan (matching) dalam graf bipartit merupakan cakupan Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat utama bagi Bab 2 (siklus genap), Bab 11 (penghalang bawah siklus ganjil), dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira graf K_{3,3} butuh 3 warna karena tampak rumit atau non-planar; nyatanya χ(K_{3,3}) = 2.</p>

  </details>

  <details>
  <summary><h3>B. Teorema ketiadaan siklus ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dan menerapkan kriteria klasik bahwa graf bipartit tepat adalah graf yang bebas siklus ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan teorema König untuk graf 2-kromatik</li>
    <li>Arah mudah: graf bipartit tidak mungkin memuat siklus ganjil</li>
    <li>Arah balik: penentuan warna berdasarkan paritas jarak BFS dari simpul awal</li>
    <li>Aplikasi langsung sebagai uji tolak 2-warna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah graf G bersifat bipartit (χ(G) ≤ 2) jika dan hanya jika G tidak memuat siklus berpanjang ganjil (C_3, C_5, C_7, …). Sumber: West (2001, Bab 1.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan graf bukan 2-kromatik, cukup temukan satu siklus ganjil; untuk membuktikan graf 2-kromatik, jalankan pewarnaan dua warna bergantian pada setiap komponen terhubung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kubus Q_3 (8 simpul, 12 sisi) semua siklusnya berpanjang genap (4, 6, atau 8), sehingga χ(Q_3) = 2. Sebaliknya graf yang memuat segitiga C_3 langsung dipastikan χ(G) ≥ 3. Latihan: uji apakah siklus dengan satu tali (chord) yang membentuk C_3 dan C_4 masih bipartit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Hall atau algoritma maksimum matching pada graf bipartit.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke uji cepat pada Bab 11 dan audit kesalahan pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa segitiga (C_3) dan lupa memeriksa siklus ganjil lebih panjang seperti C_5 atau C_7.</p>

  </details>

  <details>
  <summary><h3>C. Uji 2-pewarnaan dengan BFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajarkan prosedur langkah demi langkah untuk mewarnai graf dengan dua warna memakai penelusuran melebar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inisialisasi simpul awal berwarna 0</li>
    <li>Aturan memberi warna berlawanan (1 − c(u)) ke semua tetangga</li>
    <li>Deteksi konflik jika tetangga sudah berwarna sama</li>
    <li>Penanganan graf tak terhubung dengan mengulang pada simpul belum terwarnai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk komponen terhubung dengan simpul akar s, tetapkan c(v) = dist(s, v) mod 2. Komponen itu bipartit jika dan hanya jika tak ada sisi uv dengan dist(s, u) ≡ dist(s, v) (mod 2). Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis lapisan L_0={s} (warna 0), L_1 (warna 1), L_2 (warna 0), dan seterusnya; periksa apakah ada sisi di dalam lapisan yang sama. Jika ada, graf bukan bipartit dan terdapat siklus ganjil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C_6 (1-2-3-4-5-6-1) mulai dari 1: L_0={1}(0), L_1={2,6}(1), L_2={3,5}(0), L_3={4}(1); tak ada sisi dalam lapisan sama → bipartit, χ=2. Latihan: jalankan BFS dari simpul 1 pada C_5 dan temukan lapisan konflik.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi kode penelusuran BFS umum menjadi milik Buku 28; di sini BFS dipakai sebagai alat pembuktian 2-warna.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 13 (Latihan mewarnai) dan Bab 14 (Latihan nomor kromatik).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah satu komponen selesai padahal masih ada komponen lain yang memuat siklus ganjil.</p>

  </details>

  <details>
  <summary><h3>D. Pohon dan graf kisi sebagai graf bipartit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa semua pohon dan kisi persegi panjang m×n otomatis dapat diwarnai dengan dua warna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pohon tidak memiliki siklus sama sekali sehingga bebas siklus ganjil</li>
    <li>Pewarnaan papan catur pada kisi P_m □ P_n: c(i,j) = (i+j) mod 2</li>
    <li>Nilai χ(T) = 2 untuk setiap pohon dengan minimal 2 simpul</li>
    <li>Manfaat praktis saat mengenali struktur pohon dalam soal cerita</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pohon T dengan |V(T)| ≥ 2 memenuhi χ(T) = 2 karena tidak mengandung siklus. Setiap graf kisi persegi panjang P_m □ P_n (m·n ≥ 2) juga memenuhi χ = 2 melalui pewarnaan paritas koordinat c(i, j) = (i + j) mod 2. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kisi, beri warna hitam bila i+j genap dan putih bila i+j ganjil; setiap langkah horizontal atau vertikal mengubah paritas i+j tepat 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: papan catur 8×8 (64 simpul kisi) hanya membutuhkan 2 warna (32 hitam, 32 putih) sehingga χ = 2 meskipun jumlah simpul dan sisinya banyak. Latihan: buktikan setiap hutan (forest) yang memiliki minimal satu sisi ber-χ = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat khusus pohon rentang dan enumerasi pohon menjadi milik Buku 24–25.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan pembanding cepat pada Bab 16 saat algoritme rakus kadang memakai lebih dari 2 warna pada pohon.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pohon bercabang banyak (Δ besar) pasti memerlukan lebih dari 2 warna.</p>

  </details>

  <details>
  <summary><h3>E. Contoh graf bukan bipartit yang dekat dengan bipartit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kepekaan pembaca dengan menambahkan satu sisi ke graf bipartit hingga melompat ke χ = 3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak menambah sisi antara dua simpul di partisi X yang sama</li>
    <li>Terbentuknya siklus ganjil baru secara instan</li>
    <li>Perbandingan C_6 (χ=2) dengan C_6 + diagonal pendek (χ=3) versus diagonal panjang (χ=2)</li>
    <li>Klasifikasi efek sisi baru terhadap paritas jarak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G bipartit dengan partisi X ⊔ Y, penambahan sisi uv dengan u, v keduanya di X (atau keduanya di Y) selalu menghasilkan χ(G + uv) = 3 karena membentuk siklus ganjil bersama lintasan u–v sebelumnya. Sumber: Bondy &amp; Murty (2008, Bab 14.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah kedua ujung sisi baru berjarak genap (partisi sama ⇒ χ naik jadi 3) atau berjarak ganjil (partisi beda ⇒ tetap bipartit, χ tetap 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C_6 (1-2-3-4-5-6-1), menambahkan diagonal (1,4) menghubungkan jarak ganjil (3) sehingga tetap bipartit (χ=2); menambahkan diagonal (1,3) menghubungkan jarak genap (2) sehingga terbentuk segitiga 1-2-3 dan χ melonjak menjadi 3. Latihan: periksa efek diagonal (2,5) dan (2,4) pada C_6.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau satu atau dua penambahan sisi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 ke Bab 11 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan setiap penambahan sisi ke graf bipartit pasti merusak sifat bipartit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Algoritme rakus</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan algoritme pewarnaan rakus (greedy coloring) yang memproses simpul sesuai urutan tertentu dan selalu memilih warna terkecil yang belum dipakai tetangga terwarnainya. Pembaca akan melihat bahwa urutan simpul sangat memengaruhi jumlah warna yang dihasilkan.</p>

  <details>
  <summary><h3>A. Mekanisme algoritme pewarnaan rakus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan langkah kerja algoritme rakus secara deterministik untuk urutan simpul v_1, v_2, …, v_n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Input berupa graf G dan urutan tetap π = (v_1, …, v_n)</li>
    <li>Aturan pemilihan warna terkecil yang tidak muncul di tetangga terdahulu</li>
    <li>Jaminan bahwa algoritme selalu menghasilkan pewarnaan sejati</li>
    <li>Kompleksitas dasar O(|V| + |E|) dengan representasi daftar tetangga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan urutan π = (v_1, …, v_n), algoritme rakus menetapkan c(v_i) = min {k ∈ ℕ : k ≠ c(u) untuk semua u ∈ N(v_i) ∩ {v_1, …, v_{i-1}}}. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan baris demi baris: untuk setiap v_i, tulis daftar tetangganya yang sudah diberi warna, catat warna yang terlarang, lalu pilih bilangan bulat positif terkecil yang tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada P_4 (1-2-3-4) dengan urutan (1,2,3,4), c(1)=1, c(2)=2 (tetangga {1}), c(3)=1 (tetangga {2}), c(4)=2 (tetangga {3}); total 2 warna. Latihan: telusuri P_4 dengan urutan (1,4,2,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan struktur data lanjutan; fokus pada ketepatan pelacakan manual dan sifat matematis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi algoritme Welsh-Powell pada Bab 6 dan perbandingan pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih warna baru padahal warna 1 atau 2 masih tersedia karena lupa memeriksa semua tetangga yang sudah diwarnai.</p>

  </details>

  <details>
  <summary><h3>B. Batas atas Δ(G) + 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa algoritme rakus untuk urutan sembarang tidak pernah menggunakan lebih dari Δ(G) + 1 warna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap simpul v_i paling banyak memiliki Δ(G) tetangga secara total</li>
    <li>Di antara himpunan {1, …, Δ(G)+1}, selalu ada minimal 1 warna bebas</li>
    <li>Implikasi langsung χ(G) ≤ Δ(G) + 1 untuk semua graf sederhana</li>
    <li>Keterbatasan batas atas yang sering longgar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap simpul v_i memiliki paling banyak deg(v_i) ≤ Δ(G) tetangga terdahulu, paling banyak Δ(G) warna terlarang muncul saat mewarnai v_i. Oleh karena itu, c(v_i) ≤ Δ(G) + 1 selalu terpenuhi, sehingga χ(G) ≤ Δ(G) + 1. Sumber: Diestel (2017, Bab 5.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung derajat setiap simpul, ambil nilai maksimumnya Δ(G), lalu laporkan batas jaminan atas Δ(G) + 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah graf berderajat maksimum Δ = 4 dijamin bisa diwarnai paling banyak 5 warna oleh algoritme rakus untuk urutan apa pun. Latihan: tentukan batas Δ + 1 untuk graf bipartit K_{3,5} dan bandingkan dengan χ(K_{3,5}) = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas degenerasi (k-degenerate) dan pewarnaan berurutan optimal dibahas hanya secara ringkas pada Bab 5E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan perbandingan terhadap Welsh-Powell di Bab 6 dan batas bawah di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira algoritme rakus selalu tepat memakai Δ(G)+1 warna atau sebaliknya selalu menghasilkan χ(G).</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh urutan simpul terhadap jumlah warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan dengan contoh konkret bahwa mengganti urutan simpul dapat mengubah jumlah warna drastis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh P_4 dengan urutan buruk (1,4,2,3) menghasilkan 3 warna</li>
    <li>Bandingkan terhadap urutan baik (1,2,3,4) menghasilkan 2 warna</li>
    <li>Contoh graf mahkota (crown graph) M_n atau K_{n,n} − matching sempurna</li>
    <li>Pelajaran penting bahwa urutan adalah penentu kualitas rakus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk graf bipartit K_{n,n} dikurangi satu pencocokan sempurna M (yaitu G_n dengan simpul a_i bertetangga ke b_j bila i ≠ j), urutan buruk (a_1, b_1, a_2, b_2, …, a_n, b_n) memaksa algoritme rakus memakai tepat n warna padahal χ(G_n) = 2. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memunculkan kasus buruk pada graf bipartit, selang-selingkan simpul dari dua partisi yang tidak saling bertetangga secara langsung namun bertetangga ke semua simpul sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada P_4 (1-2-3-4), urutan (1,4,2,3) memberi c(1)=1, c(4)=1, c(2)=2 (tetangga {1}), c(3)=3 (tetangga {2,4} yang berwarna {2,1}); hasilnya 3 warna padahal χ(P_4)=2. Latihan: uji K_{3,3} − M dengan urutan (a_1,b_1,a_2,b_2,a_3,b_3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menganalisis probabilitas urutan acak secara asimtotik.</p>

  <h4>Keterkaitan</h4>
  <p>Motivasi langsung bagi strategi pengurutan derajat pada Bab 6 (Welsh-Powell).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan graf atau menyimpulkan χ(G) naik hanya karena urutan input yang buruk.</p>

  </details>

  <details>
  <summary><h3>D. Keberadaan urutan optimal untuk setiap graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk setiap graf G selalu ada setidaknya satu urutan simpul yang membuat algoritme rakus menghasilkan tepat χ(G) warna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi urutan dari pewarnaan optimal V_1, V_2, …, V_{χ(G)}</li>
    <li>Semua simpul di V_1 diletakkan pertama, lalu V_2, dst.</li>
    <li>Bukti induksi bahwa simpul di V_i tidak pernah mendapat warna lebih dari i</li>
    <li>Paradoks praktis: mencari urutan optimal sama sulitnya dengan mencari χ(G)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan c* adalah pewarnaan optimal G dengan kelas warna V_1, …, V_k (k = χ(G)). Jika π mengurutkan seluruh simpul V_1 terlebih dahulu, lalu V_2, …, hingga V_k, maka algoritme rakus pada π menggunakan paling banyak k warna, dan karena χ(G) = k, hasilnya tepat k. Sumber: Diestel (2017, Bab 5.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi secara teoritis: setiap simpul di V_j hanya bisa bertetangga dengan simpul dari V_1, …, V_{j-1} pada urutan tersebut sehingga selalu tersedia warna ≤ j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada P_4 dengan urutan optimal (1,3,2,4) (kelas V_1={1,3} lalu V_2={2,4}), algoritme rakus memberi c(1)=1, c(3)=1, c(2)=2, c(4)=2 → tepat 2 warna. Latihan: tulis urutan optimal untuk C_5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian NP-completeness formal masalah pewarnaan graf.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas batas antara teori (urutan optimal selalu ada) dan heuristik praktis (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira heuristik pengurutan sederhana (seperti derajat menurun) pasti menemukan urutan optimal ini.</p>

  </details>

  <details>
  <summary><h3>E. Strategi pengurutan alternatif: smallest-last dan pengantar DSATUR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan variasi urutan dinamis dan mundur sebagai pembanding terhadap urutan statis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gagasan urutan terbesar-pertama (largest-first) sebagai dasar Welsh-Powell</li>
    <li>Gagasan urutan terkecil-terakhir (smallest-last / degenerasi d)</li>
    <li>Gagasan DSATUR (Brélaz 1979): pilih simpul dengan jumlah warna berbeda terbanyak pada tetangga</li>
    <li>Perbedaan batas jaminan 1 + d terhadap Δ + 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritme DSATUR (Brélaz, 1979) memilih simpul belum terwarnai dengan derajat saturasi tertinggi (banyaknya warna berbeda pada tetangganya), dengan pemecah seri derajat tertinggi. Untuk graf dengan degenerasi d, urutan smallest-last menjamin paling banyak d + 1 warna. Sumber: Brélaz (1979).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada DSATUR, perbarui tabel saturasi tiap langkah setelah satu simpul diwarnai; jika seri, pilih simpul yang memiliki tetangga tak terwarnai terbanyak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada P_4 (1-2-3-4), DSATUR mulai dari simpul berderajat 2 (misal 2, warna 1), lalu tetangga 1 dan 3 sama-sama saturasi 1 (warnai 3 dengan 2, maka 2 dan 3 bersaturasi), dan selalu menghasilkan tepat 2 warna. Latihan: bandingkan jumlah warna smallest-last dan urutan biasa pada pohon bintang K_{1,5}.</p>

  <h4>Batas Cakupan</h4>
  <p>DSATUR dibahas sebagai pembanding ringkas; prosedur utama buku tetap algoritme rakus dan Welsh-Powell.</p>

  <h4>Keterkaitan</h4>
  <p>Diperbandingkan lebih lanjut pada Bab 16 (Membandingkan hasil algoritme).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira derajat saturasi sama dengan derajat total graf (padahal saturasi menghitung warna berbeda di tetangga yang sudah diwarnai).</p>

  </details>

  <details>
  <summary><h3>F. Tabel pelacakan manual algoritme rakus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan format tabel kerja baku untuk mengurangi kesalahan pelacakan tangan saat menjalankan algoritme rakus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom tabel: langkah, simpul, tetangga terwarnai, warna terlarang, warna terpilih</li>
    <li>Aturan pencatatan warna sebagai bilangan bulat 1, 2, 3, …</li>
    <li>Audit akhir dengan mencocokkan seluruh sisi setelah tabel penuh</li>
    <li>Kelebihan tabel untuk soal ujian tertulis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format pelacakan deterministik menjamin setiap keputusan c(v_i) dapat diaudit ulang tanpa harus mengulang seluruh graf dari awal. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi satu baris untuk tiap simpul sesuai urutan π; coret warna yang muncul di kolom 'warna terlarang' dari daftar {1,2,3,…}, lalu tulis bilangan terkecil yang tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk C_5 (1-2-3-4-5-1) dengan π=(1,2,3,4,5): (1) v=1, terlarang={}, pilih 1; (2) v=2, terlarang={1}, pilih 2; (3) v=3, terlarang={2}, pilih 1; (4) v=4, terlarang={1}, pilih 2; (5) v=5, terlarang={1,2}, pilih 3. Total 3 warna. Latihan: buat tabel serupa untuk π=(1,3,5,2,4).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada format pelacakan manual yang bersih dan siap cetak di buku.</p>

  <h4>Keterkaitan</h4>
  <p>Format ini digunakan kembali di Bab 6, Bab 13, Bab 15, dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan simpul yang terhubung melalui sisi terakhir (seperti sisi 5–1 pada C_5) ke kolom tetangga terwarnai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Algoritme Welsh-Powell</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh algoritme Welsh-Powell (1967), baik langkah pengurutan derajat menurun, pengisian satu warna sekaligus untuk seluruh simpul non-tetangga, batas atas derajat terindeks, maupun bukti konkret bahwa hasilnya tidak selalu sama dengan χ(G).</p>

  <details>
  <summary><h3>A. Langkah baku algoritme Welsh-Powell (1967)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan prosedur lengkap Welsh-Powell dari pengurutan derajat hingga seluruh simpul selesai diwarnai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: hitung derajat semua simpul deg(v)</li>
    <li>Langkah 2: urutkan simpul dari derajat terbesar ke terkecil (d_1 ≥ d_2 ≥ … ≥ d_n)</li>
    <li>Langkah 3: beri warna ke-1 pada simpul pertama tak terwarnai, lalu lanjutkan ke semua simpul berikutnya yang tidak bertetangga dengan simpul berwarna 1</li>
    <li>Langkah 4: ulangi untuk warna ke-2, ke-3, dst. sampai semua simpul terwarnai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritme Welsh–Powell (1967) memproses simpul berdasarkan urutan derajat tidak menaik d(v_1) ≥ d(v_2) ≥ … ≥ d(v_n), lalu membangun setiap kelas warna secara serakah satu warna penuh pada satu waktu. Sumber: Welsh &amp; Powell (1967).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengisi warna c, pindai daftar urut dari atas ke bawah; tambahkan simpul v ke kelas warna c hanya jika v belum berwarna dan tidak bertetangga dengan anggota mana pun yang sudah masuk kelas warna c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf W_4 (pusat p berderajat 4, simpul luar a,b,c,d berderajat 3 membentuk C_4), urutan (p,a,b,c,d). Warna 1: {p} (semua lain bertetangga p). Warna 2: {a,c}. Warna 3: {b,d}. Total 3 warna (= χ(W_4)). Latihan: jalankan Welsh-Powell pada W_5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman kode komputer; prosedur disajikan sebagai algoritma matematis langkah demi langkah.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti inti Batas Cakupan Buku 23 dan menjadi metode utama pada Bab 9, 15, 16, dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan pengisian per-warna Welsh-Powell dengan aturan hanya mengecek simpul tepat sebelumnya (wajib mengecek SEMUA simpul yang sudah berwarna sama).</p>

  </details>

  <details>
  <summary><h3>B. Batas atas Welsh-Powell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menghitung batas atas nomor kromatik Welsh-Powell yang sering lebih ketat daripada Δ(G) + 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus χ(G) ≤ max_{1≤i≤n} min(d_i + 1, i)</li>
    <li>Cara membaca kurva derajat terurut d_1 ≥ d_2 ≥ … ≥ d_n</li>
    <li>Perbandingan ketajaman terhadap Δ(G) + 1</li>
    <li>Interpretasi kombinatorial mengapa warna ke-i tidak pernah melebihi min(d_i+1, i)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika derajat simpul diurutkan d_1 ≥ d_2 ≥ … ≥ d_n, Welsh &amp; Powell (1967) membuktikan batas atas χ(G) ≤ max_{i=1..n} min(d_i + 1, i). Sumber: Welsh &amp; Powell (1967).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel tiga kolom: i, d_i + 1, dan min(d_i + 1, i). Ambil nilai maksimum pada kolom ketiga sebagai batas atas Welsh-Powell.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf dengan barisan derajat terurut (5, 5, 2, 2, 2, 2). Batas Δ+1 adalah 6, tetapi tabel min(d_i+1, i) menghasilkan (1, 2, 3, 3, 3, 3), sehingga batas atas Welsh-Powell hanya 3! Latihan: hitung batas Welsh-Powell untuk barisan derajat (4, 4, 4, 2, 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku sebagai batas atas; tidak memberi jaminan batas bawah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5B dan dipakai pada Bab 16 saat menilai ketajaman batas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai minimum atau rata-rata kolom min(d_i+1, i) alih-alih nilai maksimumnya.</p>

  </details>

  <details>
  <summary><h3>C. Pemecahan seri derajat (tie-breaking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana aturan pemecahan seri ketika beberapa simpul berderajat sama dapat memengaruhi hasil Welsh-Powell.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Situasi derajat sama pada urutan d_1 ≥ … ≥ d_n</li>
    <li>Berbagai aturan pemecah seri: alfabetis, nomor simpul, atau tetangga berderajat tinggi</li>
    <li>Dampak pada kualitas warna akhir</li>
    <li>Kewajiban mencantumkan aturan pemecah seri dalam jawaban</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritme Welsh-Powell tidak mendefinisikan urutan unik untuk simpul berderajat sama. Akibatnya, dua eksekusi sah dengan aturan pemecah seri berbeda dapat menghasilkan partisi warna dan jumlah warna berbeda. Sumber: Welsh &amp; Powell (1967); West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan secara eksplisit aturan pemecah seri yang digunakan (misalnya urutan alfabetis A sebelum B sebelum C atau indeks menaik v_1, v_2, …) sebelum memulai langkah pewarnaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf mahkota/jalan bercabang K_{3,3} − M (semua 6 simpul berderajat 2), karena seluruh simpul seri derajat 2, urutan (a_1, a_2, a_3, b_1, b_2, b_3) menghasilkan 2 warna, sedangkan urutan (a_1, b_1, a_2, b_2, a_3, b_3) menghasilkan 3 warna. Latihan: uji dua aturan pemecah seri pada C_6.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada transparansi langkah manual.</p>

  <h4>Keterkaitan</h4>
  <p>Berperan langsung dalam analisis perbandingan di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah urutan simpul seri di tengah proses pewarnaan tanpa mencatat alasannya.</p>

  </details>

  <details>
  <summary><h3>D. Contoh Welsh-Powell gagal mencapai χ(G)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara eksplisit bahwa pewarnaan k-warna dari Welsh-Powell tidak menjamin χ(G) = k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf uji klasik: P_6 atau graf 8 simpul berderajat simetris</li>
    <li>Pelacakan lengkap Welsh-Powell yang menghasilkan 3 warna</li>
    <li>Pewarnaan optimal 2 warna yang membuktikan χ(G) = 2</li>
    <li>Peringatan inti: output Welsh-Powell adalah batas atas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk graf P_4 atau graf 6 simpul bipartit K_{3,3} − M (seluruh derajat = 2), maupun graf 8 simpul non-bipartit/bipartit terhubung dengan derajat tidak sama (seperti amplop atau pohon berkaki), Welsh-Powell dapat menghasilkan lebih banyak warna daripada χ(G). Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun satu graf bipartit (χ=2) di mana dua simpul dari partisi berbeda memiliki derajat tertinggi sehingga sama-sama mendapat urutan awal dan memicu konflik pada warna ke-3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh konkret (graf bipartit tak reguler 8 simpul): himpunan simpul L = {a, b, c, d} dan R = {p, q, r, s} dengan 8 sisi {aq, ar, as, pb, pc, pd, br, cq}. Karena seluruh sisi menghubungkan L ke R, graf ini bipartit sehingga χ(G) = 2 (pewarnaan optimal: warna 1 untuk L, warna 2 untuk R). Derajat tiap simpul berurut tak naik (pemecahan seri alfabetis): a(3), p(3), b(2), c(2), q(2), r(2), d(1), s(1). Pelacakan Welsh-Powell: warna 1 mengambil a lalu p (tidak bertetangga); warna 2 mengambil b, c, d, dan s (seluruhnya saling tak bertetangga); simpul tersisa q (tetangga c di warna 2) dan r (tetangga b di warna 2) terpaksa mendapat warna 3. Total keluar 3 warna walau χ(G) = 2, membuktikan bahwa hasil Welsh-Powell hanya merupakan batas atas χ(G) ≤ 3. Latihan: ulangi pelacakan dengan urutan pemecahan seri (a, p, b, q, c, r, d, s) dan catat perubahan anggota kelas warna ke-2 dan ke-3.</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan bahwa Welsh-Powell adalah heuristik, bukan algoritme eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Poin kunci Batas Cakupan Buku 23 dan rujukan utama Bab 12 &amp; Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan χ(G) = 3 semata-mata karena algoritme Welsh-Powell berhenti pada 3 warna.</p>

  </details>

  <details>
  <summary><h3>E. Welsh-Powell untuk masalah graf kecil dan sedang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan efisiensi praktis Welsh-Powell dalam pengerjaan tangan untuk graf 6 hingga 12 simpul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan pemindaian per warna dibanding lompat-lompat warna</li>
    <li>Pengurangan beban memori saat mengerjakannya di kertas</li>
    <li>Pengecekan jumlah total simpul tiap kelas warna ∑|V_i| = |V|</li>
    <li>Audit sisi lintas kelas warna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf berukuran sedang (6–12 simpul), pengisian satu kelas warna penuh mengurangi kemungkinan terlewatnya konflik karena pengamat hanya memeriksa satu kelompok warna aktif pada satu waktu. Sumber: Welsh &amp; Powell (1967).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda silang/lingkar berbeda atau kode angka di atas simpul; setelah satu warna penuh, jumlahkan ukuran semua kelas warna dan verifikasi tidak ada sisi antarsimpul dalam kelas yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf 8 simpul berderajat maksimal 4 dengan 14 sisi, pembagian 3 kelas warna (ukuran 3, 3, 2; jumlah = 8) lebih mudah diaudit daripada 8 catatan warna terpisah. Latihan: jalankan Welsh-Powell pada graf oktahedron (6 simpul, 12 sisi, reguler derajat 4) dan verifikasi diperoleh 3 warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi komputasi untuk jutaan simpul tidak dibahas di buku dasar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Siap diterapkan pada Bab 15 (jadwal ujian) dan Bab 18 (frekuensi radio).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan simpul yang tidak bertetangga dengan simpul pertama tetapi bertetangga dengan simpul kedua dalam kelas warna yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan perbandingan Welsh-Powell dan rakus polos</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan konsep antara algoritme rakus berurutan tetap dan Welsh-Powell.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan simpul: sembarang vs derajat tidak menaik</li>
    <li>Strategi loop: per simpul vs per warna</li>
    <li>Batas atas terjamin: Δ+1 vs max_i min(d_i+1, i)</li>
    <li>Kemiripan: keduanya menghasilkan pewarnaan sah, bukan jaminan χ(G)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Welsh-Powell dapat dipandang sebagai optimasi pengurutan dan penjadwalan warna atas algoritme rakus; keduanya menghasilkan pewarnaan sejati yang tidak selalu optimal. Sumber: Welsh &amp; Powell (1967); Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih Welsh-Powell bila ingin batas warna yang lebih ketat pada graf dengan sebaran derajat timpang; gunakan rakus polos saat urutan waktu/antrean tidak boleh diubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bintang K_{1,5} dengan urutan (daun_1, …, daun_5, pusat), rakus polos tetap 2 warna, sedangkan pada graf bintang ganda atau bipartit dengan urutan buruk, Welsh-Powell biasanya lebih hemat warna karena menangani simpul penghubung berderajat besar lebih awal. Latihan: susun daftar kapan keduanya menghasilkan jumlah warna identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan metaheuristik seperti tabu search atau simulated annealing.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 16 (Membandingkan hasil algoritme).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira loop per warna Welsh-Powell otomatis membuat hasilnya selalu berbeda dari rakus berurutan derajat menurun (pada urutan tertentu hasilnya identik).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pewarnaan peta</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan pewarnaan simpul pada masalah pewarnaan peta geografis, termasuk konversi daerah ke simpul, perbedaan batas garis dan titik sudut, kasus pulau/enklave, serta peta sederhana yang membutuhkan tepat 1, 2, 3, atau 4 warna.</p>

  <details>
  <summary><h3>A. Aturan konversi peta ke graf dual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajarkan cara mengubah peta wilayah menjadi graf sederhana agar dapat diwarnai dengan teori simpul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu simpul mewakili satu wilayah/provinsi terhubung</li>
    <li>Dua simpul bertetangga bila berbagi batas berupa segmen kurva</li>
    <li>Tidak menyertakan wilayah laut luar kecuali diminta soal</li>
    <li>Pengecekan wilayah tak terhubung (eksklave)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pewarnaan peta sejati menugaskan warna ke setiap wilayah sehingga dua wilayah yang berbagi segmen perbatasan memiliki warna berbeda. Dalam graf dual G*, setiap wilayah menjadi simpul dan setiap segmen batas menjadi sisi. Sumber: Diestel (2017, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: beri nomor tiap wilayah, buat daftar pasangan yang berbagi garis batas sepanjang lebih dari satu titik, gambar graf hasilnya, lalu warnai simpulnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta 5 wilayah dengan 1 ibu kota di tengah yang dikelilingi 4 wilayah melingkar membentuk graf roda W_4 (χ = 3 warna). Latihan: gambarkan graf dari peta 6 wilayah dengan 1 pusat dikelilingi 5 wilayah (membentuk W_5, χ = 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori formal dualitas planar dan rumus Euler dibahas penuh di Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1C pada konteks peta yang lebih kaya serta menyiapkan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua wilayah yang hanya bersentuhan di satu sudut sebagai bertetangga.</p>

  </details>

  <details>
  <summary><h3>B. Kasus dua, tiga, dan empat warna pada peta nyata/ilustratif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan contoh peta nyata atau skematik yang memiliki nomor kromatik tepat 2, 3, dan 4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta rantai/papan catur (2 warna)</li>
    <li>Peta cincin genap negara mengelilingi 1 pusat (3 warna)</li>
    <li>Peta cincin ganjil negara mengelilingi 1 pusat (4 warna)</li>
    <li>Analisis mengapa tidak ada peta planar standar yang butuh 5 warna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta dengan wilayah pusat yang dikelilingi tepat n wilayah berurutan (membentuk graf roda W_n) memerlukan 3 warna bila n genap dan 4 warna bila n ganjil. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa apakah sebuah peta butuh 4 warna, carilah satu wilayah pusat yang dikelilingi oleh rantai wilayah berjumlah ganjil (misal 3 atau 5 wilayah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta negara bagian AS Nevada (atau ilustrasi wilayah pusat dikelilingi 5 tetangga berurutan) membentuk W_5 sehingga membutuhkan tepat 4 warna. Sebaliknya peta 4 wilayah melingkar tanpa pusat membentuk C_4 sehingga hanya butuh 2 warna. Latihan: rancang peta sederhana 5 wilayah yang wajib memakai 4 warna (misalnya 4 wilayah membentuk K_4 ditambah 1 wilayah ke-5 di luarnya).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian bahwa batas maksimumnya 4 warna menjadi pokok Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 2D dalam konteks spasial.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap peta geografis besar selalu wajib memakai tepat 4 warna (padahal banyak peta cukup 3 warna).</p>

  </details>

  <details>
  <summary><h3>C. Wilayah enklave dan batas terputus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pemodelan khusus ketika ada wilayah yang sepenuhnya berada di dalam wilayah lain atau terpisah lautan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enklave tunggal hanya bertetangga dengan 1 negara pengeliling (derajat 1)</li>
    <li>Konsekuensi pewarnaan: enklave cukup memakai 1 warna berbeda dari pengelilingnya</li>
    <li>Eksklave (bagian terpisah) yang harus diberi warna sama</li>
    <li>Penanganan dengan penyusutan/identifikasi simpul</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah enklave yang seluruh batasnya menyentuh satu negara S menjadi simpul berderajat 1 yang selalu dapat diwarnai berbeda dari S tanpa menambah nomor kromatik total. Wilayah eksklave dimodelkan dengan menggabungkan semua bagiannya menjadi satu simpul tunggal. Sumber: Jensen &amp; Toft (1995, Bab 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan seluruh daratan milik negara yang sama ke satu simpul sebelum menarik sisi batas; untuk enklave, pastikan warnanya tidak sama dengan negara pengelilingnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lesotho dikelilingi Afrika Selatan → simpul berderajat 1 di graf Afrika, cukup diberi warna apa pun selain warna Afrika Selatan. Jika negara A punya pulau terpisah yang berbatasan dengan B, simpul A tetap satu simpul tunggal bertetangga dengan B. Latihan: modelkan sebuah peta 4 wilayah dengan 1 enklave di wilayah tengah.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Heawood untuk peta dengan kerajaan (m-pire) tidak dibahas di buku dasar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan pemodelan nyata sebelum Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberi dua simpul terpisah untuk negara ber-eksklave sehingga kedua bagiannya bisa terwarnai berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Batas luar peta dan wilayah laut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan ruang kosong/laut luar diabaikan dan kapan ikut dihitung sebagai wilayah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi umum: laut tidak diberi warna (dianggap latar belakang)</li>
    <li>Konvensi ketat: jika laut wajib 1 warna khusus (misal biru), semua negara pesisir tidak boleh biru</li>
    <li>Dampak pada jumlah warna: menambah paling banyak 1 warna</li>
    <li>Contoh perubahan graf dengan menambahkan simpul universal laut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila wilayah laut atau latar belakang diberi satu warna khusus tetap, hal itu setara dengan menambahkan satu simpul universal w yang bertetangga ke seluruh wilayah pesisir, sehingga kebutuhan warna naik paling banyak 1 (bisa jadi 5 warna jika peta pesisir sendiri butuh 4 warna). Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa instruksi soal: apakah lautan boleh memakai warna wilayah daratan (biasanya biru khusus ditambahkan di luar hitungan 4 warna peta).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta pesisir dengan struktur W_5 (butuh 4 warna daratan) jika laut dihitung sebagai wilayah ke-7 yang menyentuh semua daratan akan membentuk graf yang membutuhkan 5 warna total (4 warna daratan + 1 warna laut). Latihan: tentukan χ bila laut menyentuh 4 negara berbentuk C_4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengembangan ke pewarnaan permukaan non-planar (torus) tidak menjadi bahasan utama.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir pada soal cerita pewarnaan peta.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 'laut biru' sebagai pelanggaran Teorema Empat Warna pada peta daratan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan konversi dan verifikasi peta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan pola latihan terstruktur untuk mengonversi sketsa peta menjadi graf, mewarnai, lalu mewarnai ulang petanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap gambar graf dual bersih tanpa garis berpotongan bila memungkinkan</li>
    <li>Tahap pewarnaan simpul (misal dengan Welsh-Powell)</li>
    <li>Tahap pemindahan warna kembali ke wilayah peta</li>
    <li>Verifikasi visual akhir di sepanjang setiap garis batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses dua arah Peta → Graf → Pewarnaan Simpul → Peta Berwarna memisahkan logika konflik dari gangguan bentuk geometris wilayah. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah memindahkan label warna (M, B, H, K) kembali ke sketsa peta, telusuri setiap garis batas antarwilayah dan pastikan tak ada garis yang memisahkan dua huruf warna yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta 6 wilayah dibagi menjadi 2 kolom × 3 baris (W1..W6) menghasilkan graf kisi P_2 □ P_3 yang cukup 2 warna (W1=W4=W5=Merah, W2=W3=W6=Biru). Latihan: tambahkan satu diagonal batas antara W1 dan W4 lalu periksa apakah masih 2 warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan pemodelan dan audit visual manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan pembuka sebelum Bab 13 (Latihan mewarnai).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa batas pendek di antara dua wilayah besar sehingga terjadi warna kembar pada peta akhir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teorema empat warna pengenalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan sejarah, bunyi tepat, dan gambaran pembuktian Teorema Empat Warna (Appel–Haken 1976/1977; Robertson–Sanders–Seymour–Thomas 1997), termasuk perbandingan dengan bukti sederhana Teorema Lima Warna (Heawood 1890) serta kekeliruan umum tentang teorema ini.</p>

  <details>
  <summary><h3>A. Pernyataan tepat Teorema Empat Warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan Teorema Empat Warna beserta seluruh syarat asumsi yang wajib dipenuhi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi teorema: setiap graf planar sederhana (tanpa loop) dapat diwarnai dengan paling banyak 4 warna</li>
    <li>Syarat planaritas dan ketiadaan kalang (loop)</li>
    <li>Ekuivalensi untuk peta wilayah terhubung di bidang datar atau bola</li>
    <li>Perbedaan makna 'paling banyak 4' dan 'tepat 4'</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Empat Warna: setiap graf planar tanpa kalang (loopless planar graph) memenuhi χ(G) ≤ 4. Secara historis dikonjekturkan oleh Francis Guthrie (1852) dan dibuktikan oleh Appel–Haken (1976) serta disederhanakan oleh Robertson, Sanders, Seymour, &amp; Thomas (1997). Sumber: Robertson dkk. (1997).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menggunakan jaminan χ(G) ≤ 4, pastikan dua syarat terpenuhi: graf bersifat planar dan tidak memiliki loop (sisi ganda tidak mengganggu pewarnaan simpul).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_4 planar sehingga χ(K_4) = 4 ≤ 4; K_5 tidak planar sehingga χ(K_5) = 5 tidak melanggar teorema ini. Latihan: periksa apakah graf Petersen (χ=3, non-planar) berkaitan dengan batas 4 warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori karakterisasi planaritas Kuratowski berada di Buku 22; di sini teorema disajikan sebagai pengenalan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7 dan menjadi konteks historis penting dalam Teori Graf Dasar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua graf di dunia (termasuk yang non-planar) bisa diwarnai 4 warna.</p>

  </details>

  <details>
  <summary><h3>B. Sejarah singkat: Kempe, Heawood, hingga Appel–Haken dan RSST</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan garis waktu pencapaian dan koreksi kesalahan dalam sejarah 145 tahun Teorema Empat Warna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konjektur Guthrie (1852)</li>
    <li>Bukti Kempe (1879) yang kemudian ditemukan cacatnya oleh Heawood (1890)</li>
    <li>Teorema Lima Warna (Heawood 1890) dari rantai Kempe</li>
    <li>Bukti berbantuan komputer Appel–Haken (1976/1977) dan RSST (1997)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Heawood (1890) menemukan cacat pada bukti Kempe (1879) untuk 4 warna, tetapi berhasil menggunakan gagasan rantai Kempe untuk membuktikan Teorema Lima Warna: setiap graf planar sederhana memenuhi χ(G) ≤ 5. Bukti 4 warna akhirnya dicapai Appel &amp; Haken (1976) dan diperingkas oleh Robertson dkk. (1997) menjadi 633 konfigurasi tereduksi. Sumber: Robertson dkk. (1997).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan kronologis ini untuk memahami perbedaan bukti klasik penuh tangan (5 warna) dan bukti reduksi-discharging berbantuan komputer (4 warna).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kesalahan Kempe muncul pada kasus simpul berderajat 5 ketika dua penukaran rantai warna yang dikira saling terpisah ternyata dapat saling berpotongan dan merusak pewarnaan. Latihan: buat garis waktu ringkas 1852→1879→1890→1976→1997.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail daftar 633 konfigurasi tereduksi berada jauh di luar cakupan buku pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi wawasan ilmiah dan ketelitian pembuktian bagi pembaca.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan Teorema Empat Warna telah dibuktikan sempurna oleh Kempe pada 1879.</p>

  </details>

  <details>
  <summary><h3>C. Inti bukti Teorema Lima Warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan gagasan bukti induksi yang bersih untuk χ(G) ≤ 5 menggunakan fakta simpul berderajat ≤ 5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta dari rumus Euler: setiap graf planar sederhana memiliki simpul v dengan deg(v) ≤ 5</li>
    <li>Induksi pada jumlah simpul |V(G)|</li>
    <li>Kasus deg(v) ≤ 4 mudah diselesaikan langsung</li>
    <li>Kasus deg(v) = 5 diselesaikan dengan penukaran warna rantai Kempe</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan G planar sederhana dan v simpul dengan deg(v) ≤ 5. Hapus v; menurut hipotesis induksi G − v dapat diwarnai 5 warna. Jika tetangga v memakai paling banyak 4 warna, berikan warna ke-5 pada v. Jika memakai 5 warna berbeda, lakukan penukaran rantai Kempe pada sepasang warna tak bertetangga. Sumber: Diestel (2017, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami skema reduksi + induksi: cukup periksa kasus deg(v) = 5 dengan menggambar urutan melingkar 5 tetangga v_1, v_2, v_3, v_4, v_5 di sekitar v.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika v_1 berwarna merah dan v_3 berwarna biru, tinjau subgraf merah-biru. Jika v_1 dan v_3 berada di komponen berbeda, tukar merah↔biru pada komponen v_1 sehingga v_1 jadi biru dan warna merah bebas untuk v. Latihan: jelaskan mengapa bila v_1 dan v_3 terhubung rantai merah-biru, maka v_2 (hijau) dan v_4 (kuning) pasti terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Fakta Euler |E| ≤ 3|V|−6 dirujuk dari Buku 22 tanpa membuktikannya ulang panjang lebar.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan intelektual antara induksi dasar dan pembuktian teori graf modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua rantai warna pada bidang datar boleh saling menyeberang tanpa bertemu di satu simpul.</p>

  </details>

  <details>
  <summary><h3>D. Apa yang TIDAK dijamin oleh Teorema Empat Warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan salah kaprah umum mengenai penerapan Teorema Empat Warna dalam praktik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak berarti setiap peta membutuhkan 4 warna (bisa 1, 2, atau 3)</li>
    <li>Tidak berlaku bagi negara dengan eksklave tak terhubung</li>
    <li>Tidak berlaku untuk graf non-planar seperti K_5 atau jadwal ujian padat</li>
    <li>Tidak memberikan algoritme cepat untuk memutuskan apakah 3 warna sudah cukup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun menguji 4-pewarnaan pada graf planar selalu berjawaban 'ya' (dan konstruksi dapat dilakukan dalam waktu polinomial O(n²)), masalah memutuskan apakah graf planar dapat diwarnai dengan 3 warna (3-Colorability) tetap sulit secara komputasi (NP-complete). Sumber: Jensen &amp; Toft (1995, Bab 2); Robertson dkk. (1997).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menghadapi graf planar, bedakan pertanyaan 'apakah 4 warna cukup?' (selalu ya) dari 'apakah 3 warna cukup?' (perlu analisis khusus atau pencarian).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta kisi 100 wilayah berbentuk papan catur cukup 2 warna; sebaliknya sebuah peta 5 negara berbentuk W_3 + 1 negara luar yang saling terhubung K_4 wajib memakai 4 warna. Latihan: beri 2 contoh situasi ketika batas 4 warna tidak berlaku.</p>

  <h4>Batas Cakupan</h4>
  <p>Kompleksitas NP-complete disebut sebagai fakta literatur tanpa pembuktian reduksi 3-SAT.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kejujuran batas teorema untuk Bab 9 (penjadwalan) dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Teorema Empat Warna untuk menjamin jadwal ujian selalu cukup 4 slot waktu.</p>

  </details>

  <details>
  <summary><h3>E. Latihan konseptual batas 4 dan 5 warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih identifikasi syarat berlaku teorema pada serangkaian graf dan sketsa peta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan planaritas sederhana</li>
    <li>Identifikasi K_5 sebagai contoh penyangkal non-planar</li>
    <li>Pemahaman alasan batas 4 tidak dapat diturunkan menjadi 3</li>
    <li>Pengaitan graf roda ganjil W_5 dengan batas bawah 4</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf roda W_3 (identik dengan K_4) dan W_5 membuktikan bahwa batas 4 pada Teorema Empat Warna bersifat tajam (tight): tidak ada bilangan bulat lebih kecil dari 4 yang cukup untuk semua graf planar. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa apakah sebuah batas bersifat tajam, cukup sajikan satu contoh yang memenuhi syarat teorema dan memiliki nomor kromatik tepat sama dengan batas itu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_4 planar dan χ(K_4) = 4, sehingga batas 4 tidak bisa diturunkan menjadi 3. Latihan: jelaskan apakah menambahkan 1 simpul terisolasi ke K_4 memengaruhi ketajaman batas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teorema Grötzsch (graf planar bebas segitiga selalu 3-dapat diwarnai) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup modul teori peta Bab 7–8 sebelum beralih ke aplikasi jadwal di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira graf planar yang tidak mengandung K_4 selalu butuh kurang dari 4 warna (padahal W_5 bebas K_4 tetapi tetap χ=4).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pewarnaan dan penjadwalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan cara menerjemahkan masalah konflik waktu sederhana (jadwal mata kuliah, rapat, dan shift) menjadi graf konflik untuk diwarnai. Batas cakupannya dijaga pada pemodelan graf dan pewarnaan dasar tanpa masuk ke riset operasi/optimasi terapan kompleks.</p>

  <details>
  <summary><h3>A. Membangun graf konflik jadwal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membakukan langkah pemodelan masalah penjadwalan menjadi graf konflik sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul = kegiatan / mata kuliah / rapat</li>
    <li>Sisi = larangan tampil bersamaan (minimal 1 peserta sama atau ruang tunggal)</li>
    <li>Warna = slot waktu (sesi/hari/ruang)</li>
    <li>Keabsahan jadwal ekuivalen dengan pewarnaan simpul sejati</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam graf konflik G = (V, E), V adalah himpunan tugas, dan sisi uv ∈ E ada jika dan hanya jika tugas u dan v tidak dapat dilaksanakan pada slot waktu yang sama. Jadwal bebas bentrok dengan k slot ekuivalen dengan pewarnaan k-warna sejati pada G. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) daftar semua tugas, (2) daftar konflik per peserta/kendala, (3) tarik satu sisi unik untuk setiap pasangan tugas yang berkonflik (abaikan duplikat konflik), (4) warnai graf.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 rapat A, B, C, D dengan konflik (A,B), (A,C), (B,C), (C,D). C berderajat 3, {A,B,C} membentuk K_3 sehingga minimal butuh 3 slot waktu: Slot 1={A,D}, Slot 2={B}, Slot 3={C}. Latihan: gambarkan graf konflik untuk 5 mata kuliah dengan 3 kelompok mahasiswa.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritme penjadwalan terapan dengan batasan kapasitas ruang, dosen, dan preferensi bobot menjadi milik cabang Matematika Terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan lengkap pada Bab 15 (Soal cerita jadwal ujian).</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik sisi antara dua tugas yang justru BOLEH berjalan bersamaan (membalik arti sisi konflik).</p>

  </details>

  <details>
  <summary><h3>B. Menafsirkan nomor kromatik sebagai jumlah slot minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan χ(G) langsung dengan jumlah sesi/slot waktu minimum yang mungkin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelas warna V_i berarti daftar kegiatan yang berjalan paralel pada slot ke-i</li>
    <li>Batas bawah dari klik K_m = ada m kegiatan yang saling bentrok</li>
    <li>Peringatan bahwa jumlah slot dari Welsh-Powell belum tentu minimum mutlak</li>
    <li>Verifikasi bebas bentrok per peserta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah slot waktu minimum yang dibutuhkan untuk menyelesaikan seluruh kegiatan tanpa bentrok adalah tepat χ(G). Setiap kelas warna V_i merepresentasikan satu sesi paralel. Sumber: Welsh &amp; Powell (1967).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa hasil jadwal dengan mengecek setiap peserta satu per satu: tidak boleh ada dua kegiatan milik peserta yang sama muncul pada warna/slot yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika 3 mata kuliah {Matematika, Fisika, Kimia} diambil bersamaan oleh seorang mahasiswa, ketiganya membentuk K_3 sehingga jadwal wajib memiliki minimal 3 slot waktu. Latihan: buktikan jadwal 5 rapat dengan 1 peserta hadir di semua rapat kecuali satu pasangan tertentu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung durasi waktu tidak seragam (preemptive/non-preemptive scheduling).</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke Bab 2 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap total jumlah kegiatan adalah satu-satunya penentu slot tanpa memperhatikan kegiatan yang bisa paralel.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali konflik ganda dan menyederhanakan sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajarkan cara menghindari duplikasi sisi konflik yang tidak mengubah kebutuhan slot.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua peserta berbeda memiliki pasangan konflik (u,v) yang sama</li>
    <li>Untuk pewarnaan simpul, sisi ganda diperlakukan sebagai satu sisi sederhana</li>
    <li>Konflik diri sendiri (u dengan u) adalah mustahil dalam jadwal normal</li>
    <li>Format matriks atau tabel pasangan konflik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika banyak peserta sama-sama mengambil pasangan mata kuliah {u, v}, konflik tersebut cukup direpresentasikan oleh satu sisi tunggal uv ∈ E(G) karena syarat c(u) ≠ c(v) tidak berubah oleh multiplisitas sisi. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel segitiga atas pasangan tugas (u sebelum v): beri tanda X pada pasangan yang memiliki minimal satu peserta bersama, lalu abaikan pengulangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 40 mahasiswa mengambil Matematika dan Algoritma bersamaan tetap hanya menghasilkan 1 sisi antara Matematika dan Algoritma (bukan 40 sisi). Latihan: sederhanakan daftar konflik 6 mahasiswa menjadi graf sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Bobot jumlah mahasiswa bentrok (untuk meminimalkan penalti jika slot terpaksa kurang) menjadi cakupan optimasi terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai saat membaca soal cerita panjang di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung derajat simpul dengan menjumlahkan sisi ganda sehingga urutan Welsh-Powell menjadi keliru.</p>

  </details>

  <details>
  <summary><h3>D. Menjalankan Welsh-Powell pada jadwal kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan algoritme Welsh-Powell untuk menyusun jadwal bebas bentrok 6–8 kegiatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung derajat (banyak kegiatan lain yang bentrok dengan suatu kegiatan)</li>
    <li>Memprioritaskan kegiatan yang paling banyak bentroknya</li>
    <li>Mengelompokkan kegiatan bebas bentrok ke sesi yang sama</li>
    <li>Memeriksa apakah hasil masih bisa diperbaiki</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengurutkan tugas berdasarkan jumlah konflik terbanyak (derajat menurun) sesuai Welsh &amp; Powell (1967) secara intuitif menempatkan tugas paling 'sulit' terlebih dahulu sehingga slot berikutnya mudah diisi tugas berkonflik rendah. Sumber: Welsh &amp; Powell (1967).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah selesai mewarnai dengan Welsh-Powell, periksa secara manual apakah ada anggota kelas warna terakhir yang dapat dipindahkan ke kelas warna lebih awal untuk mengurangi 1 slot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 ujian {M, F, K, B, S} dengan derajat M(4), F(3), K(3), B(2), S(2): M mendapat slot 1 sendiri; sisa 4 membentuk C_4 yang terbagi tepat ke slot 2 dan slot 3 → 3 slot total. Latihan: jalankan Welsh-Powell pada 6 kelas praktikum dan cek optimalitasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membangun jadwal mingguan berlapis ruang/gedung yang kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung untuk Bab 15 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memindahkan satu tugas ke slot lain tanpa memeriksa apakah ia berkonflik dengan SEMUA tugas lain di slot tujuan.</p>

  </details>

  <details>
  <summary><h3>E. Kendala tambahan sederhana: slot terlarang (pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringan cara memodelkan sebuah tugas yang tidak boleh berada di satu slot tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memodelkan satu slot terlarang dengan simpul semu (dummy vertex)</li>
    <li>Menghubungkan simpul tugas ke simpul semu slot tersebut</li>
    <li>Beda antara pre-coloring dan pewarnaan graf bebas</li>
    <li>Cukup sebagai wawasan batas atas sebelum Matematika Terapan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kendala bahwa tugas u tidak boleh menempati slot waktu t dapat dimodelkan dengan menambahkan simpul semu s_t (yang sudah diberi warna tetap t) lalu menambahkan sisi us_t, serta menghubungkan semua simpul semu s_1, …, s_k membentuk klik. Sumber: Jensen &amp; Toft (1995, Bab 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai slot terlarang pada tabel warna sebelum memulai langkah algoritme rakus atau Welsh-Powell.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika jadwal punya 3 slot {1,2,3} dan rapat A tidak bisa pada slot 1, maka himpunan warna tersedia untuk A menjadi {2,3}. Latihan: sesuaikan jadwal 4 rapat saat satu rapat hanya tersedia pada slot terakhir.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori lengkap list coloring (choosability) tidak dibahas di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas batas antara pewarnaan murni dan penjadwalan terapan.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa simpul semu slot wajib diberi warna berbeda satu sama lain agar benar-benar mewakili slot berbeda.</p>

  </details>

  <details>
  <summary><h3>F. Studi kecil penjadwalan rapat 6 divisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan satu contoh lengkap penjadwalan rapat 6 divisi dari narasi, graf konflik, bukti batas bawah, hingga jadwal akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar 6 rapat dan anggota tumpang tindih</li>
    <li>Konstruksi graf konflik dan tabel derajat</li>
    <li>Penentuan batas bawah dari klik</li>
    <li>Tabel jadwal akhir bebas bentrok</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu siklus lengkap pemodelan penjadwalan menggabungkan: tabel konflik → graf sederhana → batas bawah ω(G) → pewarnaan Welsh-Powell → verifikasi ulang pada daftar anggota. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup selalu dengan tabel matriks 'Divisi × Slot' agar pembaca awam dapat langsung membaca jadwal tanpa harus memahami notasi graf.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 rapat {R1..R6} dengan konflik R1-R2, R1-R3, R2-R3 (klik K_3), R2-R4, R3-R5, R4-R6, R5-R6. Batas bawah: ω = 3. Pewarnaan Welsh-Powell memberi Slot 1={R2,R5}, Slot 2={R3,R4}, Slot 3={R1,R6}; seluruh 7 sisi menghubungkan slot berbeda → optimal 3 slot! Latihan: tambahkan konflik R1-R4 dan periksa apakah 3 slot masih cukup.</p>

  <h4>Batas Cakupan</h4>
  <p>Skala industri dan perangkat lunak penjadwalan menjadi cakupan Matematika Terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Templat kerja yang dipakai ulang di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jadwal sudah optimal tanpa mengecek apakah ada bukti batas bawah yang menyamai jumlah slot.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Polinom kromatik awal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengenalkan polinom kromatik P(G, k) (Birkhoff 1912) sebagai fungsi pencacah banyaknya pewarnaan simpul sejati berlabel dari graf G memakai paling banyak k warna. Pembahasan dibatasi pada graf dasar (kosong, lengkap, pohon, lintasan, siklus) dan relasi hapus-kontraksi sederhana.</p>

  <details>
  <summary><h3>A. Arti pencacahan P(G, k)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan P(G, k) sebagai banyaknya pemetaan pewarnaan sejati G ke dalam palet {1, …, k}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P(G, k) menghitung pewarnaan berlabel (tidak wajib semua k warna terpakai)</li>
    <li>Hubungan langsung dengan nomor kromatik: χ(G) = min {k ∈ ℕ : P(G, k) ≥ 1}</li>
    <li>Perbedaan P(G, k) untuk k kecil (bernilai 0) dan k besar (positif)</li>
    <li>Bentuk polinom berderajat |V(G)|</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat k ≥ 1, polinom kromatik P(G, k) menyatakan banyaknya fungsi c: V(G) → {1, …, k} sehingga c(u) ≠ c(v) untuk setiap sisi uv ∈ E(G). Nilai χ(G) adalah bilangan bulat positif terkecil k dengan P(G, k) lebih dari 0. Sumber: West (2001, Bab 5.3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu ingat bahwa warna dibedakan (Merah-Biru berbeda dari Biru-Merah), dan tidak semua k warna wajib muncul dalam satu pewarnaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk K_2 (satu sisi), P(K_2, 1) = 0, P(K_2, 2) = 2, P(K_2, 3) = 6, dan secara umum P(K_2, k) = k(k − 1). Latihan: hitung P(K_2, 4) dan P(K_2, 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori polinom Tutte dan akar kompleks polinom kromatik berada di luar cakupan Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari kaidah perkalian K_n pada Bab 3C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira P(G, k) mengharuskan semua k warna harus dipakai paling sedikit satu kali.</p>

  </details>

  <details>
  <summary><h3>B. Polinom kromatik graf kosong dan graf lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus tertutup P(E_n, k) dan P(K_n, k) menggunakan kaidah perkalian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf kosong n simpul: P(E_n, k) = k^n</li>
    <li>Graf lengkap n simpul: P(K_n, k) = k(k−1)…(k−n+1)</li>
    <li>Verifikasi nilai P(K_n, n) = n!</li>
    <li>Interpretasi bahwa semua graf n simpul memiliki P(G, k) di antara keduanya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk graf kosong E_n berlaku P(E_n, k) = k^n. Untuk graf lengkap K_n berlaku faktorial jatuh P(K_n, k) = k(k − 1)(k − 2)…(k − n + 1). Sumber: Bondy &amp; Murty (2008, Bab 14.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada graf kosong setiap simpul bebas memilih k warna; pada graf lengkap setiap simpul baru kehilangan 1 pilihan warna dari simpul-simpul sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P(E_3, k) = k^3 sehingga P(E_3, 2) = 8; P(K_3, k) = k(k−1)(k−2) sehingga P(K_3, 3) = 6 dan P(K_3, 2) = 0. Latihan: evaluasi P(K_4, 4) dan P(K_4, 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung ekspansi bilangan Stirling jenis kedua secara mendalam (dibahas pada rumpun kombinatorika).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus dasar bagi perhitungan hapus-kontraksi pada Bab 10D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor yang turun pada K_n dan menulis k^n.</p>

  </details>

  <details>
  <summary><h3>C. Polinom kromatik pohon dan lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa seluruh pohon berorde n (termasuk lintasan P_n) memiliki polinom kromatik identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus P(T_n, k) = k(k − 1)^{n-1} untuk setiap pohon berorde n</li>
    <li>Penurunan bertahap dari akar ke anak</li>
    <li>Contoh graf tak isomorfik (P_4 dan K_{1,3}) yang berpolinom kromatik sama</li>
    <li>Implikasi: P(G, k) tidak menentukan graf secara unik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap pohon T pada n ≥ 1 simpul, berlaku P(T, k) = k(k − 1)^{n-1}. Karena P_4 dan K_{1,3} sama-sama pohon berorde 4, keduanya memiliki P(G, k) = k(k − 1)^3 meskipun tidak isomorfik. Sumber: Diestel (2017, Bab 5.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu simpul akar (k pilihan warna), lalu telusuri pohon secara BFS/DFS: setiap simpul baru hanya memiliki tepat 1 induk yang sudah berwarna sehingga memiliki k − 1 pilihan warna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk P_4 (n=4), P(P_4, k) = k(k−1)^3. Untuk k = 3: 3 × 2^3 = 24 pewarnaan; untuk k = 2: 2 × 1^3 = 2 pewarnaan. Latihan: hitung P(K_{1,4}, 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat kromatik ekuivalen umum hanya disinggung lewat contoh P_4 dan K_{1,3}.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4D tentang sifat bipartit pohon.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua graf dengan polinom kromatik sama pasti isomorfik.</p>

  </details>

  <details>
  <summary><h3>D. Relasi hapus-kontraksi (deletion-contraction)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajarkan identitas rekursif dasar P(G, k) = P(G − e, k) − P(G · e, k) untuk menghitung polinom graf kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti penghapusan sisi G − e</li>
    <li>Arti kontraksi sisi G · e (menggabungkan kedua ujung e menjadi satu simpul, menghapus loop &amp; sisi ganda)</li>
    <li>Pembagian kasus pewarnaan G − e: c(u) ≠ c(v) versus c(u) = c(v)</li>
    <li>Aturan berhenti pada pohon, klik, atau graf kosong</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap sisi e = uv ∈ E(G) berlaku identitas hapus-kontraksi: P(G, k) = P(G − e, k) − P(G · e, k), dengan G · e adalah graf sederhana hasil menyatukan u dan v. Sumber: West (2001, Bab 5.3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu sisi e yang memutus siklus: hitung polinom graf hasil hapus sisi (lebih jarang) dikurangi polinom graf hasil kontraksi sisi (lebih sedikit simpulnya).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk siklus C_4, hapus satu sisi e memberi P_4, dan kontraksi e memberi K_3. Maka P(C_4, k) = P(P_4, k) − P(K_3, k) = k(k−1)^3 − k(k−1)(k−2). Untuk k = 2: 2(1)^3 − 0 = 2. Untuk k = 3: 24 − 6 = 18. Latihan: terapkan hapus-kontraksi pada C_3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke polinom Tutte dua variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus operasional utama Bab 10E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggabungkan sisi ganda setelah kontraksi atau lupa menghapus sisi e sehingga simpul gabungan menjadi berkalang.</p>

  </details>

  <details>
  <summary><h3>E. Polinom kromatik siklus C_n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus tertutup P(C_n, k) = (k − 1)^n + (−1)^n (k − 1) dan memverifikasinya untuk n kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan dengan induksi menggunakan hapus-kontraksi dari C_3 ke C_n</li>
    <li>Pemeriksaan k = 2: P(C_n, 2) = 2 bila n genap, 0 bila n ganjil</li>
    <li>Evaluasi eksplisit C_3, C_4, dan C_5</li>
    <li>Hubungan langsung dengan nilai χ(C_n) pada Bab 2D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap n ≥ 3, polinom kromatik siklus C_n adalah P(C_n, k) = (k − 1)^n + (−1)^n (k − 1). Rumus ini langsung menegaskan P(C_n, 2) = 2 jika n genap dan 0 jika n ganjil. Sumber: West (2001, Bab 5.3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat hasil akhir dengan substitusi k = 2 dan k = 1 (untuk n ≥ 3, P(C_n, 1) selalu 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C_4 (n=4), P(C_4, k) = (k−1)^4 + (k−1); untuk k=2 bernilai 1+1=2, untuk k=3 bernilai 16+2=18 (cocok dengan Bab 10D). Pada C_5 (n=5), P(C_5, 2) = 1 − 1 = 0 dan P(C_5, 3) = 32 − 2 = 30. Latihan: hitung P(C_6, 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan karakterisasi umum koefisien polinom kromatik (teorema Whitney).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara aljabar Bab 2D, Bab 4B, dan Bab 10D.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada suku (−1)^n sehingga menghasilkan P(C_5, 2) = 2 padahal C_5 tidak dapat diwarnai 2 warna.</p>

  </details>

  <details>
  <summary><h3>F. Sifat dasar koefisien dan pemeriksaan cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum ciri-ciri aljabar sederhana untuk mengaudit hasil perhitungan polinom kromatik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Derajat polinom sama dengan |V(G)| dan koefisien utama selalu 1 (monik)</li>
    <li>Suku konstan selalu 0 (karena P(G, 0) = 0)</li>
    <li>Tanda koefisien selalu bergantian (+, −, +, −, …)</li>
    <li>Koefisien suku k^{n-1} selalu tepat −|E(G)|</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika P(G, k) = c_n k^n + c_{n-1} k^{n-1} + … + c_1 k + c_0 untuk graf sederhana berorde n = |V(G)| dan ukuran m = |E(G)|, maka c_n = 1, c_{n-1} = −m, c_0 = 0, dan tanda koefisien bergantian. Sumber: Bondy &amp; Murty (2008, Bab 14.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah selesai menghitung P(G, k), lakukan 3 uji kilat: cek derajat = |V|, cek koefisien k^{n-1} = −|E|, dan cek substitusi k = 1 menghasilkan 0 (bila |E| ≥ 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P(C_4, k) = k^4 − 4k^3 + 6k^2 − 3k. Uji: derajat = 4 = |V(C_4)|, koefisien k^3 = −4 = −|E(C_4)|, c_0 = 0, tanda (+, −, +, −), dan P(C_4, 1) = 1−4+6−3 = 0. Latihan: audit P(K_3, k) = k^3 − 3k^2 + 2k.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dipakai sebagai alat uji konsistensi, bukan teori aljabar lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pengantar polinom kromatik sebelum masuk ke batas bawah pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil ekspansi negatif atau berkoefisien utama bukan 1 tanpa memeriksa ulang langkah kontraksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Batas bawah nomor kromatik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan sekumpulan argumen batas bawah yang sahih agar mampu membuktikan χ(G) ≥ k tanpa bergantung pada coba-coba. Termasuk di dalamnya batas klik ω(G), batas himpunan bebas |V|/α(G), penghalang siklus ganjil, graf bebas segitiga ber-χ besar (Mycielski), dan pengenalan graf kritis.</p>

  <details>
  <summary><h3>A. Batas klik χ(G) ≥ ω(G)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan ulang dan menguji ketajaman batas bawah berbasis klik terbesar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian klik K_3, K_4, K_5 secara sistematis</li>
    <li>Teknik pemangkasan simpul berderajat kurang dari m−1 saat mencari K_m</li>
    <li>Kelebihan: cepat dan mudah diverifikasi secara visual</li>
    <li>Keterbatasan: bisa jauh lebih kecil dari χ(G)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap klik K_m memerlukan m warna berbeda sehingga χ(G) ≥ ω(G). Untuk mencari klik berukuran m, setiap simpul anggotanya wajib berderajat sekurang-kurangnya m − 1. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus sementara semua simpul berderajat di bawah 2 ketika mencari K_3, atau di bawah 3 ketika mencari K_4, lalu periksa ketetanggaan penuh di antara simpul tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf 7 simpul di mana hanya 4 simpul berderajat ≥ 3, pencarian K_4 cukup memeriksa keempat simpul itu saja. Jika keempatnya saling terhubung, langsung terbukti χ(G) ≥ 4. Latihan: cari ω graf roda W_6 (hasil: 3, karena W_6 punya segitiga tetapi tidak punya K_4).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritme pencarian klik maksimum (NP-hard) tidak dibahas secara komputasional.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai utama pada Bab 14 (Latihan nomor kromatik) dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tiga simpul yang membentuk lintasan (A-B-C) tanpa sisi A-C sudah menjadi klik K_3.</p>

  </details>

  <details>
  <summary><h3>B. Batas ukuran himpunan bebas χ(G) ≥ ⌈|V(G)| / α(G)⌉</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menerapkan batas bawah dari ukuran kelas warna terbesar yang mungkin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi bilangan independensi α(G)</li>
    <li>Setiap kelas warna memuat paling banyak α(G) simpul</li>
    <li>Ketaksamaan |V(G)| = ∑|V_i| ≤ χ(G) · α(G)</li>
    <li>Pembulatan ke atas (fungsi atap) karena χ(G) bilangan bulat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap kelas warna dalam pewarnaan sejati merupakan himpunan bebas, ukuran tiap kelas warna paling banyak α(G). Akibatnya |V(G)| ≤ χ(G)·α(G), sehingga χ(G) ≥ ⌈|V(G)| / α(G)⌉. Sumber: Diestel (2017, Bab 5.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung |V(G)|, tentukan ukuran himpunan bebas terbesar α(G) (kelompok simpul terbesar tanpa sisi di antaranya), bagi lalu bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada siklus C_5 (|V| = 5), tidak ada 3 simpul tak bertetangga sehingga α(C_5) = 2. Oleh karena itu χ(C_5) ≥ ⌈5/2⌉ = ⌈2,5⌉ = 3. Pada C_7, α(C_7) = 3 sehingga χ(C_7) ≥ ⌈7/3⌉ = 3. Latihan: hitung batas atap untuk graf Petersen (|V|=10, α=4).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dipakai pada graf kecil di mana α(G) dapat dibuktikan dengan singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat efektif ketika ω(G) = 2 (tidak ada segitiga) namun χ(G) ≥ 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membulatkan ke atas (menulis χ ≥ 2,5 dan membulatkannya ke bawah menjadi 2).</p>

  </details>

  <details>
  <summary><h3>C. Batas bawah dari siklus ganjil dan graf roda ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan subgraf C_{2r+1} dan W_{2r+1} sebagai sertifikat cepat χ ≥ 3 atau χ ≥ 4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>C_{2r+1} ⇒ χ(G) ≥ 3 (bahkan bila bebas segitiga ω = 2)</li>
    <li>W_{2r+1} = K_1 + C_{2r+1} ⇒ χ(G) ≥ 4 (bahkan bila ω = 3, bebas K_4)</li>
    <li>Penerapan pada graf Petersen (memuat C_5 sehingga χ ≥ 3)</li>
    <li>Pengecekan satu simpul terhubung ke seluruh siklus ganjil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila G memuat siklus ganjil C_{2r+1} sebagai subgraf, maka χ(G) ≥ 3. Apabila ada satu simpul tambahan v yang bertetangga dengan seluruh simpul siklus ganjil itu (membentuk W_{2r+1}), maka χ(G) ≥ 4. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika tidak menemukan K_4 tetapi curiga χ ≥ 4, carilah satu simpul pusat berderajat ≥ 5 lalu periksa apakah tetangganya membentuk siklus ganjil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf roda W_5 memiliki ω = 3 (tidak memuat K_4), namun pusatnya terhubung ke siklus ganjil C_5 sehingga χ(W_5) = 4. Latihan: buktikan bahwa graf Petersen memiliki χ ≥ 3 menggunakan satu siklus C_5 luar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi subgraf kritis berderajat tinggi umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 2D dan Bab 4B ke Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan χ(G) ≤ 3 hanya karena tidak menemukan subgraf K_4.</p>

  </details>

  <details>
  <summary><h3>D. Graf bebas segitiga dengan χ besar: konstruksi Mycielski</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konstruksi Mycielski (1955) yang membuktikan jarak χ(G) − ω(G) dapat dibuat sebesar apa pun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf Grötzsch (11 simpul, 20 sisi): bebas segitiga (ω = 2) tetapi χ = 4</li>
    <li>Gagasan konstruksi Mycielskian M(G) dari C_5 ke graf Grötzsch</li>
    <li>Mengapa konstruksi tidak pernah menciptakan segitiga baru</li>
    <li>Bukti χ(M(G)) = χ(G) + 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi Mycielski (1955) menghasilkan dari setiap graf bebas segitiga G ber-χ = k sebuah graf bebas segitiga baru M(G) dengan |V(M(G))| = 2|V(G)| + 1 dan χ(M(G)) = k + 1. Dimulai dari C_5 (ω=2, χ=3), diperoleh graf Grötzsch M(C_5) (11 simpul, 20 sisi, ω=2, χ=4). Sumber: Mycielski (1955).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti langkah konstruksi: gandakan setiap simpul v_i menjadi bayangan u_i yang terhubung ke tetangga v_i, lalu tambah satu simpul puncak w yang terhubung ke semua bayangan u_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_2 (2 simpul, ω=2, χ=2) → M(K_2) = C_5 (2×2+1=5 simpul, ω=2, χ=3) → M(C_5) = graf Grötzsch (2×5+1=11 simpul, ω=2, χ=4). Latihan: hitung jumlah simpul M(M(C_5)) yang memiliki ω=2 dan χ=5 (jawaban: 23 simpul).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya disajikan sebagai bukti eksistensi dan contoh tandingan klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Mematahkan miskonsepsi terbesar pada Bab 3B dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira graf bebas segitiga (ω = 2) selalu bisa diwarnai paling banyak 3 warna.</p>

  </details>

  <details>
  <summary><h3>E. Pengenalan graf k-kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan graf minimal yang memiliki nomor kromatik k sebagai struktur penghalang inti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi graf k-kritis: χ(G) = k tetapi χ(G − v) = k − 1 (atau χ(H) ≤ k − 1 untuk setiap subgraf sejati H)</li>
    <li>Sifat derajat minimum: setiap graf k-kritis memenuhi δ(G) ≥ k − 1</li>
    <li>Contoh graf k-kritis: K_n (n-kritis), C_{2r+1} (3-kritis)</li>
    <li>Mengapa graf dengan daun (derajat 1) tak pernah 3-kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf G disebut k-kritis bila χ(G) = k dan untuk setiap subgraf sejati H ⊂ G berlaku χ(H) ≤ k − 1. Setiap graf k-kritis pasti memiliki derajat minimum δ(G) ≥ k − 1. Sumber: Diestel (2017, Bab 5.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa apakah sebuah graf G ber-χ = 3 bersifat 3-kritis, pastikan setiap simpul memiliki derajat ≥ 2 dan menghapus sembarang simpul/sisi menurunkannya menjadi bipartit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C_5 bersifat 3-kritis karena δ(C_5) = 2 dan menghapus satu sisi menghasilkan P_5 (χ=2). Sebaliknya C_5 ditambah satu daun bukan 3-kritis karena daun berderajat 1 dapat dibuang tanpa mengubah χ. Latihan: periksa apakah K_4 bersifat 4-kritis.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori lanjut struktur graf k-kritis (seperti teorema Gallai) tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi landasan mengapa simpul berderajat kecil dapat dipangkas saat menganalisis χ.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap graf yang tidak memuat simpul berderajat 1 otomatis kritis.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan hierarki batas atas dan bawah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh batas bawah dan batas atas dalam satu rantai ketaksamaan terpadu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai: max(ω(G), ⌈|V|/α(G)⌉) ≤ χ(G) ≤ max_i min(d_i+1, i) ≤ Δ(G) + 1</li>
    <li>Kondisi ketika batas bawah langsung bertemu batas atas (masalah selesai!)</li>
    <li>Langkah eskalasi bila masih ada celah antara batas bawah dan atas</li>
    <li>Tabel ringkas untuk berbagai keluarga graf</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap graf sederhana G memenuhi rantai batas: max(ω(G), ⌈|V(G)| / α(G)⌉) ≤ χ(G) ≤ max_{1≤i≤n} min(d_i + 1, i) ≤ Δ(G) + 1. Bila batas bawah sama dengan jumlah warna suatu pewarnaan sah, maka nilai χ(G) langsung terbukti pasti. Sumber: Diestel (2017, Bab 5.2); Welsh &amp; Powell (1967).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu apit χ(G) dengan format 'LB ≤ χ(G) ≤ UB'; hanya tulis 'χ(G) = k' ketika LB = UB = k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada W_4, ω = 3 dan pewarnaan Welsh-Powell memberi 3 warna → 3 ≤ χ(W_4) ≤ 3, tuntas χ(W_4) = 3. Pada C_5, ⌈5/2⌉ = 3 dan pewarnaan rakus memberi 3 → χ(C_5) = 3. Latihan: apit χ(graf Petersen) dari batas bawah dan pewarnaan 3 warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas spektral Hoffman (menggunakan nilai eigen matriks ketetanggaan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman resmi seluruh latihan pada Bab 14 dan evaluasi Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup kesimpulan terlalu cepat saat masih terdapat celah seperti 3 ≤ χ(G) ≤ 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum pewarnaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan lima jebakan paling sering muncul saat mahasiswa dan penulis soal mengerjakan pewarnaan graf, lengkap dengan contoh penyangkal konkret dan langkah pencegahannya.</p>

  <details>
  <summary><h3>A. Menyamakan output k warna dengan χ(G) = k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus kesalahan paling fatal: menganggap satu pewarnaan k-warna yang sah sebagai bukti nomor kromatik tepat k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola kalimat keliru dalam jawaban</li>
    <li>Contoh penyangkal sederhana pada P_4 dan C_4</li>
    <li>Perbaikan bahasa bukti: ubah '=' menjadi '≤'</li>
    <li>Kewajiban mencantumkan batas bawah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ditemukannya pewarnaan sejati k-warna hanya membuktikan χ(G) ≤ k. Untuk mengklaim χ(G) = k, wajib dibuktikan pula bahwa tidak ada pewarnaan (k − 1)-warna yang sah. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit akhir pada naskah: cari setiap tanda '= ' setelah χ(G) dan pastikan di dekatnya ada argumen batas bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mewarnai pohon 5 simpul dengan 3 warna sah membuktikan χ ≤ 3, bukan χ = 3 (kenyataannya χ = 2). Latihan: koreksi pernyataan 'Karena Welsh-Powell memakai 4 warna, maka nomor kromatik graf ini 4'.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan logika bukti, bukan pada algoritme baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menegakkan peringatan utama di Batas Cakupan Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis alasan 'sudah mencoba berbagai cara dan gagal memakai 2 warna' sebagai pengganti bukti matematis.</p>

  </details>

  <details>
  <summary><h3>B. Lupa memeriksa konflik pada seluruh sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan teknis saat terdapat satu sisi yang terlewat sehingga pewarnaan tidak sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab umum: sisi silang/diagonal pada gambar graf</li>
    <li>Contoh kesalahan tersembunyi pada K_4 atau graf roda</li>
    <li>Penggunaan daftar centang |E(G)| sisi</li>
    <li>Perbaikan cepat dengan tabel pasangan ujung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu saja sisi e = uv dengan c(u) = c(v) menggugurkan keabsahan seluruh pewarnaan. Verifikasi wajib mencakup semua |E(G)| sisi. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dulu jumlah sisi |E(G)| dari jabat tangan (½ ∑ deg(v)), lalu coret setiap sisi yang sudah dicek warnanya hingga hitungan mencapai |E(G)|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada gambar C_5 + satu diagonal, seorang penilai mengecek kelima sisi keliling luar dan lupa mengecek diagonal tengah yang ternyata menghubungkan dua simpul berwarna 1. Latihan: audit tabel 8 sisi dengan daftar centang lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada disiplin audit manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat lulus seluruh latihan Bab 13–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa sisi yang tergambar di pinggir luar graf dan mengabaikan sisi diagonal.</p>

  </details>

  <details>
  <summary><h3>C. Mengira graf bebas segitiga selalu 2 atau 3 warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan kekeliruan bahwa ω(G) = 2 membatasi nomor kromatik paling banyak 2 atau 3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>C_5 bebas segitiga namun χ(C_5) = 3 (bukan 2)</li>
    <li>Graf Grötzsch bebas segitiga namun χ = 4 (bukan 3)</li>
    <li>Peran siklus ganjil dan konstruksi Mycielski</li>
    <li>Cara menjawab aman saat ω(G) = 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak adanya segitiga hanya berarti ω(G) ≤ 2 dan menjamin χ(G) ≥ 2 (bila ada sisi). Seperti ditunjukkan oleh C_5 (χ=3) dan graf Grötzsch (χ=4), bilangan klik tidak memberi batas atas untuk χ(G). Sumber: Mycielski (1955).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat tak melihat segitiga, lanjutkan periksa siklus ganjil lebih panjang (C_5, C_7) atau konstruksi terhubung tak bipartit lain sebelum menebak χ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf Petersen tidak memiliki C_3 maupun C_4 (girth = 5), namun tetap bukan bipartit dan memiliki χ = 3. Latihan: jelaskan mengapa fakta ω(G) = 2 tidak cukup untuk menyimpulkan χ(G) = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke graf ber-girth tinggi umum (teorema Erdős 1959 hanya disebut ringan bila relevan).</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk langsung ke Bab 4B dan Bab 11D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan 'bebas segitiga' dengan 'bipartit'.</p>

  </details>

  <details>
  <summary><h3>D. Salah memodelkan soal peta atau jadwal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan di tahap awal penerjemahan cerita menjadi graf sebelum pewarnaan dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menarik sisi untuk pertemuan di satu sudut peta</li>
    <li>Membalik arti konflik menjadi 'boleh bersamaan' pada jadwal</li>
    <li>Membuat dua simpul terpisah untuk negara eksklave</li>
    <li>Menghitung sisi ganda dari banyak peserta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan pemodelan menyebabkan pewarnaan graf benar secara teknis tetapi menjawab masalah yang salah. Verifikasi selalu dilakukan dengan mengembalikan solusi ke teks asli soal. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kembali dua contoh acak dari cerita asli: pastikan pasangan yang dilarang selalu bertetangga (warna beda) dan pasangan yang diizinkan di satu titik sudut tidak dipaksa bertetangga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada peta kisi 2×2, diagonal A–D ditarik sisi sehingga menghasilkan jawaban salah 3 warna padahal jawaban benar 2 warna. Latihan: periksa apakah dua mata kuliah tanpa mahasiswa bersama perlu sisi konflik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak masuk ke masalah pemodelan riset operasi lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat kembali Bab 1C, Bab 7A, dan Bab 9A.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan algoritme tanpa terlebih dahulu memeriksa kebenaran himpunan sisi E(G).</p>

  </details>

  <details>
  <summary><h3>E. Salah menerapkan batas Teorema Brooks dan Empat Warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah penyalahgunaan syarat teorema ketika hipotesisnya belum terpenuhi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menerapkan χ ≤ Δ pada K_n atau siklus ganjil (pengecualian Brooks)</li>
    <li>Menerapkan χ ≤ 4 pada graf non-planar K_5 atau graf konflik jadwal</li>
    <li>Menerapkan batas graf sederhana pada graf berkalang (loop)</li>
    <li>Daftar periksa hipotesis sebelum mengutip teorema</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap teorema memiliki domain berlaku ketat: Brooks mensyaratkan graf terhubung bukan K_n dan bukan siklus ganjil; Teorema Empat Warna mensyaratkan graf planar tanpa loop. Sumber: Brooks (1941); Robertson dkk. (1997).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu baris verifikasi hipotesis sebelum mengutip nama teorema (misal: 'Karena G planar dan bebas loop, maka menurut Teorema Empat Warna χ(G) ≤ 4').</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah graf jadwal 5 ujian yang semuanya saling bentrok adalah K_5 (non-planar, Δ=4). Mengutip Teorema Empat Warna (χ≤4) atau Brooks (χ≤4) sama-sama keliru karena χ(K_5) = 5. Latihan: cek syarat teorema pada K_4, C_7, dan Q_3.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengaudit teorema yang dipakai dalam Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup modul teori &amp; jebakan sebelum masuk ke blok latihan Bab 13–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip nama teorema besar tanpa memeriksa apakah graf pada soal memenuhi syarat-syaratnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan mewarnai</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi bank latihan terstruktur untuk melatih keterampilan pewarnaan simpul secara manual mulai dari graf kecil 5 simpul hingga graf sedang 10 simpul, memakai metode bebas, rakus berurutan, dan Welsh-Powell lengkap dengan langkah verifikasi.</p>

  <details>
  <summary><h3>A. Latihan pewarnaan manual graf kecil (5–6 simpul)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketepatan dasar memberi label warna dan memeriksa konflik pada graf berorde kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf lintasan, siklus C_5 dan C_6, serta K_4 − e</li>
    <li>Instruksi pelabelan angka {1, 2, 3, …}</li>
    <li>Pengecekan tabel sisi pasca-pewarnaan</li>
    <li>Target: 0 konflik dan tidak ada simpul terlewat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian pada graf 5–6 simpul memastikan pembaca terbiasa memeriksa seluruh |E(G)| sisi sebelum naik ke graf yang lebih rapat. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar ulang graf dengan label simpul jelas, warnai simpul satu per satu, lalu tulis tabel verifikasi semua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf amplop (5 simpul: C_4 {a,b,c,d} dengan atap e bertetangga ke a dan b; total 6 sisi). Pewarnaan c(a)=1, c(b)=2, c(c)=1, c(d)=2, c(e)=3 → 3 warna sah, dan segitiga {a,b,e} membuktikan χ=3. Latihan: warnai graf prisma segitiga (6 simpul, 9 sisi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut pembuktian polinom kromatik.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1E dan Bab 5F secara langsung.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pencatatan simpul derajat kecil sehingga tersisa satu simpul tanpa warna.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pewarnaan graf sedang (7–8 simpul)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meningkatkan ketahanan audit pembaca pada graf berderajat sedang dan memiliki banyak sisi silang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf roda W_6 (7 simpul, 12 sisi) dan W_7 (8 simpul, 14 sisi)</li>
    <li>Graf kubus Q_3 (8 simpul, 12 sisi)</li>
    <li>Verifikasi dengan jabat tangan ½∑deg(v) = |E|</li>
    <li>Pengelompokan kelas warna akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf 7–8 simpul, menuliskan hasil dalam bentuk partisi kelas warna V_1, V_2, … memudahkan pemeriksaan apakah ada sisi di dalam satu kelas. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan warna berurutan 1, 2, 3, …; setelah selesai, periksa tiap pasang simpul di dalam V_1, lalu di dalam V_2, dan seterusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kubus Q_3 (simpul 3-bit 000..111), V_1 = {000, 011, 101, 110} (paritas genap) dan V_2 = {001, 010, 100, 111} (paritas ganjil) memberi 2 warna sah (χ = 2). Latihan: warnai W_7 memakai 4 warna dan audit ke-14 sisinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada graf sederhana tanpa bobot.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kelincahan sebelum masuk ke Bab 15 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa dua simpul berjauhan secara visual di kertas yang ternyata terhubung sisi melengkung.</p>

  </details>

  <details>
  <summary><h3>C. Latihan pelacakan algoritme rakus berurutan tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kedisiplinan mengikuti urutan π yang sudah dikunci tanpa melompat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua urutan berbeda pada graf yang sama</li>
    <li>Pengisian tabel 5 kolom dari Bab 5F</li>
    <li>Perbandingan jumlah warna antarurutan</li>
    <li>Audit apakah ada warna yang terlewat di tengah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelacakan algoritme rakus yang ketat mengharuskan pemilihan bilangan bulat terkecil yang belum digunakan tetangga terdahulu. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Coret secara fisik warna yang dipakai tetangga terdahulu pada tiap baris tabel agar tidak terjadi salah pilih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf amplop (5 simpul: segitiga a-b-e + persegi a-b-c-d) dengan urutan (c, e, d, a, b): c=1, e=1, d=2, a=3 (tetangga {e=1, d=2} terlarang), dan b=2 (tetangga {a=3, c=1, e=1} terlarang). Total 3 warna. Latihan: uji ulang dengan urutan (a, b, e, c, d).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan waktu eksekusi program.</p>

  <h4>Keterkaitan</h4>
  <p>Praktik langsung materi Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Secara tak sadar memilih urutan derajat menurun padahal soal meminta urutan indeks tetap.</p>

  </details>

  <details>
  <summary><h3>D. Latihan pelacakan algoritme Welsh-Powell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih eksekusi penuh Welsh-Powell termasuk pembuatan tabel derajat dan pemecahan seri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan daftar simpul dan derajatnya</li>
    <li>Pengurutan derajat menurun dengan aturan seri eksplisit</li>
    <li>Pengisian kelas warna satu per satu hingga habis</li>
    <li>Pengecekan jumlah total simpul tiap kelas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Welsh-Powell menghasilkan partisi V_1, …, V_k secara berurutan dengan memindai simpul dari derajat terbesar ke terkecil. Sumber: Welsh &amp; Powell (1967).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap simpul yang sudah masuk warna aktif dengan lingkaran/label agar tidak diperiksa dua kali pada warna berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf oktahedron (6 simpul: 3 pasang tak bertetangga {a,d}, {b,e}, {c,f}, semua berderajat 4). Urutan alfabetis (a,b,c,d,e,f): Warna 1={a,d}, Warna 2={b,e}, Warna 3={c,f}. Total 3 warna (optimal karena memuat segitiga). Latihan: jalankan Welsh-Powell pada graf prisma segi-5 (10 simpul, reguler derajat 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modifikasi DSATUR penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Praktik langsung materi Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung derajat satu simpul akibat sisi ganda tak disengaja atau salah baca daftar tetangga.</p>

  </details>

  <details>
  <summary><h3>E. Latihan perbaikan pewarnaan boros menjadi hemat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih intuisi mereduksi jumlah warna dari sebuah pewarnaan sah yang berlebihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diberikan pewarnaan sah 4 warna pada graf 2- atau 3-kromatik</li>
    <li>Upaya memindahkan simpul dari kelas warna terakhir ke warna lebih kecil</li>
    <li>Teknik penukaran dua warna pada komponen terpisah (mirip Kempe)</li>
    <li>Audit ulang sesudah pengurangan warna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Strategi dasar mengurangi warna adalah mengosongkan kelas warna tertinggi V_k dengan menempatkan ulang setiap anggotanya ke {1, …, k−1}, baik langsung maupun lewat penukaran warna komponen. Sumber: Diestel (2017, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tiap simpul di kelas warna terakhir: jika ada warna i di {1, …, k−1} yang tidak muncul di tetangganya, langsung pindahkan simpul itu ke warna i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C_4 (1-2-3-4-1) dengan c(1)=1, c(2)=2, c(3)=3, c(4)=2, kelas warna 3={3}. Tetangga simpul 3 adalah {2,4} yang keduanya berwarna 2, sehingga warna 1 bebas; pindahkan simpul 3 ke warna 1 → tinggal 2 warna! Latihan: pangkas pewarnaan 4-warna pada W_4 menjadi 3 warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan algoritme optimalisasi penuh; ditujukan membangun kepekaan struktur.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 14 (Latihan nomor kromatik) dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memindahkan simpul ke kelas warna lebih kecil tanpa memeriksa ulang konflik terhadap seluruh tetangganya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan nomor kromatik</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembuktian penuh nomor kromatik χ(G) = k dengan pola dua arah (batas atas + batas bawah) pada keluarga graf bervariasi, termasuk graf bipartit tersembunyi, graf dengan klik tersembunyi, graf roda, dan graf Petersen.</p>

  <details>
  <summary><h3>A. Pembuktian χ = 2 pada graf bipartit tersembunyi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengenalan graf yang tampak rumit namun ternyata cukup 2 warna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gambar graf yang memiliki banyak perpotongan sisi</li>
    <li>Penerapan uji BFS 2-pewarnaan</li>
    <li>Penulisan bukti batas atas (tabel dua warna) dan batas bawah (ada minimal 1 sisi)</li>
    <li>Contoh K_{3,3} dan Q_3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan χ(G) = 2, cukup tunjukkan satu pewarnaan 2-warna sah dan tunjukkan minimal satu sisi e ∈ E(G) (sehingga 1 warna mustahil). Sumber: West (2001, Bab 1.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan tertipu tata letak melingkar atau silang; langsung mulai dari satu simpul berwarna 0 dan sebarkan warna 1 ke semua tetangganya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_{3,3} yang digambar sebagai segi-6 dengan semua diagonal utama (6 simpul, 9 sisi) ternyata tidak punya siklus ganjil; partisi {1,3,5} dan {2,4,6} memberi χ = 2. Latihan: buktikan graf tangga L_4 (8 simpul, 10 sisi) memiliki χ = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung jumlah pewarnaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2C dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerah dan menjawab 3 warna hanya karena gambar memiliki banyak sisi berpotongan.</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian χ = 3 lewat siklus ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembuktian χ(G) = 3 baik saat ada segitiga maupun saat bebas segitiga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus dengan segitiga (ω = 3)</li>
    <li>Kasus tanpa segitiga tetapi memuat C_5 atau C_7</li>
    <li>Konstruksi eksplisit pewarnaan 3 warna</li>
    <li>Pola bukti formal yang ringkas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah graf dengan pewarnaan 3 warna sah memenuhi χ(G) = 3 bila mengandung minimal satu siklus ganjil (C_3, C_5, C_7, …). Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan secara eksplisit daftar simpul pembentuk siklus ganjilnya (misal: v_1 − v_2 − v_3 − v_4 − v_5 − v_1) lalu sajikan pewarnaan 3 warna yang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf Petersen (10 simpul, 15 sisi, reguler derajat 3) bebas segitiga tetapi memuat siklus luar C_5 (1-2-3-4-5-1) sehingga χ ≥ 3; pewarnaan 3 warna sah (misal luar 1,2,1,2,3 dan bintang dalam sesuai aturan non-konflik) membuktikan χ = 3. Latihan: buktikan χ = 3 untuk prisma segi-3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan keunikan pewarnaan Petersen.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2C dan Bab 11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menunjukkan pewarnaan 3 warna setelah berhasil menemukan C_5 (baru membuktikan batas bawah χ ≥ 3).</p>

  </details>

  <details>
  <summary><h3>C. Pembuktian χ = 4 lewat K_4 atau W_{2r+1}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembuktian batas bawah 4 warna pada graf rapat maupun graf bebas K_4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi 4 simpul yang membentuk K_4 (6 sisi)</li>
    <li>Mengidentifikasi 1 pusat + siklus ganjil luar (W_5, W_7)</li>
    <li>Konstruksi 4 warna sah</li>
    <li>Pencegahan klaim palsu χ = 4 pada W_4 (χ=3)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf yang memuat K_4 atau roda ganjil W_{2r+1} wajib memenuhi χ(G) ≥ 4. Bila pewarnaan 4 warna sah tersedia, maka χ(G) = 4. Sumber: Diestel (2017, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan adanya K_4, tuliskan keempat simpul dan keenam sisinya secara eksplisit. Untuk W_5, tuliskan pusat dan kelima simpul siklus luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf roda W_5 (6 simpul, 10 sisi): pusat p harus berbeda dari siklus luar C_5; karena χ(C_5) = 3, p butuh warna ke-4 sehingga χ(W_5) ≥ 4. Pewarnaan c(p)=4, siklus luar (1,2,1,2,3) memberi χ(W_5) = 4. Latihan: tentukan χ graf yang dibentuk dari dua K_4 yang berbagi 1 segitiga.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus khusus Grötzsch (χ=4 bebas segitiga) sudah dibahas di Bab 11D.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 3B dan Bab 11C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap graf roda W_n membutuhkan 4 warna (padahal W_4 dan W_6 hanya 3 warna).</p>

  </details>

  <details>
  <summary><h3>D. Latihan campuran dengan batas atas lebih ketat dari Δ+1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penggunaan batas |V|/α(G) dan pengapitan LB ≤ χ ≤ UB pada graf tak beraturan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menemukan χ tanpa selalu memeriksa klik</li>
    <li>Kasus ⌈|V|/α(G)⌉ memberi batas bawah lebih tinggi dari ω(G)</li>
    <li>Memanfaatkan Teorema Brooks untuk mencoret nilai Δ+1</li>
    <li>Penulisan alasan lengkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf berderajat maksimum Δ = 3 atau 4 yang bukan K_n dan bukan siklus ganjil, Teorema Brooks langsung menjamin χ(G) ≤ Δ(G). Sumber: Brooks (1941).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ω, Δ, periksa apakah G adalah K_n atau siklus ganjil, lalu gabungkan batas bawah dan pewarnaan terbaik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf prisma segi-5 (10 simpul, reguler derajat 3) memuat C_5 sehingga χ ≥ 3; karena bukan K_4, menurut Brooks χ ≤ 3. Tanpa harus menebak lama, langsung terbukti χ = 3! (Pewarnaan eksplisit tetap disertakan sebagai verifikasi). Latihan: gunakan metode serupa untuk graf oktahedron (6 simpul, reguler derajat 4, ω=3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung graf berorde lebih dari 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3E, Bab 11F, dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan Brooks pada K_5 atau C_5.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa bukti dua arah χ(G) = k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan rubrik penilaian diri untuk setiap soal penentuan nomor kromatik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria 1: semua simpul diberi warna dari {1, …, k}</li>
    <li>Kriteria 2: seluruh |E(G)| sisi terverifikasi beda warna</li>
    <li>Kriteria 3: ada bukti sahih χ(G) ≥ k (klik / siklus ganjil / atap |V|/α / argumen kontradiksi)</li>
    <li>Kriteria 4: kesimpulan akhir eksplisit χ(G) = k</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bukti χ(G) = k dinyatakan lengkap hanya apabila memenuhi keempat kriteria rubrik tanpa celah logika. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menutup jawaban, beri tanda centang untuk tiap kriteria 1–4; jika salah satu kosong, lengkapi dulu sebelum menyimpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban yang hanya berisi gambar graf berwarna 3 warna tanpa penjelasan batas bawah hanya memenuhi Kriteria 1–2 (skor parsial), bukan bukti penuh χ(G) = 3. Latihan: nilai ulang satu jawaban latihan dari Bab 13 memakai rubrik 4 kriteria ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada standar kelengkapan bukti tertulis.</p>

  <h4>Keterkaitan</h4>
  <p>Siap dipakai sebagai standar evaluasi mandiri di seluruh Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap gambar rapi otomatis menggantikan penjelasan batas bawah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita jadwal ujian</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pengerjaan soal cerita jadwal ujian akhir semester secara penuh, mulai dari membaca tabel mata kuliah per mahasiswa, membangun graf konflik bebas duplikat, mewarnai dengan Welsh-Powell, membuktikan batas bawah, hingga menyajikan jadwal akhir yang mudah dibaca.</p>

  <details>
  <summary><h3>A. Membaca tabel peserta ujian dan daftar konflik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajarkan ekstraksi pasangan mata kuliah berkonflik dari daftar pilihan mahasiswa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format tabel 'Mahasiswa → Daftar Mata Kuliah'</li>
    <li>Satu mahasiswa dengan m mata kuliah memicu C(m, 2) pasangan konflik</li>
    <li>Menggabungkan semua pasangan menjadi himpunan unik E(G)</li>
    <li>Mencatat mata kuliah tanpa konflik sebagai simpul terisolasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika seorang mahasiswa mengambil himpunan mata kuliah S_j dengan |S_j| = m, seluruh pasangan berbeda dalam S_j membentuk subgraf lengkap K_m di graf konflik G. Himpunan sisi total adalah E(G) = ⋃_j {[u,v] : u,v ∈ S_j, u ≠ v}. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat matriks atau tabel pasangan berurut (u, v); tandai setiap pasangan yang muncul pada minimal satu mahasiswa, lalu hitung banyak tanda unik untuk memperoleh |E(G)|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mahasiswa 1 mengambil {A, B, C} (menghasilkan sisi AB, AC, BC); Mahasiswa 2 mengambil {B, C, D} (menghasilkan sisi BC duplikat, BD, CD). Graf akhir punya 4 simpul dan 5 sisi unik {AB, AC, BC, BD, CD}. Latihan: ubah 3 mahasiswa dengan 4 mata kuliah menjadi graf sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan kendala ruang ujian atau pengawas bergantian.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 9A ke soal cerita multi-mahasiswa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung konflik duplikat sebagai dua sisi sehingga merusak urutan derajat Welsh-Powell.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan jadwal ujian 6 mata kuliah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan satu soal cerita utuh 6 mata kuliah dengan penyelesaian langkah demi langkah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>6 mata kuliah {MK1..MK6} dari 4 kelompok mahasiswa</li>
    <li>Tabel derajat dan pengurutan Welsh-Powell</li>
    <li>Penetapan sesi ujian dan verifikasi ulang tiap kelompok</li>
    <li>Pembuktian jumlah sesi minimum (batas bawah klik)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyelesaian utuh selalu mengikuti alur: data kelompok → graf konflik → batas bawah ω(G) → pewarnaan Welsh-Powell → audit per kelompok mahasiswa. Sumber: Welsh &amp; Powell (1967).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menetapkan sesi, baca kembali daftar tiap kelompok mahasiswa dan pastikan tidak ada dua mata kuliah dalam kelompok tersebut jatuh pada sesi yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 MK {A,B,C,D,E,F}. Kelompok 1={A,B,C} (K_3), Kelompok 2={A,D,E} (K_3), Kelompok 3={B,D,F} (K_3), Kelompok 4={C,E,F} (K_3). Total 12 sisi unik, semua simpul berderajat 4. Batas bawah: ω=3. Pewarnaan: Sesi 1={A,F}, Sesi 2={B,E}, Sesi 3={C,D}. Cek tiap kelompok: {1,2,3}, {1,3,2}, {2,3,1}, {3,2,1} → semua aman, optimal 3 sesi! Latihan: tambahkan Kelompok 5={A,F} dan hitung kebutuhan sesi baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Skala jadwal ratusan mata kuliah menjadi ranah Matematika Terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh puncak bagi aplikasi penjadwalan Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menambahkan sesi baru tanpa mencoba memeriksa apakah pasangan bebas konflik dapat digabung.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali kapan 1 slot tambahan terpaksa dibutuhkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan situasi saat penambahan satu kelompok kecil mendorong χ naik dari 3 ke 4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Munculnya K_4 baru atau struktur roda ganjil W_5</li>
    <li>Ketidakmungkinan menata ulang 3 slot yang ada</li>
    <li>Pembuktian batas bawah baru dengan kontradiksi</li>
    <li>Interpretasi praktis bagi panitia ujian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila graf konflik baru G' memuat subgraf K_4 atau siklus ganjil dengan satu simpul bersama yang terhubung ke seluruh simpulnya, maka tidak ada penjadwalan ulang yang mampu menahan jumlah sesi pada 3. Sumber: Diestel (2017, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat jumlah sesi naik dari 3 ke 4, segera periksa apakah itu disebabkan oleh urutan Welsh-Powell yang kurang baik (bisa diperbaiki) atau oleh munculnya penghalang struktural seperti K_4 (mustahil diperbaiki).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari jadwal 6 MK di atas (3 sesi: {A,F}, {B,E}, {C,D}), penambahan konflik {A,F} saja tetap cukup 3 atau naik 4? Cek: A berkonflik dengan B,C,D,E,F (derajat 5!), sehingga A butuh sesi sendiri; sisa {B,C,D,E,F} memuat sisi BC,BD,BF,CE,CF,DE,DF,EF (masih memuat segitiga {B,D,F}!), jadi total 4 sesi wajib! Latihan: buktikan minimal 4 sesi dibutuhkan bila 4 MK diambil 1 mahasiswa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis biaya/penalti jika jadwal terpaksa dibuat bentrok.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih perbedaan antara batas heuristik dan kenaikan χ sejati.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap konflik baru pasti menaikkan jumlah sesi ujian sebanyak 1.</p>

  </details>

  <details>
  <summary><h3>D. Menyajikan jadwal akhir yang ramah pembaca</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membakukan format keluaran akhir berupa tabel sesi dan daftar mata kuliah agar siap dipakai di dunia nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengubahan label warna angka (1, 2, 3) menjadi label sesi/hari/jam</li>
    <li>Tabel ringkas: Sesi, Daftar MK, Jumlah Peserta Bentrok = 0</li>
    <li>Ringkasan bukti optimalitas singkat di bawah tabel</li>
    <li>Verifikasi bahwa setiap MK muncul tepat satu kali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal akhir yang baik memisahkan perhitungan graf internal dari tampilan operasional sehingga panitia dapat membacanya tanpa mengerti istilah klik atau derajat. Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ∑ (jumlah MK per sesi) sama dengan total MK awal dan setiap MK hanya tercantum satu kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konversi kelas warna V_1={A,F}, V_2={B,E}, V_3={C,D} menjadi: Senin 08.00 (A, F), Senin 13.00 (B, E), Selasa 08.00 (C, D). Total 6 MK, 0 bentrok. Latihan: susun ulang keluaran latihan Bab 15B dalam format tabel jadwal 2 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada kejelasan penyajian hasil.</p>

  <h4>Keterkaitan</h4>
  <p>Standar penyajian yang dipakai ulang di kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan satu mata kuliah terisolasi (tanpa konflik) sehingga tidak tercantum di jadwal akhir.</p>

  </details>

  <details>
  <summary><h3>E. Latihan mandiri soal cerita ujian dengan jebakan konflik semu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketelitian membedakan kendala nyata dari informasi pengecoh dalam narasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Informasi pengecoh: jumlah mahasiswa per kelas (tidak memengaruhi χ selama ≥ 1)</li>
    <li>Informasi pengecoh: urutan abjad nama mata kuliah</li>
    <li>Informasi relevan: daftar irisan peserta dan larangan waktu tertentu</li>
    <li>Audit akhir seluruh syarat soal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama minimal ada 1 mahasiswa yang mengambil dua mata kuliah bersamaan, sisi konflik tetap ada; apakah mahasiswa itu berjumlah 1 atau 100 orang tidak mengubah syarat c(u) ≠ c(v). Sumber: Rosen (2019, Bab 10.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Garis bawahi kalimat yang menyatakan siapa mengambil apa; abaikan angka populasi peserta kecuali soal meminta minimasi penalti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 mahasiswa mengambil {Kimia, Sejarah} tetap menimbulkan 1 sisi konflik sama kuatnya dengan 80 mahasiswa yang mengambil {Matematika, Fisika}. Latihan: saring teks 1 paragraf jadwal ujian untuk membuang data pengecoh dan hitung χ graf konfliknya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan optimasi pembobotan jumlah bentrok.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 9C dan Bab 12D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pasangan konflik yang hanya dialami 1 mahasiswa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Membandingkan hasil algoritme</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan secara berdampingan hasil algoritme rakus berurutan tetap, Welsh-Powell (dengan variasi pemecah seri), dan DSATUR pada graf-graf uji yang sama, lalu menilai selisihnya terhadap nomor kromatik sejati χ(G).</p>

  <details>
  <summary><h3>A. Matriks perbandingan rakus polos versus Welsh-Powell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan kuantitatif jumlah warna kedua algoritme pada beberapa graf uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar graf uji: P_4, C_5, W_4, W_5, K_{3,3} − M, Q_3</li>
    <li>Kolom tabel: graf, χ(G) sejati, rakus polos (urutan buruk), Welsh-Powell, selisih</li>
    <li>Analisis kapan keduanya sama-sama optimal</li>
    <li>Analisis kapan keduanya meleset dari χ(G)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan sistematis pada graf uji tetap memperlihatkan bahwa tidak ada heuristik pewarnaan statis sederhana yang menjamin hasil tepat χ(G) untuk seluruh kelas graf. Sumber: Welsh &amp; Powell (1967); West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap graf pada minimal dua urutan berbeda, catat jumlah warna yang terpakai, lalu bandingkan langsung dengan nilai χ(G) yang sudah dibuktikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada K_{3,3} − M (χ=2), rakus urutan (a_1,b_1,a_2,b_2,a_3,b_3) memakai 3 warna (selisih +1), sedangkan urutan (a_1,a_2,a_3,b_1,b_2,b_3) memakai 2 warna (selisih 0). Pada W_5 (χ=4), Welsh-Powell langsung memberi 4 warna (selisih 0). Latihan: lengkapi baris perbandingan untuk graf oktahedron dan C_6.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menjalankan benchmark statistik ribuan graf acak.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan hasil Bab 5, Bab 6, dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan umum 'Welsh-Powell selalu lebih baik' hanya dari satu contoh graf.</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan Welsh-Powell terhadap DSATUR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa pengurutan dinamis saturasi (Brélaz 1979) sering menghindari jebakan urutan statis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat dinamis DSATUR yang memperbarui prioritas tiap langkah</li>
    <li>Contoh pada graf bipartit K_{3,3} − M: DSATUR langsung optimal 2 warna</li>
    <li>Fakta bahwa DSATUR juga bukan algoritme eksak untuk graf umum</li>
    <li>Trade-off kemudahan manual (Welsh-Powell) vs ketajaman (DSATUR)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DSATUR (Brélaz, 1979) bersifat eksak untuk seluruh graf bipartit (selalu menghasilkan ≤ 2 warna), namun tetap heuristik pada graf umum ber-χ ≥ 3. Sumber: Brélaz (1979).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Welsh-Powell saat mengerjakan cepat di kertas tanpa perlu memperbarui prioritas; gunakan DSATUR saat hasil Welsh-Powell terasa boros pada graf yang padat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada K_{3,3} − M dengan simpul awal a_1 berwarna 1, semua tetangga b_2, b_3 kini bersaturasi 1 (b_1 bersaturasi 0!). DSATUR wajib mewarnai b_2 atau b_3 dengan warna 2, lalu tetangga mereka bersaturasi 1, hingga selesai tepat 2 warna. Latihan: jalankan DSATUR pada W_4 dan bandingkan langkahnya dengan Welsh-Powell.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti eksaknya DSATUR pada graf bipartit disebut secara intuitif tanpa formalisasi panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5E dengan evaluasi komparatif.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira DSATUR selalu menemukan χ(G) untuk setiap graf di dunia.</p>

  </details>

  <details>
  <summary><h3>C. Ketajaman batas atas Δ+1 versus batas Welsh-Powell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung seberapa besar penghematan batas atas dari max_i min(d_i+1, i) dibanding Δ+1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf bintang K_{1,10}: Δ+1 = 11, batas Welsh-Powell = 2</li>
    <li>Graf teratur (d-regular): kedua batas cenderung sangat dekat atau sama</li>
    <li>Graf tidak merata (satu simpul pusat, banyak daun): penghematan besar</li>
    <li>Pembandingan terhadap χ(G) sebenarnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf reguler berderajat d dengan n ≥ d + 1, batas Welsh-Powell bernilai d + 1 = Δ(G) + 1. Penghematan besar muncul ketika derajat simpul menurun tajam dari beberapa hub ke banyak simpul berderajat kecil. Sumber: Welsh &amp; Powell (1967).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih (Δ + 1) − max_i min(d_i + 1, i) untuk mengetahui apakah pengurutan derajat memberi jaminan batas atas yang lebih ketat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada K_{1,10}, barisan derajat adalah (10, 1, 1, …, 1). Δ+1 = 11, sedangkan kolom min(d_i+1, i) bernilai (1, 2, 2, …, 2) sehingga batas Welsh-Powell hanya 2 — tepat sama dengan χ(K_{1,10}) = 2! Latihan: hitung kedua batas untuk barisan derajat (6, 6, 3, 3, 3, 3, 1, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas atas berbasis degenerasi secara asimtotik.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6B dan Bab 11F dalam analisis perbandingan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas Welsh-Powell selalu lebih kecil daripada Δ + 1 bahkan untuk graf reguler.</p>

  </details>

  <details>
  <summary><h3>D. Menilai kualitas solusi dengan celah (k − LB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan metrik sederhana untuk mengukur seberapa dekat hasil algoritme terhadap kemungkinan optimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisikan k = jumlah warna hasil algoritme</li>
    <li>Definisikan LB = batas bawah terbaik yang terbukti (misal max(ω, ⌈|V|/α⌉))</li>
    <li>Celah = k − LB; jika celah = 0 maka solusi dijamin optimal</li>
    <li>Tindakan bila celah ≥ 1: coba perbaiki pewarnaan atau pertajam LB</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap pewarnaan k-warna yang sah dan batas bawah LB ≤ χ(G), berlaku 0 ≤ χ(G) − LB ≤ k − LB. Ketika celah k − LB = 0, dipastikan k = χ(G). Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu laporkan pasangan (k, LB, celah = k − LB) saat mempresentasikan hasil algoritme agar pembaca langsung tahu apakah hasil sudah optimal atau masih bisa dipersempit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila algoritme memberi k = 4 dan subgraf K_4 ditemukan (LB = 4), celah = 0 → optimal pasti! Bila k = 4 tetapi hanya ditemukan C_5 (LB = 3), celah = 1 → wajib investigasi lebih lanjut apakah χ sebenarnya 3 atau 4. Latihan: hitung celah untuk Welsh-Powell pada graf Grötzsch bila hanya ω=2 yang diketahui.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rasio aproksimasi asimtotik n / log² n.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ukuran kualitas standar pada Bab 15 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap celah k − LB = 1 otomatis berarti algoritme gagal (bisa jadi LB yang terlalu lemah).</p>

  </details>

  <details>
  <summary><h3>E. Latihan memilih algoritme sesuai ukuran dan struktur graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kemampuan memutuskan strategi pewarnaan yang paling tepat untuk suatu soal tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf tanpa siklus ganjil → langsung BFS 2-pewarnaan</li>
    <li>Graf kecil ≤ 8 simpul → Welsh-Powell + audit celah</li>
    <li>Graf reguler dengan banyak seri derajat → uji dua aturan seri atau DSATUR</li>
    <li>Klaim χ(G) = k → selalu lengkapi batas bawah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih metode yang sesuai struktur graf menghemat langkah sekaligus meminimalkan risiko terlewatnya pewarnaan optimal. Sumber: Rosen (2019, Bab 10.8); Brélaz (1979).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pohon keputusan tiga langkah: (1) uji bipartit? (2) cari klik/siklus ganjil untuk LB; (3) jalankan Welsh-Powell/DSATUR dan evaluasi celah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghadapi kisi P_5 □ P_6 (30 simpul), jangan jalankan Welsh-Powell manual; langsung kenali sifat bipartit kisi dan warnai paritas (i+j) mod 2 dalam satu langkah untuk χ = 2. Latihan: tentukan metode terbaik untuk graf prisma segi-4, W_5, dan K_{4,4}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman solver SAT/ILP.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh alur algoritmik sebelum Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan prosedur berat Welsh-Powell untuk graf sederhana seperti pohon atau bintang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan pewarnaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah perilaku nomor kromatik ketika dua graf G dan H digabungkan melalui operasi dasar: gabungan lepas (disjoint union), penggabungan penuh (join), identifikasi pada satu simpul/klik, komplemen graf, serta hasil kali Kartesius sederhana.</p>

  <details>
  <summary><h3>A. Gabungan lepas G ⊔ H</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus χ(G ⊔ H) = max(χ(G), χ(H)) untuk graf yang tidak saling terhubung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak ada sisi antara simpul di G dan simpul di H</li>
    <li>Palet warna yang sama boleh dipakai ulang di kedua komponen</li>
    <li>Bukti batas atas dan batas bawah langsung</li>
    <li>Generalisasi untuk r komponen terhubung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gabungan lepas G ⊔ H berlaku χ(G ⊔ H) = max(χ(G), χ(H)), karena pewarnaan G dan H sepenuhnya independen dan dapat berbagi himpunan warna {1, …, max(χ(G), χ(H))}. Sumber: Diestel (2017, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan graf menjadi komponen-komponen terhubung, cari χ masing-masing komponen, lalu ambil nilai maksimumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika G = K_3 (χ=3) dan H = C_4 (χ=2), maka χ(G ⊔ H) = max(3, 2) = 3. Latihan: hitung χ(P_5 ⊔ C_5 ⊔ K_2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung polinom kromatik hasil kali di sini (sebagai catatan: P(G⊔H,k) = P(G,k)·P(H,k)).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan aturan komponen tak terhubung dari Bab 2A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nomor kromatik komponen (menulis 3 + 2 = 5 alih-alih max(3, 2) = 3).</p>

  </details>

  <details>
  <summary><h3>B. Operasi join G + H (penambahan semua sisi lintas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus χ(G + H) = χ(G) + χ(H) ketika setiap simpul G bertetangga dengan setiap simpul H.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi join G + H (seluruh pasangan u ∈ V(G), v ∈ V(H) dihubungkan sisi)</li>
    <li>Kelas warna G dan H wajib terpisah sepenuhnya (palet disjoin)</li>
    <li>Akibat langsung: χ(G + H) = χ(G) + χ(H)</li>
    <li>Contoh graf roda W_n = K_1 + C_n dan K_{m,n} = E_m + E_n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf join G + H, tidak ada warna yang boleh dipakai bersama oleh V(G) dan V(H) karena setiap simpul di G bertetangga dengan setiap simpul di H. Oleh karena itu χ(G + H) = χ(G) + χ(H). Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah seluruh pasangan lintas terhubung penuh; bila ya, jumlahkan nomor kromatik kedua graf pembentuknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: W_5 = K_1 + C_5 ⇒ χ(W_5) = χ(K_1) + χ(C_5) = 1 + 3 = 4. K_{3,4} = E_3 + E_4 ⇒ χ(K_{3,4}) = 1 + 1 = 2. Latihan: hitung χ(C_4 + K_3) dan χ(C_5 + C_5).</p>

  <h4>Batas Cakupan</h4>
  <p>Berbeda dengan gabungan lepas; selalu periksa keberadaan semua |V(G)|·|V(H)| sisi lintas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan pola roda (Bab 2D), lengkap (Bab 3A), dan bipartit lengkap (Bab 4A).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara rumus join (+) dan rumus gabungan lepas (max).</p>

  </details>

  <details>
  <summary><h3>C. Graf yang ditempel pada satu simpul atau satu klik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa merekatkan dua graf pada satu simpul potong atau klik K_r tetap memberi χ = max(χ(G), χ(H)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus simpul potong (artikulasi): χ(G ∪_v H) = max(χ(G), χ(H))</li>
    <li>Trik permutasi nama warna agar warna v di kedua graf cocok</li>
    <li>Generalisasi menempel pada klik K_r bersama</li>
    <li>Peringatan: gagal bila ditempel pada subgraf non-klik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G dan H hanya beririsan pada satu simpul tunggal v (atau lebih umum pada sebuah klik K_r), pewarnaan optimal keduanya selalu dapat diselaraskan lewat permutasi warna pada irisan itu sehingga χ(G ∪ H) = max(χ(G), χ(H)). Sumber: Bondy &amp; Murty (2008, Bab 14.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Warnai G dengan max(χ(G), χ(H)) warna, lalu warnai H; tukar nama warna pada H sehingga warna tiap simpul di irisan klik K_r tepat sama dengan warnanya di G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua segitiga K_3 yang berbagi tepat satu sisi (klik K_2) membentuk graf berlian dengan χ = max(3, 3) = 3; dua C_5 yang berbagi satu simpul juga cukup max(3, 3) = 3 warna. Latihan: hitung χ dari tiga K_4 yang dirangkai secara rantai lewat satu simpul potong masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus penempelan pada subgraf non-klik (seperti P_3) bisa menaikkan χ dan dicontohkan secara ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk memecah graf soal ujian menjadi blok-blok kecil.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan warna pada kedua blok yang hanya berbagi satu simpul potong.</p>

  </details>

  <details>
  <summary><h3>D. Hasil kali Kartesius G □ H</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan sifat elegan χ(G □ H) = max(χ(G), χ(H)) untuk graf kisi, prisma, dan kubus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi singkat G □ H: simpul (u,v), bertetangga bila satu koordinat sama dan koordinat lain bertetangga</li>
    <li>Bukti pewarnaan modular: c(u,v) = ((c_G(u) + c_H(v)) mod k) + 1 dengan k = max(χ(G), χ(H)) pada himpunan warna {1, …, k}</li>
    <li>Penerapan pada kisi P_m □ P_n (χ=2), hiperkubus Q_d (χ=2), dan prisma C_n □ K_2</li>
    <li>Kontras terhadap hasil kali leksikografi atau join</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk hasil kali Kartesius dua graf G dan H berlaku χ(G □ H) = max(χ(G), χ(H)). Pewarnaan eksplisit memakai k = max(χ(G), χ(H)) warna dengan label {1, 2, …, k} adalah c(u, v) = ((c_G(u) + c_H(v)) mod k) + 1. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari χ(G) dan χ(H) terpisah, ambil k = max(χ(G), χ(H)), lalu gunakan penjumlahan modulo k untuk menghasilkan pewarnaan bebas konflik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: prisma segi-5 adalah C_5 □ K_2 → χ = max(3, 2) = 3. Kisi 4×5 adalah P_4 □ P_5 → χ = max(2, 2) = 2. Hiperkubus Q_4 = Q_3 □ K_2 → χ = max(2, 2) = 2. Latihan: tulis pewarnaan eksplisit C_5 □ K_2 memakai c(u,v) = ((c_C(u) + c_K(v)) mod 3) + 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hasil kali kuat (strong product) atau hasil kali tensor (Konjektur Hedetniemi).</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat kembali Bab 4D (kisi &amp; kubus) serta latihan prisma di Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memakai modulo k sehingga menghasilkan 2k warna alih-alih k warna.</p>

  </details>

  <details>
  <summary><h3>E. Pewarnaan graf komplemen dan ketaksamaan Nordhaus–Gaddum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan hubungan antara nomor kromatik graf G dan graf komplemennya Ḡ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi komplemen Ḡ (sisi ada di Ḡ tepat bila tidak ada di G)</li>
    <li>Batas bawah perkalian: χ(G) · χ(Ḡ) ≥ |V(G)|</li>
    <li>Batas bawah penjumlahan: χ(G) + χ(Ḡ) ≥ 2√|V(G)|</li>
    <li>Batas atas penjumlahan Nordhaus–Gaddum: χ(G) + χ(Ḡ) ≤ |V(G)| + 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap graf sederhana G berorde n, Teorema Nordhaus–Gaddum (1956) menyatakan: 2√n ≤ χ(G) + χ(Ḡ) ≤ n + 1, dan n ≤ χ(G)·χ(Ḡ) ≤ ((n + 1)/2)². Sumber: Diestel (2017, Bab 5.5); Bondy &amp; Murty (2008, Bab 14.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan batas bawah perkalian, buat pasangan warna (c_G(v), c_Ḡ(v)); karena setiap pasang simpul berbeda bertetangga di salah satu G atau Ḡ, semua pasangan warna wajib berbeda sehingga paling banyak χ(G)·χ(Ḡ) simpul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C_5 (n = 5), komplemennya ̄C_5 isomorfik dengan C_5 sehingga χ(C_5) = χ(̄C_5) = 3. Cek: χ + χ̄ = 6 ≤ 6 (mencapai batas atas!) dan χ · χ̄ = 9 ≥ 5. Pada K_4 (n = 4), χ(K_4) = 4, χ(E_4) = 1 → jumlah = 5 = n + 1. Latihan: periksa ketaksamaan Nordhaus–Gaddum untuk P_4 (self-complementary, χ = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan pernyataan dasar dan verifikasi pada graf kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas wawasan hubungan antara himpunan bebas di G (klik di Ḡ) dan pewarnaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira χ(Ḡ) selalu sama dengan |V| − χ(G).</p>

  </details>

  <details>
  <summary><h3>F. Latihan dekomposisi graf gabungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih strategi memecah graf besar menjadi komponen, join, klik-tempel, atau hasil kali Kartesius.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi struktur tersembunyi di graf besar</li>
    <li>Menghitung χ tiap blok kecil</li>
    <li>Menggabungkan hasil dengan rumus yang tepat (max vs +)</li>
    <li>Verifikasi satu contoh pewarnaan gabungan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi struktural memungkinkan penentuan χ graf berorde 10–15 secara eksak dalam beberapa baris tanpa melacak algoritme penuh. Sumber: West (2001, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pengecekan: (1) terpisah? (pakai max); (2) ada simpul/klik pemisah? (pakai max); (3) join penuh? (pakai +); (4) hasil kali Kartesius? (pakai max).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf 9 simpul dibentuk dari (K_1 + C_4) ⊔ K_4. Blok 1 adalah W_4 (χ=3), blok 2 adalah K_4 (χ=4), gabungan lepas memberi χ = max(3, 4) = 4. Jika keduanya dihubungkan penuh (join), χ = 3 + 4 = 7. Latihan: hitung χ((C_5 ⊔ K_3) + K_2).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan operasi yang dibahas di Bab 17A–17D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan ketangkasan analitis sebelum kajian kasus terakhir di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai rumus penjumlahan pada graf yang hanya terhubung oleh satu jembatan (bridge).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pembagian frekuensi radio</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan satu kajian kasus menyeluruh tentang pembagian kanal frekuensi bagi 8 menara pemancar radio agar tidak terjadi interferensi. Seluruh keterampilan buku disatukan: pemodelan graf interferensi, batas bawah klik/siklus ganjil, Welsh-Powell, audit konflik, analisis celah, serta catatan batas model nyata.</p>

  <details>
  <summary><h3>A. Deskripsi skenario dan matriks jarak antar menara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan data posisi/jarak 8 menara pemancar dan ambang interferensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>8 menara pemancar {T1, T2, …, T8}</li>
    <li>Ambang interferensi: jarak kurang dari atau sama dengan 10 km wajib beda frekuensi</li>
    <li>Pasangan jarak lebih dari 10 km boleh berbagi frekuensi yang sama</li>
    <li>Daftar seluruh pasangan konflik unik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam masalah alokasi frekuensi biner dasar, graf interferensi G = (V, E) memiliki simpul = menara pemancar dan sisi ij ∈ E jika dan hanya jika jarak d(T_i, T_j) ≤ R (ambang interferensi). Alokasi bebas interferensi dengan k kanal ekuivalen dengan pewarnaan k-warna sejati pada G. Sumber: Rosen (2019, Bab 10.8); Jensen &amp; Toft (1995, Bab 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah tabel jarak menjadi daftar sisi: catat hanya pasangan (T_i, T_j) dengan d ≤ 10 km; abaikan semua pasangan dengan d lebih dari 10 km.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 8 menara diperoleh 14 pasangan interferensi: T1-T2, T1-T3, T1-T4, T2-T3, T2-T5, T3-T4, T3-T6, T4-T6, T4-T7, T5-T6, T5-T8, T6-T7, T6-T8, T7-T8. Latihan: periksa apakah ada menara berderajat 0 (boleh memakai frekuensi mana pun).</p>

  <h4>Batas Cakupan</h4>
  <p>Model lanjutan dengan jarak pengaman bertingkat (T-coloring / |c(u) − c(v)| ≥ d_{uv}) hanya disinggung sebagai catatan di Bab 18E.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi puncak yang memadukan Bab 1, Bab 6, Bab 11, dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik sisi untuk pasangan menara yang jaraknya tepat di atas ambang interferensi.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung derajat, batas bawah, dan urutan Welsh-Powell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan tahap analisis struktur dan pengurutan derajat untuk kedelapan menara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung derajat tiap menara dari ke-14 sisi (verifikasi ∑deg = 28 = 2×14)</li>
    <li>Mencari klik terbesar ω(G) sebagai batas bawah</li>
    <li>Menyusun urutan derajat tidak menaik dengan pemecah seri indeks menaik</li>
    <li>Menghitung batas atas Welsh-Powell max_i min(d_i+1, i)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari daftar 14 sisi: deg(T1)=3, deg(T2)=3, deg(T3)=4, deg(T4)=4, deg(T5)=3, deg(T6)=5, deg(T7)=3, deg(T8)=3 (jumlah = 28 = 2×14, valid!). Klik {T1, T2, T3} adalah K_3 dan {T4, T6, T7} adalah K_3 (ω = 3). Tidak ada K_4 sehingga LB awal = 3. Sumber: Welsh &amp; Powell (1967).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jumlah semua derajat genap dan tepat sama dengan 2|E| sebelum memulai pengurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: urutan Welsh-Powell (seri dipecah T_i indeks menaik) adalah (T6, T3, T4, T1, T2, T5, T7, T8) dengan barisan derajat (5, 4, 4, 3, 3, 3, 3, 3). Batas atas Welsh-Powell = max(1, 2, 3, 4, 4, 4, 4, 4) = 4. Latihan: periksa mengapa {T1, T2, T3, T4} bukan K_4 (sisi T2–T4 tidak ada).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memakai kriteria derajat standar Welsh-Powell.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 6A–6C dan Bab 11A.</p>

  <h4>Kesalahan umum</h4>
  <p>Melanjutkan pewarnaan tanpa memeriksa ∑deg = 2|E| sehingga satu sisi terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Eksekusi alokasi frekuensi dan audit 14 sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mewarnai kedelapan menara menggunakan urutan Welsh-Powell lalu memverifikasi nol interferensi pada seluruh 14 sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian Kanal F1, F2, F3, … secara berurutan</li>
    <li>Tabel alokasi tiap menara ke kanal</li>
    <li>Audit lengkap seluruh 14 sisi konflik</li>
    <li>Evaluasi celah k − LB</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menelusuri urutan (T6, T3, T4, T1, T2, T5, T7, T8): Kanal F1: {T6, T1} (T1 tak bertetangga T6; T3,T4,T5,T7,T8 bertetangga T6; T2 bertetangga T1). Kanal F2: {T3, T5, T7} (T3-T5 tidak ada, T3-T7 tidak ada, T5-T7 tidak ada; T4,T2 bertetangga T3; T8 bertetangga T5,T7). Kanal F3: {T4, T2, T8} (T4-T2 tidak ada, T4-T8 tidak ada, T2-T8 tidak ada). Total tepat 3 kanal! Sumber: Welsh &amp; Powell (1967).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiap pasangan di dalam kanal yang sama: di F1={T1,T6} tidak ada sisi; di F2={T3,T5,T7} tidak ada sisi; di F3={T2,T4,T8} tidak ada sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh 14 sisi menghubungkan kanal berbeda — T1-T2(F1,F3), T1-T3(F1,F2), T1-T4(F1,F3), T2-T3(F3,F2), T2-T5(F3,F2), T3-T4(F2,F3), T3-T6(F2,F1), T4-T6(F3,F1), T4-T7(F3,F2), T5-T6(F2,F1), T5-T8(F2,F3), T6-T7(F1,F2), T6-T8(F1,F3), T7-T8(F2,F3). Celah = 3 − 3 = 0 → **optimal pasti: χ = 3 kanal**! Latihan: periksa apakah ada alokasi 3 kanal lain yang menukar T1 dengan T2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan lebar pita (bandwidth) yang berbeda per menara.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti konkret celah = 0 dari Bab 16D.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan T2 bersama T1 di Kanal F1 padahal sisi T1–T2 ada.</p>

  </details>

  <details>
  <summary><h3>D. Analisis sensitivitas: menambah satu menara atau sisi baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji dampak perubahan lapangan (penambahan interferensi atau menara ke-9) terhadap kebutuhan kanal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambah satu sisi T2–T4 menciptakan K_4 = {T1, T2, T3, T4}?</li>
    <li>Cek T1-T2, T1-T3, T1-T4, T2-T3, T2-T4, T3-T4 → keenam sisi ada!</li>
    <li>Lonjakan langsung ke minimal 4 kanal</li>
    <li>Menyiapkan rencana cadangan kanal bagi operator</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan satu pasangan interferensi T2–T4 membentuk subgraf lengkap K_4 pada {T1, T2, T3, T4}, sehingga menurut Bab 3B kebutuhan minimum melonjak dari 3 menjadi minimal 4 kanal. Pewarnaan lama tetap cukup diubah dengan memindahkan T2 ke kanal baru F4 (menghasilkan 4 kanal sah, celah 4 − 4 = 0). Sumber: Diestel (2017, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum merancang ulang seluruh jaringan akibat satu perubahan, cek apakah perubahan itu membentuk klik baru atau cukup diatasi dengan menggeser satu simpul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika T2–T4 ditambahkan, cukup beri T2 kanal F4 (F1={T1,T6}, F2={T3,T5,T7}, F3={T4,T8}, F4={T2}) untuk memperoleh alokasi optimal 4 kanal tanpa memindahkan 7 menara lainnya! Latihan: uji apa yang terjadi bila sisi T3–T7 justru yang ditambahkan (tetap 3 kanal atau naik 4?).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau satu perubahan sisi lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kemampuan pengambilan keputusan praktis dari Bab 2E dan Bab 15C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun ulang seluruh tabel dari nol padahal hanya satu simpul yang mengalami konflik.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan model pewarnaan biner dan arah belajar lanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup buku secara jujur dengan menjelaskan batas model pewarnaan simpul standar dan peta jalan ke buku berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan 1: jarak antar frekuensi (channel spacing / T-coloring)</li>
    <li>Keterbatasan 2: interferensi kumulatif (SINR) bukan sekadar pasangan biner</li>
    <li>Keterbatasan 3: kebutuhan banyak frekuensi berbeda per menara (multiset/list coloring)</li>
    <li>Jembatan ke buku selanjutnya: pohon (Buku 24–25) dan pewarnaan sisi/kecocokan (Buku 30)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model pewarnaan simpul sejati mengasumsikan interferensi bersifat biner (ya/tidak) dan tiap simpul butuh tepat 1 kanal. Pada jaringan seluler nyata, diperlukan perluasan seperti T-coloring (jarak |c(u) − c(v)| ≥ t_uv) atau list coloring (palet terbatas per menara). Sumber: Jensen &amp; Toft (1995, Bab 1 &amp; Bab 6).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan model Buku 23 untuk tahap awal analisis konflik dan batas bawah cepat; konsultasikan model optimasi lanjutan bila jarak spektrum atau daya sinyal masuk sebagai kendala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila menara T1 dan T2 tidak boleh hanya berbeda kanal tetapi wajib berjarak minimal 2 kanal (misal 101 MHz dan 103 MHz), alokasi {1, 2, 3} harus dipetakan ulang menjadi {1, 3, 5}. Latihan: buat peta ringkas perbedaan cakupan Buku 22 (planar), Buku 23 (pewarnaan simpul), dan Buku 30 (kecocokan &amp; pewarnaan sisi).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga batas tegas terhadap cabang Matematika Terapan dan buku teori graf lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup utuh seluruh rangkaian 18 bab Buku 23: Pewarnaan Graf.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi 3 kanal biner sudah langsung siap dipasang ke pemancar radio komersial tanpa memeriksa jarak kanal.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Bondy, J. A., &amp; Murty, U. S. R. (2008). <em>Graph Theory</em>. Graduate Texts in Mathematics, Vol. 244. Springer. ISBN 978-1-84628-969-9; DOI 10.1007/978-1-84628-970-5.</li>
  <li>Brélaz, D. (1979). New methods to color the vertices of a graph. <em>Communications of the ACM</em>, 22(4), 251–256. DOI 10.1145/359094.359101.</li>
  <li>Brooks, R. L. (1941). On colouring the nodes of a network. <em>Proceedings of the Cambridge Philosophical Society</em>, 37(2), 194–197. DOI 10.1017/S030500410002168X.</li>
  <li>Diestel, R. (2017). <em>Graph Theory</em> (5th ed.). Graduate Texts in Mathematics, Vol. 173. Springer-Verlag. ISBN 978-3-662-53621-6; DOI 10.1007/978-3-662-53622-3.</li>
  <li>Jensen, T. R., &amp; Toft, B. (1995). <em>Graph Coloring Problems</em>. John Wiley &amp; Sons. ISBN 978-0-471-02865-9.</li>
  <li>Mycielski, J. (1955). Sur le coloriage des graphes. <em>Colloquium Mathematicum</em>, 3(2), 161–162.</li>
  <li>Robertson, N., Sanders, D., Seymour, P., &amp; Thomas, R. (1997). The four-colour theorem. <em>Journal of Combinatorial Theory, Series B</em>, 70(1), 2–44. DOI 10.1006/jctb.1997.1750.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
  <li>Welsh, D. J. A., &amp; Powell, M. B. (1967). An upper bound for the chromatic number of a graph and its application to timetabling problems. <em>The Computer Journal</em>, 10(1), 85–86. DOI 10.1093/comjnl/10.1.85.</li>
  <li>West, D. B. (2001/2017 update). <em>Introduction to Graph Theory</em> (2nd ed.). Pearson. ISBN 978-0-13-143737-1.</li>
</ul>
