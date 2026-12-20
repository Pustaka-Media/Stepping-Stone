<h1>Metode Pemisahan Variabel untuk Masalah Nilai Batas</h1>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Batas Cakupan:</strong> metode pemisahan variabel, syarat batas homogen, tak homogen, serta periodik, masalah eigen terkait, dan penyusunan deret solusi; teori umum deret Fourier menjadi milik cabang Calculus Buku 34, teori Sturm-Liouville orde satu menjadi milik rumpun 07, dan kewellposisan solusi dibahas pada Buku 37.</p>

<details>
<summary><h2>Bab 1: Gagasan pemisahan variabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan asumsi produk terpisah u(x,t) = X(x)T(t) untuk mengubah PDP linear homogen menjadi pasangan PDB.</p>

  <details>
  <summary><h3>A. Mengandaikan hasil kali fungsi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir mengandaikan hasil kali fungsi pada bahasan gagasan pemisahan variabel secara tepat dan terukur (unit 1.1).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip mengandaikan hasil kali fungsi dalam konteks gagasan pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Keortogonalan pada topik mengandaikan hasil kali fungsi didefinisikan melalui hasil kali dalam integral ∫ X_m(x) X_n(x) dx = 0 untuk indeks berbeda m ≠ n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi bentuk produk u = X(x)T(t) lalu bagi kedua ruas dengan XT agar peubah ruang dan waktu terpisah sempurna pada mengandaikan hasil kali fungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.1: Pada tali yang dipetik di tengah dengan simpangan awal segitiga, seluruh mode harmonik genap memiliki amplitudo nol karena simetri tengah (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mengandaikan hasil kali fungsi tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Konsep mengandaikan hasil kali fungsi menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam mengandaikan hasil kali fungsi: mencampur batas Dirichlet dan Neumann tanpa menyesuaikan batas integrasi keortogonalan.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji contoh kasus pada bahasan gagasan pemisahan variabel secara tepat dan terukur (unit 1.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip contoh kasus dalam konteks gagasan pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi contoh kasus menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator gagasan pemisahan variabel terpecah menjadi persamaan biasa (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.2: Tali bergetar u_tt = c² u_xx pada (0, L) dengan ujung terikat u(0,t) = u(L,t) = 0 memiliki nilai eigen λ_n = (nπ/L)² dan frekuensi sudut ω_n = nπc/L (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Hasil contoh kasus menjelaskan peluruhan mode tinggi yang dimanfaatkan saat menaksir suku pertama di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang suku konstanta A₀/2 saat menyelesaikan contoh kasus bersyarat batas Neumann murni atau periodik.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan memeriksa hasil pada bahasan gagasan pemisahan variabel secara tepat dan terukur (unit 1.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa hasil dalam konteks gagasan pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batas memeriksa hasil menetapkan nilai fungsi (Dirichlet), turunan normal (Neumann), atau kombinasi linear (Robin) pada ujung domain gagasan pemisahan variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.3: Superposisi dua solusi terpisah u₁ dan u₂ tetap memenuhi PDP linear homogen dan syarat batas homogen tanpa mengubah konstanta pemisah (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Efek nonlinier pada persamaan panas atau gelombang tidak dibahas dalam kerangka linear memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Materi memeriksa hasil menguatkan kerangka Bab 1 dan langsung dipakai pada prosedur evaluasi di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada memeriksa hasil terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan menyimpulkan pada bahasan gagasan pemisahan variabel secara tepat dan terukur (unit 1.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip menyimpulkan dalam konteks gagasan pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batas menyimpulkan menetapkan nilai fungsi (Dirichlet), turunan normal (Neumann), atau kombinasi linear (Robin) pada ujung domain gagasan pemisahan variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk domain dua dimensi persegi, pisahkan dua tahap: pertama peubah x dan y, kemudian padukan dua indeks m dan n pada menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.4: Batang terisolasi ujung u_x(0,t) = u_x(L,t) = 0 memiliki nilai eigen λ₀ = 0 dengan fungsi eigen konstan X₀(x) = 1 dan suku cos(nπx/L) untuk n ≥ 1 (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai eigen Sturm–Liouville berbobot umum dibahas terpisah pada rumpun 07 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Pemahaman menyimpulkan menyiapkan pembaca menghadapi kajian kestabilan serta kewellposisan solusi di Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan menyimpulkan Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memisah peubah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan latihan memisah peubah pada bahasan gagasan pemisahan variabel secara tepat dan terukur (unit 1.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip latihan memisah peubah dalam konteks gagasan pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi latihan memisah peubah menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator gagasan pemisahan variabel terpecah menjadi persamaan biasa (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada latihan memisah peubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.5: Pergeseran batas tak homogen bertahap pada persegi membagi soal menjadi jumlah empat masalah Laplace yang masing-masing hanya satu sisi taknol (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Cakupan latihan memisah peubah terbatas pada PDP linear homogen berdomain geometri sederhana; domain lengkung umum memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan latihan memisah peubah memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan latihan memisah peubah Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan memeriksa syarat batas pada bahasan gagasan pemisahan variabel secara tepat dan terukur (unit 1.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip memeriksa syarat batas dalam konteks gagasan pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada memeriksa syarat batas adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang gagasan pemisahan variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret memeriksa syarat batas selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.6: Syarat batas periodik pada cincin sepanjang 2π menghasilkan pasangan eigen cos(nx) dan sin(nx) dengan multiplisitas dua untuk setiap n positif (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pemrograman penjumlahan deret takhingga menjadi bagian cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Uraian memeriksa syarat batas melengkapi tabel kerja pemisahan variabel (Bab 12) agar siap digunakan pada latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di memeriksa syarat batas ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Memisahkan persamaan panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan pemisahan variabel pada persamaan panas satu dimensi dengan syarat batas ujung terisolasi atau suhu tetap.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan contoh kasus pada bahasan memisahkan persamaan panas secara tepat dan terukur (unit 2.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip contoh kasus dalam konteks memisahkan persamaan panas, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam contoh kasus merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain memisahkan persamaan panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode contoh kasus yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.1: Pada membran persegi [0,a] × [0,b] dengan tepi tetap, frekuensi mode ganda (m,n) memenuhi ω_mn = cπ √((m/a)² + (n/b)²) (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pemrograman penjumlahan deret takhingga menjadi bagian cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Langkah pada contoh kasus menjadi fondasi penyelesaian masalah pelat suhu tetap (Bab 16) dan getaran membran (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Pada contoh kasus, kesalahan faktor 2/L dalam rumus koefisien Fourier mengakibatkan amplitudo solusi meleset dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan memeriksa hasil pada bahasan memisahkan persamaan panas secara tepat dan terukur (unit 2.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip memeriksa hasil dalam konteks memisahkan persamaan panas, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada memeriksa hasil adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang memisahkan persamaan panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk domain dua dimensi persegi, pisahkan dua tahap: pertama peubah x dan y, kemudian padukan dua indeks m dan n pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.2: Pada data awal f(x) = x(π − x), koefisien sinus bernilai nol untuk seluruh n genap akibat simetri genap fungsi di sekitar x = π/2 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Efek nonlinier pada persamaan panas atau gelombang tidak dibahas dalam kerangka linear memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Langkah pada memeriksa hasil menjadi fondasi penyelesaian masalah pelat suhu tetap (Bab 16) dan getaran membran (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada memeriksa hasil ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi menyimpulkan pada bahasan memisahkan persamaan panas secara tepat dan terukur (unit 2.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip menyimpulkan dalam konteks memisahkan persamaan panas, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam menyimpulkan merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain memisahkan persamaan panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.3: Pada batang panas dengan ujung u(0,t) = 20 dan u(L,t) = 100, solusi tunak linear adalah v(x) = 20 + 80x/L sehingga w = u − v memenuhi syarat homogen (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai eigen Sturm–Liouville berbobot umum dibahas terpisah pada rumpun 07 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Uraian menyimpulkan melengkapi tabel kerja pemisahan variabel (Bab 12) agar siap digunakan pada latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan menyimpulkan Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mencatat hasil pada bahasan memisahkan persamaan panas secara tepat dan terukur (unit 2.4).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip mencatat hasil dalam konteks memisahkan persamaan panas, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada mencatat hasil menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang memisahkan persamaan panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode mencatat hasil yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.4: Uji tanda konstanta pemisah pada X″ + λX = 0 dengan X(0) = X(L) = 0: kasus λ negatif menghasilkan fungsi hiperbolik yang memaksa solusi trivial (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian mencatat hasil mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Hasil mencatat hasil menjelaskan peluruhan mode tinggi yang dimanfaatkan saat menaksir suku pertama di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam mencatat hasil: mencampur batas Dirichlet dan Neumann tanpa menyesuaikan batas integrasi keortogonalan.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun memeriksa syarat batas pada bahasan memisahkan persamaan panas secara tepat dan terukur (unit 2.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip memeriksa syarat batas dalam konteks memisahkan persamaan panas, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada memeriksa syarat batas menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang memisahkan persamaan panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian memeriksa syarat batas dalam memisahkan persamaan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.5: Tali bergetar u_tt = c² u_xx pada (0, L) dengan ujung terikat u(0,t) = u(L,t) = 0 memiliki nilai eigen λ_n = (nπ/L)² dan frekuensi sudut ω_n = nπc/L (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memeriksa syarat batas tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Materi memeriksa syarat batas menguatkan kerangka Bab 1 dan langsung dipakai pada prosedur evaluasi di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di memeriksa syarat batas ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Memisahkan persamaan gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan persamaan gelombang tali guna memperoleh mode getaran normal dan frekuensi sudut eigen.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan contoh kasus pada bahasan memisahkan persamaan gelombang secara tepat dan terukur (unit 3.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip contoh kasus dalam konteks memisahkan persamaan gelombang, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada contoh kasus menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang memisahkan persamaan gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.1: Pada tali yang dipetik di tengah dengan simpangan awal segitiga, seluruh mode harmonik genap memiliki amplitudo nol karena simetri tengah (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pemrograman penjumlahan deret takhingga menjadi bagian cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan contoh kasus memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada contoh kasus ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi memeriksa hasil pada bahasan memisahkan persamaan gelombang secara tepat dan terukur (unit 3.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip memeriksa hasil dalam konteks memisahkan persamaan gelombang, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi memeriksa hasil menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator memisahkan persamaan gelombang terpecah menjadi persamaan biasa (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk domain dua dimensi persegi, pisahkan dua tahap: pertama peubah x dan y, kemudian padukan dua indeks m dan n pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.2: Pada membran persegi [0,a] × [0,b] dengan tepi tetap, frekuensi mode ganda (m,n) memenuhi ω_mn = cπ √((m/a)² + (n/b)²) (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa hasil mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Uraian memeriksa hasil melengkapi tabel kerja pemisahan variabel (Bab 12) agar siap digunakan pada latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan memeriksa hasil Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan menyimpulkan pada bahasan memisahkan persamaan gelombang secara tepat dan terukur (unit 3.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip menyimpulkan dalam konteks memisahkan persamaan gelombang, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Keortogonalan pada topik menyimpulkan didefinisikan melalui hasil kali dalam integral ∫ X_m(x) X_n(x) dx = 0 untuk indeks berbeda m ≠ n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan fungsi tunak linear v(x) yang memenuhi batas tak homogen sehingga peubah baru w = u − v menjadi homogen pada menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.3: Pergeseran batas tak homogen bertahap pada persegi membagi soal menjadi jumlah empat masalah Laplace yang masing-masing hanya satu sisi taknol (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai eigen Sturm–Liouville berbobot umum dibahas terpisah pada rumpun 07 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan menyimpulkan memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada menyimpulkan terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mencatat hasil pada bahasan memisahkan persamaan gelombang secara tepat dan terukur (unit 3.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip mencatat hasil dalam konteks memisahkan persamaan gelombang, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi mencatat hasil menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator memisahkan persamaan gelombang terpecah menjadi persamaan biasa (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret mencatat hasil selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.4: Koefisien deret sinus Fourier b_n = (2/L) ∫₀^L f(x) sin(nπx/L) dx memastikan data awal f(x) terproyeksi tepat ke basis ortogonal (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai eigen Sturm–Liouville berbobot umum dibahas terpisah pada rumpun 07 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Hasil mencatat hasil menjelaskan peluruhan mode tinggi yang dimanfaatkan saat menaksir suku pertama di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi mencatat hasil konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memisah peubah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi latihan memisah peubah pada bahasan memisahkan persamaan gelombang secara tepat dan terukur (unit 3.5).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip latihan memisah peubah dalam konteks memisahkan persamaan gelombang, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi latihan memisah peubah menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator memisahkan persamaan gelombang terpecah menjadi persamaan biasa (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan fungsi tunak linear v(x) yang memenuhi batas tak homogen sehingga peubah baru w = u − v menjadi homogen pada latihan memisah peubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.5: Uji tanda konstanta pemisah pada X″ + λX = 0 dengan X(0) = X(L) = 0: kasus λ negatif menghasilkan fungsi hiperbolik yang memaksa solusi trivial (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Konsep latihan memisah peubah menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan latihan memisah peubah Laplace Neumann membuat solusi tidak ada.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Memisahkan persamaan Laplace</h2></summary>
<p><strong>Catatan:</strong> Bab ini memecahkan persamaan Laplace dua dimensi pada persegi panjang dengan batas Dirichlet maupun Neumann.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji contoh kasus pada bahasan memisahkan persamaan laplace secara tepat dan terukur (unit 4.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip contoh kasus dalam konteks memisahkan persamaan laplace, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada contoh kasus menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang memisahkan persamaan laplace.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret contoh kasus selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.1: Persamaan panas u_t = u_xx pada (0, π) dengan u(0,t) = u(π,t) = 0 dan u(x,0) = sin x + 0,5 sin 3x menghasilkan u(π/2, 1) = e⁻¹ − 0,5 e⁻⁹ ≈ 0.3678 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian contoh kasus mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Langkah pada contoh kasus menjadi fondasi penyelesaian masalah pelat suhu tetap (Bab 16) dan getaran membran (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan contoh kasus Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan memeriksa hasil pada bahasan memisahkan persamaan laplace secara tepat dan terukur (unit 4.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip memeriksa hasil dalam konteks memisahkan persamaan laplace, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Keortogonalan pada topik memeriksa hasil didefinisikan melalui hasil kali dalam integral ∫ X_m(x) X_n(x) dx = 0 untuk indeks berbeda m ≠ n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian memeriksa hasil dalam memisahkan persamaan laplace.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.2: Mode fundamental (n=1) pada persamaan panas meluruh sebesar e⁻¹, sedangkan mode ketiga (n=3) meluruh sebesar e⁻⁹ sehingga didominasi suku pertama (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Efek nonlinier pada persamaan panas atau gelombang tidak dibahas dalam kerangka linear memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memeriksa hasil menyiapkan pembaca menghadapi kajian kestabilan serta kewellposisan solusi di Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada memeriksa hasil terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan menyimpulkan pada bahasan memisahkan persamaan laplace secara tepat dan terukur (unit 4.3).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip menyimpulkan dalam konteks memisahkan persamaan laplace, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada menyimpulkan adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang memisahkan persamaan laplace.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.3: Pada persamaan Laplace dalam cakram berjari-jari R, pemisahan kutub menghasilkan suku rⁿ cos(nθ) dan rⁿ sin(nθ) yang berhingga di pusat (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian menyimpulkan mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Kuasai menyimpulkan untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Pada menyimpulkan, kesalahan faktor 2/L dalam rumus koefisien Fourier mengakibatkan amplitudo solusi meleset dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun mencatat hasil pada bahasan memisahkan persamaan laplace secara tepat dan terukur (unit 4.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip mencatat hasil dalam konteks memisahkan persamaan laplace, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada mencatat hasil menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang memisahkan persamaan laplace.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.4: Pada tali yang dipetik di tengah dengan simpangan awal segitiga, seluruh mode harmonik genap memiliki amplitudo nol karena simetri tengah (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai eigen Sturm–Liouville berbobot umum dibahas terpisah pada rumpun 07 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Materi mencatat hasil menguatkan kerangka Bab 3 dan langsung dipakai pada prosedur evaluasi di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada mencatat hasil terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memisah peubah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan latihan memisah peubah pada bahasan memisahkan persamaan laplace secara tepat dan terukur (unit 4.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip latihan memisah peubah dalam konteks memisahkan persamaan laplace, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam latihan memisah peubah merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain memisahkan persamaan laplace.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode latihan memisah peubah yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.5: Tali bergetar u_tt = c² u_xx pada (0, L) dengan ujung terikat u(0,t) = u(L,t) = 0 memiliki nilai eigen λ_n = (nπ/L)² dan frekuensi sudut ω_n = nπc/L (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Cakupan latihan memisah peubah terbatas pada PDP linear homogen berdomain geometri sederhana; domain lengkung umum memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Materi latihan memisah peubah menguatkan kerangka Bab 3 dan langsung dipakai pada prosedur evaluasi di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada latihan memisah peubah ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan memeriksa syarat batas pada bahasan memisahkan persamaan laplace secara tepat dan terukur (unit 4.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip memeriksa syarat batas dalam konteks memisahkan persamaan laplace, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal memeriksa syarat batas menggambarkan pola osilasi atau peluruhan tunggal yang mempertahankan bentuk ruang sepanjang waktu pada memisahkan persamaan laplace.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk domain dua dimensi persegi, pisahkan dua tahap: pertama peubah x dan y, kemudian padukan dua indeks m dan n pada memeriksa syarat batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.6: Uji tanda konstanta pemisah pada X″ + λX = 0 dengan X(0) = X(L) = 0: kasus λ negatif menghasilkan fungsi hiperbolik yang memaksa solusi trivial (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel memeriksa syarat batas mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Hasil memeriksa syarat batas menjelaskan peluruhan mode tinggi yang dimanfaatkan saat menaksir suku pertama di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada memeriksa syarat batas ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Syarat batas homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan peran syarat batas homogen agar himpunan solusi membentuk ruang vektor dan mendukung superposisi.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir contoh kasus pada bahasan syarat batas homogen secara tepat dan terukur (unit 5.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip contoh kasus dalam konteks syarat batas homogen, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal contoh kasus menggambarkan pola osilasi atau peluruhan tunggal yang mempertahankan bentuk ruang sepanjang waktu pada syarat batas homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan fungsi tunak linear v(x) yang memenuhi batas tak homogen sehingga peubah baru w = u − v menjadi homogen pada contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.1: Pada tali yang dipetik di tengah dengan simpangan awal segitiga, seluruh mode harmonik genap memiliki amplitudo nol karena simetri tengah (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Cakupan contoh kasus terbatas pada PDP linear homogen berdomain geometri sederhana; domain lengkung umum memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Pemahaman contoh kasus menyiapkan pembaca menghadapi kajian kestabilan serta kewellposisan solusi di Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada contoh kasus terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan memeriksa hasil pada bahasan syarat batas homogen secara tepat dan terukur (unit 5.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa hasil dalam konteks syarat batas homogen, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada memeriksa hasil adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang syarat batas homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi bentuk produk u = X(x)T(t) lalu bagi kedua ruas dengan XT agar peubah ruang dan waktu terpisah sempurna pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.2: Pada persamaan Laplace dalam cakram berjari-jari R, pemisahan kutub menghasilkan suku rⁿ cos(nθ) dan rⁿ sin(nθ) yang berhingga di pusat (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel memeriksa hasil mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Uraian memeriksa hasil melengkapi tabel kerja pemisahan variabel (Bab 12) agar siap digunakan pada latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam memeriksa hasil: mencampur batas Dirichlet dan Neumann tanpa menyesuaikan batas integrasi keortogonalan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir menyimpulkan pada bahasan syarat batas homogen secara tepat dan terukur (unit 5.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip menyimpulkan dalam konteks syarat batas homogen, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi menyimpulkan menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator syarat batas homogen terpecah menjadi persamaan biasa (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret menyimpulkan selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.3: Rasio amplitudo mode kedua terhadap mode pertama pada persamaan panas untuk k = 1, L = π, t = 1 menyusut sebanding e⁻³ ≈ 0,0498 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Pemahaman menyimpulkan menyiapkan pembaca menghadapi kajian kestabilan serta kewellposisan solusi di Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada menyimpulkan terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mencatat hasil pada bahasan syarat batas homogen secara tepat dan terukur (unit 5.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip mencatat hasil dalam konteks syarat batas homogen, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada mencatat hasil menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang syarat batas homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk domain dua dimensi persegi, pisahkan dua tahap: pertama peubah x dan y, kemudian padukan dua indeks m dan n pada mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.4: Koefisien deret sinus Fourier b_n = (2/L) ∫₀^L f(x) sin(nπx/L) dx memastikan data awal f(x) terproyeksi tepat ke basis ortogonal (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Cakupan mencatat hasil terbatas pada PDP linear homogen berdomain geometri sederhana; domain lengkung umum memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Materi mencatat hasil menguatkan kerangka Bab 4 dan langsung dipakai pada prosedur evaluasi di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di mencatat hasil ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir memeriksa syarat batas pada bahasan syarat batas homogen secara tepat dan terukur (unit 5.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip memeriksa syarat batas dalam konteks syarat batas homogen, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada memeriksa syarat batas menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang syarat batas homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian memeriksa syarat batas dalam syarat batas homogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.5: Pada membran persegi [0,a] × [0,b] dengan tepi tetap, frekuensi mode ganda (m,n) memenuhi ω_mn = cπ √((m/a)² + (n/b)²) (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa syarat batas mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan memeriksa syarat batas memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi memeriksa syarat batas konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Masalah eigen yang muncul</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan nilai eigen serta fungsi eigen yang lahir dari masalah nilai batas ruang X″ + λX = 0.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji contoh kasus pada bahasan masalah eigen yang muncul secara tepat dan terukur (unit 6.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip contoh kasus dalam konteks masalah eigen yang muncul, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Keortogonalan pada topik contoh kasus didefinisikan melalui hasil kali dalam integral ∫ X_m(x) X_n(x) dx = 0 untuk indeks berbeda m ≠ n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode contoh kasus yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.1: Rasio amplitudo mode kedua terhadap mode pertama pada persamaan panas untuk k = 1, L = π, t = 1 menyusut sebanding e⁻³ ≈ 0,0498 (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Kuasai contoh kasus untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan contoh kasus Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis memeriksa hasil pada bahasan masalah eigen yang muncul secara tepat dan terukur (unit 6.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa hasil dalam konteks masalah eigen yang muncul, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Keortogonalan pada topik memeriksa hasil didefinisikan melalui hasil kali dalam integral ∫ X_m(x) X_n(x) dx = 0 untuk indeks berbeda m ≠ n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.2: Uji tanda konstanta pemisah pada X″ + λX = 0 dengan X(0) = X(L) = 0: kasus λ negatif menghasilkan fungsi hiperbolik yang memaksa solusi trivial (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memeriksa hasil tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Uraian memeriksa hasil melengkapi tabel kerja pemisahan variabel (Bab 12) agar siap digunakan pada latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada memeriksa hasil ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan menyimpulkan pada bahasan masalah eigen yang muncul secara tepat dan terukur (unit 6.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip menyimpulkan dalam konteks masalah eigen yang muncul, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada menyimpulkan menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang masalah eigen yang muncul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi bentuk produk u = X(x)T(t) lalu bagi kedua ruas dengan XT agar peubah ruang dan waktu terpisah sempurna pada menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.3: Syarat batas periodik pada cincin sepanjang 2π menghasilkan pasangan eigen cos(nx) dan sin(nx) dengan multiplisitas dua untuk setiap n positif (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pemrograman penjumlahan deret takhingga menjadi bagian cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Konsep menyimpulkan menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada menyimpulkan terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan mencatat hasil pada bahasan masalah eigen yang muncul secara tepat dan terukur (unit 6.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip mencatat hasil dalam konteks masalah eigen yang muncul, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada mencatat hasil adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang masalah eigen yang muncul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan fungsi tunak linear v(x) yang memenuhi batas tak homogen sehingga peubah baru w = u − v menjadi homogen pada mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.4: Menguji diferensiasi suku-demi-suku deret panas untuk t positif: faktor e⁻ⁿ²ᵏᵗ meredam pertumbuhan pangkat n secara eksponensial (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel mencatat hasil mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Hasil mencatat hasil menjelaskan peluruhan mode tinggi yang dimanfaatkan saat menaksir suku pertama di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada mencatat hasil ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memisah peubah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan latihan memisah peubah pada bahasan masalah eigen yang muncul secara tepat dan terukur (unit 6.5).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip latihan memisah peubah dalam konteks masalah eigen yang muncul, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal latihan memisah peubah menggambarkan pola osilasi atau peluruhan tunggal yang mempertahankan bentuk ruang sepanjang waktu pada masalah eigen yang muncul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan latihan memisah peubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.5: Persamaan panas u_t = u_xx pada (0, π) dengan u(0,t) = u(π,t) = 0 dan u(x,0) = sin x + 0,5 sin 3x menghasilkan u(π/2, 1) = e⁻¹ − 0,5 e⁻⁹ ≈ 0.3678 (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel latihan memisah peubah mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan latihan memisah peubah memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di latihan memisah peubah ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Menyusun deret solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan seluruh mode eigen menjadi deret takhingga melalui prinsip superposisi linear.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan contoh kasus pada bahasan menyusun deret solusi secara tepat dan terukur (unit 7.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip contoh kasus dalam konteks menyusun deret solusi, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Keortogonalan pada topik contoh kasus didefinisikan melalui hasil kali dalam integral ∫ X_m(x) X_n(x) dx = 0 untuk indeks berbeda m ≠ n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.1: Koefisien deret sinus Fourier b_n = (2/L) ∫₀^L f(x) sin(nπx/L) dx memastikan data awal f(x) terproyeksi tepat ke basis ortogonal (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pemrograman penjumlahan deret takhingga menjadi bagian cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Uraian contoh kasus melengkapi tabel kerja pemisahan variabel (Bab 12) agar siap digunakan pada latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi contoh kasus konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan memeriksa hasil pada bahasan menyusun deret solusi secara tepat dan terukur (unit 7.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip memeriksa hasil dalam konteks menyusun deret solusi, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal memeriksa hasil menggambarkan pola osilasi atau peluruhan tunggal yang mempertahankan bentuk ruang sepanjang waktu pada menyusun deret solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian memeriksa hasil dalam menyusun deret solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.2: Superposisi dua solusi terpisah u₁ dan u₂ tetap memenuhi PDP linear homogen dan syarat batas homogen tanpa mengubah konstanta pemisah (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Cakupan memeriksa hasil terbatas pada PDP linear homogen berdomain geometri sederhana; domain lengkung umum memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Materi memeriksa hasil menguatkan kerangka Bab 6 dan langsung dipakai pada prosedur evaluasi di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Pada memeriksa hasil, kesalahan faktor 2/L dalam rumus koefisien Fourier mengakibatkan amplitudo solusi meleset dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan menyimpulkan pada bahasan menyusun deret solusi secara tepat dan terukur (unit 7.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip menyimpulkan dalam konteks menyusun deret solusi, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada menyimpulkan adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang menyusun deret solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan fungsi tunak linear v(x) yang memenuhi batas tak homogen sehingga peubah baru w = u − v menjadi homogen pada menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.3: Mode fundamental (n=1) pada persamaan panas meluruh sebesar e⁻¹, sedangkan mode ketiga (n=3) meluruh sebesar e⁻⁹ sehingga didominasi suku pertama (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Cakupan menyimpulkan terbatas pada PDP linear homogen berdomain geometri sederhana; domain lengkung umum memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Langkah pada menyimpulkan menjadi fondasi penyelesaian masalah pelat suhu tetap (Bab 16) dan getaran membran (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di menyimpulkan ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mencatat hasil pada bahasan menyusun deret solusi secara tepat dan terukur (unit 7.4).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip mencatat hasil dalam konteks menyusun deret solusi, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi bagi mencatat hasil mengizinkan penjumlahan kombinasi linear seluruh mode eigen agar dapat menyesuaikan data awal-batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.4: Uji tanda konstanta pemisah pada X″ + λX = 0 dengan X(0) = X(L) = 0: kasus λ negatif menghasilkan fungsi hiperbolik yang memaksa solusi trivial (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel mencatat hasil mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Materi mencatat hasil menguatkan kerangka Bab 6 dan langsung dipakai pada prosedur evaluasi di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan mencatat hasil Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memisah peubah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan latihan memisah peubah pada bahasan menyusun deret solusi secara tepat dan terukur (unit 7.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip latihan memisah peubah dalam konteks menyusun deret solusi, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada latihan memisah peubah adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang menyusun deret solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret latihan memisah peubah selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.5: Batang terisolasi ujung u_x(0,t) = u_x(L,t) = 0 memiliki nilai eigen λ₀ = 0 dengan fungsi eigen konstan X₀(x) = 1 dan suku cos(nπx/L) untuk n ≥ 1 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel latihan memisah peubah mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Kuasai latihan memisah peubah untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di latihan memisah peubah ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir memeriksa syarat batas pada bahasan menyusun deret solusi secara tepat dan terukur (unit 7.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip memeriksa syarat batas dalam konteks menyusun deret solusi, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi bagi memeriksa syarat batas mengizinkan penjumlahan kombinasi linear seluruh mode eigen agar dapat menyesuaikan data awal-batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada memeriksa syarat batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.6: Syarat kompatibilitas pada persamaan Laplace dengan seluruh batas Neumann murni menuntut integral fluks keliling ∮ ∂u/∂n ds bernilai nol (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel memeriksa syarat batas mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Konsep memeriksa syarat batas menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di memeriksa syarat batas ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Menentukan koefisien deret</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan keortogonalan fungsi sinus dan kosinus untuk menghitung koefisien deret Fourier solusi.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun contoh kasus pada bahasan menentukan koefisien deret secara tepat dan terukur (unit 8.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip contoh kasus dalam konteks menentukan koefisien deret, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batas contoh kasus menetapkan nilai fungsi (Dirichlet), turunan normal (Neumann), atau kombinasi linear (Robin) pada ujung domain menentukan koefisien deret.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk domain dua dimensi persegi, pisahkan dua tahap: pertama peubah x dan y, kemudian padukan dua indeks m dan n pada contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.1: Superposisi dua solusi terpisah u₁ dan u₂ tetap memenuhi PDP linear homogen dan syarat batas homogen tanpa mengubah konstanta pemisah (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel contoh kasus mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan contoh kasus memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam contoh kasus: mencampur batas Dirichlet dan Neumann tanpa menyesuaikan batas integrasi keortogonalan.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi memeriksa hasil pada bahasan menentukan koefisien deret secara tepat dan terukur (unit 8.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menguji prinsip memeriksa hasil dalam konteks menentukan koefisien deret, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi bagi memeriksa hasil mengizinkan penjumlahan kombinasi linear seluruh mode eigen agar dapat menyesuaikan data awal-batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian memeriksa hasil dalam menentukan koefisien deret.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.2: Menguji diferensiasi suku-demi-suku deret panas untuk t positif: faktor e⁻ⁿ²ᵏᵗ meredam pertumbuhan pangkat n secara eksponensial (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai eigen Sturm–Liouville berbobot umum dibahas terpisah pada rumpun 07 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan memeriksa hasil memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam memeriksa hasil: mencampur batas Dirichlet dan Neumann tanpa menyesuaikan batas integrasi keortogonalan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan menyimpulkan pada bahasan menentukan koefisien deret secara tepat dan terukur (unit 8.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip menyimpulkan dalam konteks menentukan koefisien deret, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada menyimpulkan adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang menentukan koefisien deret.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode menyimpulkan yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.3: Syarat batas periodik pada cincin sepanjang 2π menghasilkan pasangan eigen cos(nx) dan sin(nx) dengan multiplisitas dua untuk setiap n positif (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Materi menyimpulkan menguatkan kerangka Bab 7 dan langsung dipakai pada prosedur evaluasi di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada menyimpulkan ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mencatat hasil pada bahasan menentukan koefisien deret secara tepat dan terukur (unit 8.4).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip mencatat hasil dalam konteks menentukan koefisien deret, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada mencatat hasil adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang menentukan koefisien deret.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi bentuk produk u = X(x)T(t) lalu bagi kedua ruas dengan XT agar peubah ruang dan waktu terpisah sempurna pada mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.4: Koefisien deret sinus Fourier b_n = (2/L) ∫₀^L f(x) sin(nπx/L) dx memastikan data awal f(x) terproyeksi tepat ke basis ortogonal (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pemrograman penjumlahan deret takhingga menjadi bagian cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Kuasai mencatat hasil untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada mencatat hasil ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi memeriksa syarat batas pada bahasan menentukan koefisien deret secara tepat dan terukur (unit 8.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip memeriksa syarat batas dalam konteks menentukan koefisien deret, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi memeriksa syarat batas menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator menentukan koefisien deret terpecah menjadi persamaan biasa (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada memeriksa syarat batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.5: Rasio amplitudo mode kedua terhadap mode pertama pada persamaan panas untuk k = 1, L = π, t = 1 menyusut sebanding e⁻³ ≈ 0,0498 (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memeriksa syarat batas tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Langkah pada memeriksa syarat batas menjadi fondasi penyelesaian masalah pelat suhu tetap (Bab 16) dan getaran membran (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi memeriksa syarat batas konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Syarat batas periodik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas syarat batas periodik pada cincin atau silinder yang menghasilkan pasangan sinus serta kosinus.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi contoh kasus pada bahasan syarat batas periodik secara tepat dan terukur (unit 9.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip contoh kasus dalam konteks syarat batas periodik, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada contoh kasus menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang syarat batas periodik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi bentuk produk u = X(x)T(t) lalu bagi kedua ruas dengan XT agar peubah ruang dan waktu terpisah sempurna pada contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.1: Pada membran persegi [0,a] × [0,b] dengan tepi tetap, frekuensi mode ganda (m,n) memenuhi ω_mn = cπ √((m/a)² + (n/b)²) (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Efek nonlinier pada persamaan panas atau gelombang tidak dibahas dalam kerangka linear contoh kasus.</p>
  <h4>Keterkaitan</h4><p>Pemahaman contoh kasus menyiapkan pembaca menghadapi kajian kestabilan serta kewellposisan solusi di Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di contoh kasus ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis memeriksa hasil pada bahasan syarat batas periodik secara tepat dan terukur (unit 9.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip memeriksa hasil dalam konteks syarat batas periodik, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam memeriksa hasil merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain syarat batas periodik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan fungsi tunak linear v(x) yang memenuhi batas tak homogen sehingga peubah baru w = u − v menjadi homogen pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.2: Batang terisolasi ujung u_x(0,t) = u_x(L,t) = 0 memiliki nilai eigen λ₀ = 0 dengan fungsi eigen konstan X₀(x) = 1 dan suku cos(nπx/L) untuk n ≥ 1 (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memeriksa hasil tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Materi memeriksa hasil menguatkan kerangka Bab 8 dan langsung dipakai pada prosedur evaluasi di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi memeriksa hasil konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir menyimpulkan pada bahasan syarat batas periodik secara tepat dan terukur (unit 9.3).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip menyimpulkan dalam konteks syarat batas periodik, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam menyimpulkan merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain syarat batas periodik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode menyimpulkan yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.3: Pada data awal f(x) = x(π − x), koefisien sinus bernilai nol untuk seluruh n genap akibat simetri genap fungsi di sekitar x = π/2 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pemrograman penjumlahan deret takhingga menjadi bagian cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan menyimpulkan memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang suku konstanta A₀/2 saat menyelesaikan menyimpulkan bersyarat batas Neumann murni atau periodik.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mencatat hasil pada bahasan syarat batas periodik secara tepat dan terukur (unit 9.4).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip mencatat hasil dalam konteks syarat batas periodik, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Keortogonalan pada topik mencatat hasil didefinisikan melalui hasil kali dalam integral ∫ X_m(x) X_n(x) dx = 0 untuk indeks berbeda m ≠ n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian mencatat hasil dalam syarat batas periodik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.4: Syarat kompatibilitas pada persamaan Laplace dengan seluruh batas Neumann murni menuntut integral fluks keliling ∮ ∂u/∂n ds bernilai nol (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencatat hasil tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan mencatat hasil memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di mencatat hasil ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memisah peubah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi latihan memisah peubah pada bahasan syarat batas periodik secara tepat dan terukur (unit 9.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip latihan memisah peubah dalam konteks syarat batas periodik, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batas latihan memisah peubah menetapkan nilai fungsi (Dirichlet), turunan normal (Neumann), atau kombinasi linear (Robin) pada ujung domain syarat batas periodik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk domain dua dimensi persegi, pisahkan dua tahap: pertama peubah x dan y, kemudian padukan dua indeks m dan n pada latihan memisah peubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.5: Persamaan Laplace u_xx + u_yy = 0 pada persegi satuan [0,1]² dengan u(x,1) = sin(πx) dan tiga sisi nol menghasilkan u(0,5; 0,5) = sinh(π/2)/sinh(π) ≈ 0.1993 (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Kajian latihan memisah peubah mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Langkah pada latihan memisah peubah menjadi fondasi penyelesaian masalah pelat suhu tetap (Bab 16) dan getaran membran (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang suku konstanta A₀/2 saat menyelesaikan latihan memisah peubah bersyarat batas Neumann murni atau periodik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Syarat batas tak homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani syarat batas tak homogen dengan memisahkan solusi keadaan tunak dan masalah transien homogen.</p>

  <details>
  <summary><h3>A. Mengubah menjadi homogen</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mengubah menjadi homogen pada bahasan syarat batas tak homogen secara tepat dan terukur (unit 10.1).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip mengubah menjadi homogen dalam konteks syarat batas tak homogen, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal mengubah menjadi homogen menggambarkan pola osilasi atau peluruhan tunggal yang mempertahankan bentuk ruang sepanjang waktu pada syarat batas tak homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian mengubah menjadi homogen dalam syarat batas tak homogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.1: Pada batang panas dengan ujung u(0,t) = 20 dan u(L,t) = 100, solusi tunak linear adalah v(x) = 20 + 80x/L sehingga w = u − v memenuhi syarat homogen (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel mengubah menjadi homogen mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Konsep mengubah menjadi homogen menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi mengubah menjadi homogen konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan contoh kasus pada bahasan syarat batas tak homogen secara tepat dan terukur (unit 10.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip contoh kasus dalam konteks syarat batas tak homogen, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi bagi contoh kasus mengizinkan penjumlahan kombinasi linear seluruh mode eigen agar dapat menyesuaikan data awal-batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan fungsi tunak linear v(x) yang memenuhi batas tak homogen sehingga peubah baru w = u − v menjadi homogen pada contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.2: Persamaan Laplace u_xx + u_yy = 0 pada persegi satuan [0,1]² dengan u(x,1) = sin(πx) dan tiga sisi nol menghasilkan u(0,5; 0,5) = sinh(π/2)/sinh(π) ≈ 0.1993 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Materi contoh kasus menguatkan kerangka Bab 9 dan langsung dipakai pada prosedur evaluasi di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada contoh kasus ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi memeriksa hasil pada bahasan syarat batas tak homogen secara tepat dan terukur (unit 10.3).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip memeriksa hasil dalam konteks syarat batas tak homogen, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batas memeriksa hasil menetapkan nilai fungsi (Dirichlet), turunan normal (Neumann), atau kombinasi linear (Robin) pada ujung domain syarat batas tak homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode memeriksa hasil yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.3: Pergeseran batas tak homogen bertahap pada persegi membagi soal menjadi jumlah empat masalah Laplace yang masing-masing hanya satu sisi taknol (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel memeriksa hasil mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Hasil memeriksa hasil menjelaskan peluruhan mode tinggi yang dimanfaatkan saat menaksir suku pertama di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada memeriksa hasil terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun menyimpulkan pada bahasan syarat batas tak homogen secara tepat dan terukur (unit 10.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip menyimpulkan dalam konteks syarat batas tak homogen, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam menyimpulkan merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain syarat batas tak homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret menyimpulkan selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.4: Menguji diferensiasi suku-demi-suku deret panas untuk t positif: faktor e⁻ⁿ²ᵏᵗ meredam pertumbuhan pangkat n secara eksponensial (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Kajian menyimpulkan mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Konsep menyimpulkan menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di menyimpulkan ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memisah peubah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan latihan memisah peubah pada bahasan syarat batas tak homogen secara tepat dan terukur (unit 10.5).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip latihan memisah peubah dalam konteks syarat batas tak homogen, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi bagi latihan memisah peubah mengizinkan penjumlahan kombinasi linear seluruh mode eigen agar dapat menyesuaikan data awal-batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk domain dua dimensi persegi, pisahkan dua tahap: pertama peubah x dan y, kemudian padukan dua indeks m dan n pada latihan memisah peubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.5: Mode fundamental (n=1) pada persamaan panas meluruh sebesar e⁻¹, sedangkan mode ketiga (n=3) meluruh sebesar e⁻⁹ sehingga didominasi suku pertama (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Efek nonlinier pada persamaan panas atau gelombang tidak dibahas dalam kerangka linear latihan memisah peubah.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan latihan memisah peubah memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada latihan memisah peubah ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan memeriksa syarat batas pada bahasan syarat batas tak homogen secara tepat dan terukur (unit 10.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip memeriksa syarat batas dalam konteks syarat batas tak homogen, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batas memeriksa syarat batas menetapkan nilai fungsi (Dirichlet), turunan normal (Neumann), atau kombinasi linear (Robin) pada ujung domain syarat batas tak homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi bentuk produk u = X(x)T(t) lalu bagi kedua ruas dengan XT agar peubah ruang dan waktu terpisah sempurna pada memeriksa syarat batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.6: Tali bergetar u_tt = c² u_xx pada (0, L) dengan ujung terikat u(0,t) = u(L,t) = 0 memiliki nilai eigen λ_n = (nπ/L)² dan frekuensi sudut ω_n = nπc/L (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai eigen Sturm–Liouville berbobot umum dibahas terpisah pada rumpun 07 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Langkah pada memeriksa syarat batas menjadi fondasi penyelesaian masalah pelat suhu tetap (Bab 16) dan getaran membran (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada memeriksa syarat batas ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Konvergensi deret solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memeriksa kekonvergenan seragam, diferensiabilitas suku-demi-suku, serta sifat penghalusan deret solusi.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan contoh kasus pada bahasan konvergensi deret solusi secara tepat dan terukur (unit 11.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip contoh kasus dalam konteks konvergensi deret solusi, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi bagi contoh kasus mengizinkan penjumlahan kombinasi linear seluruh mode eigen agar dapat menyesuaikan data awal-batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret contoh kasus selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.1: Pada persamaan Laplace dalam cakram berjari-jari R, pemisahan kutub menghasilkan suku rⁿ cos(nθ) dan rⁿ sin(nθ) yang berhingga di pusat (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai eigen Sturm–Liouville berbobot umum dibahas terpisah pada rumpun 07 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Konsep contoh kasus menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam contoh kasus: mencampur batas Dirichlet dan Neumann tanpa menyesuaikan batas integrasi keortogonalan.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan memeriksa hasil pada bahasan konvergensi deret solusi secara tepat dan terukur (unit 11.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa hasil dalam konteks konvergensi deret solusi, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam memeriksa hasil merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain konvergensi deret solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret memeriksa hasil selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.2: Mode fundamental (n=1) pada persamaan panas meluruh sebesar e⁻¹, sedangkan mode ketiga (n=3) meluruh sebesar e⁻⁹ sehingga didominasi suku pertama (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pemrograman penjumlahan deret takhingga menjadi bagian cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Materi memeriksa hasil menguatkan kerangka Bab 10 dan langsung dipakai pada prosedur evaluasi di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada memeriksa hasil ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun menyimpulkan pada bahasan konvergensi deret solusi secara tepat dan terukur (unit 11.3).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip menyimpulkan dalam konteks konvergensi deret solusi, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Keortogonalan pada topik menyimpulkan didefinisikan melalui hasil kali dalam integral ∫ X_m(x) X_n(x) dx = 0 untuk indeks berbeda m ≠ n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret menyimpulkan selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.3: Pada tali yang dipetik di tengah dengan simpangan awal segitiga, seluruh mode harmonik genap memiliki amplitudo nol karena simetri tengah (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Efek nonlinier pada persamaan panas atau gelombang tidak dibahas dalam kerangka linear menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan menyimpulkan memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Pada menyimpulkan, kesalahan faktor 2/L dalam rumus koefisien Fourier mengakibatkan amplitudo solusi meleset dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan mencatat hasil pada bahasan konvergensi deret solusi secara tepat dan terukur (unit 11.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip mencatat hasil dalam konteks konvergensi deret solusi, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada mencatat hasil adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang konvergensi deret solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.4: Persamaan Laplace u_xx + u_yy = 0 pada persegi satuan [0,1]² dengan u(x,1) = sin(πx) dan tiga sisi nol menghasilkan u(0,5; 0,5) = sinh(π/2)/sinh(π) ≈ 0.1993 (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Efek nonlinier pada persamaan panas atau gelombang tidak dibahas dalam kerangka linear mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Hasil mencatat hasil menjelaskan peluruhan mode tinggi yang dimanfaatkan saat menaksir suku pertama di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan mencatat hasil Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi memeriksa syarat batas pada bahasan konvergensi deret solusi secara tepat dan terukur (unit 11.5).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip memeriksa syarat batas dalam konteks konvergensi deret solusi, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada memeriksa syarat batas adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang konvergensi deret solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode memeriksa syarat batas yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.5: Koefisien deret sinus Fourier b_n = (2/L) ∫₀^L f(x) sin(nπx/L) dx memastikan data awal f(x) terproyeksi tepat ke basis ortogonal (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa syarat batas mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan memeriksa syarat batas memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang suku konstanta A₀/2 saat menyelesaikan memeriksa syarat batas bersyarat batas Neumann murni atau periodik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel langkah pemisahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum alur kerja pemisahan variabel ke dalam tabel langkah standar untuk pemeriksaan mandiri.</p>

  <details>
  <summary><h3>A. Kolom langkah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kolom langkah pada bahasan tabel langkah pemisahan secara tepat dan terukur (unit 12.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menguji prinsip kolom langkah dalam konteks tabel langkah pemisahan, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi kolom langkah menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator tabel langkah pemisahan terpecah menjadi persamaan biasa (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret kolom langkah selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.1: Syarat batas periodik pada cincin sepanjang 2π menghasilkan pasangan eigen cos(nx) dan sin(nx) dengan multiplisitas dua untuk setiap n positif (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Efek nonlinier pada persamaan panas atau gelombang tidak dibahas dalam kerangka linear kolom langkah.</p>
  <h4>Keterkaitan</h4><p>Materi kolom langkah menguatkan kerangka Bab 11 dan langsung dipakai pada prosedur evaluasi di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi kolom langkah konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

  <details>
  <summary><h3>B. Kolom hasil antara</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kolom hasil antara pada bahasan tabel langkah pemisahan secara tepat dan terukur (unit 12.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip kolom hasil antara dalam konteks tabel langkah pemisahan, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada kolom hasil antara adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang tabel langkah pemisahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode kolom hasil antara yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.2: Pada batang panas dengan ujung u(0,t) = 20 dan u(L,t) = 100, solusi tunak linear adalah v(x) = 20 + 80x/L sehingga w = u − v memenuhi syarat homogen (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kolom hasil antara tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Langkah pada kolom hasil antara menjadi fondasi penyelesaian masalah pelat suhu tetap (Bab 16) dan getaran membran (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang suku konstanta A₀/2 saat menyelesaikan kolom hasil antara bersyarat batas Neumann murni atau periodik.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan contoh pengisian pada bahasan tabel langkah pemisahan secara tepat dan terukur (unit 12.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip contoh pengisian dalam konteks tabel langkah pemisahan, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batas contoh pengisian menetapkan nilai fungsi (Dirichlet), turunan normal (Neumann), atau kombinasi linear (Robin) pada ujung domain tabel langkah pemisahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian contoh pengisian dalam tabel langkah pemisahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.3: Pada data awal f(x) = x(π − x), koefisien sinus bernilai nol untuk seluruh n genap akibat simetri genap fungsi di sekitar x = π/2 (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Langkah pada contoh pengisian menjadi fondasi penyelesaian masalah pelat suhu tetap (Bab 16) dan getaran membran (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam contoh pengisian: mencampur batas Dirichlet dan Neumann tanpa menyesuaikan batas integrasi keortogonalan.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan memeriksa hasil pada bahasan tabel langkah pemisahan secara tepat dan terukur (unit 12.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip memeriksa hasil dalam konteks tabel langkah pemisahan, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal memeriksa hasil menggambarkan pola osilasi atau peluruhan tunggal yang mempertahankan bentuk ruang sepanjang waktu pada tabel langkah pemisahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.4: Mode fundamental (n=1) pada persamaan panas meluruh sebesar e⁻¹, sedangkan mode ketiga (n=3) meluruh sebesar e⁻⁹ sehingga didominasi suku pertama (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa hasil mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Konsep memeriksa hasil menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang suku konstanta A₀/2 saat menyelesaikan memeriksa hasil bersyarat batas Neumann murni atau periodik.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir mencatat hasil pada bahasan tabel langkah pemisahan secara tepat dan terukur (unit 12.5).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip mencatat hasil dalam konteks tabel langkah pemisahan, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam mencatat hasil merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain tabel langkah pemisahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.5: Pergeseran batas tak homogen bertahap pada persegi membagi soal menjadi jumlah empat masalah Laplace yang masing-masing hanya satu sisi taknol (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Efek nonlinier pada persamaan panas atau gelombang tidak dibahas dalam kerangka linear mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Pemahaman mencatat hasil menyiapkan pembaca menghadapi kajian kestabilan serta kewellposisan solusi di Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Pada mencatat hasil, kesalahan faktor 2/L dalam rumus koefisien Fourier mengakibatkan amplitudo solusi meleset dua kali lipat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum pemisahan variabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kesalahan lazim seperti salah tanda konstanta pemisah λ atau lupa mengecek nilai eigen λ = 0.</p>

  <details>
  <summary><h3>A. Lupa syarat batas saat memisah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir lupa syarat batas saat memisah pada bahasan kesalahan umum pemisahan variabel secara tepat dan terukur (unit 13.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip lupa syarat batas saat memisah dalam konteks kesalahan umum pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada lupa syarat batas saat memisah menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang kesalahan umum pemisahan variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode lupa syarat batas saat memisah yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.1: Syarat kompatibilitas pada persamaan Laplace dengan seluruh batas Neumann murni menuntut integral fluks keliling ∮ ∂u/∂n ds bernilai nol (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pemrograman penjumlahan deret takhingga menjadi bagian cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan lupa syarat batas saat memisah memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi lupa syarat batas saat memisah konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

  <details>
  <summary><h3>B. Salah tanda pemisahan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan salah tanda pemisahan pada bahasan kesalahan umum pemisahan variabel secara tepat dan terukur (unit 13.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip salah tanda pemisahan dalam konteks kesalahan umum pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada salah tanda pemisahan adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang kesalahan umum pemisahan variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada salah tanda pemisahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.2: Pada data awal f(x) = x(π − x), koefisien sinus bernilai nol untuk seluruh n genap akibat simetri genap fungsi di sekitar x = π/2 (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Kajian salah tanda pemisahan mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Pemahaman salah tanda pemisahan menyiapkan pembaca menghadapi kajian kestabilan serta kewellposisan solusi di Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi salah tanda pemisahan konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

  <details>
  <summary><h3>C. Salah menghitung koefisien</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi salah menghitung koefisien pada bahasan kesalahan umum pemisahan variabel secara tepat dan terukur (unit 13.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip salah menghitung koefisien dalam konteks kesalahan umum pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi salah menghitung koefisien menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator kesalahan umum pemisahan variabel terpecah menjadi persamaan biasa (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret salah menghitung koefisien selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.3: Menguji diferensiasi suku-demi-suku deret panas untuk t positif: faktor e⁻ⁿ²ᵏᵗ meredam pertumbuhan pangkat n secara eksponensial (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan salah menghitung koefisien tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Materi salah menghitung koefisien menguatkan kerangka Bab 12 dan langsung dipakai pada prosedur evaluasi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan salah menghitung koefisien Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan cara memperbaiki pada bahasan kesalahan umum pemisahan variabel secara tepat dan terukur (unit 13.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip cara memperbaiki dalam konteks kesalahan umum pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada cara memperbaiki menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang kesalahan umum pemisahan variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan cara memperbaiki.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.4: Menguji diferensiasi suku-demi-suku deret panas untuk t positif: faktor e⁻ⁿ²ᵏᵗ meredam pertumbuhan pangkat n secara eksponensial (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Langkah pada cara memperbaiki menjadi fondasi penyelesaian masalah pelat suhu tetap (Bab 16) dan getaran membran (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada cara memperbaiki terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memisah peubah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji latihan memisah peubah pada bahasan kesalahan umum pemisahan variabel secara tepat dan terukur (unit 13.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menguji prinsip latihan memisah peubah dalam konteks kesalahan umum pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi bagi latihan memisah peubah mengizinkan penjumlahan kombinasi linear seluruh mode eigen agar dapat menyesuaikan data awal-batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan fungsi tunak linear v(x) yang memenuhi batas tak homogen sehingga peubah baru w = u − v menjadi homogen pada latihan memisah peubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.5: Syarat batas periodik pada cincin sepanjang 2π menghasilkan pasangan eigen cos(nx) dan sin(nx) dengan multiplisitas dua untuk setiap n positif (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan latihan memisah peubah tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Kuasai latihan memisah peubah untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Pada latihan memisah peubah, kesalahan faktor 2/L dalam rumus koefisien Fourier mengakibatkan amplitudo solusi meleset dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis memeriksa syarat batas pada bahasan kesalahan umum pemisahan variabel secara tepat dan terukur (unit 13.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip memeriksa syarat batas dalam konteks kesalahan umum pemisahan variabel, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam memeriksa syarat batas merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain kesalahan umum pemisahan variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian memeriksa syarat batas dalam kesalahan umum pemisahan variabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.6: Pada persamaan Laplace dalam cakram berjari-jari R, pemisahan kutub menghasilkan suku rⁿ cos(nθ) dan rⁿ sin(nθ) yang berhingga di pusat (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai eigen Sturm–Liouville berbobot umum dibahas terpisah pada rumpun 07 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Materi memeriksa syarat batas menguatkan kerangka Bab 12 dan langsung dipakai pada prosedur evaluasi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada memeriksa syarat batas terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan syarat homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan terstruktur untuk persamaan panas, gelombang, dan Laplace bersyarat homogen.</p>

  <details>
  <summary><h3>A. Soal panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan soal panas pada bahasan latihan syarat homogen secara tepat dan terukur (unit 14.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menguji prinsip soal panas dalam konteks latihan syarat homogen, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam soal panas merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain latihan syarat homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk domain dua dimensi persegi, pisahkan dua tahap: pertama peubah x dan y, kemudian padukan dua indeks m dan n pada soal panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.1: Pada persamaan Laplace dalam cakram berjari-jari R, pemisahan kutub menghasilkan suku rⁿ cos(nθ) dan rⁿ sin(nθ) yang berhingga di pusat (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Cakupan soal panas terbatas pada PDP linear homogen berdomain geometri sederhana; domain lengkung umum memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Kuasai soal panas untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada soal panas ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>B. Soal gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis soal gelombang pada bahasan latihan syarat homogen secara tepat dan terukur (unit 14.2).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip soal gelombang dalam konteks latihan syarat homogen, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi bagi soal gelombang mengizinkan penjumlahan kombinasi linear seluruh mode eigen agar dapat menyesuaikan data awal-batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi bentuk produk u = X(x)T(t) lalu bagi kedua ruas dengan XT agar peubah ruang dan waktu terpisah sempurna pada soal gelombang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.2: Batang terisolasi ujung u_x(0,t) = u_x(L,t) = 0 memiliki nilai eigen λ₀ = 0 dengan fungsi eigen konstan X₀(x) = 1 dan suku cos(nπx/L) untuk n ≥ 1 (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Uraian soal gelombang melengkapi tabel kerja pemisahan variabel (Bab 12) agar siap digunakan pada latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada soal gelombang terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan soal campuran pada bahasan latihan syarat homogen secara tepat dan terukur (unit 14.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip soal campuran dalam konteks latihan syarat homogen, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal soal campuran menggambarkan pola osilasi atau peluruhan tunggal yang mempertahankan bentuk ruang sepanjang waktu pada latihan syarat homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada soal campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.3: Pada persamaan Laplace dalam cakram berjari-jari R, pemisahan kutub menghasilkan suku rⁿ cos(nθ) dan rⁿ sin(nθ) yang berhingga di pusat (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel soal campuran mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Materi soal campuran menguatkan kerangka Bab 13 dan langsung dipakai pada prosedur evaluasi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang suku konstanta A₀/2 saat menyelesaikan soal campuran bersyarat batas Neumann murni atau periodik.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir pembahasan pada bahasan latihan syarat homogen secara tepat dan terukur (unit 14.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip pembahasan dalam konteks latihan syarat homogen, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal pembahasan menggambarkan pola osilasi atau peluruhan tunggal yang mempertahankan bentuk ruang sepanjang waktu pada latihan syarat homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan pembahasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.4: Pada data awal f(x) = x(π − x), koefisien sinus bernilai nol untuk seluruh n genap akibat simetri genap fungsi di sekitar x = π/2 (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Efek nonlinier pada persamaan panas atau gelombang tidak dibahas dalam kerangka linear pembahasan.</p>
  <h4>Keterkaitan</h4><p>Kuasai pembahasan untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di pembahasan ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun memeriksa syarat batas pada bahasan latihan syarat homogen secara tepat dan terukur (unit 14.5).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip memeriksa syarat batas dalam konteks latihan syarat homogen, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada memeriksa syarat batas adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang latihan syarat homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk domain dua dimensi persegi, pisahkan dua tahap: pertama peubah x dan y, kemudian padukan dua indeks m dan n pada memeriksa syarat batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.5: Menguji diferensiasi suku-demi-suku deret panas untuk t positif: faktor e⁻ⁿ²ᵏᵗ meredam pertumbuhan pangkat n secara eksponensial (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memeriksa syarat batas menyiapkan pembaca menghadapi kajian kestabilan serta kewellposisan solusi di Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Pada memeriksa syarat batas, kesalahan faktor 2/L dalam rumus koefisien Fourier mengakibatkan amplitudo solusi meleset dua kali lipat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan syarat tak homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih teknik pergeseran fungsi tunak guna menyelesaikan masalah nilai batas tak homogen.</p>

  <details>
  <summary><h3>A. Soal panas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan soal panas pada bahasan latihan syarat tak homogen secara tepat dan terukur (unit 15.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip soal panas dalam konteks latihan syarat tak homogen, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi soal panas menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator latihan syarat tak homogen terpecah menjadi persamaan biasa (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret soal panas selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.1: Superposisi dua solusi terpisah u₁ dan u₂ tetap memenuhi PDP linear homogen dan syarat batas homogen tanpa mengubah konstanta pemisah (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan soal panas tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Konsep soal panas menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada soal panas ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

  <details>
  <summary><h3>B. Soal gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan soal gelombang pada bahasan latihan syarat tak homogen secara tepat dan terukur (unit 15.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip soal gelombang dalam konteks latihan syarat tak homogen, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal soal gelombang menggambarkan pola osilasi atau peluruhan tunggal yang mempertahankan bentuk ruang sepanjang waktu pada latihan syarat tak homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan fungsi tunak linear v(x) yang memenuhi batas tak homogen sehingga peubah baru w = u − v menjadi homogen pada soal gelombang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.2: Rasio amplitudo mode kedua terhadap mode pertama pada persamaan panas untuk k = 1, L = π, t = 1 menyusut sebanding e⁻³ ≈ 0,0498 (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Masalah nilai eigen Sturm–Liouville berbobot umum dibahas terpisah pada rumpun 07 sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Uraian soal gelombang melengkapi tabel kerja pemisahan variabel (Bab 12) agar siap digunakan pada latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Pada soal gelombang, kesalahan faktor 2/L dalam rumus koefisien Fourier mengakibatkan amplitudo solusi meleset dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis soal campuran pada bahasan latihan syarat tak homogen secara tepat dan terukur (unit 15.3).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip soal campuran dalam konteks latihan syarat tak homogen, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batas soal campuran menetapkan nilai fungsi (Dirichlet), turunan normal (Neumann), atau kombinasi linear (Robin) pada ujung domain latihan syarat tak homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian soal campuran dalam latihan syarat tak homogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.3: Koefisien deret sinus Fourier b_n = (2/L) ∫₀^L f(x) sin(nπx/L) dx memastikan data awal f(x) terproyeksi tepat ke basis ortogonal (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan soal campuran tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan soal campuran memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada soal campuran terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pembahasan pada bahasan latihan syarat tak homogen secara tepat dan terukur (unit 15.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip pembahasan dalam konteks latihan syarat tak homogen, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada pembahasan menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang latihan syarat tak homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode pembahasan yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.4: Pada tali yang dipetik di tengah dengan simpangan awal segitiga, seluruh mode harmonik genap memiliki amplitudo nol karena simetri tengah (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Cakupan pembahasan terbatas pada PDP linear homogen berdomain geometri sederhana; domain lengkung umum memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Kuasai pembahasan untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi pembahasan konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji mencatat hasil pada bahasan latihan syarat tak homogen secara tepat dan terukur (unit 15.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip mencatat hasil dalam konteks latihan syarat tak homogen, menautkan intuisi fisis dengan ketepatan matematis (Strauss, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi mencatat hasil menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator latihan syarat tak homogen terpecah menjadi persamaan biasa (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan fungsi tunak linear v(x) yang memenuhi batas tak homogen sehingga peubah baru w = u − v menjadi homogen pada mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.5: Persamaan panas u_t = u_xx pada (0, π) dengan u(0,t) = u(π,t) = 0 dan u(x,0) = sin x + 0,5 sin 3x menghasilkan u(π/2, 1) = e⁻¹ − 0,5 e⁻⁹ ≈ 0.3678 (Strauss, 2008).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Kuasai mencatat hasil untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi mencatat hasil konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita suhu pelat dengan tepi tetap</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan distribusi suhu tunak pelat persegi panjang dengan tepi bersuhu tetap.</p>

  <details>
  <summary><h3>A. Membaca masalah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan membaca masalah pada bahasan soal cerita suhu pelat dengan tepi tetap secara tepat dan terukur (unit 16.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip membaca masalah dalam konteks soal cerita suhu pelat dengan tepi tetap, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam membaca masalah merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain soal cerita suhu pelat dengan tepi tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan membaca masalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.1: Rasio amplitudo mode kedua terhadap mode pertama pada persamaan panas untuk k = 1, L = π, t = 1 menyusut sebanding e⁻³ ≈ 0,0498 (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membaca masalah tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan membaca masalah memadukan teori nilai eigen rumpun 07 dengan kebutuhan syarat batas PDP linear.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam membaca masalah: mencampur batas Dirichlet dan Neumann tanpa menyesuaikan batas integrasi keortogonalan.</p>
  </details>

  <details>
  <summary><h3>B. Memisah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji memisah pada bahasan soal cerita suhu pelat dengan tepi tetap secara tepat dan terukur (unit 16.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip memisah dalam konteks soal cerita suhu pelat dengan tepi tetap, menautkan intuisi fisis dengan ketepatan matematis (Haberman, 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi memisah menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator soal cerita suhu pelat dengan tepi tetap terpecah menjadi persamaan biasa (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian memisah dalam soal cerita suhu pelat dengan tepi tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.2: Pergeseran batas tak homogen bertahap pada persegi membagi soal menjadi jumlah empat masalah Laplace yang masing-masing hanya satu sisi taknol (Haberman, 2013).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Kuasai memisah untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Pada memisah, kesalahan faktor 2/L dalam rumus koefisien Fourier mengakibatkan amplitudo solusi meleset dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan menghitung pada bahasan soal cerita suhu pelat dengan tepi tetap secara tepat dan terukur (unit 16.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip menghitung dalam konteks soal cerita suhu pelat dengan tepi tetap, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak dalam menghitung merujuk pada bagian bebas waktu yang menyerap nilai batas tak homogen pada domain soal cerita suhu pelat dengan tepi tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian menghitung dalam soal cerita suhu pelat dengan tepi tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.3: Mode fundamental (n=1) pada persamaan panas meluruh sebesar e⁻¹, sedangkan mode ketiga (n=3) meluruh sebesar e⁻⁹ sehingga didominasi suku pertama (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel menghitung mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Uraian menghitung melengkapi tabel kerja pemisahan variabel (Bab 12) agar siap digunakan pada latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi menghitung konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji menyimpulkan pada bahasan soal cerita suhu pelat dengan tepi tetap secara tepat dan terukur (unit 16.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip menyimpulkan dalam konteks soal cerita suhu pelat dengan tepi tetap, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal menyimpulkan menggambarkan pola osilasi atau peluruhan tunggal yang mempertahankan bentuk ruang sepanjang waktu pada soal cerita suhu pelat dengan tepi tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi bentuk produk u = X(x)T(t) lalu bagi kedua ruas dengan XT agar peubah ruang dan waktu terpisah sempurna pada menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.4: Pergeseran batas tak homogen bertahap pada persegi membagi soal menjadi jumlah empat masalah Laplace yang masing-masing hanya satu sisi taknol (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pemrograman penjumlahan deret takhingga menjadi bagian cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Uraian menyimpulkan melengkapi tabel kerja pemisahan variabel (Bab 12) agar siap digunakan pada latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang suku konstanta A₀/2 saat menyelesaikan menyimpulkan bersyarat batas Neumann murni atau periodik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memisah peubah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan latihan memisah peubah pada bahasan soal cerita suhu pelat dengan tepi tetap secara tepat dan terukur (unit 16.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip latihan memisah peubah dalam konteks soal cerita suhu pelat dengan tepi tetap, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Keortogonalan pada topik latihan memisah peubah didefinisikan melalui hasil kali dalam integral ∫ X_m(x) X_n(x) dx = 0 untuk indeks berbeda m ≠ n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada latihan memisah peubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.5: Pada tali yang dipetik di tengah dengan simpangan awal segitiga, seluruh mode harmonik genap memiliki amplitudo nol karena simetri tengah (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Kajian latihan memisah peubah mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Kuasai latihan memisah peubah untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang suku konstanta A₀/2 saat menyelesaikan latihan memisah peubah bersyarat batas Neumann murni atau periodik.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan memeriksa syarat batas pada bahasan soal cerita suhu pelat dengan tepi tetap secara tepat dan terukur (unit 16.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa syarat batas dalam konteks soal cerita suhu pelat dengan tepi tetap, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi bagi memeriksa syarat batas mengizinkan penjumlahan kombinasi linear seluruh mode eigen agar dapat menyesuaikan data awal-batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan fungsi tunak linear v(x) yang memenuhi batas tak homogen sehingga peubah baru w = u − v menjadi homogen pada memeriksa syarat batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.6: Pada batang panas dengan ujung u(0,t) = 20 dan u(L,t) = 100, solusi tunak linear adalah v(x) = 20 + 80x/L sehingga w = u − v memenuhi syarat homogen (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa syarat batas mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Konsep memeriksa syarat batas menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam memeriksa syarat batas: mencampur batas Dirichlet dan Neumann tanpa menyesuaikan batas integrasi keortogonalan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir suku deret pertama</h2></summary>
<p><strong>Catatan:</strong> Bab ini menaksir perilaku asimtotik solusi difusi panas hanya dari suku eigen pertama berfrekuensi terendah.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji contoh pembanding pada bahasan menaksir suku deret pertama secara tepat dan terukur (unit 17.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip contoh pembanding dalam konteks menaksir suku deret pertama, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi bagi contoh pembanding mengizinkan penjumlahan kombinasi linear seluruh mode eigen agar dapat menyesuaikan data awal-batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan contoh pembanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.1: Syarat batas periodik pada cincin sepanjang 2π menghasilkan pasangan eigen cos(nx) dan sin(nx) dengan multiplisitas dua untuk setiap n positif (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pemrograman penjumlahan deret takhingga menjadi bagian cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman contoh pembanding menyiapkan pembaca menghadapi kajian kestabilan serta kewellposisan solusi di Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuang suku konstanta A₀/2 saat menyelesaikan contoh pembanding bersyarat batas Neumann murni atau periodik.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan memeriksa kewajaran pada bahasan menaksir suku deret pertama secara tepat dan terukur (unit 17.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip memeriksa kewajaran dalam konteks menaksir suku deret pertama, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi memeriksa kewajaran menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator menaksir suku deret pertama terpecah menjadi persamaan biasa (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan deret awal dengan fungsi eigen X_m(x) dan integralkan sepanjang domain guna mengisolasi koefisien ke-m pada memeriksa kewajaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.2: Syarat kompatibilitas pada persamaan Laplace dengan seluruh batas Neumann murni menuntut integral fluks keliling ∮ ∂u/∂n ds bernilai nol (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Cakupan memeriksa kewajaran terbatas pada PDP linear homogen berdomain geometri sederhana; domain lengkung umum memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Hasil memeriksa kewajaran menjelaskan peluruhan mode tinggi yang dimanfaatkan saat menaksir suku pertama di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi memeriksa kewajaran konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan menyimpulkan pada bahasan menaksir suku deret pertama secara tepat dan terukur (unit 17.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip menyimpulkan dalam konteks menaksir suku deret pertama, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi menyimpulkan menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator menaksir suku deret pertama terpecah menjadi persamaan biasa (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga tanda parameter pemisah (λ negatif, nol, positif) secara berurutan guna memastikan tidak ada mode menyimpulkan yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.3: Superposisi dua solusi terpisah u₁ dan u₂ tetap memenuhi PDP linear homogen dan syarat batas homogen tanpa mengubah konstanta pemisah (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel menyimpulkan mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Kuasai menyimpulkan untuk menghindari jebakan konstanta pemisah dan batas tak homogen yang diulas di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di menyimpulkan ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun mencatat hasil pada bahasan menaksir suku deret pertama secara tepat dan terukur (unit 17.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip mencatat hasil dalam konteks menaksir suku deret pertama, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batas mencatat hasil menetapkan nilai fungsi (Dirichlet), turunan normal (Neumann), atau kombinasi linear (Robin) pada ujung domain menaksir suku deret pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung substitusi batas pada ujung kiri dan kanan serta syarat awal t = 0 setelah deret mencatat hasil selesai disusun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.4: Pada membran persegi [0,a] × [0,b] dengan tepi tetap, frekuensi mode ganda (m,n) memenuhi ω_mn = cπ √((m/a)² + (n/b)²) (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Cakupan mencatat hasil terbatas pada PDP linear homogen berdomain geometri sederhana; domain lengkung umum memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Konsep mencatat hasil menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada mencatat hasil terjadi saat menerapkan superposisi langsung pada masalah bersyarat batas tak homogen.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi memeriksa syarat batas pada bahasan menaksir suku deret pertama secara tepat dan terukur (unit 17.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip memeriksa syarat batas dalam konteks menaksir suku deret pertama, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batas memeriksa syarat batas menetapkan nilai fungsi (Dirichlet), turunan normal (Neumann), atau kombinasi linear (Robin) pada ujung domain menaksir suku deret pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan memeriksa syarat batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.5: Pada batang panas dengan ujung u(0,t) = 20 dan u(L,t) = 100, solusi tunak linear adalah v(x) = 20 + 80x/L sehingga w = u − v memenuhi syarat homogen (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Analisis kewellposisan dan ketergantungan kontinu data awal-batas dilanjutkan secara khusus di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Materi memeriksa syarat batas menguatkan kerangka Bab 16 dan langsung dipakai pada prosedur evaluasi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deret solusi memeriksa syarat batas konvergen mulus di titik lompatan data awal tanpa mempertimbangkan fenomena Gibbs keliru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus getaran membran persegi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup buku dengan kajian kasus getaran membran persegi panjang dan frekuensi dasar harmoniknya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi membaca data pada bahasan kajian kasus getaran membran persegi secara tepat dan terukur (unit 18.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip membaca data dalam konteks kajian kasus getaran membran persegi, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi batas membaca data menetapkan nilai fungsi (Dirichlet), turunan normal (Neumann), atau kombinasi linear (Robin) pada ujung domain kajian kasus getaran membran persegi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral koefisien dengan integrasi parsial bertahap dan pisahkan kasus indeks ganjil serta genap saat mengerjakan membaca data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.1: Syarat kompatibilitas pada persamaan Laplace dengan seluruh batas Neumann murni menuntut integral fluks keliling ∮ ∂u/∂n ds bernilai nol (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan variabel membaca data mengasumsikan koefisien fisis (difusivitas k atau cepat rambat c) bernilai konstan positif.</p>
  <h4>Keterkaitan</h4><p>Uraian membaca data melengkapi tabel kerja pemisahan variabel (Bab 12) agar siap digunakan pada latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan membaca data Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan menyelesaikan pada bahasan kajian kasus getaran membran persegi secara tepat dan terukur (unit 18.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip menyelesaikan dalam konteks kajian kasus getaran membran persegi, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ pada menyelesaikan adalah parameter pemisah yang memungkinkan solusi taktrivial bagi masalah nilai batas ruang kajian kasus getaran membran persegi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi bentuk produk u = X(x)T(t) lalu bagi kedua ruas dengan XT agar peubah ruang dan waktu terpisah sempurna pada menyelesaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.2: Superposisi dua solusi terpisah u₁ dan u₂ tetap memenuhi PDP linear homogen dan syarat batas homogen tanpa mengubah konstanta pemisah (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Cakupan menyelesaikan terbatas pada PDP linear homogen berdomain geometri sederhana; domain lengkung umum memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Konsep menyelesaikan menyambungkan dasar pemisahan ruang-waktu menuju perhitungan koefisien ortogonal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan menyelesaikan Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan menyimpulkan pada bahasan kajian kasus getaran membran persegi secara tepat dan terukur (unit 18.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip menyimpulkan dalam konteks kajian kasus getaran membran persegi, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi menyimpulkan menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator kajian kasus getaran membran persegi terpecah menjadi persamaan biasa (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian menyimpulkan dalam kajian kasus getaran membran persegi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.3: Mode fundamental (n=1) pada persamaan panas meluruh sebesar e⁻¹, sedangkan mode ketiga (n=3) meluruh sebesar e⁻⁹ sehingga didominasi suku pertama (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyimpulkan tidak mencakup transformasi Fourier kontinu pada seluruh garis real tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Materi menyimpulkan menguatkan kerangka Bab 17 dan langsung dipakai pada prosedur evaluasi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat kompatibilitas fluks batas nol saat mengerjakan menyimpulkan Laplace Neumann membuat solusi tidak ada.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan menyusun laporan pada bahasan kajian kasus getaran membran persegi secara tepat dan terukur (unit 18.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip menyusun laporan dalam konteks kajian kasus getaran membran persegi, menautkan intuisi fisis dengan ketepatan matematis (Evans, 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi menyusun laporan menyatakan solusi dalam bentuk perkalian fungsi satu variabel agar operator kajian kasus getaran membran persegi terpecah menjadi persamaan biasa (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk domain dua dimensi persegi, pisahkan dua tahap: pertama peubah x dan y, kemudian padukan dua indeks m dan n pada menyusun laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.4: Menguji diferensiasi suku-demi-suku deret panas untuk t positif: faktor e⁻ⁿ²ᵏᵗ meredam pertumbuhan pangkat n secara eksponensial (Evans, 2010).</p>
  <h4>Batas Cakupan</h4><p>Kajian menyusun laporan mengasumsikan teorema kelengkapan deret Fourier dari cabang Calculus Buku 34 sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Hasil menyusun laporan menjelaskan peluruhan mode tinggi yang dimanfaatkan saat menaksir suku pertama di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di menyusun laporan ialah langsung mengasumsikan λ positif tanpa memeriksa apakah λ = 0 merupakan nilai eigen.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi mencatat hasil pada bahasan kajian kasus getaran membran persegi secara tepat dan terukur (unit 18.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menguji prinsip mencatat hasil dalam konteks kajian kasus getaran membran persegi, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi seragam pada mencatat hasil menjamin jumlah parsial deret mendekati solusi sejati secara merata di seluruh selang kajian kasus getaran membran persegi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jumlah parsial N suku dan bandingkan galat potongan terhadap toleransi ε guna memvalidasi ketelitian mencatat hasil dalam kajian kasus getaran membran persegi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.5: Pada persamaan Laplace dalam cakram berjari-jari R, pemisahan kutub menghasilkan suku rⁿ cos(nθ) dan rⁿ sin(nθ) yang berhingga di pusat (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Efek nonlinier pada persamaan panas atau gelombang tidak dibahas dalam kerangka linear mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Pemahaman mencatat hasil menyiapkan pembaca menghadapi kajian kestabilan serta kewellposisan solusi di Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering muncul pada mencatat hasil ketika tanda minus di persamaan ruang X″ = −λX tertukar menjadi positif.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Evans, L. C. (2010). <em>Partial Differential Equations</em> (Edisi ke-2, Graduate Studies in Mathematics, Vol. 19). Providence, RI: American Mathematical Society.</li>
<li>Haberman, R. (2013). <em>Applied Partial Differential Equations with Fourier Series and Boundary Value Problems</em> (Edisi ke-5). Boston, MA: Pearson.</li>
<li>Strauss, W. A. (2008). <em>Partial Differential Equations: An Introduction</em> (Edisi ke-2). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Teschl, G. (2009). <em>Ordinary Differential Equations and Dynamical Systems</em> (Graduate Studies in Mathematics, Vol. 140). Providence, RI: American Mathematical Society.</li>
</ul>
