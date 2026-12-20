<h1>Stabilitas Lyapunov dan Kestabilan Asimptotik</h1>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Batas Cakupan:</strong> fungsi Lyapunov, kestabilan dalam pengertian keseluruhan serta asimptotik, dan fungsi energi untuk sistem mekanis; linearisasi serta teorema Hartman-Grobman menjadi milik Buku 22, kekacauan serta atraktornya menjadi milik Buku 26, stabilitas sistem linier kekonstanan menjadi milik Buku 21.</p>

<details>
<summary><h2>Bab 1: Gagasan kestabilan menurut Lyapunov</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan inti kestabilan dalam pengertian Lyapunov tanpa harus mencari solusi eksplisit persamaan diferensial nonlinier.</p>

  <details>
  <summary><h3>A. Solusi tetap dekat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi epsilon-delta kestabilan Lyapunov bagi titik seimbang x* = 0 (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk setiap &epsilon; &gt; 0, ada &delta;(&epsilon;) &gt; 0 sehingga ||x(0)|| &lt; &delta; menjamin ||x(t)|| &lt; &epsilon; untuk semua t &ge; 0</li>
    <li>Bukan sekadar memeriksa batas saat t &rarr; &infin;</li>
    <li>Menjaga solusi tidak keluar jauh di waktu antara</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas Lyapunov menangkap gagasan sederhana: gangguan awal yang cukup kecil menghasilkan tanggapan yang tetap kecil sepanjang waktu t &ge; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi bola awal berjari-jari &delta; dan bola aman berjari-jari &epsilon; pada bidang fase.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator harmonik x&prime; = y, y&prime; = &minus;x, lingkaran x<sup>2</sup> + y<sup>2</sup> = r<sup>2</sup> invarian sehingga untuk setiap &epsilon; &gt; 0 cukup dipilih &delta; = &epsilon;. Latihan: jika lintasan berawal di dalam bola &delta; tetapi sempat melonjak keluar melewati &epsilon; sebelum kembali ke 0, apakah syarat Lyapunov terpenuhi? (Kunci: tidak untuk pasangan (&epsilon;, &delta;) tersebut; harus dicari &delta; yang lebih kecil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sistem otonom C<sup>1</sup> dengan titik seimbang digeser ke titik asal x* = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh definisi Bab 2 sampai Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kestabilan Lyapunov dengan keharusan solusi menuju tepat nol saat t &rarr; &infin;.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tiga perilaku dasar sistem planar: stabil tak asimptotik, stabil asimptotik, dan tak stabil (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat murni x&prime; = &minus;y, y&prime; = x (stabil Lyapunov, tidak asimptotik)</li>
    <li>Osilator teredam x&prime; = y, y&prime; = &minus;x &minus; y (stabil asimptotik)</li>
    <li>Pelana x&prime; = x, y&prime; = &minus;y (tak stabil)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga contoh linier ini menjadi tolok ukur visual untuk membaca seluruh kasus nonlinier yang dianalisis dengan fungsi Lyapunov.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati jarak radial r(t) = &radic;(x(t)<sup>2</sup> + y(t)<sup>2</sup>) untuk t &ge; 0 pada ketiga sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pusat murni r(t) = r<sub>0</sub> (konstan, &delta; = &epsilon;). Pada pelana, mulai dari (&delta;/2, 0) solusi tumbuh x(t) = (&delta;/2)e<sup>t</sup> sehingga pasti keluar melewati &epsilon; berapa pun kecilnya &delta;. Latihan: manakah dari ketiga sistem yang memenuhi lim<sub>t&rarr;&infin;</sub> r(t) = 0? (Kunci: hanya osilator teredam.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh dipilih sederhana agar kontras tiga definisi langsung jelas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemisahan tajam di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut pusat murni x&prime; = &minus;y, y&prime; = x sebagai sistem yang tak stabil karena solusinya tidak meluruh ke 0.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah ketidaksamaan kestabilan Lyapunov berlaku untuk semua t &ge; 0 dengan menguji solusi yang tumbuh sementara (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sistem miring x&prime; = &minus;x + 10y, y&prime; = &minus;y: jarak r(t) dapat membesar sesaat</li>
    <li>Tetap stabil Lyapunov karena puncak maksimum sebanding dengan ||x(0)||</li>
    <li>Pemilihan &delta; = &epsilon;/M untuk faktor lonjakan M &gt; 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas Lyapunov tidak menuntut jarak radial r(t) turun monoton; cukup ada faktor pengali terbatas M sehingga ||x(t)|| &le; M||x(0)||.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan batas lonjakan sementara maksimum terhadap nilai &epsilon; target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila suatu sistem stabil memiliki batas lonjakan sementara ||x(t)|| &le; 5||x(0)||, maka untuk menjamin ||x(t)|| &lt; 0,5 cukup pilih &delta; = 0,5/5 = 0,1. Latihan: bila &epsilon; = 1 dan M = 4, berapakah &delta; yang aman? (Kunci: &delta; = 1/4 = 0,25.)</p>

  <h4>Batas Cakupan</h4>
  <p>Memperjelas mengapa kita butuh fungsi Lyapunov berbentuk elips, bukan selalu lingkaran.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung catatan matriks tak simetris dari Buku 22 Bab 17E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak sebuah sistem sebagai tak stabil hanya karena r&prime;(0) &gt; 0 pada sebagian titik.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan metode langsung Lyapunov dibandingkan pencarian solusi eksplisit maupun linearisasi (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak perlu menyelesaikan persamaan diferensial secara eksplisit</li>
    <li>Tetap bekerja saat linearisasi gagal (titik non-hiperbolik)</li>
    <li>Dapat menaksir daerah tarikan global atau berhingga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ide jenius Lyapunov adalah memantau naik-turunnya suatu besaran energi buatan V(x) di sepanjang lintasan tanpa pernah menghitung x(t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan turunan rantai V&prime;(x) = &nabla;V(x) &middot; f(x) untuk menguji apakah solusi selalu meluncur menuruni permukaan V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika permukaan V berbentuk mangkuk menghadap ke atas dengan dasar di (0, 0) dan V&prime; &le; 0 di seluruh mangkuk, tidak ada lintasan pun yang dapat memanjat keluar dari batas V = c. Latihan: apa yang terjadi bila pada kasus non-hiperbolik linearisasi gagal? (Kunci: metode langsung Lyapunov tetap dapat membuktikan stabilitas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Peta konsep pengantar sebelum definisi formal fungsi Lyapunov Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan dari Buku 22 (linearisasi).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira metode langsung Lyapunov memerlukan penyelesaian ODE secara numerik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menerka fungsi energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerka kandidat fungsi Lyapunov kuadratik paling sederhana V(x, y) = ax<sup>2</sup> + by<sup>2</sup> bagi sistem planar dasar (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih koefisien a &gt; 0, b &gt; 0 agar suku silang xy saling hapus dalam V&prime;</li>
    <li>Contoh pada x&prime; = &minus;y, y&prime; = 2x</li>
    <li>Hasil: V = 2x<sup>2</sup> + y<sup>2</sup> memberi V&prime; = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyelaraskan rasio koefisien a/b tepat untuk membatalkan suku silang adalah teknik konstruksi Lyapunov paling mendasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung V&prime; = 2axf + 2byg lalu pilih a dan b positif yang melenyapkan suku xy.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x&prime; = &minus;y, y&prime; = 2x: V&prime; = &minus;2axy + 4bxy = (4b &minus; 2a)xy. Pilih b = 1, a = 2 sehingga V = 2x<sup>2</sup> + y<sup>2</sup> dan V&prime; = 0 (elips invarian!). Latihan: cari rasio a/b untuk sistem x&prime; = &minus;3y, y&prime; = x. (Kunci: &minus;6a + 2b = 0 memberi a/b = 1/3, misalnya V = x<sup>2</sup> + 3y<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada fungsi diagonal kuadratik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan konstruksi Bab 6 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih a atau b negatif sehingga V tidak berbentuk mangkuk definit positif.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa definisi orbital turunan fungsi V sepanjang lintasan x&prime; = f(x) tanpa menyelesaikan ODE (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan rantai: d/dt V(x(t), y(t)) = V<sub>x</sub> x&prime; + V<sub>y</sub> y&prime; = V<sub>x</sub>f(x, y) + V<sub>y</sub>g(x, y)</li>
    <li>Hanya bergantung pada posisi (x, y) dan ruas kanan sistem</li>
    <li>Hasil berupa fungsi skalar V&#775;(x, y)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Turunan orbital adalah hasil kali titik antara gradien permukaan &nabla;V dan medan vektor kecepatan f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung V<sub>x</sub> dan V<sub>y</sub> secara terpisah, kalikan dengan f dan g, lalu jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk V(x, y) = x<sup>2</sup> + y<sup>2</sup> pada sistem x&prime; = &minus;x<sup>3</sup>, y&prime; = &minus;y<sup>3</sup>: V&#775; = 2x(&minus;x<sup>3</sup>) + 2y(&minus;y<sup>3</sup>) = &minus;2(x<sup>4</sup> + y<sup>4</sup>) &lt; 0 untuk semua (x, y) &ne; (0, 0). Latihan: hitung V&#775; untuk V = x<sup>2</sup> + y<sup>2</sup> pada x&prime; = y, y&prime; = &minus;x. (Kunci: 2xy + 2y(&minus;x) = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Digunakan berulang kali pada hampir seluruh bab Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan teknis inti Bab 4 sampai Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan V terhadap t secara parsial lalu menyimpulkan V&#775; = 0 karena t tidak muncul eksplisit di V.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kestabilan dan kestabilan asimptotik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas antara kestabilan Lyapunov (tetap dekat), keterarikan (menuju nol), dan kestabilan asimptotik (keduanya sekaligus).</p>

  <details>
  <summary><h3>A. Beda keduanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan definisi stabil Lyapunov, atraktif, dan stabil asimptotik (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabil Lyapunov: solusi dekat tetap dekat untuk semua t &ge; 0</li>
    <li>Atraktif: ada r &gt; 0 sehingga ||x(0)|| &lt; r menjamin lim<sub>t&rarr;&infin;</sub> x(t) = 0</li>
    <li>Stabil asimptotik: stabil Lyapunov sekaligus atraktif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perlu ditekankan bahwa sifat atraktif saja belum otomatis menjamin stabilitas Lyapunov bila terdapat lintasan yang memutar sangat jauh sebelum kembali ke nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji dua syarat terpisah saat mengklaim kestabilan asimptotik: keterbatasan seragam &epsilon;-&delta; dan limit menuju nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem pendulum teredam di posisi bawah (0, 0), solusi tetap dekat sekaligus meluruh menuju (0, 0), sehingga stabil asimptotik. Pada pendulum tanpa gesekan di (0, 0), solusi tetap dekat tetapi tidak meluruh ke 0 (stabil Lyapunov saja). Latihan: bila sebuah sistem stabil Lyapunov dan memenuhi lim<sub>t&rarr;&infin;</sub> x(t) = 0 di dekat asal, apa statusnya? (Kunci: stabil asimptotik.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi lokal di sekitar titik seimbang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembeda awal Bab 1B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sebuah titik stabil asimptotik hanya dengan memeriksa V&#775; &le; 0.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis perbedaan laju peluruhan antara sistem stabil asimptotik eksponensial dan aljabar (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksponensial: x&prime; = &minus;x memberi x(t) = x<sub>0</sub>e<sup>&minus;t</sup></li>
    <li>Aljabar (non-eksponensial): x&prime; = &minus;x<sup>3</sup> memberi x(t) = x<sub>0</sub>/&radic;(1 + 2x<sub>0</sub><sup>2</sup>t)</li>
    <li>Keduanya stabil asimptotik global, tetapi laju peluruhannya berbeda drastis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas asimptotik tidak selalu berarti peluruhan cepat eksponensial; titik non-hiperbolik biasanya meluruh lambat secara aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan waktu yang dibutuhkan untuk turun dari x<sub>0</sub> = 1 ke x = 0,1 pada kedua sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x&prime; = &minus;x: t = ln 10 &approx; 2,30 s. Pada x&prime; = &minus;x<sup>3</sup>: 1 + 2t = 100 memberi t = 49,5 s (lebih dari 20 kali lebih lambat!). Latihan: berapa waktu untuk turun dari x<sub>0</sub> = 1 ke x = 0,5 pada x&prime; = &minus;x<sup>3</sup>? (Kunci: 1 + 2t = 4 memberi t = 1,5 s.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh skalar untuk menonjolkan kontras laju peluruhan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kestabilan non-hiperbolik Buku 22 dengan Lyapunov.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua titik stabil asimptotik memiliki waktu relaksasi eksponensial.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa contoh terkenal titik yang atraktif tetapi tidak stabil Lyapunov (kurva homoklinik pada lingkaran) (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada lingkaran satuan &theta;&prime; = 1 &minus; cos &theta;, titik &theta; = 0 adalah titik seimbang</li>
    <li>Semua lintasan dari &theta; &gt; 0 berjalan memutari seluruh lingkaran hingga kembali ke 0</li>
    <li>Dari dekat &theta; = 0<sup>+</sup>, solusi menjauh sampai &pi; sebelum kembali: gagal syarat &epsilon;-&delta;!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh ini membuktikan secara geometris mengapa definisi stabil asimptotik wajib mensyaratkan stabil Lyapunov di samping atraktivitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil &epsilon; = 0,5 rad; uji apakah gangguan awal sekecil &theta;(0) = 0,001 rad tetap berada di dalam |&theta;(t)| &lt; 0,5 untuk semua t &ge; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena &theta;&prime; = 1 &minus; cos &theta; &gt; 0 untuk semua &theta; &isin; (0, 2&pi;), lintasan pasti melewati &theta; = &pi; sebelum kembali ke 2&pi; &equiv; 0, sehingga syarat &epsilon;-&delta; gagal! Latihan: apakah titik &theta; = 0 tersebut bersifat atraktif pada lingkaran? (Kunci: ya, karena lim<sub>t&rarr;&infin;</sub> &theta;(t) = 2&pi; &equiv; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Satu contoh tandingan klasik untuk memperjelas teori.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan ketatnya syarat dalam definisi Bab 2A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sifat atraktif saja sudah cukup untuk menyimpulkan stabil asimptotik.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum hierarki status kestabilan titik seimbang dari terlemah hingga terkuat (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tak stabil (gagal syarat &epsilon;-&delta;)</li>
    <li>Stabil Lyapunov (tetap dekat, contoh: pusat murni)</li>
    <li>Stabil asimptotik (tetap dekat + menuju nol) dan stabil eksponensial (peluruhan &le; Ce<sup>&minus;&alpha;t</sup>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki ini menentukan jenis jaminan yang dapat diklaim sesuai tanda V&#775; yang berhasil ditemukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Posisikan setiap hasil uji V pada tingkat tertinggi yang terbukti oleh teorema, jangan melampauinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika V definit positif dan V&#775; = 0, tingkat yang terbukti adalah Stabil Lyapunov. Jika V&#775; definit negatif, tingkatnya naik menjadi Stabil Asimptotik. Latihan: apakah setiap titik yang stabil eksponensial pasti juga stabil asimptotik? (Kunci: ya, karena Ce<sup>&minus;&alpha;t</sup> &rarr; 0 saat t &rarr; &infin;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi dipakai konsisten sampai Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi struktur kolom kesimpulan pada tabel Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim stabil eksponensial dari x&prime; = &minus;x<sup>3</sup>.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi tanda V&#775; untuk membedakan stabil Lyapunov (V&#775; &le; 0) dari stabil asimptotik (V&#775; negatif) pada contoh konkret (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V = x<sup>2</sup> + y<sup>2</sup> pada x&prime; = &minus;y, y&prime; = x memberi V&#775; = 0 (stabil Lyapunov)</li>
    <li>V = x<sup>2</sup> + y<sup>2</sup> pada x&prime; = &minus;y &minus; x<sup>3</sup>, y&prime; = x &minus; y<sup>3</sup> memberi V&#775; = &minus;2(x<sup>4</sup> + y<sup>4</sup>) &lt; 0 (stabil asimptotik)</li>
    <li>Kasus semi-definit negatif V&#775; = &minus;y<sup>2</sup> membutuhkan prinsip invariansi LaSalle</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan antara tanda &le; 0 dan &lt; 0 ketat adalah kunci pemisah antara teorema stabilitas biasa dan teorema stabilitas asimptotik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah ada titik selain (0, 0) yang membuat V&#775;(x, y) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V&#775; = &minus;2(x<sup>4</sup> + y<sup>4</sup>), persamaan V&#775; = 0 hanya dipenuhi di (0, 0) (definit negatif ketat!). Sebaliknya, pada V&#775; = &minus;2y<sup>2</sup>, seluruh sumbu x membuat V&#775; = 0 (semi-definit negatif). Latihan: uji apakah V&#775; = &minus;x<sup>2</sup> &minus; y<sup>4</sup> definit negatif di R<sup>2</sup>. (Kunci: ya, karena keduanya tak negatif dan hanya nol bersamaan di (0, 0).)</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip LaSalle dibahas sebagai pengayaan pada Bab 4 dan Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat formal fungsi Lyapunov di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap V&#775; = &minus;y<sup>2</sup> definit negatif di seluruh bidang (x, y).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Fungsi Lyapunov</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan syarat formal fungsi Lyapunov: definit positif lokal, terdiferensialkan kontinu, serta cara membedakan fungsi definit positif dari semi-definit dan tak tentu.</p>

  <details>
  <summary><h3>A. Definisi dan syarat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat lengkap fungsi definit positif V(x, y) di sekitar (0, 0) (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V(0, 0) = 0</li>
    <li>V(x, y) &gt; 0 untuk setiap (x, y) &ne; (0, 0) dalam domain D</li>
    <li>V terdiferensialkan kontinu (C<sup>1</sup>) di D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara geometris, grafik fungsi definit positif membentuk mangkuk cekung sempurna dengan satu titik dasar terendah tepat di (0, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat V(0, 0) = 0 terlebih dahulu, lalu buktikan ketaksamaan V(x, y) &gt; 0 untuk semua titik lain di D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>V(x, y) = x<sup>2</sup> + 2y<sup>2</sup> definit positif di seluruh R<sup>2</sup>. Sebaliknya, V(x, y) = x<sup>2</sup> hanya semi-definit positif karena bernilai 0 di sepanjang sumbu y (x = 0, y &ne; 0). Latihan: tentukan apakah V(x, y) = x<sup>2</sup> + (x &minus; y)<sup>2</sup> definit positif di R<sup>2</sup>. (Kunci: ya, karena nol hanya jika x = 0 dan x &minus; y = 0, yaitu (0, 0).)</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk sistem tiga peubah, definisi sama berlaku pada bola terbuka di R<sup>3</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak sebelum teorema uji Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira V(x, y) = (x + y)<sup>2</sup> definit positif padahal bernilai nol sepanjang garis y = &minus;x.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan empat jenis sifat tanda fungsi skalar: definit positif, semi-definit positif, definit negatif, dan tak tentu (indefinite) (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definit positif: x<sup>2</sup> + y<sup>4</sup></li>
    <li>Semi-definit positif: (x &minus; y)<sup>2</sup></li>
    <li>Tak tentu: x<sup>2</sup> &minus; y<sup>2</sup> atau x<sup>2</sup> + y<sup>3</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tak tentu memiliki bukit positif sekaligus lembah negatif tepat di sebelah titik asal sehingga tidak dapat dipakai membuktikan kestabilan Lyapunov.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tanda sepanjang sumbu x, sumbu y, dan garis diagonal y = &plusmn;x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V(x, y) = x<sup>2</sup> + y<sup>3</sup>: di (0, y) untuk y &gt; 0 bernilai positif, tetapi untuk y &lt; 0 bernilai y<sup>3</sup> &lt; 0 (negatif!), sehingga tak tentu. Latihan: golongkan V(x, y) = &minus;x<sup>2</sup> &minus; 3y<sup>2</sup>. (Kunci: definit negatif.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fungsi polinomial dan trigonometri sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kolom pemeriksaan tabel Bab 12D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima V = x<sup>2</sup> + y<sup>3</sup> sebagai definit positif hanya karena pangkat x genap.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa sifat definit positif lokal pada fungsi trigonometri seperti V(x, y) = (1 &minus; cos x) + (1/2)y<sup>2</sup> (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di (0, 0): V(0, 0) = 0</li>
    <li>Untuk |x| &lt; 2&pi; (atau |x| &lt; &pi;): 1 &minus; cos x &gt; 0 bila x &ne; 0</li>
    <li>Lokal definit positif meski tidak global (bernilai 0 lagi di x = &plusmn;2&pi;)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak fungsi energi fisis bersifat definit positif hanya secara lokal pada domain terbatas D, bukan di seluruh R<sup>2</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan domain terbuka D terbesar di sekitar (0, 0) tempat tidak ada titik nol lain dari V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V = (1 &minus; cos x) + (1/2)y<sup>2</sup>, titik nol berikutnya di sumbu x muncul di x = &plusmn;2&pi;; titik pelana energi berada di x = &plusmn;&pi; dengan nilai V = 2. Latihan: berapakah nilai V di titik (0, 2)? (Kunci: 0 + (1/2)(4) = 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Domain lokal ini dipakai langsung pada model pendulum Bab 6 dan 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan konsep daerah tarikan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap energi pendulum definit positif secara global di seluruh R<sup>2</sup>.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum hubungan kurva tingkat V(x, y) = c dengan lingkungan tertutup di sekitar titik asal (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk fungsi definit positif dan c kecil positif, himpunan {V(x, y) &le; c} berbentuk daerah kompak tertutup mengelilingi (0, 0)</li>
    <li>Syarat radial tak terbatas (radially unbounded): V(x) &rarr; &infin; saat ||x|| &rarr; &infin;</li>
    <li>Menjamin kurva tingkat tertutup untuk semua c &gt; 0 (penting bagi kestabilan global)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebuah fungsi definit positif gagal radial tak terbatas, kurva tingkatnya bisa terbuka ke tak hingga sehingga gagal membuktikan kestabilan global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah lim<sub>||x||&rarr;&infin;</sub> V(x, y) = +&infin; di seluruh arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>V(x, y) = x<sup>2</sup>/(1 + x<sup>2</sup>) + y<sup>2</sup> definit positif di seluruh R<sup>2</sup> tetapi tidak radial tak terbatas karena saat x &rarr; &infin;, y = 0 nilainya terbatas di 1. Latihan: apakah V(x, y) = x<sup>2</sup> + y<sup>4</sup> radial tak terbatas? (Kunci: ya, karena saat x atau y membesar ke tak hingga, nilainya menuju +&infin;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dipakai ulang di Bab 9 (kestabilan global).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan ketajaman teorema kestabilan global.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan global hanya dari definit positif tanpa memeriksa sifat radial tak terbatas.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan sifat kandidat fungsi Lyapunov dalam format tiga cek (V(0)=0, definit positif + domain D, radial tak terbatas) (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis rumus V(x, y) secara eksplisit</li>
    <li>Cantumkan domain D tempat V definit positif</li>
    <li>Tandai Ya/Tidak untuk sifat radial tak terbatas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format tiga cek mencegah penggunaan fungsi yang melanggar domain sebelum menghitung turunan orbital.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan ketiga cek sebelum masuk ke perhitungan V&#775;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk V(x, y) = 2x<sup>2</sup> + 3y<sup>2</sup>: V(0, 0) = 0, definit positif di seluruh R<sup>2</sup>, radial tak terbatas (Ya). Latihan: bagaimana status V = (1 &minus; cos x) + (1/2)y<sup>2</sup> pada ketiga cek? (Kunci: V(0,0) = 0, definit positif lokal pada |x| &lt; 2&pi;, tidak radial tak terbatas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pendokumentasian untuk seluruh soal Bab 14–18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tiga kolom pertama tabel induk Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung V&#775; tanpa mencatat domain tempat V definit positif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Uji dengan turunan fungsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan teorema langsung Lyapunov untuk kestabilan dan kestabilan asimptotik serta pengayaan prinsip invariansi LaSalle bagi kasus semi-definit negatif.</p>

  <details>
  <summary><h3>A. Tanda turunan di sepanjang lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema langsung Lyapunov: V definit positif dan V&#775; &le; 0 menghasilkan stabil; V&#775; negatif menghasilkan stabil asimptotik (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: V(x) definit positif pada domain terbuka D memuat 0</li>
    <li>Syarat 2a: V&#775;(x) &le; 0 di D &rarr; titik asal stabil Lyapunov</li>
    <li>Syarat 2b: V&#775;(x) &lt; 0 untuk semua x &ne; 0 di D &rarr; titik asal stabil asimptotik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai V yang tidak pernah naik memagari solusi di dalam kurva tingkat V = c; bila V selalu turun ketat, solusi terpaksa meluncur sampai ke dasar mangkuk di (0, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung V&#775; = &nabla;V &middot; f, sederhanakan aljabarnya, lalu uji tanda di seluruh D kecuali (0, 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x&prime; = &minus;x<sup>3</sup> + 2y, y&prime; = &minus;x &minus; y<sup>3</sup>, pilih V = x<sup>2</sup> + 2y<sup>2</sup>: V&#775; = 2x(&minus;x<sup>3</sup> + 2y) + 4y(&minus;x &minus; y<sup>3</sup>) = &minus;2x<sup>4</sup> &minus; 4y<sup>4</sup> &lt; 0 untuk semua (x, y) &ne; (0, 0), membuktikan stabil asimptotik global! Latihan: berapa tanda V&#775; pada sistem tersebut di titik (1, 1)? (Kunci: &minus;2 &minus; 4 = &minus;6 &lt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sistem otonom C<sup>1</sup> berdimensi n.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teorema utama seluruh Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat V definit positif ketika mendapati V&#775; &lt; 0.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan prinsip invariansi LaSalle untuk membuktikan kestabilan asimptotik saat V&#775; hanya semi-definit negatif (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tentukan himpunan E = {(x, y) &isin; D : V&#775;(x, y) = 0}</li>
    <li>Periksa himpunan invarian terbesar M di dalam E (lintasan yang diam selamanya di E)</li>
    <li>Bila M hanya berisi {(0, 0)}, titik asal stabil asimptotik!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem mekanis berredaman, gesekan hanya bergantung pada kecepatan sehingga V&#775; = &minus;by<sup>2</sup> bernilai nol di seluruh sumbu posisi y = 0; LaSalle menyelamatkan bukti kestabilan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan syarat V&#775; = 0 ke dalam persamaan diferensial asli lalu cek apakah y(t) &equiv; 0 memaksa x(t) &equiv; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator teredam x&prime; = y, y&prime; = &minus;x &minus; y dengan V = (1/2)(x<sup>2</sup> + y<sup>2</sup>): V&#775; = &minus;y<sup>2</sup> &le; 0, sehingga E = {y = 0}. Bila lintasan tetap di y = 0, maka y&prime; = 0 memaksa &minus;x = 0 yakni x = 0. Jadi M = {(0, 0)}, terbukti stabil asimptotik! Latihan: gunakan argumen sama pada pendulum teredam x&prime; = y, y&prime; = &minus;sin x &minus; by (b positif) untuk |x| &lt; &pi;. (Kunci: y &equiv; 0 memberi sin x = 0, sehingga di |x| &lt; &pi; hanya x = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan LaSalle ditekankan pada domain kompak/terbatas tempat solusi terkurung.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai di Bab 6 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap E = {y = 0} otomatis membuat LaSalle gagal tanpa mengecek himpunan invarian M.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kasus saat LaSalle tidak menghasilkan {(0, 0)}, menandakan adanya titik seimbang atau siklus batas di dalam E (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: x&prime; = y, y&prime; = &minus;x &minus; y(1 &minus; x<sup>2</sup> &minus; y<sup>2</sup>) atau sistem dua keseimbangan</li>
    <li>Himpunan E memuat lebih dari satu lintasan invarian</li>
    <li>Solusi hanya dijamin mendekati M, bukan selalu (0, 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika di dalam E = {V&#775; = 0} terdapat seluruh kurva lingkaran invarian atau titik seimbang lain, solusi dapat berhenti di objek lain tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan persamaan E ke seluruh persamaan keadaan dan daftar semua solusi penuh yang tinggal di E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = &minus;y, y&prime; = x dengan V = x<sup>2</sup> + y<sup>2</sup>, V&#775; = 0 di seluruh bidang sehingga M adalah seluruh daerah tertutup {r &le; c}; tidak ada kesimpulan konvergensi ke (0, 0). Latihan: pada x&prime; = 0, y&prime; = &minus;y dengan V = x<sup>2</sup> + y<sup>2</sup>, apakah M hanya berisi (0, 0)? (Kunci: tidak, seluruh sumbu x adalah titik seimbang di E.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas sah penerapan prinsip LaSalle.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindarkan kesalahan logika di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan menuju (0, 0) padahal di dalam E masih ada titik seimbang lain.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan bukti kestabilan sistem non-hiperbolik murni menggunakan fungsi Lyapunov tanpa menyentuh Jacobian (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: x&prime; = &minus;y &minus; x<sup>3</sup>, y&prime; = x &minus; y<sup>3</sup></li>
    <li>Linearisasi memberi pusat palsu &lambda; = &plusmn;i (gagal)</li>
    <li>V = x<sup>2</sup> + y<sup>2</sup> memberi V&#775; = &minus;2(x<sup>4</sup> + y<sup>4</sup>) &lt; 0 (sukses global!)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh ini menyempurnakan kegagalan teorema Hartman-Grobman pada Buku 22 Bab 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis lengkap: V definit positif global, radial tak terbatas, dan V&#775; definit negatif global.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena tidak ada syarat kecilnya radius, titik (0, 0) bahkan terbukti stabil asimptotik global. Latihan: apakah bukti Lyapunov yang sama berhasil untuk x&prime; = &minus;y &minus; x<sup>5</sup>, y&prime; = x &minus; y<sup>5</sup>? (Kunci: ya, V&#775; = &minus;2(x<sup>6</sup> + y<sup>6</sup>) &lt; 0 untuk semua (x, y) &ne; (0, 0).)</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi bukti nyata kekuatan metode langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup persoalan tertunda dari Buku 22 Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menguji nilai eigen Jacobian untuk sistem yang jelas-jelas berorde kubik di nol.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menerka fungsi energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan koefisien fungsi V = ax<sup>2</sup> + by<sup>2</sup> untuk melenyapkan suku silang bertanda berlawanan pada sistem nonlinier (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem: x&prime; = &minus;x<sup>3</sup> + 3y, y&prime; = &minus;x &minus; y<sup>3</sup></li>
    <li>Uji V = ax<sup>2</sup> + by<sup>2</sup> memberi suku silang (6a &minus; 2b)xy</li>
    <li>Pilih a = 1, b = 3 agar V&#775; = &minus;2x<sup>4</sup> &minus; 6y<sup>4</sup> &lt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih rasio bobot a : b yang pas mengubah sistem tampak rumit menjadi turunan murni negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suku silang terlebih dahulu dan samakan koefisiennya dengan nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan a = 1, b = 3: V = x<sup>2</sup> + 3y<sup>2</sup> definit positif global, dan V&#775; = 2x(&minus;x<sup>3</sup> + 3y) + 6y(&minus;x &minus; y<sup>3</sup>) = &minus;2x<sup>4</sup> &minus; 6y<sup>4</sup> &lt; 0. Latihan: cari pasangan bilangan bulat positif (a, b) terkecil untuk x&prime; = &minus;x + 2y, y&prime; = &minus;5x &minus; y. (Kunci: 4a &minus; 10b = 0 memberi a = 5, b = 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada trik pembatalan suku silang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan latihan Bab 1E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan V = x<sup>2</sup> + y<sup>2</sup> secara kaku lalu terjebak pada suku silang +4xy yang tak tentu tandanya.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa suku campuran dalam V&#775; memakai ketaksamaan kuadrat sempurna (melengkapi kuadrat) (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: V&#775; = &minus;x<sup>2</sup> + 2xy &minus; 2y<sup>2</sup></li>
    <li>Ubah menjadi &minus;(x &minus; y)<sup>2</sup> &minus; y<sup>2</sup></li>
    <li>Terbukti definit negatif ketat!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melengkapi kuadrat adalah cara paling meyakinkan untuk membuktikan suatu polinomial kuadratik selalu negatif tanpa melompati logika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan suku x<sup>2</sup> dan xy ke bentuk kuadrat sempurna, lalu periksa tanda suku sisa y<sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V&#775; = &minus;x<sup>2</sup> + 2xy &minus; 2y<sup>2</sup> = &minus;[(x &minus; y)<sup>2</sup> + y<sup>2</sup>], nilai hanya nol bila y = 0 dan x &minus; y = 0, yaitu (0, 0). Latihan: uji tanda V&#775; = &minus;4x<sup>2</sup> + 4xy &minus; y<sup>2</sup>. (Kunci: &minus;(2x &minus; y)<sup>2</sup> &le; 0, hanya semi-definit negatif karena nol di garis y = 2x.)</p>

  <h4>Batas Cakupan</h4>
  <p>Akan diperluas menjadi kriteria Sylvester di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan verifikasi aljabar Bab 7 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan &minus;x<sup>2</sup> + 2xy &minus; 2y<sup>2</sup> tak tentu hanya karena ada suku +2xy positif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Uji ketidakstabilan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan teorema ketidakstabilan Lyapunov dan Chetaev untuk membuktikan bahwa suatu titik seimbang pasti tidak stabil ketika ada arah keluar energi positif.</p>

  <details>
  <summary><h3>A. Tanda turunan positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema ketidakstabilan Lyapunov: V(0) = 0, ada titik dengan V positif dekat 0, dan V&#775; definit positif lokal (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V tidak wajib definit positif; cukup bernilai positif pada beberapa titik di setiap bola dekat 0</li>
    <li>Bila V&#775;(x) definit positif di domain D, titik asal pasti tak stabil</li>
    <li>Versi Chetaev: cukup V&#775; &gt; 0 di dalam sektor terbuka tempat V &gt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika di suatu kantong terbuka tepat di dekat (0, 0) nilai V positif dan terus tumbuh ketat, setiap lintasan yang mulai di kantong itu pasti terdorong keluar menjauhi titik asal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari kandidat V sederhana (bahkan boleh tak tentu seperti V = xy) lalu pastikan V&#775; &gt; 0 di wilayah V &gt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = x + y<sup>2</sup>, y&prime; = y + x<sup>2</sup>, pilih V = x<sup>2</sup> + y<sup>2</sup>: V&#775; = 2x<sup>2</sup> + 2y<sup>2</sup> + 2xy(x + y) &gt; 0 untuk r cukup kecil, membuktikan titik asal tak stabil! Latihan: untuk x&prime; = 2x, y&prime; = &minus;y (pelana), apakah V = x<sup>2</sup> &minus; y<sup>2</sup> memenuhi syarat ketidakstabilan Chetaev? (Kunci: ya! Pada sektor |x| &gt; |y| bernilai V &gt; 0 dan V&#775; = 4x<sup>2</sup> + 2y<sup>2</sup> &gt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada domain lokal sekitar (0, 0).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji kestabilan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira V harus definit positif untuk dipakai membuktikan ketidakstabilan.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketidakstabilan sistem non-hiperbolik x&prime; = y + x<sup>3</sup>, y&prime; = &minus;x + y<sup>3</sup> memakai V = x<sup>2</sup> + y<sup>2</sup> (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Linearisasi memberi &lambda; = &plusmn;i (gagal)</li>
    <li>V = x<sup>2</sup> + y<sup>2</sup> memberi V&#775; = 2(x<sup>4</sup> + y<sup>4</sup>) &gt; 0</li>
    <li>Terbukti tak stabil global (bahkan spiral keluar)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengganti tanda negatif menjadi positif di suku kubik langsung membalik seluruh kesimpulan kestabilan dalam satu baris aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung V&#775; lalu periksa bahwa nilai V&#775; &gt; 0 untuk semua (x, y) &ne; (0, 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di seluruh R<sup>2</sup> selain asal, V&#775; = 2(x<sup>4</sup> + y<sup>4</sup>) &gt; 0 sehingga semua lintasan menjauh tanpa henti dari (0, 0). Latihan: uji ketidakstabilan x&prime; = x<sup>3</sup>, y&prime; = &minus;y di (0, 0) dengan V = x<sup>2</sup> &minus; y<sup>2</sup>. (Kunci: V&#775; = 2x<sup>4</sup> + 2y<sup>2</sup> &gt; 0, dan di (x, 0) bernilai V = x<sup>2</sup> &gt; 0, terbukti tak stabil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Melengkapi kasus Bab 4D.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan simetri antara teorema stabilitas dan ketidakstabilan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima bukti V&#775; = 2x<sup>4</sup> + 2y<sup>2</sup> &gt; 0 tanpa mengecek bahwa memang ada titik V &gt; 0 di dekat asal.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kasus sektor Chetaev pada titik pelana dengan contoh fungsi V = xy pada sistem x&prime; = y + x<sup>2</sup>, y&prime; = x + y<sup>2</sup> (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kuadran pertama (x &gt; 0, y &gt; 0): V = xy &gt; 0</li>
    <li>Turunan orbital: V&#775; = x(x + y<sup>2</sup>) + y(y + x<sup>2</sup>) = x<sup>2</sup> + y<sup>2</sup> + xy(x + y)</li>
    <li>Di kuadran pertama semua suku positif ketat sehingga V&#775; &gt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Chetaev jauh lebih luwes daripada versi Lyapunov karena hanya menuntut V&#775; &gt; 0 di dalam sektor V &gt; 0, bukan di seluruh bola.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan sektor terbuka U tempat V &gt; 0 dan batas V = 0, lalu uji tanda V&#775; murni di dalam U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada U = {x &gt; 0, y &gt; 0}, setiap suku pada V&#775; = x<sup>2</sup> + y<sup>2</sup> + x<sup>2</sup>y + xy<sup>2</sup> bernilai positif ketat, sehingga solusi yang mulai di dekat (0, 0) dalam kuadran I tidak bisa kembali ke 0 maupun menembus batas xy = 0. Latihan: apakah V = xy dapat bernilai positif di kuadran II? (Kunci: tidak, karena x &lt; 0 dan y &gt; 0 memberi xy &lt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Mengenalkan ide sektor Chetaev secara intuitif.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teorema Bab 5A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak V = xy karena bernilai negatif di kuadran II dan IV padahal teorema Chetaev membolehkannya.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum daftar kriteria cepat membedakan gagal mencari V dari bukti nyata ketidakstabilan (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan menemukan V sehingga V&#775; &le; 0 tidak membuktikan ketidakstabilan</li>
    <li>Ketidakstabilan hanya sah terbukti bila memenuhi teorema Lyapunov/Chetaev (atau Jacobian Re(&lambda;) &gt; 0)</li>
    <li>Satu kandidat V yang V&#775;-nya tak tentu belum memberi kesimpulan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan logika paling umum adalah mengira jika V = x<sup>2</sup> + y<sup>2</sup> menghasilkan V&#775; tak tentu, maka titik asal pasti tak stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan antara belum terbukti (uji tidak konklusif) dan terbukti tak stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = &minus;x + 10y, y&prime; = &minus;y, memilih V = x<sup>2</sup> + y<sup>2</sup> memberi V&#775; = &minus;2x<sup>2</sup> + 20xy &minus; 2y<sup>2</sup> (tak tentu!), padahal sistem sebenarnya stabil asimptotik (terbukti jika memakai V = x<sup>2</sup> + 50y<sup>2</sup>!). Latihan: apakah V&#775; tak tentu membuktikan titik asal tak stabil? (Kunci: tidak, bisa saja kandidat V-nya kurang cocok.)</p>

  <h4>Batas Cakupan</h4>
  <p>Disiplin logika penting bagi seluruh Bab 13 dan 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan peringatan ke Bab 13A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap satu kegagalan kandidat V = x<sup>2</sup> + y<sup>2</sup> sebagai bukti ketidakstabilan.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji bahwa V = x<sup>2</sup> + 50y<sup>2</sup> memang membuat sistem x&prime; = &minus;x + 10y, y&prime; = &minus;y stabil asimptotik global (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V&#775; = 2x(&minus;x + 10y) + 100y(&minus;y) = &minus;2x<sup>2</sup> + 20xy &minus; 100y<sup>2</sup></li>
    <li>Diskriminan kuadratik: b<sup>2</sup> &minus; 4ac = 400 &minus; 800 = &minus;400 &lt; 0</li>
    <li>Definit negatif ketat di seluruh R<sup>2</sup>!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh ini memperlihatkan bahwa mengubah skala sumbu y dengan faktor 50 mengubah turunan yang semula tampak tak stabil menjadi definit negatif ketat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis V&#775; sebagai &minus;[2(x &minus; 5y)<sup>2</sup> + 50y<sup>2</sup>] untuk memastikan tandanya tanpa ragu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek aljabar: &minus;2(x<sup>2</sup> &minus; 10xy + 25y<sup>2</sup>) &minus; 50y<sup>2</sup> = &minus;2x<sup>2</sup> + 20xy &minus; 100y<sup>2</sup> (identik!). Latihan: apakah V = x<sup>2</sup> + 25y<sup>2</sup> juga cukup membuat V&#775; definit negatif? (Kunci: V&#775; = &minus;2x<sup>2</sup> + 20xy &minus; 50y<sup>2</sup> = &minus;2[(x &minus; 5y)<sup>2</sup>] &le; 0, hanya semi-definit negatif sehingga tepat di batas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menyiapkan intuisi persamaan matriks Lyapunov Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok teori ketidakstabilan.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menguji ulang b<sup>2</sup> &minus; 4ac setelah mengganti bobot dari 1 ke 50.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Fungsi energi sistem mekanis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggunakan energi total mekanis (kinetik ditambah potensial) sebagai fungsi Lyapunov alami bagi sistem pegas nonlinier dan pendulum teredam.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun fungsi energi total E(x, y) = (1/2)my<sup>2</sup> + U(x) bagi sistem mekanis x&prime; = y, my&prime; = &minus;U&prime;(x) &minus; by (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi kinetik T = (1/2)my<sup>2</sup></li>
    <li>Energi potensial U(x) = &int;<sub>0</sub><sup>x</sup> g(s) ds sehingga U(0) = 0</li>
    <li>Turunan orbital energi: E&#775; = &minus;by<sup>2</sup> &le; 0 (laju disipasi daya gesekan!)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap sistem mekanis pasif dengan gesekan, energi total otomatis memenuhi syarat V&#775; &le; 0 karena gaya konservatif saling menghilangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E&#775; = U&prime;(x)x&prime; + my y&prime; lalu amati bagaimana suku U&prime;(x)y saling membatalkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pegas keras x&Prime; + bx&prime; + x + x<sup>3</sup> = 0 (m = 1, b &gt; 0): U(x) = (1/2)x<sup>2</sup> + (1/4)x<sup>4</sup>, E = (1/2)y<sup>2</sup> + (1/2)x<sup>2</sup> + (1/4)x<sup>4</sup> definit positif global, dan E&#775; = &minus;by<sup>2</sup> &le; 0. Dengan prinsip LaSalle, (0, 0) stabil asimptotik global! Latihan: berapa energi potensial untuk pegas x&Prime; + bx&prime; + x + 2x<sup>5</sup> = 0? (Kunci: U(x) = (1/2)x<sup>2</sup> + (1/3)x<sup>6</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sistem mekanis satu derajat kebebasan (2D di ruang fase).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisika klasik dengan teori Lyapunov Bab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menurunkan konstanta massa m saat menghitung E&#775; dari (1/2)my<sup>2</sup>.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan sifat definit positif lokal atau global dari fungsi energi berdasarkan bentuk sumur potensial U(x) (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Minimum lokal ketat U(x*) menghasilkan titik seimbang stabil</li>
    <li>Maksimum lokal U(x*) menghasilkan titik pelana tak stabil</li>
    <li>Contoh: pegas lunak x&Prime; + x &minus; x<sup>3</sup> = 0 punya sumur lokal pada |x| &lt; 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Geometri bukit dan lembah energi potensial U(x) langsung memetakan seluruh stabilitas mekanis tanpa satu pun matriks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan seluruh akar U&prime;(x) = 0 lalu cek tanda U&Prime;(x*) dan nilai penghalang tepi U(x<sub>b</sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pegas lunak U(x) = (1/2)x<sup>2</sup> &minus; (1/4)x<sup>4</sup>: titik asal x = 0 adalah minimum lokal (U&Prime;(0) = 1 &gt; 0) dan titik puncak berada di x = &plusmn;1 dengan tinggi penghalang U(&plusmn;1) = 1/4 = 0,25. Latihan: berapakah energi maksimum E agar benda tetap terperangkap di dalam sumur |x| &lt; 1? (Kunci: E &lt; 0,25.)</p>

  <h4>Batas Cakupan</h4>
  <p>Energi maksimum dihitung terhadap tinggi bukit terdekat.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk daerah tarikan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pegas lunak x&Prime; + x &minus; x<sup>3</sup> = 0 stabil global karena U&Prime;(0) &gt; 0.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan fungsi energi dan prinsip LaSalle pada pendulum teredam x&prime; = y, y&prime; = &minus;&omega;<sub>0</sub><sup>2</sup> sin x &minus; by (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi: E(x, y) = (1/2)y<sup>2</sup> + &omega;<sub>0</sub><sup>2</sup>(1 &minus; cos x)</li>
    <li>Laju perubahan: E&#775; = &minus;by<sup>2</sup> &le; 0</li>
    <li>Daerah aman lokal: E(x, y) &lt; 2&omega;<sub>0</sub><sup>2</sup> dan |x| &lt; &pi;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas E = 2&omega;<sub>0</sub><sup>2</sup> tepat adalah energi ketika pendulum berhenti sejenak di posisi tegak atas (&pi;, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan domain kompak &Omega;<sub>c</sub> = {(x, y) : |x| &lt; &pi;, E(x, y) &le; c} dengan c &lt; 2&omega;<sub>0</sub><sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b &gt; 0, di dalam &Omega;<sub>c</sub> himpunan E&#775; = 0 adalah {y = 0}; syarat y&prime; = 0 memaksa sin x = 0 sehingga hanya (0, 0) berada di &Omega;<sub>c</sub>. Maka seluruh kondisi awal di dalam E &lt; 2&omega;<sub>0</sub><sup>2</sup> kembali ke bawah! Latihan: jika &omega;<sub>0</sub> = 2 dan pendulum dilepas dari diam di x<sub>0</sub> = &pi;/2 (90&deg;), apakah ia tetap kembali ke bawah? (Kunci: ya, karena E = 4(1 &minus; 0) = 4 &lt; 2(4) = 8.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pendulum berotasi melewati puncak bila energi awal melebihi 2&omega;<sub>0</sub><sup>2</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas hasil lokal Buku 22 Bab 16 menjadi daerah tarikan besar.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membatasi |x| &lt; &pi; sehingga mencampurkan titik (&pi;, 0) dan (2&pi;, 0).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan nilai energi konservatif (b = 0) dari energi terdisipasi (b positif) dalam rangkuman analisis mekanis (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat b = 0: E&#775; = 0 (stabil Lyapunov, kurva tertutup mengelilingi lembah)</li>
    <li>Saat b &gt; 0: E&#775; = &minus;by<sup>2</sup> &le; 0 (stabil asimptotik via LaSalle)</li>
    <li>Saat b &lt; 0: E&#775; &ge; 0 (pemompaan energi, tak stabil)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga tanda parameter redaman b memberikan tiga rezim fisis lengkap langsung dari satu fungsi energi yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan satu rumus E dan satu rumus E&#775;, lalu klasifikasikan menurut tanda b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh kesimpulan berlaku bahkan untuk gesekan nonlinier seperti &minus;by<sup>3</sup> atau &minus;b|y|y selama y &middot; d(y) &gt; 0 untuk y &ne; 0. Latihan: apakah pegas dengan redaman kubik x&Prime; + x&prime;<sup>3</sup> + x = 0 stabil asimptotik global? (Kunci: ya, karena E&#775; = &minus;y<sup>4</sup> &le; 0 dan LaSalle memberi M = {(0, 0)}.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan keampuhan energi untuk redaman nonlinier.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan latihan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang tanda minus pada gaya gesekan ketika menghitung E&#775;.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menerka fungsi energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit fungsi energi termodifikasi (tambahkan suku silang &epsilon;xy) untuk menghasilkan E&#775; definit negatif ketat tanpa LaSalle (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada osilator teredam x&prime; = y, y&prime; = &minus;x &minus; y</li>
    <li>V(x, y) = (1/2)(x<sup>2</sup> + y<sup>2</sup>) + &epsilon;xy dengan 0 &lt; &epsilon; &lt; 1</li>
    <li>Hasil: V&#775; = &minus;&epsilon;x<sup>2</sup> &minus; &epsilon;xy &minus; (1 &minus; &epsilon;)y<sup>2</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan sedikit suku silang &epsilon;xy menggeser permukaan energi miring sehingga turunan langsung turun ketat di seluruh bidang, termasuk di sumbu x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih &epsilon; = 1/2 lalu periksa sifat definit positif V dan definit negatif V&#775;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk &epsilon; = 0,5: V = (1/2)(x<sup>2</sup> + xy + y<sup>2</sup>) definit positif karena D = 1 &minus; 4 &lt; 0; dan V&#775; = &minus;0,5x<sup>2</sup> &minus; 0,5xy &minus; 0,5y<sup>2</sup> = &minus;(1/2)(x<sup>2</sup> + xy + y<sup>2</sup>) definit negatif ketat! Latihan: berapa batas atas nilai &epsilon; agar V = (1/2)(x<sup>2</sup> + y<sup>2</sup>) + &epsilon;xy tetap definit positif? (Kunci: |&epsilon;| &lt; 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan bahwa ketidaktelitian LaSalle bisa dihilangkan dengan V yang sedikit lebih baik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami menuju matriks P Lyapunov Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih &epsilon; = 2 sehingga V menjadi tak tentu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Fungsi Lyapunov berbentuk kuadrat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan bentuk kuadratik umum V(x) = x<sup>T</sup>Px menggunakan matriks simetris definit positif, kriteria Sylvester, dan persamaan matriks Lyapunov.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji sifat definit positif fungsi kuadratik V(x, y) = ax<sup>2</sup> + 2bxy + cy<sup>2</sup> dengan kriteria Sylvester (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks simetris P = [[a, b], [b, c]]</li>
    <li>Syarat definit positif 2&times;2: a &gt; 0 dan det(P) = ac &minus; b<sup>2</sup> &gt; 0</li>
    <li>Syarat definit negatif: a &lt; 0 dan ac &minus; b<sup>2</sup> &gt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria Sylvester memeriksa determinan minor utama secara berurutan sehingga menguji definit positif secepat menghitung determinan 2&times;2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis matriks simetris P (hati-hati membagi koefisien xy dengan 2!), lalu cek a &gt; 0 dan ac &minus; b<sup>2</sup> &gt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V = 3x<sup>2</sup> + 4xy + 2y<sup>2</sup>: P = [[3, 2], [2, 2]], minor pertama 3 &gt; 0, minor kedua 6 &minus; 4 = 2 &gt; 0 (definit positif!). Latihan: apakah V = 2x<sup>2</sup> + 6xy + 4y<sup>2</sup> definit positif? (Kunci: P = [[2, 3], [3, 4]], det(P) = 8 &minus; 9 = &minus;1 &lt; 0, tak tentu.)</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk 3&times;3, wajib memeriksa ketiga minor utama bertingkat (&Delta;<sub>1</sub> &gt; 0, &Delta;<sub>2</sub> &gt; 0, &Delta;<sub>3</sub> &gt; 0).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat hitung cepat Bab 7C dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi koefisien suku silang xy dengan 2 ketika mengisi entri luar diagonal matriks P.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan orbital V&#775; = x<sup>T</sup>(A<sup>T</sup>P + PA)x untuk sistem linier x&prime; = Ax (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi x&prime; = Ax ke V&#775; = (x&prime;)<sup>T</sup>Px + x<sup>T</sup>Px&prime;</li>
    <li>Definisi persamaan Lyapunov kontinu: A<sup>T</sup>P + PA = &minus;Q</li>
    <li>Pilihan baku sederhana: Q = I (matriks identitas)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh nilai eigen A memiliki Re(&lambda;) &lt; 0 (matriks Hurwitz), untuk setiap Q simetris definit positif pasti ada solusi tunggal P simetris definit positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan Q = I, tulis P = [[p<sub>1</sub>, p<sub>2</sub>], [p<sub>2</sub>, p<sub>3</sub>]], lalu selesaikan sistem linier 3 persamaan untuk (p<sub>1</sub>, p<sub>2</sub>, p<sub>3</sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [[0, 1], [&minus;1, &minus;1]] dan Q = I: dari A<sup>T</sup>P + PA = &minus;I diperoleh p<sub>2</sub> = 1/2, p<sub>3</sub> = 1, dan p<sub>1</sub> = 3/2, sehingga P = [[1,5; 0,5], [0,5; 1]] (det(P) = 1,25 &gt; 0, definit positif!). Latihan: cek bahwa V = 1,5x<sup>2</sup> + xy + y<sup>2</sup> memberi V&#775; = &minus;(x<sup>2</sup> + y<sup>2</sup>) untuk x&prime; = y, y&prime; = &minus;x &minus; y. (Kunci: (3x + y)y + (x + 2y)(&minus;x &minus; y) = &minus;x<sup>2</sup> &minus; y<sup>2</sup>, tepat.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyelesaian aljabar matriks 2&times;2.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan tebakan manual Bab 6E menjadi algoritma pasti.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis AP + PA<sup>T</sup> = &minus;Q alih-alih A<sup>T</sup>P + PA = &minus;Q.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai fungsi kuadratik x<sup>T</sup>Px hasil matriks linierisasi A = J(0) sebagai fungsi Lyapunov lokal sistem nonlinier (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis x&prime; = Ax + h(x) dengan h(x)/||x|| &rarr; 0</li>
    <li>Turunan orbital: V&#775; = &minus;x<sup>T</sup>Qx + 2x<sup>T</sup>Ph(x)</li>
    <li>Untuk ||x|| cukup kecil, suku negatif &minus;&lambda;<sub>min</sub>(Q)||x||<sup>2</sup> mengalahkan 2||P||||x||||h(x)||</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan ini adalah bukti resmi di balik metode tidak langsung Lyapunov bahwa stabilitas linierisasi menjamin stabilitas lokal sistem nonlinier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai eigen terkecil matriks Q untuk menaksir bola tempat V&#775; &lt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Q = I, &lambda;<sub>min</sub>(Q) = 1, sehingga cukup pastikan 2||P|| &middot; ||h(x)|| &lt; ||x|| untuk menjamin lintasan masuk ke dalam elips level V(x) = c. Latihan: mengapa fungsi V kuadratik dari A<sup>T</sup>P + PA = &minus;I lebih kuat dibanding V = x<sup>2</sup> + y<sup>2</sup>? (Kunci: karena selalu berhasil untuk semua matriks A Hurwitz, termasuk matriks tak simetris.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi penghubung langsung ke estimasi daerah tarikan Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 22 dengan metode langsung Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan V = x<sup>T</sup>Px langsung berlaku global bagi sistem nonlinier tanpa memeriksa suku h(x).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tiga hasil numerik kunci untuk setiap kandidat kuadratik: matriks P, uji Sylvester P, dan ekspresi V&#775; (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis P secara simetris</li>
    <li>Cantumkan nilai &Delta;<sub>1</sub> dan &Delta;<sub>2</sub> dari P</li>
    <li>Cantumkan ekspresi Q atau hasil uji Sylvester dari &minus;V&#775;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencatat ketiga unsur tersebut memastikan bukti kuadratik dapat langsung diverifikasi orang lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pula kesesuaian tanda negatif pada Q.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P = [[1,5; 0,5], [0,5; 1]], &Delta;<sub>1</sub> = 1,5 &gt; 0, &Delta;<sub>2</sub> = 1,25 &gt; 0, Q = I (&Delta;<sub>1</sub> = 1 &gt; 0, &Delta;<sub>2</sub> = 1 &gt; 0). Latihan: jika det(P) &gt; 0 tetapi p<sub>11</sub> &lt; 0, apa status matriks P? (Kunci: definit negatif, bukan definit positif.)</p>

  <h4>Batas Cakupan</h4>
  <p>Digunakan ulang di Bab 12 dan 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga standar pembuktian matriks.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa det(P) &gt; 0 tanpa memeriksa p<sub>11</sub> &gt; 0.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menerka fungsi energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari nilai parameter c pada matriks diagonal P = diag(1, c) agar V&#775; definit negatif pada sistem x&prime; = &minus;2x + y, y&prime; = &minus;x &minus; y (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V = x<sup>2</sup> + cy<sup>2</sup> (c &gt; 0)</li>
    <li>V&#775; = &minus;4x<sup>2</sup> + 2(1 &minus; c)xy &minus; 2cy<sup>2</sup></li>
    <li>Pilihan c = 1 langsung membatalkan suku silang menjadi &minus;4x<sup>2</sup> &minus; 2y<sup>2</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencari pilihan diagonal terlebih dahulu selalu lebih cepat daripada langsung memecahkan tiga persamaan penuh Lyapunov.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah ada c &gt; 0 yang membuat koefisien xy nol; jika tidak, pakai kriteria Sylvester pada &minus;V&#775;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan c = 1: V = x<sup>2</sup> + y<sup>2</sup> memberi V&#775; = &minus;4x<sup>2</sup> &minus; 2y<sup>2</sup> &lt; 0. Latihan: tentukan nilai c yang membatalkan suku silang untuk x&prime; = &minus;x + 3y, y&prime; = &minus;x &minus; 2y. (Kunci: 6 &minus; 2c = 0 memberi c = 3, sehingga V = x<sup>2</sup> + 3y<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Trik cepat yang berlaku pada sistem berpasangan tanda berlawanan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4E dan Bab 7B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tidak ada solusi bila suku silang tidak nol untuk c = 1.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa matriks kuadratik Q = [[q<sub>1</sub>, q<sub>2</sub>], [q<sub>2</sub>, q<sub>3</sub>]] dari &minus;V&#775; menggunakan kriteria Sylvester (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah &minus;V&#775; ke bentuk matriks simetris Q</li>
    <li>Syarat V&#775; definit negatif sama dengan Q definit positif</li>
    <li>Pastikan q<sub>1</sub> &gt; 0 dan q<sub>1</sub>q<sub>3</sub> &minus; q<sub>2</sub><sup>2</sup> &gt; 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menegatifkan V&#775; ke bentuk Q menghilangkan kerancuan tanda pada minor utama ketiga dan seterusnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan V&#775; dengan &minus;1 terlebih dahulu lalu lakukan uji Sylvester standar positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk V&#775; = &minus;4x<sup>2</sup> + 4xy &minus; 2y<sup>2</sup>: Q = [[4, &minus;2], [&minus;2, 2]] memiliki q<sub>1</sub> = 4 &gt; 0 dan det(Q) = 8 &minus; 4 = 4 &gt; 0, sehingga V&#775; definit negatif ketat. Latihan: uji tanda V&#775; = &minus;x<sup>2</sup> + 6xy &minus; 4y<sup>2</sup>. (Kunci: Q = [[1, &minus;3], [&minus;3, 4]], det(Q) = 4 &minus; 9 = &minus;5 &lt; 0, tak tentu.)</p>

  <h4>Batas Cakupan</h4>
  <p>Melengkapi Bab 4F.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali ketelitian tanda pada Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda seluruh koefisien saat membentuk Q dari &minus;V&#775;.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Daerah tarikan melalui fungsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara memakai kurva tingkat terbesar V(x, y) &le; c yang masih termuat di dalam daerah V&#775; negatif sebagai estimasi aman (konservatif) daerah tarikan titik seimbang.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas estimasi daerah tarikan berupa himpunan level &Omega;<sub>c</sub> = {V(x, y) &le; c} yang sepenuhnya berada dalam daerah V&#775; negatif (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung dulu daerah D<sub>neg</sub> tempat V&#775; &lt; 0 (untuk semua x &ne; 0)</li>
    <li>Cari nilai c terbesar sehingga kurva tingkat V = c masih di dalam D<sub>neg</sub></li>
    <li>Setiap lintasan mulai di &Omega;<sub>c</sub> pasti menuju (0, 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daerah estimasi wajib berupa himpunan level V = c (invarian positif), bukan sembarang bagian dari daerah V&#775; &lt; 0!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan nilai minimum V(x, y) di sepanjang kurva batas V&#775;(x, y) = 0 (selain titik asal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = &minus;x + xy<sup>2</sup>, y&prime; = &minus;y + x<sup>2</sup>y dengan V = x<sup>2</sup> + y<sup>2</sup>: V&#775; = &minus;2(x<sup>2</sup> + y<sup>2</sup> &minus; 2x<sup>2</sup>y<sup>2</sup>). Karena 2x<sup>2</sup>y<sup>2</sup> &le; (x<sup>2</sup> + y<sup>2</sup>)<sup>2</sup>/2, maka V&#775; &lt; 0 selama V &lt; 2. Jadi estimasi daerah tarikannya adalah lingkaran x<sup>2</sup> + y<sup>2</sup> &lt; 2! Latihan: apakah titik awal (1, 0,5) berada di dalam estimasi aman tersebut? (Kunci: V = 1 + 0,25 = 1,25 &lt; 2, ya!)</p>

  <h4>Batas Cakupan</h4>
  <p>Menghasilkan estimasi yang aman (himpunan bagian dari daerah tarikan sejati).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penerapan utama Bab 4 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh wilayah D<sub>neg</sub> (tempat V&#775; &lt; 0) adalah daerah tarikan padahal lintasan bisa keluar sementara dari D<sub>neg</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat konservatif estimasi Lyapunov melalui perbandingan terhadap separatrix sejati (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh titik di &Omega;<sub>c</sub> dijamin tertarik ke (0, 0)</li>
    <li>Titik di luar &Omega;<sub>c</sub> masih mungkin tertarik ke (0, 0)</li>
    <li>Kualitas estimasi sangat bergantung pada bentuk kandidat V</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah lingkaran V = x<sup>2</sup> + y<sup>2</sup> menjadi elips V = ax<sup>2</sup> + by<sup>2</sup> sering memperluas taksiran daerah tarikan secara drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan luas &Omega;<sub>c</sub> dari dua kandidat V berbeda pada sistem yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pegas lunak teredam x&prime; = y, y&prime; = &minus;x + x<sup>3</sup> &minus; y: menggunakan energi mekanis E = (1/2)y<sup>2</sup> + (1/2)x<sup>2</sup> &minus; (1/4)x<sup>4</sup> memberi daerah aman E &lt; 1/4 = 0,25 yang jauh lebih luas daripada lingkaran sederhana x<sup>2</sup> + y<sup>2</sup> &lt; r<sup>2</sup>. Latihan: bila titik (0,9; 0) diuji pada energi pegas lunak tersebut, berapa nilainya? (Kunci: 0,5(0,81) &minus; 0,25(0,6561) = 0,405 &minus; 0,164 = 0,241 &lt; 0,25, aman!)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh menunjukkan mengapa fungsi energi fisis unggul.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Bab 16 dan 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan titik tepat di luar &Omega;<sub>c</sub> pasti divergen.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan mengapa daerah invarian positif (sublevel set) diperlukan agar lintasan tidak pernah bocor keluar (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada batas V(x, y) = c, gradien &nabla;V mengarah tegak lurus ke luar</li>
    <li>V&#775; = &nabla;V &middot; f &lt; 0 memaksa panah kecepatan mengarah ke dalam mangkuk</li>
    <li>Lintasan yang sudah di dalam &Omega;<sub>c</sub> terkunci selamanya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analogi fisika: tanpa batas kontur ketinggian tertutup, air bisa mengalir sementara melewati daerah datar lalu tumpah keluar jurang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kurva V = c tertutup dan kompak serta tidak menyentuh titik seimbang lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Subbab A, titik pelana terdekat berada di (1, 1) dan (&plusmn;1, &plusmn;1) di mana V = 2; tepat di lingkaran c = 2 keempat titik pelana itu tersentuh. Latihan: mengapa c = 2 tidak dapat diperbesar menjadi c = 2,5? (Kunci: karena kurva V = 2,5 melewati titik pelana dan memuat daerah V&#775; &gt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada fungsi V kontinu yang memiliki kurva tingkat kompak.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 3D dan Bab 8A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan daerah aman berdasar hanya pada syarat V&#775; &lt; 0 di satu sumbu.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum estimasi daerah tarikan dalam format standar: kandidat V, persamaan batas V&#775; = 0, dan nilai kritis c* (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebutkan kandidat V beserta domain definit positifnya</li>
    <li>Tuliskan nilai kritis c* = min<sub>V&#775;=0, x&ne;0</sub> V(x)</li>
    <li>Nyatakan daerah aman sebagai &Omega;<sub>c</sub> = {V(x) &lt; c*}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format ringkas ini dapat langsung dipakai sebagai batas operasi aman dalam laporan teknik maupun kontrol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua titik sampel: satu tepat di dalam (aman) dan satu di batas luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem Bab 8A: V = x<sup>2</sup> + y<sup>2</sup>, c* = 2, daerah aman x<sup>2</sup> + y<sup>2</sup> &lt; 2. Titik uji (1, 0) memiliki V = 1 &lt; 2 (aman); titik (1, 1) tepat berada di pelana batas V = 2. Latihan: tuliskan radius lingkaran aman untuk x<sup>2</sup> + y<sup>2</sup> &lt; 2. (Kunci: R = &radic;2 &approx; 1,414.)</p>

  <h4>Batas Cakupan</h4>
  <p>Format baku bagi kajian kasus Bab 17 dan 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup blok daerah tarikan.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan titik asal (0, 0) saat meminimalkan V pada himpunan V&#775; = 0.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi nilai c* pada x&prime; = &minus;x + xy, y&prime; = &minus;y dengan V = x<sup>2</sup> + y<sup>2</sup> menggunakan turunan kalkulus (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V&#775; = &minus;2x<sup>2</sup> + 2x<sup>2</sup>y &minus; 2y<sup>2</sup></li>
    <li>Syarat agar V&#775; &lt; 0 di seluruh lingkaran: x<sup>2</sup>(y &minus; 1) &minus; y<sup>2</sup> &lt; 0</li>
    <li>Terpenuhi pasti bila y &lt; 1, sehingga batas lingkaran aman c* = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memanfaatkan syarat sederhana y &lt; 1 jauh lebih mudah daripada menghitung pengali Lagrange penuh pada kurva V&#775; = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari batas lingkaran terbesar yang termuat penuh di setengah bidang y &lt; 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran x<sup>2</sup> + y<sup>2</sup> &lt; 1 sepenuhnya terletak di bawah garis y = 1 (c* = 1). Padahal dengan metode eksak x = 0 memberi V&#775; &lt; 0 untuk semua y, dan pengali Lagrange pada V&#775; = 0 memberi batas lebih besar dari 1. Latihan: apakah titik (0, 0,9) berada di dalam daerah aman x<sup>2</sup> + y<sup>2</sup> &lt; 1? (Kunci: ya, V = 0,81 &lt; 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan keseimbangan antara kemudahan hitung dan ketajaman batas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengira daerah aman sama dengan seluruh setengah bidang y &lt; 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kestabilan seragam dan global</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas konsep kestabilan lokal menjadi kestabilan asimptotik global (GAS) dengan syarat radial tak terbatas serta memperkenalkan definisi kestabilan seragam.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema Barbashin-Krasovskii untuk kestabilan asimptotik global (GAS) (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V(0) = 0 dan V(x) &gt; 0 untuk semua x &ne; 0 di R<sup>n</sup></li>
    <li>V radial tak terbatas: V(x) &rarr; +&infin; saat ||x|| &rarr; &infin;</li>
    <li>V&#775;(x) &lt; 0 untuk semua x &ne; 0 di R<sup>n</sup></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat tambahan radial tak terbatas adalah kunci mutlak yang menutup celah kebocoran lintasan menuju tak hingga saat kita menaikkan klaim dari lokal ke global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketiga syarat sekaligus di seluruh ruang R<sup>n</sup> tanpa membatasi domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = &minus;x + y, y&prime; = &minus;x &minus; y<sup>3</sup>, kandidat V = x<sup>2</sup> + y<sup>2</sup> memenuhi ketiga syarat (V radial tak terbatas dan V&#775; = &minus;2x<sup>2</sup> &minus; 2y<sup>4</sup> &lt; 0 untuk semua (x, y) &ne; (0, 0)), membuktikan GAS! Latihan: apakah sistem tersebut memiliki titik seimbang lain selain (0, 0)? (Kunci: tidak mungkin, karena GAS menjamin semua lintasan menuju (0, 0).)</p>

  <h4>Batas Cakupan</h4>
  <p>GAS otomatis melarang keberadaan titik seimbang lain atau siklus batas di mana pun di R<sup>n</sup>.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan syarat Bab 3D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim GAS padahal masih ada titik seimbang kedua di R<sup>n</sup>.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa contoh terkenal kegagalan klaim GAS akibat fungsi Lyapunov yang tidak radial tak terbatas (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V(x, y) = x<sup>2</sup>/(1 + x<sup>2</sup>) + y<sup>2</sup></li>
    <li>Definit positif di seluruh R<sup>2</sup> dan bisa memiliki V&#775; &lt; 0 di seluruh R<sup>2</sup></li>
    <li>Gagal menjamin kurva tingkat V = 2 tertutup di arah x &rarr; &infin;</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tingkat yang terbuka ke tak hingga memungkinkan sebuah solusi meluncur semakin jauh menuju x &rarr; &infin; sambil nilai V-nya tetap turun menuju 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji arah sumbu x (y = 0) dan sumbu y (x = 0) saat x, y &rarr; &plusmn;&infin;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat y = 0, nilai V(x, 0) = x<sup>2</sup>/(1 + x<sup>2</sup>) selalu kurang dari 1 berapa pun besarnya |x|. Artinya kurva tingkat V = 1,5 berupa dua kurva terbuka tak terhubung! Latihan: modifikasi fungsi tersebut agar menjadi radial tak terbatas. (Kunci: misalnya V = x<sup>2</sup> + y<sup>2</sup> atau tambahkan suku ln(1 + x<sup>2</sup>).)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh standar klasik pada buku teks kontrol nonlinier.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perlunya syarat radial tak terbatas di Bab 9A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira V &gt; 0 di seluruh R<sup>2</sup> sudah otomatis berarti V &rarr; &infin; saat ||x|| &rarr; &infin;.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti kestabilan seragam (uniform stability) dan mengapa setiap sistem otonom yang stabil otomatis seragam (Perko, 2001, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sistem otonom x&prime; = f(x), nilai &delta;(&epsilon;) tidak bergantung pada waktu awal t<sub>0</sub></li>
    <li>Pergeseran waktu t &rarr; t &minus; t<sub>0</sub> tidak mengubah solusi sistem otonom</li>
    <li>Pada sistem tak otonom x&prime; = f(t, x), &delta; bisa menyusut saat t<sub>0</sub> membesar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Invariansi terhadap pergeseran waktu membuat seluruh istilah stabil dan stabil asimptotik pada sistem otonom otomatis bersifat seragam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah variabel t muncul eksplisit di ruas kanan ODE sebelum menanyakan sifat seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x&prime; = &minus;x, untuk setiap t<sub>0</sub> berlaku |x(t)| = |x(t<sub>0</sub>)|e<sup>&minus;(t&minus;t0)</sup> &le; |x(t<sub>0</sub>)| sehingga &delta;(&epsilon;) = &epsilon; berlaku seragam. Latihan: sebutkan syarat utama yang membedakan sistem otonom dari tak otonom. (Kunci: ruas kanan f tidak bergantung secara eksplisit pada waktu t.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi jembatan pengantar menuju Bab 10 (sistem bergantung waktu).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1–9 dengan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan istilah stabil global dengan stabil seragam.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan secara ringkas empat kombinasi sifat: (lokal/global) dan (stabil/asimptotik) (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabil lokal (pusat pendulum)</li>
    <li>Stabil global (osilator linier tak teredam)</li>
    <li>Stabil asimptotik lokal (pendulum teredam) dan GAS (pegas keras teredam)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih label yang persis sesuai dengan bukti mencegah klaim berlebihan di laporan akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa: apakah domain D = R<sup>n</sup>, apakah V radial tak terbatas, dan apakah V&#775; &lt; 0 ketat (atau LaSalle).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Osilator harmonik linier x&prime; = y, y&prime; = &minus;x bersifat stabil Lyapunov global (tetapi bukan asimptotik), sedangkan x&prime; = y, y&prime; = &minus;x &minus; x<sup>3</sup> &minus; y bersifat GAS. Latihan: bagaimana klasifikasi pegas keras teredam x&Prime; + x&prime; + x + x<sup>3</sup> = 0? (Kunci: stabil asimptotik global / GAS.)</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi dipakai pada rangkuman Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok sistem otonom murni.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut sistem osilator tak teredam sebagai GAS.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menerka fungsi energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun fungsi Lyapunov radial tak terbatas untuk membuktikan GAS pada sistem dengan redaman tak linier x&prime; = &minus;x + y, y&prime; = &minus;x &minus; y &minus; y<sup>3</sup> (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat V(x, y) = x<sup>2</sup> + y<sup>2</sup></li>
    <li>Uji radial tak terbatas: jelas r<sup>2</sup> &rarr; &infin;</li>
    <li>V&#775; = &minus;2x<sup>2</sup> &minus; 2y<sup>2</sup> &minus; 2y<sup>4</sup> &lt; 0 di seluruh R<sup>2</sup> kecuali (0, 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku kubik disipatif &minus;y<sup>3</sup> langsung memberikan kontribusi &minus;2y<sup>4</sup> &le; 0 yang memperkuat kestabilan global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pembatalan suku silang +2xy dan &minus;2xy terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena suku silang tepat nol, V&#775; &le; &minus;2(x<sup>2</sup> + y<sup>2</sup>) = &minus;2V, yang bahkan membuktikan kestabilan eksponensial global (||x(t)|| &le; ||x(0)||e<sup>&minus;t</sup>)! Latihan: hitung batas atas V(t) bila V(0) = 9. (Kunci: V(t) &le; 9e<sup>&minus;2t</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ideal menunjukkan penaksiran laju peluruhan eksponensial global.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 2D dan Bab 9A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 di eksponen saat berpindah dari V = ||x||<sup>2</sup> ke ||x||.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kestabilan sistem bergantung waktu</h2></summary>

<p><strong>Catatan:</strong> Pada bab ini fungsi Lyapunov diperluas ke sistem tak otonom x' = f(t, x), sehingga fungsi kandidat V(t, x) dan fungsi pembatas W(x) harus bekerja seragam terhadap waktu t.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep fungsi Lyapunov tak otonom V(t, x) dan fungsi pembatas W<sub>1</sub>(x), W<sub>2</sub>(x) pada sistem x&prime; = f(t, x) (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat positif definit seragam: W<sub>1</sub>(x) &le; V(t, x) &le; W<sub>2</sub>(x)</li>
    <li>Turunan total wajib menyertakan suku parsial &part;V/&part;t</li>
    <li>Aplikasi pada sistem linear bergantung waktu x&prime; = &minus;a(t)x dengan a(t) &ge; c positif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem tak otonom x&prime; = f(t, x) dengan f(t, 0) = 0, fungsi V(t, x) disebut <em>positif definit seragam</em> bila ada fungsi positif definit tak bergantung waktu W<sub>1</sub>(x) dan W<sub>2</sub>(x) sehingga W<sub>1</sub>(x) &le; V(t, x) &le; W<sub>2</sub>(x) untuk semua t &ge; t<sub>0</sub>. Turunan sepanjang lintasan ialah V&#775;(t, x) = &part;V/&part;t + (&nabla;<sub>x</sub>V)<sup>T</sup> f(t, x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan rantai multipeubah penuh terhadap t dan x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinjau x&prime; = &minus;(1 + cos<sup>2</sup>t)x dengan V(t, x) = x<sup>2</sup>/2. Di sini &part;V/&part;t = 0 dan V&#775; = &minus;(1 + cos<sup>2</sup>t)x<sup>2</sup> &le; &minus;x<sup>2</sup> = &minus;2V. Karena pembatas atas bernilai negatif definit seragam, titik nol stabil asimptotik seragam. Latihan: tentukan batas bawah koefisien a(t) = 2 + sin t. (Kunci: a(t) &ge; 1 untuk semua t.)</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas metode Lyapunov langsung untuk sistem tak otonom dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 1 sampai Bab 9 dari sistem otonom ke sistem bergantung waktu.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan suku parsial &part;V/&part;t saat menurunkan V(t, x) sepanjang lintasan.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kondisi kestabilan seragam dan kestabilan asimptotik seragam menggunakan pembatas tak bergantung waktu (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji batas bawah W<sub>1</sub>(x) &le; V(t, x)</li>
    <li>Uji batas atas V(t, x) &le; W<sub>2</sub>(x) (decrescent)</li>
    <li>Uji batas negatif seragam V&#775;(t, x) &le; &minus;W<sub>3</sub>(x)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi V(t, x) &le; W<sub>2</sub>(x) disebut sifat <em>decrescent</em> (menurun seragam menuju nol saat x &rarr; 0 tanpa bergantung t). Sifat ini krusial agar kestabilan berlaku seragam untuk semua waktu awal t<sub>0</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan ketiga pertidaksamaan untuk seluruh t &ge; 0 dan x dalam domain D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk V(t, x) = (1 + e<sup>&minus;t</sup>)x<sup>2</sup>, kita peroleh x<sup>2</sup> &le; V(t, x) &le; 2x<sup>2</sup> untuk semua t &ge; 0, sehingga V positif definit dan decrescent. Latihan: periksa apakah V(t, x) = e<sup>t</sup>x<sup>2</sup> bersifat decrescent. (Kunci: tidak, karena faktor e<sup>t</sup> tidak terbatas saat t &rarr; &infin;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi tiga ketidaksamaan seragam utama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi saringan wajib sebelum menyimpulkan hasil Bab 10A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap V(t, x) positif untuk setiap t tetap sudah otomatis menjamin kestabilan seragam.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menarik putusan kestabilan seragam, kestabilan asimptotik seragam, atau hanya tak terputuskan pada sistem tak otonom (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V&#775; &le; 0 + positif definit + decrescent menjamin stabil seragam</li>
    <li>V&#775; &le; &minus;W<sub>3</sub>(x) menjamin stabil asimptotik seragam</li>
    <li>Bila salah satu pembatas gagal, putusan harus ditunda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Lyapunov tak otonom menyatakan: jika W<sub>1</sub>(x) &le; V(t, x) &le; W<sub>2</sub>(x) dan V&#775;(t, x) &le; &minus;W<sub>3</sub>(x) dengan W<sub>1</sub>, W<sub>2</sub>, W<sub>3</sub> positif definit, maka titik nol stabil asimptotik seragam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai bukti ketiga fungsi pembatas secara eksplisit sebelum menulis simpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x&prime; = &minus;x/(1 + t), dengan V = x<sup>2</sup>/2 didapat V&#775; = &minus;x<sup>2</sup>/(1 + t) &le; 0. Tidak ada fungsi positif definit W<sub>3</sub>(x) sehingga V&#775; &le; &minus;W<sub>3</sub>(x) untuk semua t &ge; 0, sehingga kita hanya menyimpulkan stabil seragam (bahkan solusi eksplisit x(t) = x<sub>0</sub>/(1+t) tetap menuju nol, tetapi tidak seragam). Latihan: tentukan apakah x(t) = x<sub>0</sub>/(1+t) stabil asimptotik seragam. (Kunci: tidak seragam terhadap t<sub>0</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan perbedaan antara stabil asimptotik biasa dan seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemeriksaan dari Bab 10B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kestabilan asimptotik seragam dari V&#775; &lt; 0 yang meluruh menuju nol saat t &rarr; &infin;.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan fungsi kandidat V(t, x), pembatas W<sub>1</sub>, W<sub>2</sub>, W<sub>3</sub>, serta rentang t<sub>0</sub> secara sistematis (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat suku &part;V/&part;t secara terpisah</li>
    <li>Menuliskan batas eksplisit untuk semua fungsi pembatas</li>
    <li>Mencatat domain ruang keadaan dan waktu t &ge; t<sub>0</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan audit sistem tak otonom memuat lima kolom baku: bentuk sistem, kandidat V(t, x), pembatas W<sub>1</sub>/W<sub>2</sub>, ekspresi V&#775; beserta batas W<sub>3</sub>, dan status keseragaman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi kelima kolom berurutan agar setiap syarat teorema mudah diperiksa ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan contoh x&prime; = &minus;(2 + sin t)x: V = x<sup>2</sup>/2; W<sub>1</sub> = W<sub>2</sub> = x<sup>2</sup>/2; &part;V/&part;t = 0; V&#775; &le; &minus;x<sup>2</sup> sehingga W<sub>3</sub> = x<sup>2</sup>; status: stabil asimptotik seragam global. Latihan: lengkapi kolom W<sub>3</sub> untuk x&prime; = &minus;(3 + e<sup>&minus;t</sup>)x. (Kunci: W<sub>3</sub>(x) = 3x<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kerapian pelaporan uji Lyapunov tak otonom.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi format dasar bagi tabel audit di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan syarat t &ge; t<sub>0</sub> pada catatan pembatas.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menerka fungsi energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih intuisi memilih kandidat V(t, x) untuk sistem tak otonom seperti osilator teredam bergantung waktu (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat energi dengan koefisien tetap</li>
    <li>Kandidat energi dengan pegas bergantung waktu k(t)</li>
    <li>Menambah suku silang kecil &epsilon;xy bila diperlukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk osilator x&Prime; + c(t)x&prime; + k(t)x = 0 dengan k(t) &gt; 0 dan k&prime;(t) &le; 0, energi mekanis V(t, x, y) = y<sup>2</sup>/2 + k(t)x<sup>2</sup>/2 menghasilkan V&#775; = &minus;c(t)y<sup>2</sup> + k&prime;(t)x<sup>2</sup>/2 &le; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan kandidat energi dan periksa tanda k&prime;(t) serta c(t) secara serentak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan x&Prime; + 2x&prime; + (4 + e<sup>&minus;t</sup>)x = 0. Kandidat V = y<sup>2</sup>/2 + (4 + e<sup>&minus;t</sup>)x<sup>2</sup>/2 memiliki k&prime;(t) = &minus;e<sup>&minus;t</sup> &lt; 0, sehingga V&#775; = &minus;2y<sup>2</sup> &minus; e<sup>&minus;t</sup>x<sup>2</sup>/2 &le; 0. Latihan: tentukan batas bawah dan atas V terhadap energi konstan E<sub>0</sub> = y<sup>2</sup>/2 + 2x<sup>2</sup>. (Kunci: E<sub>0</sub> &le; V &le; (5/4)E<sub>0</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan berfokus pada sistem orde dua dengan parameter meluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 10A dengan tafsiran energi mekanis Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih k(t) yang terus tumbuh cepat tanpa memperhitungkan suku +k&prime;(t)x<sup>2</sup>/2.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit tanda ekspresi V&#775;(t, x) untuk kasus di mana suku &part;V/&part;t berlawanan tanda dengan suku fluks (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan suku disipatif dan suku &part;V/&part;t</li>
    <li>Mencari nilai t terburuk (supremum)</li>
    <li>Menguji contoh penyangkal numerik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu fungsi V&#775;(t, x) = &minus;g(t, x) + h(t, x) negatif definit seragam bila inf<sub>t&ge;0</sub> [g(t, x) &minus; h(t, x)] tetap positif untuk setiap x &ne; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan laju peluruhan maksimum h dengan disipasi minimum g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x&prime; = &minus;2x dan V(t, x) = (1 + e<sup>&minus;t</sup>)x<sup>2</sup>, kita dapat V&#775; = &minus;e<sup>&minus;t</sup>x<sup>2</sup> &minus; 4(1 + e<sup>&minus;t</sup>)x<sup>2</sup> = &minus;(4 + 5e<sup>&minus;t</sup>)x<sup>2</sup> &le; &minus;4x<sup>2</sup>. Latihan: cek tanda V&#775; bila V(t, x) = e<sup>5t</sup>x<sup>2</sup> pada sistem yang sama. (Kunci: V&#775; = (5 &minus; 4)e<sup>5t</sup>x<sup>2</sup> = e<sup>5t</sup>x<sup>2</sup> positif, gagal.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketelitian aljabar saat tanda suku saling bersaing.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan verifikasi akhir sebelum masuk ke Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku &part;V/&part;t yang bernilai positif karena dianggap kecil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tafsiran energi pada model</h2></summary>

<p><strong>Catatan:</strong> Pada bab ini fungsi Lyapunov dihubungkan langsung dengan hukum kekekalan dan disipasi energi pada sistem fisis seperti pegas, pendulum, dan rangkaian RLC.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun fungsi energi total E(x, y) = K + U sebagai kandidat Lyapunov pada sistem mekanis dan elektris (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi kinetik K = mv<sup>2</sup>/2</li>
    <li>Energi potensial U(x) dengan minimum lokal di titik setimbang</li>
    <li>Laju perubahan energi E&#775; sama dengan daya redaman negatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem Hamiltonian dengan redaman mx&Prime; + bx&prime; + U&prime;(x) = 0 (m, b &gt; 0), energi mekanis total E(x, v) = mv<sup>2</sup>/2 + U(x) memenuhi E&#775; = &minus;bv<sup>2</sup> &le; 0. Agar E positif definit di sekitar x*, geser potensial menjadi V(x, v) = mv<sup>2</sup>/2 + [U(x) &minus; U(x*)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Geser konstanta potensial sehingga V(x*, 0) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator Duffing teredam x&Prime; + 0,5x&prime; + x + x<sup>3</sup> = 0, potensial U(x) = x<sup>2</sup>/2 + x<sup>4</sup>/4 memiliki minimum global di x = 0 dengan U(0) = 0. Maka V = y<sup>2</sup>/2 + x<sup>2</sup>/2 + x<sup>4</sup>/4 menghasilkan V&#775; = &minus;0,5y<sup>2</sup> &le; 0. Latihan: hitung V(1, 0). (Kunci: 3/4.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menyoroti sistem konservatif dan teredam satu derajat kebebasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konkretisasi fisis dari Bab 4 sampai Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan nilai U(x*) sehingga V(x*, 0) tidak bernilai nol.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah energi potensial U(x) benar-benar memiliki minimum ketat lokal di titik setimbang (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji turunan pertama U&prime;(x*) = 0</li>
    <li>Uji turunan kedua U&Prime;(x*) positif untuk minimum ketat</li>
    <li>Uji titik pelana ketika U&Prime;(x*) negatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik setimbang x* dari sistem mekanis teredam merupakan minimum ketat potensial bila U&prime;(x*) = 0 dan U&Prime;(x*) &gt; 0. Dalam kasus itu, U(x) &minus; U(x*) positif definit di suatu selang sekitar x*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung U&prime; dan U&Prime; sebelum menyatakan E sebagai fungsi Lyapunov yang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk potensial dua sumur U(x) = x<sup>4</sup>/4 &minus; x<sup>2</sup>/2, U&prime;(x) = x(x<sup>2</sup> &minus; 1) = 0 memberi x = 0, &plusmn;1. Di x = 0, U&Prime;(0) = &minus;1 &lt; 0 (pelana, bukan minimum), sedangkan di x = &plusmn;1, U&Prime;(&plusmn;1) = 2 &gt; 0 (minimum ketat). Latihan: tentukan V(x, v) yang berpusat di (1, 0). (Kunci: V = v<sup>2</sup>/2 + (x<sup>4</sup>/4 &minus; x<sup>2</sup>/2 + 1/4).)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis kurva potensial satu peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah pemakaian kandidat energi di titik pelana.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap titik dengan U&prime;(x*) = 0 otomatis merupakan minimum energi.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan tafsiran energi dengan prinsip invariansi LaSalle untuk menyimpulkan kestabilan asimptotik (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>E&#775; = &minus;bv<sup>2</sup> hanya semidefinit negatif</li>
    <li>Himpunan S = {(x, v) : v = 0}</li>
    <li>Lintasan yang bertahan di S harus memenuhi U&prime;(x) = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika gaya gesek hanya bergantung kecepatan, E&#775; = 0 tepat saat v = 0. Menurut prinsip LaSalle, sistem meluncur ke himpunan invarians terbesar di dalam S, yaitu himpunan titik setimbang dengan U&prime;(x) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan v(t) &equiv; 0 dan v&prime;(t) &equiv; 0 ke persamaan gerak untuk menemukan himpunan M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada osilator Duffing teredam x&Prime; + 0,5x&prime; + x + x<sup>3</sup> = 0, jika v &equiv; 0 maka x konstan dan 0 = &minus;(x + x<sup>3</sup>) memaksa x = 0. Jadi M = {(0, 0)} dan titik asal stabil asimptotik global. Latihan: bagaimana bila ada gesekan kering Coulomb? (Kunci: himpunan titik diam dapat membentuk suatu selang, bukan satu titik.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi LaSalle bagi sistem mekanis teredam.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 7 dan menjadi dasar kajian rangkaian Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan stabil asimptotik langsung dari E&#775; = &minus;bv<sup>2</sup> &le; 0 tanpa memeriksa himpunan S.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan neraca energi yang memuat bentuk K, U, daya disipasi, dan batas energi awal (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan satuan fisis tiap suku energi</li>
    <li>Mencatat tingkat energi maksimum V = c agar tetap dalam sumur potensial</li>
    <li>Menandai titik sadel terdekat sebagai batas pelarian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila potensial memiliki puncak lokal U<sub>max</sub> di x<sub>s</sub>, maka setiap lintasan dengan energi awal E<sub>0</sub> &lt; U<sub>max</sub> terperangkap di dalam sumur potensial di sekitar x*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan energi awal E(x<sub>0</sub>, v<sub>0</sub>) terhadap tinggi penghalang potensial U<sub>max</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pendulum teredam &theta;&Prime; + 0,2&theta;&prime; + sin &theta; = 0, V = &theta;&prime;<sup>2</sup>/2 + (1 &minus; cos &theta;). Puncak potensial di &theta; = &plusmn;&pi; bernilai V = 2. Setiap kondisi awal dengan V(&theta;<sub>0</sub>, &omega;<sub>0</sub>) &lt; 2 pasti terperangkap di sekitar (0, 0). Latihan: apakah kondisi awal (&theta;<sub>0</sub>, &omega;<sub>0</sub>) = (0, 1,5) terperangkap? (Kunci: V = 1,125 lebih kecil dari 2, ya terperangkap.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan neraca energi sebagai penaksir wilayah aman.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan Bab 15 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membandingkan energi awal dengan nilai potensial di titik pelana pembatas.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit tanda daya disipasi E&#775; pada sistem mekanis dan rangkaian RLC dengan elemen nonlinier (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya resistor pasif v<sub>R</sub>i<sub>R</sub> tak negatif</li>
    <li>Pendeteksian suku resistansi negatif (pemasok energi)</li>
    <li>Uji E&#775; pada sumbu koordinat dan di luar sumbu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rangkaian RLC dengan arus i dan tegangan kapasitor v, energi V = Li<sup>2</sup>/2 + Cv<sup>2</sup>/2 memberi V&#775; = &minus;i<sup>2</sup>R(i) untuk resistor pasif (iR(i) &ge; 0). Jika ada elemen aktif seperti dioda terowongan, V&#775; dapat berubah tanda positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan hukum Kirchhoff arus dan tegangan ke turunan E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rangkaian dengan karakteristik resistor v<sub>R</sub> = i + i<sup>3</sup>, diperoleh V&#775; = &minus;i(i + i<sup>3</sup>) = &minus;i<sup>2</sup> &minus; i<sup>4</sup> &le; 0 di seluruh bidang. Latihan: cek tanda V&#775; di i = 0,5 bila v<sub>R</sub> = &minus;i + i<sup>3</sup>. (Kunci: V&#775; = 0,25 &minus; 0,0625 = +0,1875 positif, ada pemasukan energi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan pemeriksaan kepasifan elemen rangkaian.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi persiapan langsung bagi kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua suku resistor otomatis membuang energi tanpa memeriksa tanda v<sub>R</sub>(i).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel uji fungsi Lyapunov</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun templat tabel kerja standar agar proses pemilihan kandidat, pemeriksaan definit positif, dan audit tanda turunan dapat dijalankan secara seragam dan bebas kelupaan.</p>

  <details>
  <summary><h3>A. Kolom kandidat fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang kolom identifikasi kandidat V(x) beserta alasan pemilihannya dalam tabel uji (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nomor dan bentuk eksplisit V(x)</li>
    <li>Jenis kandidat: kuadratik, energi, atau campuran</li>
    <li>Nilai V(0) dan domain D yang ditinjau</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom kandidat yang baik mencatat secara tegas apakah V berbentuk diagonal, kuadratik penuh x<sup>T</sup>Px, fungsi energi mekanis, atau fungsi dengan suku silang/kuartik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan rumus lengkap beserta domain D (misal R<sup>2</sup> atau ||x|| kurang dari r).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh entri kolom: V<sub>1</sub>(x, y) = x<sup>2</sup> + 2y<sup>2</sup> | Jenis: kuadratik diagonal | V<sub>1</sub>(0, 0) = 0 | Domain: R<sup>2</sup>. Latihan: buat entri serupa untuk V<sub>2</sub> = y<sup>2</sup>/2 + 1 &minus; cos x. (Kunci: jenis energi pendulum, V<sub>2</sub>(0, 0) = 0, domain |x| &lt; &pi;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur kolom pertama dan kedua tabel audit.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum standar pencatatan dari Bab 3, Bab 10D, dan Bab 11D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis V = x<sup>2</sup> + y<sup>2</sup> tanpa mencantumkan apakah uji berlaku lokal atau global.</p>
  </details>

  <details>
  <summary><h3>B. Kolom tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang kolom ekspresi dan tanda turunan orbital V&#775;(x) agar memisahkan kasus definit dan semidefinit negatif (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ekspansi lengkap V&#775; = &nabla;V &middot; f</li>
    <li>Klasifikasi tanda: ND, NSD, atau tak tentu</li>
    <li>Himpunan S = {x : V&#775;(x) = 0} bila NSD</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan kode status ND (<em>negatif definit</em>), NSD (<em>negatif semidefinit</em>), dan TT (<em>tak tentu</em>) mempercepat pembacaan tabel dan langsung memicu uji LaSalle saat tertulis NSD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lampirkan hasil penyederhanaan aljabar sebelum mengisi kode ND/NSD/TT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh entri: V&#775; = &minus;2x<sup>2</sup> &minus; 4y<sup>2</sup> | Status: ND global | S: {(0, 0)}. Latihan: klasifikasikan V&#775; = &minus;3y<sup>2</sup>. (Kunci: NSD; S = {(x, 0) : x &isin; R}.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan kejelasan klasifikasi tanda turunan dalam satu baris.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kolom tanda dengan prosedur LaSalle Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan NSD dengan ND sehingga mengklaim stabil asimptotik terlalu dini.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperagakan pengisian tabel uji lengkap untuk tiga kandidat berbeda pada satu sistem nonlinier yang sama (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan V<sub>1</sub> = x<sup>2</sup> + y<sup>2</sup> (gagal/TT)</li>
    <li>Membandingkan V<sub>2</sub> = x<sup>2</sup> + 2y<sup>2</sup> (NSD)</li>
    <li>Membandingkan V<sub>3</sub> dengan suku silang (ND)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu sistem nonlinier dapat gagal pada satu kandidat namun lulus pada kandidat lain. Tabel perbandingan membantu menghindari kesimpulan keliru bahwa sistem tidak stabil hanya karena satu kandidat gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji minimal dua kandidat berbeda sebelum menyatakan kegagalan pencarian Lyapunov.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem: x&prime; = &minus;x + y, y&prime; = &minus;x &minus; y<sup>3</sup>. Baris 1: V = x<sup>2</sup> + y<sup>2</sup> &rarr; V&#775; = &minus;2x<sup>2</sup> &minus; 2y<sup>4</sup> (ND global, langsung lulus!). Baris 2: V = 2x<sup>2</sup> + y<sup>2</sup> &rarr; V&#775; = &minus;4x<sup>2</sup> + 2xy &minus; 2y<sup>4</sup> (TT di dekat nol karena suku +2xy). Latihan: uji V = x<sup>2</sup> + 2y<sup>2</sup>. (Kunci: suku silang &minus;2xy muncul, TT di dekat nol.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh perbandingan multi-kandidat pada satu sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 12A dan 12B dengan contoh terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan pencarian dan menyimpulkan sistem tak stabil setelah satu kandidat bertanda TT.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa definit positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan kolom verifikasi Sylvester atau bukti langsung untuk memastikan V(x) benar-benar definit positif (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji V(0) = 0</li>
    <li>Uji minor utama matriks P untuk bentuk kuadratik</li>
    <li>Uji radial tak terbatas bila mengincar putusan global</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk V(x) = x<sup>T</sup>Px berdimensi dua dengan P = [[a, b], [b, c]], syarat definit positif adalah a &gt; 0 dan ac &minus; b<sup>2</sup> &gt; 0 (kriteria Sylvester).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat nilai minor utama &Delta;<sub>1</sub> dan &Delta;<sub>2</sub> di kolom verifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kandidat V = 2x<sup>2</sup> + 2xy + y<sup>2</sup> memiliki P = [[2, 1], [1, 1]], sehingga &Delta;<sub>1</sub> = 2 &gt; 0 dan &Delta;<sub>2</sub> = 2(1) &minus; 1<sup>2</sup> = 1 &gt; 0 (PD dan radial tak terbatas). Latihan: uji V = x<sup>2</sup> + 4xy + y<sup>2</sup>. (Kunci: &Delta;<sub>2</sub> = 1 &minus; 16 = &minus;15 negatif, bukan PD.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji definit positif matriks simetris dua dan tiga dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kolom kandidat di Bab 12A.</p>

  <h4>Kesalahan umum</h4>
  <p>Melihat semua koefisien positif lalu langsung menganggap bentuk kuadratik definit positif.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan kolom putusan akhir tabel uji dengan mencantumkan sifat lokal/global dan batas wilayah aman (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Status: stabil, stabil asimptotik, atau tak terputuskan</li>
    <li>Cakupan: lokal pada &Omega;<sub>c</sub> atau global pada R<sup>n</sup></li>
    <li>Rujukan ke langkah lanjutan (misal uji LaSalle atau linearisasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baris terakhir tabel uji selalu ditutup dengan satu kalimat putusan baku yang memuat keempat unsur: nama titik setimbang, jenis kestabilan, cakupan (lokal/global), dan teorema dasar yang digunakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa konsistensi antara kode PD, kode ND/NSD, dan putusan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Putusan baku: "Titik (0, 0) stabil asimptotik global berdasarkan teorema Lyapunov-Barbashin-Krasovskii karena V radial tak terbatas dan V&#775; ND di seluruh R<sup>2</sup>." Latihan: perbaiki putusan bila V&#775; hanya NSD dan M = {(0, 0)}. (Kunci: ganti rujukan menjadi prinsip invariansi LaSalle.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada standar penulisan simpulan di ujung tabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian perancangan tabel di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'stabil' tanpa menyebut apakah itu stabil Lyapunov, asimptotik, lokal, atau global.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum uji Lyapunov</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas jebakan yang paling sering merusak pembuktian kestabilan Lyapunov, beserta cara cepat mengenali dan memperbaikinya.</p>

  <details>
  <summary><h3>A. Memilih fungsi yang tak definit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali bahaya memilih kandidat V(x) yang tidak definit positif seperti fungsi bernilai nol di luar titik setimbang atau mengandung suku negatif (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat semidefinit seperti V = x<sup>2</sup> di R<sup>2</sup></li>
    <li>Kandidat tak tentu seperti V = x<sup>2</sup> &minus; y<sup>2</sup></li>
    <li>Dampaknya pada garis kontur (tidak tertutup)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila V tidak definit positif, himpunan sublevel {x : V(x) &le; c} tidak membentuk lingkungan tertutup terbatas di sekitar titik asal, sehingga lintasan dapat lolos ke tak hingga walaupun V&#775; &le; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek apakah V(x) = 0 hanya mempunyai solusi tunggal x = 0 di domain D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh gagal: pada x&prime; = &minus;x, y&prime; = y, kandidat V = x<sup>2</sup> memberikan V&#775; = &minus;2x<sup>2</sup> &le; 0! Namun titik asal jelas tak stabil karena y(t) = y<sub>0</sub>e<sup>t</sup> meledak. Latihan: mengapa V = x<sup>2</sup> gagal? (Kunci: V tidak definit positif karena bernilai 0 di seluruh sumbu y.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menyoroti kegagalan syarat dasar positif definit.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali syarat wajib Bab 3 dan Bab 12D.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa tanda V&#775; tanpa memastikan V positif definit.</p>
  </details>

  <details>
  <summary><h3>B. Salah menurunkan sepanjang lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kekeliruan hitung pada aturan rantai V&#775; = &nabla;V &middot; f, termasuk tanda negatif, urutan peubah, dan suku parsial waktu (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda minus tertinggal pada suku silang</li>
    <li>Tertukar antara komponen x&prime; dan y&prime;</li>
    <li>Lupa mengalikan turunan parsial &part;V/&part;x dengan dx/dt</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk V(x, y), rumus baku adalah V&#775; = (&part;V/&part;x)x&prime; + (&part;V/&part;y)y&prime;. Kesalahan satu tanda pada suku silang dapat mengubah fungsi stabil menjadi tampak tak tentu atau sebaliknya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji hasil V&#775; secara numerik di satu titik uji (x<sub>0</sub>, y<sub>0</sub>) menggunakan selisih hingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika V = x<sup>2</sup> + xy + y<sup>2</sup>, maka &part;V/&part;x = 2x + y dan &part;V/&part;y = x + 2y. Kesalahan umum adalah menulis &part;V/&part;x = 2x saja dan melupakan suku +y. Latihan: hitung V&#775; di titik (1, 1) untuk x&prime; = &minus;x, y&prime; = &minus;2y. (Kunci: (3)(&minus;1) + (3)(&minus;2) = &minus;9.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada ketelitian diferensiasi sepanjang lintasan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi audit numerik di Bab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku turunan silang saat menurunkan bentuk kuadratik penuh.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan dari satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa memeriksa tanda V&#775; di satu atau beberapa titik sampel saja tidak pernah sah untuk membuktikan kestabilan (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti kestabilan bersifat universal untuk semua x dalam D</li>
    <li>Satu titik V&#775; positif memang cukup menggagalkan kandidat</li>
    <li>Tetapi seratus titik V&#775; negatif belum cukup membuktikan ND</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara logika, tanda negatif di satu titik tidak menyingkirkan kemungkinan adanya celah sempit (sektor tipis) di dekat titik asal tempat V&#775; bernilai positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktorisasi aljabar, melengkapi kuadrat, atau diskriminan untuk membuktikan tanda di seluruh domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinjau V&#775; = &minus;x<sup>2</sup> + 10xy &minus; y<sup>2</sup>. Di sumbu x dan sumbu y keduanya negatif, namun di sepanjang garis y = x didapat V&#775; = +8x<sup>2</sup> positif! Latihan: cari satu garis lain tempat V&#775; positif. (Kunci: misalnya y = 2x memberi V&#775; = &minus;1 + 20 &minus; 4 = +15x<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Mengingatkan perbedaan bukti analitik dengan uji sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Bab 12D dan Bab 13D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji V&#775; hanya pada (1, 0) dan (0, 1) lalu menyimpulkan negatif definit.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan protokol perbaikan langkah demi langkah ketika suatu kandidat Lyapunov gagal memberi putusan (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: sesuaikan bobot diagonal ax<sup>2</sup> + by<sup>2</sup></li>
    <li>Langkah 2: tambahkan suku silang 2cxy atau pecahkan melalui persamaan Lyapunov linear</li>
    <li>Langkah 3: terapkan LaSalle atau beralih ke analisis linearisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan satu kandidat tidak berarti kegagalan metode Lyapunov. Untuk sistem yang linearisasinya Hurwitz, selalu ada matriks P definit positif solusi A<sup>T</sup>P + PA = &minus;Q yang menghasilkan kandidat kuadratik yang berhasil secara lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan urutan perbaikan dari yang paling ringan secara aljabar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x&prime; = y, y&prime; = &minus;x &minus; y, kandidat V = x<sup>2</sup> + y<sup>2</sup> memberi V&#775; = &minus;2y<sup>2</sup> (hanya NSD). Perbaikan: tambahkan suku silang &epsilon;xy (misal V = x<sup>2</sup> + xy + y<sup>2</sup>) atau gunakan prinsip LaSalle. Latihan: hitung V&#775; untuk V = x<sup>2</sup> + xy + y<sup>2</sup>. (Kunci: V&#775; = &minus;x<sup>2</sup> &minus; y<sup>2</sup>, langsung ND!)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada strategi koreksi kandidat yang praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan pemecahan masalah saat mengerjakan Bab 14 sampai Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyerah pada satu kandidat tanpa mencoba pembobotan ulang atau suku silang.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menerka fungsi energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih keterampilan mengidentifikasi dan memperbaiki fungsi energi yang tidak lengkap pada sistem dua dimensi (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyeimbangkan suku berderajat beda</li>
    <li>Mengenali fungsi kuadratik yang perlu tambahan suku kuartik</li>
    <li>Menguji kandidat yang telah diperbaiki</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem x&prime; = &minus;y &minus; x<sup>3</sup>, y&prime; = x &minus; y<sup>3</sup>, bila seseorang mencoba V = x<sup>2</sup> + 2y<sup>2</sup> maka suku silang 2xy tidak saling meniadakan; dengan menyamakan bobot menjadi V = x<sup>2</sup> + y<sup>2</sup>, suku silang lenyap sempurna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih rasio bobot a : b yang membatalkan suku silang dominan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem: x&prime; = &minus;2y &minus; x<sup>3</sup>, y&prime; = x &minus; y<sup>3</sup>. Suku silang dari V = ax<sup>2</sup> + by<sup>2</sup> ialah (&minus;4a + 2b)xy. Agar nol, pilih b = 2a, misalnya a = 1, b = 2 sehingga V = x<sup>2</sup> + 2y<sup>2</sup>. Latihan: hitung V&#775;. (Kunci: V&#775; = &minus;2x<sup>4</sup> &minus; 4y<sup>4</sup>, ND global.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penentuan rasio bobot pembatal suku silang.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 13D sebelum masuk ke latihan mandiri Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan V = x<sup>2</sup> + y<sup>2</sup> secara otomatis pada sistem tak simetris.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan daftar periksa akhir untuk mendeteksi kesalahan klasik pada ekspresi tanda turunan sebelum menulis simpulan (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek keseragaman derajat suku dekat nol</li>
    <li>Cek syarat radial tak terbatas bila klaim global</li>
    <li>Cek kembali tanda setiap suku setelah penyederhanaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pertanyaan saringan akhir: (1) apakah V(x) benar-benar definit positif? (2) apakah V&#775;(x) tidak berubah tanda positif di arah mana pun? (3) apakah cakupan lokal/global didukung oleh radial tak terbatas atau himpunan sublevel &Omega;<sub>c</sub>?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Centang ketiga pertanyaan secara berurutan pada setiap pembuktian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa klaim: "V = x<sup>2</sup>/(1+x<sup>2</sup>) + y<sup>2</sup> memiliki V&#775; negatif definit global, jadi GAS." Saringan (3) gagal karena saat x &rarr; &infin; dan y = 0, V &rarr; 1 (tidak radial tak terbatas!). Latihan: perbaiki klaim tersebut. (Kunci: tidak bisa langsung menyimpulkan GAS tanpa analisis tambahan pada himpunan tak terbatas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar periksa diagnostik penutup bab kesalahan umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengantar ke Bab 14 sampai Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan syarat radial tak terbatas saat menyatakan kestabilan global.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan fungsi kuadrat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan terstruktur menggunakan fungsi Lyapunov kuadratik untuk sistem dua peubah, tiga peubah, dan kasus campuran.</p>

  <details>
  <summary><h3>A. Soal dua peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih konstruksi dan audit fungsi Lyapunov kuadratik pada sistem otonom dua peubah (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: sistem simetris teredam</li>
    <li>Soal 2: sistem dengan suku silang tak seimbang</li>
    <li>Soal 3: sistem linearisasi dengan gangguan nonlinier orde tiga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem planar, pilih V(x, y) = ax<sup>2</sup> + 2bxy + cy<sup>2</sup> dan pastikan a &gt; 0, ac &minus; b<sup>2</sup> &gt; 0 sebelum menganalisis V&#775;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kandidat, uji definit positif, hitung V&#775;, lalu simpulkan lokal atau global.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: selidiki titik (0, 0) pada (1) x&prime; = &minus;x + 2y, y&prime; = &minus;2x &minus; y; (2) x&prime; = &minus;x &minus; y<sup>3</sup>, y&prime; = x &minus; y; (3) x&prime; = &minus;x + xy<sup>2</sup>, y&prime; = &minus;y &minus; x<sup>2</sup>y. (Kunci ringkas: (1) V = x<sup>2</sup>+y<sup>2</sup>, V&#775; = &minus;2x<sup>2</sup>&minus;2y<sup>2</sup>, GAS; (2) V = x<sup>2</sup>+y<sup>2</sup>, V&#775; = &minus;2x<sup>2</sup>&minus;2y<sup>2</sup>&minus;2xy<sup>3</sup>+2xy; uji ulang bobot atau lokal; (3) V = x<sup>2</sup>+y<sup>2</sup>, V&#775; = &minus;2x<sup>2</sup>&minus;2y<sup>2</sup>, GAS karena suku silang saling hapus!)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan terfokus pada sistem R<sup>2</sup> dengan kandidat kuadratik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode Bab 12 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan sistem (3) tanpa menyadari bahwa +2x<sup>2</sup>y<sup>2</sup> dan &minus;2x<sup>2</sup>y<sup>2</sup> tepat batal.</p>
  </details>

  <details>
  <summary><h3>B. Soal tiga peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas keterampilan fungsi Lyapunov kuadratik ke sistem berdimensi tiga dengan tiga minor utama (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal dengan pembatalan suku silang siklik</li>
    <li>Soal dengan persamaan Lyapunov tiga dimensi</li>
    <li>Pemeriksaan kriteria Sylvester untuk matriks 3&times;3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks simetris P berukuran 3&times;3, kriteria definit positif mensyaratkan ketiga minor utama berurutan (&Delta;<sub>1</sub>, &Delta;<sub>2</sub>, &Delta;<sub>3</sub>) bernilai positif ketat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari bobot diagonal a, b, c terlebih dahulu sebelum menambah suku silang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: uji kestabilan (0, 0, 0) pada x&prime; = &minus;x + yz, y&prime; = &minus;2y &minus; xz, z&prime; = &minus;3z. Gunakan V = x<sup>2</sup> + y<sup>2</sup> + z<sup>2</sup>. (Kunci: V&#775; = &minus;2x<sup>2</sup> &minus; 4y<sup>2</sup> &minus; 6z<sup>2</sup> + 2xyz &minus; 2xyz = &minus;2x<sup>2</sup> &minus; 4y<sup>2</sup> &minus; 6z<sup>2</sup>, negatif definit global sehingga titik nol GAS!)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan berfokus pada sistem R<sup>3</sup> berstruktur rapi.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan kompleksitas dari Bab 14A.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa elemen diagonal positif pada matriks 3&times;3 tanpa menghitung determinan.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal yang memadukan fungsi kuadratik dengan syarat wilayah lokal atau prinsip invariansi LaSalle (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal dengan tanda V&#775; lokal saja</li>
    <li>Soal dengan V&#775; semidefinit negatif</li>
    <li>Soal dengan parameter bebas k untuk dicari rentangnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beberapa soal menuntut penentuan rentang parameter k &gt; 0 agar bentuk kuadratik tetap menghasilkan V&#775; negatif definit atau negatif semidefinit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan kondisi definit sebagai pertidaksamaan parameter k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: tentukan rentang k sehingga V = x<sup>2</sup> + ky<sup>2</sup> membuktikan kestabilan global untuk x&prime; = &minus;x + 3y, y&prime; = &minus;x &minus; 2y. (Kunci: suku silang (6 &minus; 2k)xy = 0 saat k = 3, sehingga V&#775; = &minus;2x<sup>2</sup> &minus; 12y<sup>2</sup> negatif definit global pada k = 3.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada soal analitik berparameter dan lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji fleksibilitas pemilihan parameter bobot.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih k = 0 sehingga V kehilangan sifat definit positif.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan langkah pembahasan terperinci dan alternatif kandidat untuk soal-soal pilihan Bab 14A sampai 14C (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah aljabar lengkap tanpa lompatan</li>
    <li>Verifikasi domain dan keseragaman</li>
    <li>Catatan perbandingan bila ada dua kandidat berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembahasan yang baik selalu memuat tiga pos: (1) uji definit positif V, (2) penurunan V&#775; beserta penyederhanaannya, dan (3) simpulan resmi beserta alasan teorema.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jawaban mandiri dengan ketiga pos pembahasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem Bab 14A(3), x&prime; = &minus;x + xy<sup>2</sup>, y&prime; = &minus;y &minus; x<sup>2</sup>y: V = x<sup>2</sup> + y<sup>2</sup> &rarr; V&#775; = 2x(&minus;x + xy<sup>2</sup>) + 2y(&minus;y &minus; x<sup>2</sup>y) = &minus;2x<sup>2</sup> &minus; 2y<sup>2</sup>. Karena V radial tak terbatas dan V&#775; ND di seluruh R<sup>2</sup>, titik (0, 0) stabil asimptotik global. Latihan: cek apakah V = x<sup>2</sup> + 2y<sup>2</sup> juga berhasil. (Kunci: muncul &minus;2x<sup>2</sup>y<sup>2</sup>, justru tetap ND global!)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada audit langkah kerja dan solusi alternatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci verifikasi bagi Bab 14A, 14B, dan 14C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencocokkan hanya kata 'stabil' di akhir tanpa memverifikasi jenis dan cakupannya.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pemeriksaan cepat tanda ekspresi kuadratik hasil latihan dengan metode melengkapi kuadrat (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah Ax<sup>2</sup> + Bxy + Cy<sup>2</sup> menjadi bentuk kuadrat sempurna</li>
    <li>Cek diskriminan B<sup>2</sup> &minus; 4AC</li>
    <li>Uji satu titik diagonal sebagai pengontrol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu bentuk kuadratik Ax<sup>2</sup> + Bxy + Cy<sup>2</sup> negatif definit jika dan hanya jika A &lt; 0 dan B<sup>2</sup> &minus; 4AC &lt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai diskriminan sebelum memutuskan apakah perlu mencari kandidat baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa V&#775; = &minus;2x<sup>2</sup> + 3xy &minus; 2y<sup>2</sup>. Di sini A = &minus;2 &lt; 0 dan B<sup>2</sup> &minus; 4AC = 9 &minus; 16 = &minus;7 &lt; 0, sehingga V&#775; benar-benar negatif definit! Latihan: periksa V&#775; = &minus;x<sup>2</sup> + 3xy &minus; 2y<sup>2</sup>. (Kunci: B<sup>2</sup> &minus; 4AC = 9 &minus; 8 = +1 positif, bukan ND.)</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik aljabar cepat untuk memvalidasi tanda turunan kuadratik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian latihan fungsi kuadrat Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap koefisien tengah positif otomatis membuat ekspresi tak tentu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan fungsi energi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengasah keterampilan menerapkan fungsi energi Lyapunov pada model pegas nonlinier, pendulum teredam, dan sistem campuran.</p>

  <details>
  <summary><h3>A. Soal pegas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih analisis kestabilan berbagai model pegas nonlinier teredam menggunakan fungsi energi total (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pegas keras (hardening spring) k<sub>1</sub>x + k<sub>3</sub>x<sup>3</sup></li>
    <li>Pegas lunak (softening spring) k<sub>1</sub>x &minus; k<sub>3</sub>x<sup>3</sup></li>
    <li>Menaksir batas aman bagi pegas lunak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pegas lunak x&Prime; + bx&prime; + x &minus; x<sup>3</sup> = 0 memiliki potensial U(x) = x<sup>2</sup>/2 &minus; x<sup>4</sup>/4 dengan puncak di x = &plusmn;1 bernilai U = 1/4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun energi V = y<sup>2</sup>/2 + U(x) lalu cari titik kritis U&prime;(x) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: tentukan rentang energi awal agar pegas lunak x&Prime; + 0,4x&prime; + x &minus; x<sup>3</sup> = 0 kembali ke (0, 0). (Kunci: V(x<sub>0</sub>, y<sub>0</sub>) &lt; 1/4 dan |x<sub>0</sub>| &lt; 1 menjamin lintasan terperangkap lalu meluruh ke (0, 0) oleh LaSalle.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada model pegas satu derajat kebebasan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konsep energi Bab 11 pada soal latihan.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan syarat |x<sub>0</sub>| &lt; 1 untuk pegas lunak sehingga titik di luar sumur ikut terhitung.</p>
  </details>

  <details>
  <summary><h3>B. Soal pendulum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kestabilan pendulum sederhana dan pendulum teredam dengan fungsi energi trigonometris (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik setimbang bawah (&theta; = 0)</li>
    <li>Titik setimbang atas (&theta; = &pi;)</li>
    <li>Pengaruh redaman viskos pada konvergensi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendulum tak teredam &theta;&Prime; + sin &theta; = 0 hanya stabil Lyapunov di (0, 0) karena V&#775; = 0 identik. Penambahan redaman b&theta;&prime; (b &gt; 0) membuat V&#775; = &minus;b&omega;<sup>2</sup> &le; 0 dan memicu kestabilan asimptotik lokal via LaSalle.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah posisi awal berada di dalam selang (&minus;&pi;, &pi;) dengan V &lt; 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: untuk &theta;&Prime; + 0,5&theta;&prime; + sin &theta; = 0, periksa apakah kondisi awal (&theta;<sub>0</sub>, &omega;<sub>0</sub>) = (&pi;/2, 1) kembali ke (0, 0). (Kunci: V = 1/2 + (1 &minus; cos(&pi;/2)) = 1,5 lebih kecil dari 2, ya kembali ke (0, 0).)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada energi pendulum klasik dan teredam.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi latihan Bab 15A dengan potensial periodik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pendulum tak teredam stabil asimptotik karena energinya tidak bertambah.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan gagasan potensial nonlinier dengan suku redaman bergantung posisi atau kecepatan nonlinier (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Redaman kubik b(x&prime;)<sup>3</sup></li>
    <li>Redaman kuadratik |x&prime;|x&prime;</li>
    <li>Osilator dengan dua sumur potensial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama gaya redaman g(v) memenuhi v g(v) &gt; 0 untuk v &ne; 0, maka E&#775; = &minus;v g(v) selalu negatif semidefinit dan mengarah pada himpunan S = {v = 0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda v g(v) tanpa perlu memecahkan persamaan diferensialnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: selidiki titik setimbang x = 0 pada x&Prime; + |x&prime;|x&prime; + x + x<sup>5</sup> = 0. (Kunci: V = y<sup>2</sup>/2 + x<sup>2</sup>/2 + x<sup>6</sup>/6; V&#775; = &minus;|y|y<sup>2</sup> &le; 0; dengan LaSalle, (0, 0) stabil asimptotik global.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menangani hukum redaman tak linier yang umum dalam fisika.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas ruang gerak latihan sebelum pembahasan Bab 15D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis turunan x<sup>6</sup>/6 secara salah atau ragu dengan nilai mutlak pada |y|y<sup>2</sup>.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan pembahasan langkah penuh untuk memeriksa energi, himpunan invarians M, dan batas pelarian (Strogatz, 2015, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi titik kritis U&prime;(x) = 0</li>
    <li>Batas penghalang potensial U<sub>max</sub></li>
    <li>Konfirmasi invariansi M = {(x*, 0)}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem potensial ganda U(x) = x<sup>4</sup>/4 &minus; x<sup>2</sup>/2 dengan redaman, energi awal kurang dari 0 menentukan ke sumur mana (x = +1 atau x = &minus;1) lintasan akan mengendap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai E<sub>0</sub> terhadap nilai U(0) = 0 pada pemisah kedua sumur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kondisi awal (x<sub>0</sub>, v<sub>0</sub>) = (0,8, 0,2), maka E<sub>0</sub> = 0,02 + (0,4096/4 &minus; 0,64/2) = 0,02 + 0,1024 &minus; 0,32 = &minus;0,1976 &lt; 0. Karena x<sub>0</sub> &gt; 0, lintasan pasti mengendap ke (1, 0). Latihan: bagaimana bila x<sub>0</sub> = &minus;0,8? (Kunci: pasti mengendap ke (&minus;1, 0).)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis sumur ganda dan daerah atraksi terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Mengukuhkan pemahaman atas Bab 15A sampai 15C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan titik asal sebagai satu-satunya tujuan meski energi awal berada di dalam sumur kanan atau kiri.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel ringkasan hasil latihan fungsi energi mencakup potensial, penghalang energi, dan sifat kestabilan (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nama model dan titik setimbang</li>
    <li>Rumus V dan E&#775;</li>
    <li>Taksiran energi aman maksimum V<sub>max</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan akhir membantu membandingkan dengan cepat model mana yang stabil asimptotik global (V<sub>max</sub> = &infin;) dan mana yang hanya lokal (V<sub>max</sub> berhingga).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tabel tiga kolom untuk setiap soal latihan di Bab 15.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: Pegas keras Duffing &rarr; V<sub>max</sub> = &infin; (GAS); Pegas lunak &rarr; V<sub>max</sub> = 1/4 (lokal); Pendulum teredam &rarr; V<sub>max</sub> = 2 (lokal). Latihan: tambahkan baris untuk x&Prime; + x&prime; + sinh x = 0. (Kunci: U = cosh x &minus; 1, V<sub>max</sub> = &infin;, GAS.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 dengan pemetaan perbandingan yang ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bahan transisi ke soal cerita Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat batas V<sub>max</sub> tanpa menjelaskan titik pelana yang menentukan batas tersebut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita kestabilan posisi setimbang</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih alih bahasa dari masalah nyata (teknik, fisika, dan biologi) ke model diferensial, lalu membuktikan kestabilannya dengan metode Lyapunov.</p>

  <details>
  <summary><h3>A. Membaca model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan deskripsi naratif posisi setimbang fisis atau biologis menjadi sistem otonom standar x&prime; = f(x) dengan titik uji di (0, 0) (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi peubah keadaan dan parameter positif</li>
    <li>Menemukan titik setimbang operasional x*</li>
    <li>Melakukan pergeseran koordinat u = x &minus; x*</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah pertama setiap soal cerita adalah memastikan arti fisis semua parameter (positif/negatif) dan menggeser koordinat sehingga titik setimbang yang diuji berada tepat di titik asal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis definisi peubah baru u = x &minus; x* dan nyatakan sistem dalam u.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Narasi: bandul lengan robot bekerja di sekitar sudut &theta;* = 0 dengan redaman proporsional kecepatan. Model pergeseran u<sub>1</sub> = &theta;, u<sub>2</sub> = &theta;&prime; menghasilkan u<sub>1</sub>&prime; = u<sub>2</sub>, u<sub>2</sub>&prime; = &minus;a sin u<sub>1</sub> &minus; bu<sub>2</sub> dengan a, b &gt; 0. Latihan: bila sasaran sudut ialah &theta;* = &pi;/6 dengan torsi konstan T = a/2, definisikan u<sub>1</sub>. (Kunci: u<sub>1</sub> = &theta; &minus; &pi;/6.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan pemodelan dan pergeseran koordinat titik kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar ke proses pemilihan fungsi pada Bab 16B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan V = x<sup>2</sup> + y<sup>2</sup> sebelum menggeser titik setimbang x* &ne; 0 ke titik asal.</p>
  </details>

  <details>
  <summary><h3>B. Memilih fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kandidat Lyapunov yang selaras dengan konteks soal cerita, baik energi fisis maupun fungsi kuadratik/logaritmik (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi mekanis untuk sistem pegas/robotik</li>
    <li>Fungsi kuadratik untuk sistem kendali linear-plus-nonlinier</li>
    <li>Fungsi Volterra untuk model populasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk model populasi predator-mangsa Lotka-Volterra klasik dengan titik koeksistensi (x*, y*), fungsi Lyapunov non-kuadratik V(x, y) = (x &minus; x* &minus; x* ln(x/x*)) + (y &minus; y* &minus; y* ln(y/y*)) sangat alami karena terdefinisi di kuadran pertama x, y &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih kandidat berdasarkan domain alami (R<sup>n</sup> atau kuadran positif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kendali suhu u&prime; = &minus;ku &minus; u<sup>3</sup> dengan k &gt; 0, fungsi kuadratik sederhana V = u<sup>2</sup>/2 langsung cocok. Latihan: cek V(x*, y*) pada fungsi Volterra. (Kunci: V(x*, y*) = 0 karena ln(1) = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menyesuaikan jenis kandidat dengan sifat domain masalah nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 16A dengan langkah pengujian Bab 16C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih fungsi yang tidak mencerminkan kendala domain positif (misal membiarkan x negatif pada model populasi).</p>
  </details>

  <details>
  <summary><h3>C. Menguji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan seluruh rangkaian uji definit positif, turunan orbital V&#775;, dan bila perlu prinsip LaSalle terhadap model soal cerita (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan V positif definit di domain operasional</li>
    <li>Menyederhanakan V&#775; dengan hati-hati memakai asumsi parameter</li>
    <li>Memeriksa apakah ada titik setimbang lain di domain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada soal cerita, batas parameter fisis (seperti massa m &gt; 0, gesekan b &gt; 0, induktansi L &gt; 0) merupakan kunci utama yang menentukan tanda setiap suku dalam V dan V&#775;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai secara eksplisit di setiap langkah di mana syarat positif parameter digunakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model Lotka-Volterra teredam, suku tambahan &minus;&epsilon;x<sup>2</sup> memberi tambahan &minus;&epsilon;(x &minus; x*)<sup>2</sup> negatif pada V&#775; sehingga titik koeksistensi berubah dari sekadar pusat menjadi stabil asimptotik! Latihan: periksa apakah V = x &minus; x* &minus; x* ln(x/x*) positif untuk semua x &gt; 0 kecuali x*. (Kunci: ya, karena x &minus; 1 &minus; ln x &ge; 0 untuk semua x &gt; 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembuktian analitik yang bersih untuk soal terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemilihan fungsi Bab 16B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan syarat parameter positif ketika menyimpulkan tanda V&#775;.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan simpulan matematis kembali ke bahasa operasional yang dapat dipakai pengambil keputusan atau insinyur (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah istilah 'stabil asimptotik lokal' ke arti fisis</li>
    <li>Menyatakan rentang gangguan awal yang masih dapat dipulihkan</li>
    <li>Menjelaskan apa yang terjadi bila gangguan melampaui batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan operasional yang baik tidak berhenti pada frasa teknis, melainkan menerjemahkannya: misalnya, "setiap penyimpangan awal di bawah batas energi ini akan kembali meredam ke posisi kerja tanpa berayun lepas."</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan satu kalimat matematis formal dan satu kalimat makna fisis praktis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lengan robot Bab 16A dengan redaman b &gt; 0 dan batas V &lt; 2a, simpulan praktisnya ialah robot selalu kembali ke posisi tegak bawah selama energi ayunan awal tidak cukup untuk melewatinya ke puncak atas. Latihan: terjemahkan arti 'GAS' pada sistem pemanas ruangan. (Kunci: suhu selalu kembali ke set-point berapa pun gangguan suhu awalnya.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi praktis dari putusan Lyapunov.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 16C dengan laporan kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis simpulan yang tidak menjawab pertanyaan praktis dalam narasi soal.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menerka fungsi energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pemilihan cepat fungsi energi yang disesuaikan pada tiga skenario nyata berbeda (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario katup pegas hidraulik</li>
    <li>Skenario generator sinkron sederhana</li>
    <li>Skenario kontrol kecepatan motor DC nonlinier</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skenario generator sinkron &delta;&Prime; + D&delta;&prime; = P<sub>m</sub> &minus; P<sub>e</sub> sin &delta; identik dengan struktur pendulum bertorsi konstan, sehingga energi V = &omega;<sup>2</sup>/2 + &int;(P<sub>e</sub> sin s &minus; P<sub>m</sub>)ds sangat efektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali kemiripan struktur persamaan dengan sistem klasik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk generator dengan D &gt; 0, P<sub>e</sub> &gt; P<sub>m</sub> &gt; 0, dan titik kerja &delta;* = arcsin(P<sub>m</sub>/P<sub>e</sub>), turunan energi V&#775; = &minus;D&omega;<sup>2</sup> &le; 0. Latihan: tentukan batas sudut atas (titik sadel) untuk generator ini. (Kunci: &delta;<sub>s</sub> = &pi; &minus; &delta;*.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pemetaan struktur soal baru ke fungsi energi baku.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya intuisi pemodelan sebelum Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memaksakan energi linear pegas pada gaya pemulih sinusoidal.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa tanda V&#775; terhadap semua batasan fisis soal cerita, termasuk kemungkinan saturasi atau gesekan balik (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek dimensi satuan di setiap suku V&#775;</li>
    <li>Uji kondisi batas ekstrem (seperti sudut besar atau arus nol)</li>
    <li>Pastikan tidak ada asumsi fisis yang dilanggar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis dimensi adalah alat audit tercepat pada soal cerita: semua suku dalam V harus bersatuan energi yang sama (misal Joule), dan semua suku dalam V&#775; bersatuan daya (Watt).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan satuan suku kinetik, potensial, dan disipasi secara tertulis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika V = mv<sup>2</sup>/2 + kx<sup>2</sup>/2 (Joule), maka V&#775; = &minus;bv<sup>2</sup> harus bersatuan (N&middot;s/m)(m<sup>2</sup>/s<sup>2</sup>) = N&middot;m/s = Watt. Latihan: cek dimensi V&#775; bila b berdimensi N/m. (Kunci: tidak cocok, menghasilkan N&middot;m/s<sup>2</sup>, ada kesalahan model!)</p>

  <h4>Batas Cakupan</h4>
  <p>Memakai analisis dimensi sebagai pengaman tanda dan rumus.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dengan pemeriksaan kewajaran fisis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketidaksesuaian satuan saat menggabungkan konstanta dari narasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir wilayah aman</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan cara menaksir daerah atraksi (region of attraction) secara aman menggunakan himpunan sublevel terbesar V(x) kurang dari c yang masih berada di dalam zona V&#775; negatif.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan taksiran wilayah aman menggunakan dua kandidat Lyapunov berbeda pada satu sistem nonlinier yang sama (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan sublevel &Omega;<sub>c</sub> = {x : V(x) &le; c}</li>
    <li>Syarat agar &Omega;<sub>c</sub> termuat di dalam daerah D<sub>&minus;</sub> = {x : V&#775;(x) negatif}</li>
    <li>Perbandingan bentuk bulat versus elips</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan sublevel terbesar &Omega;<sub>c*</sub> yang tetap terbatas dan sepenuhnya terletak di dalam daerah tempat V&#775;(x) &lt; 0 (selain di nol) merupakan taksiran dalam (konservatif) yang dijamin sah bagi daerah atraksi sejati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari nilai c terbesar sebelum kurva V(x) = c menyentuh kurva batas V&#775;(x) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinjau x&prime; = &minus;x + x<sup>2</sup>, y&prime; = &minus;y dengan V = x<sup>2</sup> + y<sup>2</sup>. Maka V&#775; = &minus;2x<sup>2</sup>(1 &minus; x) &minus; 2y<sup>2</sup>, negatif pasti untuk x &lt; 1. Lingkaran terbesar yang termuat dalam x &lt; 1 ialah x<sup>2</sup> + y<sup>2</sup> &lt; 1 (c* = 1). Latihan: apakah titik (0,5, 0,5) berada dalam &Omega;<sub>c*</sub>? (Kunci: 0,25 + 0,25 = 0,5 lebih kecil dari 1, ya.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan konstruksi himpunan sublevel &Omega;<sub>c</sub> sebagai jaminan aman.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep lokal Bab 3 menjadi ukuran kuantitatif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh daerah D<sub>&minus;</sub> otomatis menjadi daerah atraksi (padahal lintasan bisa keluar dari D<sub>&minus;</sub>!).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah batas wilayah aman &Omega;<sub>c*</sub> konsisten dengan lokasi titik setimbang tak stabil terdekat dan tidak melebihi batas sejati (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek lokasi titik pelana atau titik tak stabil lain</li>
    <li>Memastikan &Omega;<sub>c*</sub> benar-benar tertutup dan terbatas</li>
    <li>Mengecek secara numerik lintasan di luar &Omega;<sub>c*</sub></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran dalam &Omega;<sub>c*</sub> yang benar tidak boleh pernah mengandung titik setimbang kedua selain titik uji. Bila suatu kurva level memuat titik pelana, nilai c sudah melewati batas sejati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi V(x<sub>s</sub>) di semua titik setimbang lain sebagai batas atas keras bagi c*.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x&prime; = &minus;x + x<sup>2</sup>, y&prime; = &minus;y, titik setimbang kedua adalah (1, 0) dengan V(1, 0) = 1. Taksiran c* = 1 tepat menyentuh (1, 0), jadi lingkaran terbuka x<sup>2</sup> + y<sup>2</sup> &lt; 1 wajar dan maksimal untuk kandidat lingkaran tersebut. Latihan: bagaimana bila ada titik awal (0,9, 0)? (Kunci: menuju nol karena 0,81 lebih kecil dari 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi batas geometris terhadap titik setimbang lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 17A dengan uji kewajaran topologis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kandidat yang tak terbatas ke arah tertentu lalu menganggap &Omega;<sub>c</sub> sebagai bola aman.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan secara jujur sifat konservatif dari taksiran wilayah aman Lyapunov dan peluang perluasannya dengan kandidat yang lebih baik (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>&Omega;<sub>c*</sub> adalah syarat cukup, bukan syarat perlu</li>
    <li>Titik di luar &Omega;<sub>c*</sub> bisa jadi tetap konvergen</li>
    <li>Peningkatan bentuk kandidat dapat memperluas luas wilayah aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena daerah atraksi sejati biasanya tidak berbentuk lingkaran, mengubah V dari lingkaran ke elips atau menambahkan suku orde tinggi sering memperluas taksiran aman secara signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan taksiran sebagai batas bawah aman (misal: "minimal seluruh titik dalam lingkaran berjari-jari 1").</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh x&prime; = &minus;x + x<sup>2</sup>, y&prime; = &minus;y, sebenarnya seluruh setengah bidang x &lt; 1 menuju (0, 0) (karena y selalu meluruh mandiri). Lingkaran x<sup>2</sup> + y<sup>2</sup> &lt; 1 benar dan aman, namun sangat konservatif dibanding x &lt; 1. Latihan: mengapa titik (&minus;5, 0) konvergen meski di luar lingkaran? (Kunci: x&prime; = &minus;x + x<sup>2</sup> positif saat x negatif, sehingga x langsung ditarik menuju 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan makna konservatif taksiran sublevel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelajaran metodologis sebelum studi kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan titik di luar &Omega;<sub>c*</sub> pasti divergen hanya karena tidak lolos uji Lyapunov.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan rumus kandidat, nilai ambang c*, dan ilustrasi bentuk geometris wilayah aman dalam catatan teknis (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat nilai c* dan cara mencarinya</li>
    <li>Menuliskan pertidaksamaan eksplisit daerah aman</li>
    <li>Mencatat posisi titik kritis pembatas (touching point)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan wilayah aman lengkap memudahkan pembandingan langsung antar kandidat apabila dilakukan optimasi bentuk fungsi Lyapunov di kemudian hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan format ringkas: V, syarat V&#775; negatif, titik singgung, c*, dan pertidaksamaan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Format contoh: V = x<sup>2</sup> + 2y<sup>2</sup> | V&#775; negatif bila y &lt; 1 | titik singgung (0, 1) | c* = 2 | wilayah aman: x<sup>2</sup> + 2y<sup>2</sup> &lt; 2. Latihan: hitung panjang setengah sumbu x dan y elips tersebut. (Kunci: sumbu x sebesar &radic;2, sumbu y sebesar 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterlacakan hitungan nilai ambang c*.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi standar dokumentasi Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis hanya nilai jari-jari c* tanpa menyebutkan rumus V yang mendasarinya.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa tanda turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa titik singgung antara batas V(x) = c dan batas V&#775;(x) = 0 menggunakan syarat kesejajaran gradien (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi ekstrem terkendala: &nabla;V = &lambda; &nabla;V&#775;</li>
    <li>Menemukan kandidat nilai minimum V pada kurva V&#775; = 0</li>
    <li>Uji kembali titik di dalam sublevel terpilih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memaksimalkan c agar V(x) = c tetap berada dalam V&#775;(x) &lt; 0, masalah tersebut setara dengan meminimalkan V(x) pada kendala V&#775;(x) = 0 (dengan pengali Lagrange).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan &nabla;V = &lambda;&nabla;V&#775; bersama V&#775; = 0, lalu pilih nilai V positif terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V = x<sup>2</sup> + y<sup>2</sup> dengan batas V&#775; = 0 di garis x + y = 2: &nabla;V = (2x, 2y) = &lambda;(1, 1) memberi x = y = 1. Jadi c* = 1<sup>2</sup> + 1<sup>2</sup> = 2 (lingkaran berjari-jari &radic;2). Latihan: uji tanda x + y &minus; 2 di titik (0,5, 0,5). (Kunci: &minus;1 negatif, berada di sisi aman.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan geometri sublevel dengan pengali Lagrange dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dengan teknik penentuan c* yang tepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai V terbesar pada kurva V&#775; = 0 alih-alih nilai positif terkecil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus kestabilan rangkaian nonlinier</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh keterampilan dari Bab 1 sampai Bab 17 dalam satu kajian kasus lengkap mengenai kestabilan rangkaian RLC dengan elemen nonlinier.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun model diferensial rangkaian RLC nonlinier dari data hukum komponen dan menemukan seluruh titik operasinya (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum tegangan dan arus Kirchhoff</li>
    <li>Karakteristik resistor nonlinier i = h(v)</li>
    <li>Menentukan titik operasi setimbang (v*, i*)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rangkaian paralel atau seri dengan kapasitor C, induktor L, dan resistor nonlinier h(v), persamaan keadaan ditulis dalam peubah tegangan v dan arus i dengan parameter fisik L, C &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah persamaan ke bentuk pergeseran x<sub>1</sub> = v &minus; v*, x<sub>2</sub> = i &minus; i*.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rangkaian seri RLC dengan sumber tegangan DC E dan karakteristik resistor v<sub>R</sub> = R<sub>0</sub>i + &alpha;i<sup>3</sup> (R<sub>0</sub>, &alpha; &gt; 0): L di/dt + R<sub>0</sub>i + &alpha;i<sup>3</sup> + v = E, C dv/dt = i. Titik operasi setimbang tunggal ialah (v*, i*) = (E, 0). Dengan x<sub>1</sub> = v &minus; E dan x<sub>2</sub> = i, didapat Cx<sub>1</sub>&prime; = x<sub>2</sub> dan Lx<sub>2</sub>&prime; = &minus;x<sub>1</sub> &minus; R<sub>0</sub>x<sub>2</sub> &minus; &alpha;x<sub>2</sub><sup>3</sup>. Latihan: cek apakah titik (E, 0) unik. (Kunci: ya, karena i = 0 memaksa v = E.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemodelan rangkaian nonlinier standar.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan keterampilan pemodelan Bab 16A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tegangan sumber DC E saat menggeser koordinat v menuju nol.</p>
  </details>

  <details>
  <summary><h3>B. Menguji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan pengujian Lyapunov menggunakan fungsi energi elektromagnetik total dan prinsip invariansi LaSalle (Boyce et al., 2017, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat V = Cx<sub>1</sub><sup>2</sup>/2 + Lx<sub>2</sub><sup>2</sup>/2</li>
    <li>Uji positif definit dan radial tak terbatas</li>
    <li>Hitung V&#775; dan identifikasi himpunan invarians M</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi elektromagnetik V(x<sub>1</sub>, x<sub>2</sub>) = Cx<sub>1</sub><sup>2</sup>/2 + Lx<sub>2</sub><sup>2</sup>/2 bernilai positif definit dan radial tak terbatas di seluruh R<sup>2</sup> untuk semua C, L &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan V lalu terapkan prinsip LaSalle bila V&#775; hanya negatif semidefinit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Turunan orbital: V&#775; = x<sub>1</sub>(Cx<sub>1</sub>&prime;) + x<sub>2</sub>(Lx<sub>2</sub>&prime;) = x<sub>1</sub>x<sub>2</sub> + x<sub>2</sub>(&minus;x<sub>1</sub> &minus; R<sub>0</sub>x<sub>2</sub> &minus; &alpha;x<sub>2</sub><sup>3</sup>) = &minus;R<sub>0</sub>x<sub>2</sub><sup>2</sup> &minus; &alpha;x<sub>2</sub><sup>4</sup> &le; 0. Himpunan S = {x<sub>2</sub> = 0}. Bila x<sub>2</sub>(t) &equiv; 0 maka x<sub>2</sub>&prime; &equiv; 0 sehingga &minus;x<sub>1</sub> = 0 atau x<sub>1</sub> = 0. Jadi M = {(0, 0)}. Latihan: bagaimana jika R<sub>0</sub> = 0 tetapi &alpha; &gt; 0? (Kunci: V&#775; = &minus;&alpha;x<sub>2</sub><sup>4</sup> &le; 0, tetap GAS via LaSalle!)</p>

  <h4>Batas Cakupan</h4>
  <p>Uji lengkap satu rangkaian terpadu dari energi hingga LaSalle.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 11, Bab 12, dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim kestabilan asimptotik langsung dari V&#775; &le; 0 tanpa memeriksa himpunan S = {x<sub>2</sub> = 0}.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun simpulan kestabilan global untuk kasus pasif dan menganalisis perubahan sifat saat terdapat elemen resistansi negatif (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesimpulan kasus pasif (R<sub>0</sub> &ge; 0, &alpha; &gt; 0): GAS</li>
    <li>Perbandingan dengan kasus aktif (R<sub>0</sub> negatif)</li>
    <li>Taksiran wilayah energi di mana elemen aktif dominan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika R<sub>0</sub> &lt; 0 namun &alpha; &gt; 0, elemen aktif memasok energi di dekat titik nol (|x<sub>2</sub>| &lt; &radic;(|R<sub>0</sub>|/&alpha;)), tetapi disipasi kubik mendominasi di jauh dari nol sehingga lintasan tetap terbatas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tanda V&#775; di dekat nol versus di luar lingkaran besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk R<sub>0</sub> = &minus;1 dan &alpha; = 1, V&#775; = x<sub>2</sub><sup>2</sup>(1 &minus; x<sub>2</sub><sup>2</sup>). Di dekat nol V&#775; positif (titik setimbang tak stabil), tetapi untuk |x<sub>2</sub>| &gt; 1 disipasi menang sehingga energi total meluruh kembali ke dalam himpunan terbatas (yang kelak melahirkan siklus batas!). Latihan: cari nilai |x<sub>2</sub>| saat V&#775; tepat nol. (Kunci: |x<sub>2</sub>| = 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan hasil rangkaian nonlinier dengan transisi menuju osilasi.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi jembatan langsung menuju topik siklus batas di Buku 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan simpulan kasus pasif secara membabi buta ketika R<sub>0</sub> bernilai negatif.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh temuan kajian kasus menjadi laporan teknis singkat yang memuat model, tabel uji, bukti, dan implikasi rancangan (Strogatz, 2015, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: spesifikasi rangkaian dan titik operasi</li>
    <li>Bagian 2: tabel uji Lyapunov (PD, V&#775;, LaSalle)</li>
    <li>Bagian 3: simpulan dan rekomendasi nilai komponen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan rekayasa kestabilan yang efektif selalu menyertakan sensitivitas parameter: bagaimana kestabilan berubah bila nilai R<sub>0</sub>, L, C, atau &alpha; digeser.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan struktur tiga bagian ringkas lengkap dengan rumus dan putusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekomendasi desain contoh: untuk menjamin peredaman aman tanpa osilasi mandiri pada rangkaian uji, pertahankan karakteristik pasif R<sub>0</sub> &gt; 0 dan &alpha; &gt; 0; dengan syarat itu, tidak ada batas tegangan awal berbahaya karena sistem stabil asimptotik global. Latihan: sebutkan dampak bila C diperbesar terhadap kontur energi V. (Kunci: elips energi memipih sepanjang sumbu arus dan melebar sepanjang tegangan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyusunan laporan akhir lintas bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh kompetensi dari Buku 23 dalam satu keluaran.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyampaikan laporan tanpa mencantumkan batas keberlakuan asumsi komponen.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup Buku 23 dengan rekapitulasi akhir hasil audit rangkaian dan daftar keterampilan inti stabilitas Lyapunov (Khalil, 2002, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa kelengkapan bukti Lyapunov</li>
    <li>Ringkasan batas cakupan menuju Buku 24, 25, dan 26</li>
    <li>Verifikasi referensi utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penutupan kajian menegaskan transisi kurikulum: metode Lyapunov telah tuntas untuk memastikan kestabilan titik setimbang dan menaksir wilayah aman; fenomena osilasi tertutup terisolasi (siklus batas) akan dibahas tuntas pada Buku 24.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau ulang seluruh tabel uji Bab 12 dan arsip kasus Bab 18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daftar periksa akhir: (1) titik operasi digeser ke nol, (2) V definit positif (+ radial tak terbatas bila global), (3) V&#775; dihitung memakai aturan rantai penuh, (4) LaSalle diterapkan bila NSD, (5) hasil diterjemahkan ke bahasa fisis. Latihan: buat satu kalimat pembeda antara Buku 22 dan Buku 23. (Kunci: Buku 22 menilai stabilitas lewat linearisasi lokal, sedangkan Buku 23 membuktikannya langsung memakai fungsi energi/Lyapunov tanpa melinierkan sistem.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan penutup seluruh buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 23 dan mengantar pembaca ke Buku 24 (Siklus Batas).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan pembuktian kestabilan titik setimbang dengan bukti keberadaan siklus batas.</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<ul>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-11). John Wiley &amp; Sons. <a href="https://www.wiley.com/en-br/shop/general-introductory-mathematics/elementary-differential-equations-and-boundary-value-problems-11th-edition-p-9781119812807">https://www.wiley.com/en-br/shop/general-introductory-mathematics/elementary-differential-equations-and-boundary-value-problems-11th-edition-p-9781119812807</a></li>
  <li>Hirsch, M. W., Smale, S., &amp; Devaney, R. L. (2013). <em>Differential Equations, Dynamical Systems, and an Introduction to Chaos</em> (ed. ke-3). Academic Press / Elsevier. <a href="https://doi.org/10.1016/B978-0-12-382010-5.00001-4">https://doi.org/10.1016/B978-0-12-382010-5.00001-4</a></li>
  <li>Khalil, H. K. (2002). <em>Nonlinear Systems</em> (ed. ke-3). Prentice Hall / Pearson. <a href="https://www.pearson.com/en-gb/subject-catalog/p/nonlinear-systems-pearson-new-international-edition/P200000004623/9781292053851">https://www.pearson.com/en-gb/subject-catalog/p/nonlinear-systems-pearson-new-international-edition/P200000004623/9781292053851</a></li>
  <li>Perko, L. (2001). <em>Differential Equations and Dynamical Systems</em> (ed. ke-3). Springer-Verlag. <a href="https://doi.org/10.1007/978-1-4613-0003-8">https://doi.org/10.1007/978-1-4613-0003-8</a></li>
  <li>Strogatz, S. H. (2015). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (ed. ke-2). Westview Press / CRC Press.</li>
</ul>
</details>
