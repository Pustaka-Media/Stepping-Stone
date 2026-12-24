<h1>Respons terhadap Langkah: Domain Waktu Sistem Orde Satu dan Dua</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Kelompok Teori Sistem Kendali | Blueprint Buku 71 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Analisis domain waktu: respons sistem orde satu (time constant, gain statik) dan orde dua (underdamped/overdamped/critically damped); spesifikasi respons transient (rise time, peak time, settling time, overshoot, damping ratio ζ, frekuensi alami ωn, faktor redaman); efek pole dan zero pada respons; steady-state error dan error constants (Kp, Kv, Ka) untuk sistem tipe 0, 1, 2; pengaruh loop gain terhadap error; pendekatan metrik desain. ζ dan ωn dipakai di sini sebagai parameter respons sistem; fenomena getaran fisiknya ada di rumpun Getaran Mekanik (Buku 26–28). TIDAK membahas kestabilan formal (milik Buku 72), tidak membahas analisis frekuensi (milik Buku 73), dan tidak membahas desain controller (milik Buku 74, 76, 78).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Ogata, K. (2010). <em>Modern Control Engineering</em> (Ed. 5). Upper Saddle River: Prentice Hall.</li>
<li>Nise, N. S. (2019). <em>Control Systems Engineering</em> (Ed. 8). Hoboken: Wiley.</li>
<li>Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019). <em>Feedback Control of Dynamic Systems</em> (Ed. 8). New York: Pearson.</li>
<li>Seborg, D. E., Edgar, T. F., Mellichamp, D. A., &amp; Doyle, F. J. (2016). <em>Process Dynamics and Control</em> (Ed. 4). Hoboken: Wiley.</li>
<li>Dorf, R. C., &amp; Bishop, R. H. (2022). <em>Modern Control Systems</em> (Ed. 14). Hoboken: Pearson.</li>
</ul>

<h2>Daftar Bab Buku 71</h2>

<details>
<summary><h2>Bab 1: Pengantar Analisis Respons Domain Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan peran analisis domain waktu dan sinyal uji standar dalam menilai kinerja sistem kendali.</p>
  <details>
  <summary><h3>A. Kedudukan Respons Waktu dalam Desain Kendali</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa spesifikasi waktu menjadi tolok ukur paling intuitif sebelum melangkah ke kestabilan dan frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa spesifikasi waktu menjadi tolok ukur paling intuitif sebelum melangkah ke kestabilan dan frekuensi.</p>
  <h4>Poin bahasan</h4><p>Respons sistem kendali diukur langsung terhadap waktu <code>t</code> menjadi dua bagian: <strong>respons transien</strong> (selama berpindah dari keadaan awal menuju akhir) dan respons keadaan tunak (<em>steady-state</em>) ketika <code>t → ∞</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Respons total <code>y(t) = y_tr(t) + y_ss(t)</code>, dengan syarat sistem stabil agar <code>y_tr(t) → 0</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati respons motor dari <code>0</code> ke <code>1.000 RPM</code>. 2. Pisahkan fase naik/osilasi (<code>y_tr</code>) dari kecepatan akhir konstan (<code>y_ss</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor servo lengan robot menuntut transien cepat tanpa <em>overshoot</em> berlebih agar tidak menabrak benda kerja. Latihan: sebutkan perbedaan praktis antara evaluasi transien dan <em>steady-state</em> pada oven pemanas.</p>
  <h4>Batas Cakupan</h4><p>Membahas kerangka domain waktu; uji kestabilan formal dibahas pada Buku 72.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan seluruh Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menilai kinerja sistem kendali hanya dari nilai akhir tanpa memperhatikan lonjakan transien awal.</p>
  </details>
  <details>
  <summary><h3>B. Sinyal Uji Standar: Impuls, Langkah, Ramp, dan Parabola</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih sinyal uji yang mewakili gangguan nyata maupun perintah gerakan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sinyal uji yang mewakili gangguan nyata maupun perintah gerakan mesin.</p>
  <h4>Poin bahasan</h4><p>Karena perintah lapangan tidak selalu diketahui sebelumnya, digunakan empat sinyal uji baku: <strong>impuls</strong> <code>δ(t)</code> (kejutan), <strong>langkah</strong> <code>u(t)</code> (perubahan mendadak), <strong>ramp</strong> <code>t·u(t)</code> (kecepatan konstan), dan <strong>parabola</strong> <code>½t²·u(t)</code> (percepatan konstan).</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi Laplace sinyal uji: <code>L{δ}=1</code>, <code>L{u}=1/s</code>, <code>L{t}=1/s²</code>, <code>L{½t²}=1/s³</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk uji posisi konstan → gunakan <em>unit step</em> <code>1/s</code>. 2. Untuk pelacakan target berkecepatan tetap → gunakan <em>ramp</em> <code>1/s²</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu otomatis dan pengendali suhu umumnya diuji dengan <em>step</em>, sedangkan radar pelacak pesawat diuji dengan <em>ramp</em> dan <em>parabola</em>. Latihan: sinyal uji mana yang tepat untuk menguji pengendali kecepatan konveyor dari diam ke <code>2 m/s</code>?</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sinyal deterministik baku; sinyal acak di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada analisis error Bab 10–12.</p>
  <h4>Kesalahan umum</h4><p>Menguji sistem pelacak kecepatan hanya dengan <em>step</em> sehingga error <em>ramp</em> tidak terukur.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Alih dan Transformasi Laplace Invers</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan model fungsi alih <code>G(s)</code> dengan respons waktu <code>y(t)</code> lewat ekspansi pecahan parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan model fungsi alih <code>G(s)</code> dengan respons waktu <code>y(t)</code> lewat ekspansi pecahan parsial.</p>
  <h4>Poin bahasan</h4><p>Pada kondisi awal nol, keluaran sistem dalam domain Laplace adalah <code>Y(s) = G(s)·R(s)</code>. Ekspansi pecahan parsial memecah <code>Y(s)</code> menjadi suku sederhana untuk ditransformasikan kembali ke domain waktu <code>y(t)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan: <code>Y(s) = C(s) = T(s)·R(s)</code>, dengan <code>T(s)</code> fungsi alih lup tertutup (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>T(s) = 2/(s+2)</code> dan <code>R(s) = 1/s</code>. 2. <code>Y(s) = 1/s − 1/(s+2)</code>. 3. <code>y(t) = 1 − e^(−2t)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Transformasi Laplace mengubah persamaan diferensial linear menjadi aljabar sederhana yang cepat diselesaikan. Latihan: cari <code>y(t)</code> bila <code>T(s) = 5/(s+5)</code> diberi masukan <em>unit step</em>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem LTI (linear tidak berubah terhadap waktu) dengan kondisi awal nol.</p>
  <h4>Keterkaitan</h4><p>Mendasari seluruh penurunan Bab 2–4.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor masukan <code>R(s) = 1/s</code> saat mencari respons langkah dari <code>T(s)</code>.</p>
  </details>
  <details>
  <summary><h3>D. Respons Bebas (Homogen) versus Respons Paksa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan komponen respons yang dipicu kondisi awal dari komponen yang dipicu sinyal masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan komponen respons yang dipicu kondisi awal dari komponen yang dipicu sinyal masukan.</p>
  <h4>Poin bahasan</h4><p>Respons bebas (<em>zero-input</em>) ditentukan oleh nilai awal energi sistem (posisi/kecepatan mula-mula) dengan masukan nol. Respons paksa (<em>zero-state</em>) muncul murni akibat sinyal perintah <code>R(s)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi LTI: <code>y(t) = y_zi(t) + y_zs(t)</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan pegas yang ditarik lalu dilepas (<code>y_zi</code>) vs pegas diam yang diberi gaya langkah (<code>y_zs</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Kedua komponen memiliki mode eksponensial <code>e^(p_i·t)</code> sama karena sama-sama ditentukan oleh akar polinomial karakteristik (<em>pole</em>). Latihan: mengapa sistem nonlinier tidak mematuhi prinsip superposisi ini?</p>
  <h4>Batas Cakupan</h4><p>Konsep linearitas dasar sistem kendali.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan pole Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencampur kondisi awal non-nol ke dalam rumus fungsi alih <code>T(s)</code> standar tanpa suku tambahan.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Domain Waktu dan Peta Bidang-s (s-Plane)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menautkan lokasi akar karakteristik di bidang kompleks <code>s = σ + jω</code> dengan bentuk kurva waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menautkan lokasi akar karakteristik di bidang kompleks <code>s = σ + jω</code> dengan bentuk kurva waktu.</p>
  <h4>Poin bahasan</h4><p>Bagian riil <code>σ</code> menentukan laju peluruhan atau pertumbuhan eksponensial <code>e^(σt)</code>. Bagian imajiner <code>ω</code> menentukan frekuensi osilasi sinusoidal <code>cos(ωt)</code> dan <code>sin(ωt)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Agar respons transien meluruh ke nol, seluruh pole lup tertutup harus berada di <strong>paruh kiri bidang-s (<code>σ kurang dari 0</code>)</strong> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pole <code>s = −3</code> → peluruhan murni <code>e^(−3t)</code>. 2. Pole <code>s = −2 ± j4</code> → osilasi teredam <code>e^(−2t)cos(4t)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Semakin jauh pole ke kiri (<code>σ</code> makin negatif), semakin cepat respons sistem mencapai keadaan stabil. Latihan: sebutkan bentuk kurva waktu jika pasangan pole terletak tepat di sumbu imajiner (<code>s = ±j5</code>).</p>
  <h4>Batas Cakupan</h4><p>Pengenalan visual bidang-s; metode root locus formal dibahas di Buku 72.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 4 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira bagian imajiner <code>ω</code> menentukan kecepatan peluruhan respons sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Respons Sistem Orde Satu terhadap Langkah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas parameter konstanta waktu (<code>τ</code>), gain statik (<code>K</code>), serta metrik waktu naik dan settling pada sistem orde satu.</p>
  <details>
  <summary><h3>A. Bentuk Baku Fungsi Alih Orde Satu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali dua parameter utama sistem orde satu: penguatan DC (<code>K</code>) dan konstanta waktu (<code>τ</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dua parameter utama sistem orde satu: penguatan DC (<code>K</code>) dan konstanta waktu (<code>τ</code>).</p>
  <h4>Poin bahasan</h4><p>Sistem orde satu (seperti pemanas termal sederhana atau filter RC) dimodelkan dalam bentuk baku <code>G(s) = K / (τs + 1)</code>, dengan satu pole riil tunggal di <code>s = −1/τ</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Respons langkah satuan: <code>y(t) = K · (1 − e^(−t/τ))</code> untuk <code>t ≥ 0</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Model <code>G(s) = 10 / (2s + 1)</code> → <code>K = 10</code>, <code>τ = 2 s</code>. 2. Pole tunggal di <code>s = −0,5 rad/s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>t = τ</code>, respons selalu mencapai tepat <code>63,2%</code> dari nilai akhirnya (<code>1 − e^(−1) ≈ 0,6321</code>). Latihan: tentukan <code>K</code>, <code>τ</code>, dan lokasi pole dari <code>G(s) = 6 / (0,5s + 1)</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem orde satu tanpa zero dan tanpa tunda waktu murni.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pengukuran konstanta waktu subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai <code>τ</code> langsung dari <code>G(s) = 1/(s+4)</code> sebagai <code>4 s</code> padahal seharusnya <code>0,25 s</code>.</p>
  </details>
  <details>
  <summary><h3>B. Makna Fisis Konstanta Waktu (<code>τ</code>) dan Kemiringan Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan nilai <code>τ</code> secara grafis dari kurva respons langkah eksperimen lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai <code>τ</code> secara grafis dari kurva respons langkah eksperimen lapangan.</p>
  <h4>Poin bahasan</h4><p>Kemiringan awal kurva respons langkah pada <code>t = 0</code> tepat bernilai <code>K/τ</code>. Garis singgung di titik nol akan memotong garis nilai akhir <code>K</code> tepat pada waktu <code>t = τ</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Turunan pertama di awal: <code>dy/dt |_{t=0} = K / τ</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kurva naik dari <code>0</code> ke <code>100 °C</code> dengan laju awal <code>5 °C/s</code>. 2. Estimasi <code>τ = 100 / 5 = 20 s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>t = 3τ</code> respons mencapai <code>95,0%</code>; pada <code>t = 4τ</code> mencapai <code>98,2%</code>; pada <code>t = 5τ</code> mencapai <code>99,3%</code>. Latihan: pada waktu berapa sistem <code>τ = 0,4 s</code> mencapai <code>95%</code> nilai akhirnya?</p>
  <h4>Batas Cakupan</h4><p>Identifikasi parameter cepat di laboratorium.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada pemodelan sistem termal Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem sudah mencapai 100% penuh tepat ketika waktu mencapai <code>1τ</code>.</p>
  </details>
  <details>
  <summary><h3>C. Rise Time dan Settling Time Sistem Orde Satu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung metrik standar kecepatan naik (<code>10%–90%</code>) dan waktu tunak (<code>2%</code> dan <code>5%</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung metrik standar kecepatan naik (<code>10%–90%</code>) dan waktu tunak (<code>2%</code> dan <code>5%</code>).</p>
  <h4>Poin bahasan</h4><p>Pada sistem orde satu tanpa osilasi, <strong>rise time</strong> (<code>t_r</code>) umumnya didefinisikan sebagai selang waktu dari <code>10%</code> hingga <code>90%</code> nilai akhir. <strong>Settling time</strong> (<code>t_s</code>) memakai pita toleransi <code>2%</code> atau <code>5%</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus eksak: <code>t_r = τ · ln(9) ≈ 2,2 τ</code>; <code>t_s(2%) ≈ 4 τ</code>; <code>t_s(5%) ≈ 3 τ</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>τ = 0,5 s</code>. 2. <code>t_r = 2,2 × 0,5 = 1,1 s</code>. 3. <code>t_s(2%) = 4 × 0,5 = 2,0 s</code> dan <code>t_s(5%) = 1,5 s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Semakin kecil nilai <code>τ</code>, semakin cepat pula kedua metrik <code>t_r</code> dan <code>t_s</code> membaik secara proporsional. Latihan: hitung <code>t_r</code> dan <code>t_s(2%)</code> untuk <code>G(s) = 4 / (s + 2)</code>.</p>
  <h4>Batas Cakupan</h4><p>Metrik tanpa <em>overshoot</em> karena respons orde satu selalu monoton naik.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan orde dua Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung <em>percent overshoot</em> pada sistem orde satu murni (nilainya selalu 0%).</p>
  </details>
  <details>
  <summary><h3>D. Gain Statik (<code>K</code>) dan Skala Nilai Akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan penguatan DC dengan nilai keluaran permanen menggunakan <em>Final Value Theorem</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan penguatan DC dengan nilai keluaran permanen menggunakan <em>Final Value Theorem</em>.</p>
  <h4>Poin bahasan</h4><p><strong>Gain statik</strong> <code>K = lim_{s→0} G(s)</code> menyatakan rasio keluaran tunak terhadap masukan konstan satuan. Untuk masukan langkah beramplitudo <code>A</code>, keluaran akhir bernilai <code>K × A</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema nilai akhir: <code>y_ss = lim_{s→0} s·Y(s) = K·A</code> (syarat pole di kiri sumbu imajiner) (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = 3 / (0,2s + 1)</code>, masukan langkah <code>A = 5</code>. 2. <code>y_ss = 3 × 5 = 15</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah nilai <code>K</code> hanya meregangkan skala vertikal kurva tanpa mengubah <code>τ</code>, <code>t_r</code>, maupun <code>t_s</code>. Latihan: berapa keluaran akhir jika <code>G(s) = 8 / (s + 4)</code> diberi masukan <code>A = 2,5</code>?</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila seluruh pole <code>s·Y(s)</code> berada di paruh kiri bidang-s.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan error tipe 0 Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan teorema nilai akhir pada sistem tak stabil dengan pole di kanan sumbu imajiner.</p>
  </details>
  <details>
  <summary><h3>E. Respons Orde Satu terhadap Impuls dan Ramp</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melengkapi respons langkah dengan perilaku sistem terhadap kejutan singkat dan kenaikan linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi respons langkah dengan perilaku sistem terhadap kejutan singkat dan kenaikan linier.</p>
  <h4>Poin bahasan</h4><p>Terhadap <strong>impuls</strong>, respons orde satu melonjak ke <code>K/τ</code> lalu meluruh eksponensial <code>(K/τ)e^(−t/τ)</code>. Terhadap <strong>ramp</strong>, keluaran mengejar sejajar dengan jeda keterlambatan tunak sebesar <code>τ</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Respons ramp: <code>y(t) = K(t − τ + τe^(−t/τ))</code>; error pelacakan untuk <code>K = 1</code> adalah <code>e_ss = τ</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Termometer ber-<code>τ = 3 s</code> dimasukkan ke fluida bersuhu naik <code>2 °C/s</code>. 2. Bacaan selalu tertinggal <code>6 °C</code> di bawah suhu asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Sifat keterlambatan ramp ini menjelaskan mengapa sensor suhu lambat tidak mampu mengikuti proses pemanasan cepat secara akurat. Latihan: hitung galat tunak termometer <code>τ = 0,8 s</code> saat suhu naik <code>5 °C/s</code>.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada model orde satu ideal.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan konstanta kecepatan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem orde satu mampu melacak masukan <em>ramp</em> tanpa keterlambatan waktu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Respons Sistem Orde Dua: Bentuk Baku dan Klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan frekuensi alami (<code>ω_n</code>), rasio redaman (<code>ζ</code>), serta empat kategori respons sistem orde dua.</p>
  <details>
  <summary><h3>A. Bentuk Baku Fungsi Alih Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah polinomial kuadrat penyebut menjadi parameter standar <code>ζ</code> dan <code>ω_n</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah polinomial kuadrat penyebut menjadi parameter standar <code>ζ</code> dan <code>ω_n</code>.</p>
  <h4>Poin bahasan</h4><p>Sistem kendali orde dua klasik ditulis dalam bentuk baku <code>G(s) = ω_n² / (s² + 2ζω_n s + ω_n²)</code>. <code>ω_n</code> adalah frekuensi alami tak teredam (rad/s) dan <code>ζ</code> adalah rasio redaman (tanpa satuan).</p>
  <h4>Definisi &amp; notasi</h4><p>Penyebut karakteristik <code>s² + 2ζω_n s + ω_n² = 0</code> memiliki dua pole <code>s = −ζω_n ± ω_n√(ζ² − 1)</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = 16 / (s² + 4s + 16)</code>. 2. <code>ω_n² = 16 → ω_n = 4 rad/s</code>. 3. <code>2ζω_n = 4 → ζ = 0,5</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Kedua parameter ini merangkum seluruh perilaku osilasi maupun kecepatan peluruhan respons sistem secara elegan. Latihan: tentukan <code>ω_n</code> dan <code>ζ</code> dari <code>G(s) = 25 / (s² + 6s + 25)</code>.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada parameter respons kendali; model pegas-massa fisik dibahas di rumpun Getaran Mekanik (Buku 26–28).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar klasifikasi empat mode pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Menghitung <code>ω_n</code> dari koefisien <code>s</code> bukan dari akar suku konstanta.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi: Undamped, Underdamped, Critically Damped, Overdamped</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan nilai rasio redaman <code>ζ</code> terhadap sifat osilasi dan letak kedua pole di bidang-s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan nilai rasio redaman <code>ζ</code> terhadap sifat osilasi dan letak kedua pole di bidang-s.</p>
  <h4>Poin bahasan</h4><p><code>ζ = 0</code> (<em>undamped</em>): pole imajiner murni, osilasi abadi. <code>0 kurang dari ζ kurang dari 1</code> (<em>underdamped</em>): pole konjugasi kompleks, osilasi meluruh. <code>ζ = 1</code> (<em>critically damped</em>): pole riil kembar, tercepat tanpa overshoot. <code>ζ lebih dari 1</code> (<em>overdamped</em>): dua pole riil berbeda, lambat tanpa overshoot.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi teredam untuk <code>0 kurang dari ζ kurang dari 1</code>: <code>ω_d = ω_n √(1 − ζ²)</code> (rad/s) (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>ω_n = 10 rad/s</code>, <code>ζ = 0,6</code>. 2. Sistem <em>underdamped</em> dengan <code>ω_d = 10 × 0,8 = 8 rad/s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Mayoritas desain sistem servo memilih rentang <code>0,4 ≤ ζ ≤ 0,8</code> untuk menyeimbangkan kecepatan naik dengan overshoot kecil. Latihan: klasifikasikan sistem <code>s² + 10s + 25 = 0</code> dan <code>s² + 12s + 25 = 0</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem dengan seluruh koefisien positif (<code>ζ ≥ 0</code>).</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 4 (underdamped).</p>
  <h4>Kesalahan umum</h4><p>Menghitung <code>ω_d</code> memakai rumus <code>ω_n√(1−ζ²)</code> pada sistem <em>overdamped</em> (<code>ζ lebih dari 1</code>).</p>
  </details>
  <details>
  <summary><h3>C. Analisis Sistem Overdamped (<code>ζ lebih dari 1</code>) dan Pole Dominan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguraikan respons langkah menjadi dua eksponensial peluruh dan mengidentifikasi pole paling lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan respons langkah menjadi dua eksponensial peluruh dan mengidentifikasi pole paling lambat.</p>
  <h4>Poin bahasan</h4><p>Sistem <em>overdamped</em> memiliki dua pole riil negatif berbeda <code>−p₁</code> dan <code>−p₂</code>. Pole yang lebih dekat dengan sumbu imajiner meluruh lebih lambat sehingga mendominasi waktu tunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika <code>|p₂| ≥ 5 |p₁|</code>, sistem dapat didekati sebagai orde satu dengan <code>τ ≈ 1 / |p₁|</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>s² + 11s + 10 = (s+1)(s+10)</code> → pole di <code>−1</code> dan <code>−10</code>. 2. Pole dominan di <code>−1</code> (<code>τ ≈ 1 s</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Pendekatan pole dominan sangat membantu insinyur memperkirakan settling time tanpa ekspansi pecahan parsial panjang. Latihan: tentukan apakah <code>s = −2</code> dan <code>s = −3</code> boleh memakai aproksimasi pole dominan.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi hanya valid bila rasio jarak pole ≥ 5×.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada efek pole tambahan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pole lambat yang dekat dengan sumbu imajiner saat merancang aproksimasi.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Sistem Critically Damped (<code>ζ = 1</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami batas paling cepat menuju nilai akhir tanpa satu pun lonjakan <em>overshoot</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas paling cepat menuju nilai akhir tanpa satu pun lonjakan <em>overshoot</em>.</p>
  <h4>Poin bahasan</h4><p>Pada <code>ζ = 1</code>, kedua pole riil berimpit di <code>s = −ω_n</code>. Respons langkah satuan adalah <code>y(t) = 1 − e^(−ω_n t)(1 + ω_n t)</code>, yang tidak pernah melewati nilai <code>1</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kembar tepat: <code>ζ = 1</code> atau diskriminan <code>b² − 4ac = 0</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = 9 / (s² + 6s + 9)</code> → <code>ω_n = 3 rad/s</code>, <code>ζ = 1</code>. 2. Pada <code>t = 1 s</code>, <code>y(1) = 1 − e^(−3)(4) ≈ 0,801</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Aplikasi penutup pintu otomatis, alat ukur jarum presisi, dan beberapa robot bedah menargetkan <code>ζ ≈ 1</code> demi menghindari tumbukan overshoot. Latihan: hitung nilai <code>y(t)</code> pada <code>t = 2/ω_n</code> untuk sistem <em>critically damped</em>.</p>
  <h4>Batas Cakupan</h4><p>Batas transisi teoretis antara osilasi dan non-osilasi.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan kompromi kecepatan <em>underdamped</em> Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira <em>critically damped</em> selalu memiliki <em>rise time</em> lebih cepat dari sistem <em>underdamped</em>.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi Geometris <code>σ</code>, <code>ω_d</code>, <code>ω_n</code>, dan Sudut <code>θ</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca langsung parameter <code>ζ</code>, <code>ω_n</code>, dan <code>ω_d</code> dari koordinat pole di bidang kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca langsung parameter <code>ζ</code>, <code>ω_n</code>, dan <code>ω_d</code> dari koordinat pole di bidang kompleks.</p>
  <h4>Poin bahasan</h4><p>Untuk pole kompleks <code>s = −σ ± jω_d</code>: jarak radial dari titik asal adalah <code>ω_n</code>, proyeksi sumbu riil adalah <code>σ = ζω_n</code>, dan kosinus sudut <code>θ</code> dari sumbu riil negatif tepat sama dengan <code>ζ = cos θ</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan segitiga siku-siku: <code>ω_n = √(σ² + ω_d²)</code>, <code>ζ = cos θ</code>, <code>θ = arccos(ζ)</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pole di <code>s = −3 ± j4</code>. 2. <code>ω_n = √(9 + 16) = 5 rad/s</code>. 3. <code>ζ = 3/5 = 0,6</code> (<code>θ ≈ 53,1°</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Geometri bidang-s menjadi fondasi utama merancang daerah pole yang diinginkan (<em>design region</em>) pada kontroler. Latihan: tentukan sudut <code>θ</code> maksimum agar rasio redaman <code>ζ ≥ 0,707</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada pasangan pole kompleks paruh kiri.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke daerah stabilitas relatif Buku 72.</p>
  <h4>Kesalahan umum</h4><p>Mengukur sudut <code>θ</code> dari sumbu imajiner alih-alih dari sumbu riil negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Respons Underdamped dan Penurunan Metrik Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan respons langkah sistem <em>underdamped</em> beserta empat spesifikasi transien utama: <code>t_r</code>, <code>t_p</code>, <code>%OS</code>, dan <code>t_s</code>.</p>
  <details>
  <summary><h3>A. Persamaan Respons Langkah Underdamped (<code>0 kurang dari ζ kurang dari 1</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menuliskan bentuk tertutup respons langkah dengan selubung eksponensial teredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan bentuk tertutup respons langkah dengan selubung eksponensial teredam.</p>
  <h4>Poin bahasan</h4><p>Untuk <code>0 kurang dari ζ kurang dari 1</code>, keluaran langkah satuan adalah sinusoida teredam yang bergeser ke nilai tunak <code>1</code> dengan selubung eksponensial <code>e^(−ζω_n t)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: <code>y(t) = 1 − (e^(−ζω_n t) / √(1−ζ²)) · sin(ω_d t + ϕ)</code>, dengan <code>ϕ = arccos(ζ)</code> (rad) (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>ω_n = 5 rad/s</code>, <code>ζ = 0,6</code> → <code>σ = 3</code>, <code>ω_d = 4 rad/s</code>, <code>ϕ = 0,927 rad</code>. 2. Susun langsung <code>y(t)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Selubung <code>1 ± e^(−σt)/√(1−ζ²)</code> langsung memvisualisasikan seberapa cepat ayunan mengecil. Latihan: tentukan nilai awal <code>y(0)</code> dan turunan awal <code>y&#x27;(0)</code> dari rumus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk orde dua murni tanpa zero tambahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumber rumus <code>t_p</code>, <code>%OS</code>, dan <code>t_s</code> di bawah.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai sudut <code>ϕ</code> dalam derajat ke dalam fungsi <code>sin()</code> yang menuntut radian.</p>
  </details>
  <details>
  <summary><h3>B. Peak Time (<code>t_p</code>): Waktu Mencapai Puncak Pertama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung waktu saat respons langkah mencapai titik maksimum pertamanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu saat respons langkah mencapai titik maksimum pertamanya.</p>
  <h4>Poin bahasan</h4><p><strong>Peak time (<code>t_p</code>)</strong> diperoleh dengan menyamakan turunan pertama <code>dy/dt = 0</code> untuk nilai <code>t lebih dari 0</code> terkecil, yaitu tepat ketika <code>ω_d t_p = π</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus eksak: <code>t_p = π / ω_d = π / (ω_n √(1 − ζ²))</code> (detik) (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>ω_n = 4 rad/s</code>, <code>ζ = 0,6</code> → <code>ω_d = 3,2 rad/s</code>. 2. <code>t_p = 3,1416 / 3,2 ≈ 0,982 s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bidang-s, seluruh pole pada garis horizontal <code>ω_d</code> yang sama memiliki <strong>peak time <code>t_p</code> yang identik</strong>. Latihan: hitung <code>t_p</code> bila <code>ω_n = 10 rad/s</code> dan <code>ζ = 0,5</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya terdefinisi untuk sistem <em>underdamped</em> (<code>0 kurang dari ζ kurang dari 1</code>).</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh desain Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>ω_n</code> langsung pada penyebut <code>π/ω_n</code> tanpa faktor <code>√(1−ζ²)</code>.</p>
  </details>
  <details>
  <summary><h3>C. Percent Overshoot (<code>%OS</code>) dan Hubungan Unik ke <code>ζ</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung persentase lonjakan maksimum di atas nilai akhir hanya dari rasio redaman <code>ζ</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase lonjakan maksimum di atas nilai akhir hanya dari rasio redaman <code>ζ</code>.</p>
  <h4>Poin bahasan</h4><p><strong>Percent overshoot (<code>%OS</code>)</strong> didefinisikan sebagai <code>((y_max − y_ss) / y_ss) × 100%</code>. Nilainya hanya bergantung pada <code>ζ</code> dan tidak bergantung pada <code>ω_n</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: <code>%OS = 100 · exp(−ζπ / √(1 − ζ²))</code>; invers: <code>ζ = −ln(%OS/100) / √(π² + [ln(%OS/100)]²)</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Target <code>%OS = 10%</code>. 2. <code>ln(0,1) = −2,3026</code>. 3. <code>ζ = 2,3026 / √(9,8696 + 5,3019) ≈ 0,591</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh pole sepanjang garis radial sudut <code>θ = arccos(ζ)</code> menghasilkan <code>%OS</code> yang sama persis. Latihan: hitung <code>%OS</code> bila <code>ζ = 0,5</code> dan <code>ζ = 0,707</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak untuk orde dua murni tanpa zero tambahan.</p>
  <h4>Keterkaitan</h4><p>Mendasari daerah spesifikasi bidang-s Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar <code>ω_n</code> sambil menjaga <code>ζ</code> tetap akan menurunkan <code>%OS</code>.</p>
  </details>
  <details>
  <summary><h3>D. Settling Time (<code>t_s</code>): Pita Toleransi 2% dan 5%</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung waktu hingga kurva respons menetap selamanya di dalam pita toleransi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu hingga kurva respons menetap selamanya di dalam pita toleransi akhir.</p>
  <h4>Poin bahasan</h4><p>Dengan pendekatan selubung eksponensial, <code>t_s(2%)</code> tercapai saat <code>e^(−ζω_n t_s) ≈ 0,02</code>, dan <code>t_s(5%)</code> saat <code>e^(−ζω_n t_s) ≈ 0,05</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus baku: <code>t_s(2%) ≈ 4 / (ζω_n) = 4 / σ</code> dan <code>t_s(5%) ≈ 3 / (ζω_n) = 3 / σ</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>σ = ζω_n = 2 rad/s</code>. 2. <code>t_s(2%) = 4 / 2 = 2,0 s</code> dan <code>t_s(5%) = 3 / 2 = 1,5 s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh pole pada garis vertikal <code>σ</code> sama di bidang-s memiliki waktu settling yang hampir identik. Latihan: tentukan <code>σ</code> minimum agar <code>t_s(2%) ≤ 0,8 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi konservatif selubung; nilai aktual dapat sedikit lebih singkat.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan sistem orde satu Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyalahartikan konstanta <code>4</code> untuk pita <code>5%</code> padahal seharusnya <code>3</code>.</p>
  </details>
  <details>
  <summary><h3>E. Rise Time (<code>t_r</code>): Definisi 0–100% dan 10–90%</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih definisi waktu naik sesuai konvensi buku untuk sistem <em>underdamped</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih definisi waktu naik sesuai konvensi buku untuk sistem <em>underdamped</em>.</p>
  <h4>Poin bahasan</h4><p>Pada sistem <em>underdamped</em>, <strong>rise time</strong> sering diukur dari <code>0%</code> ke <code>100%</code> nilai akhir (<code>t_r = (π − ϕ) / ω_d</code>), sedangkan untuk non-osilasi dipakai <code>10%</code> ke <code>90%</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus <code>0%–100%</code>: <code>t_r = (π − arccos(ζ)) / ω_d</code>, dengan sudut dalam <strong>radian</strong> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>ζ = 0,5</code> (<code>ϕ = π/3</code>), <code>ω_n = 10 rad/s</code> (<code>ω_d = 8,66 rad/s</code>). 2. <code>t_r = (2π/3) / 8,66 ≈ 0,242 s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Semakin kecil <code>ζ</code>, semakin cepat <code>t_r</code> tercapai namun <code>%OS</code> melonjak tajam. Latihan: hitung <code>t_r (0–100%)</code> untuk <code>ζ = 0,707</code> dan <code>ω_n = 4 rad/s</code>.</p>
  <h4>Batas Cakupan</h4><p>Selalu nyatakan apakah memakai konvensi <code>0–100%</code> atau <code>10–90%</code> dalam spesifikasi tender.</p>
  <h4>Keterkaitan</h4><p>Menutup penurunan empat metrik transien Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka <code>t_r</code> dari dua brosur berbeda tanpa mengecek basis <code>0–100%</code> vs <code>10–90%</code>.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh Decrement Logaritmik untuk Mengukur <code>ζ</code> dari Grafik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung rasio redaman langsung dari perbandingan tinggi dua puncak osilasi berturut-turut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio redaman langsung dari perbandingan tinggi dua puncak osilasi berturut-turut.</p>
  <h4>Poin bahasan</h4><p>Selain <code>%OS</code> terhadap nilai akhir, <strong>logaritmic decrement (<code>δ</code>)</strong> memakai rasio dua puncak positif berurutan <code>A₁ / A₂</code> (diukur terhadap garis nilai tunak <code>y_ss</code>). Sangat berguna saat nilai tunak penuh belum sempat tercapai dengan jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus: <code>δ = ln(A₁ / A₂)</code> dan <code>ζ = δ / √(4π² + δ²)</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Puncak ke-1 di atas <code>y_ss</code> sebesar <code>A₁ = 20 mm</code>, puncak ke-2 <code>A₂ = 8 mm</code>. 2. <code>δ = ln(2,5) = 0,916</code>. 3. <code>ζ ≈ 0,144</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode ini sangat populer dalam pengujian getaran mekanis maupun uji ayunan sistem servo beredaman rendah. Latihan: hitung <code>ζ</code> bila <code>A₁ = 10</code> dan <code>A₂ = 2</code>.</p>
  <h4>Batas Cakupan</h4><p>Alat identifikasi redaman alternatif dari osiloskop.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13 tentang identifikasi kurva.</p>
  <h4>Kesalahan umum</h4><p>Mengukur <code>A₁</code> dan <code>A₂</code> dari sumbu nol bukan dari garis nilai akhir <code>y_ss</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Keseimbangan Metrik Desain Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas trade-off fundamental antara kecepatan respons, overshoot, serta batas fisik aktuator.</p>
  <details>
  <summary><h3>A. Konflik Kecepatan versus Redaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa menurunkan <code>ζ</code> mempercepat rise time tetapi memperburuk overshoot dan settling time.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa menurunkan <code>ζ</code> mempercepat rise time tetapi memperburuk overshoot dan settling time.</p>
  <h4>Poin bahasan</h4><p>Saat <code>ζ</code> diturunkan dari <code>0,8</code> ke <code>0,2</code>, <code>t_r</code> makin singkat namun <code>%OS</code> melesat dari <code>1,5%</code> ke <code>52,7%</code> dan ayunan berlangsung lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Optimasi klasik memilih rentang <code>ζ ≈ 0,59–0,71</code> (<code>%OS ≈ 4,3%–10%</code>) untuk kompromi terbaik (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>%OS</code> pada <code>ζ = 0,4</code> (<code>25,4%</code>) vs <code>ζ = 0,7</code> (<code>4,6%</code>). 2. Bandingkan keduanya terhadap syarat proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Proses pengisian cairan presisi melarang overshoot besar, sementara mesin pemilih cepat menerima sedikit overshoot (<code>5%</code>) demi throughput tinggi. Latihan: rentang <code>ζ</code> berapa yang menjaga <code>%OS</code> di bawah <code>5%</code>?</p>
  <h4>Batas Cakupan</h4><p>Trade-off inheren sistem orde dua linier.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh desain Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menargetkan <code>t_r</code> sangat kecil dan <code>%OS = 0%</code> sekaligus tanpa menaikkan daya aktuator (<code>ω_n</code>).</p>
  </details>
  <details>
  <summary><h3>B. Menerjemahkan Spesifikasi Waktu ke Daerah Bidang-s</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah batas <code>%OS</code>, <code>t_s</code>, dan <code>t_p</code> secara langsung menjadi batas geometri di paruh kiri bidang-s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah batas <code>%OS</code>, <code>t_s</code>, dan <code>t_p</code> secara langsung menjadi batas geometri di paruh kiri bidang-s.</p>
  <h4>Poin bahasan</h4><p>Setiap spesifikasi memotong satu area bidang-s: <code>%OS ≤ OS_max</code> menjadi kerucut sudut <code>θ</code>, <code>t_s ≤ t_s_max</code> menjadi garis vertikal <code>σ ≥ 4/t_s_max</code>, dan <code>t_p ≤ t_p_max</code> menjadi garis horizontal <code>ω_d ≥ π/t_p_max</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan ketiga area membentuk wilayah pole tertutup yang sah (<em>feasible region</em>) (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Target <code>%OS ≤ 10%</code> → <code>ζ ≥ 0,591</code> (<code>θ ≤ 53,8°</code>). 2. Target <code>t_s(2%) ≤ 2 s</code> → <code>σ ≥ 2</code>. 3. Gambar irisan di kuadran II.</p>
  <h4>Contoh &amp; latihan</h4><p>Visualisasi daerah pole memandu perancang apakah cukup mengatur penguatan atau perlu menambah kompensator. Latihan: tentukan batas <code>σ</code> dan <code>ω_d</code> untuk <code>t_s(2%) ≤ 1 s</code> dan <code>t_p ≤ 0,5 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perumusan daerah pole; teknik penggeserannya dibahas di Buku 72 dan 76.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar desain seluruh kontroler linier.</p>
  <h4>Kesalahan umum</h4><p>Mengambil pole tepat di garis batas tanpa menyediakan margin keamanan terhadap variasi parameter.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Frekuensi Alami (<code>ω_n</code>) terhadap Upaya Kendali</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan permintaan respons sangat cepat dengan kebutuhan energi dan kejenuhan aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan permintaan respons sangat cepat dengan kebutuhan energi dan kejenuhan aktuator.</p>
  <h4>Poin bahasan</h4><p>Meminta <code>t_s</code> sangat kecil menuntut <code>ω_n</code> besar, yang secara fisik berarti mempercepat energi dorong motor/katup jauh melampaui kemampuan nominal perangkat keras.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya dan puncak sinyal kontrol umumnya tumbuh tajam seiring kenaikan <code>ω_n</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Memangkas <code>t_s</code> dari <code>2 s</code> menjadi <code>0,2 s</code> menaikkan <code>ω_n</code> sebesar <code>10×</code>. 2. Cek apakah motor mampu menopang arus puncaknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Desain yang mengabaikan batas saturasi aktuator akan berujung pada <em>windup</em> dan perilaku melenceng jauh dari teori linier. Latihan: sebutkan dampak memaksakan <code>ω_n</code> terlalu tinggi pada aktuator yang memiliki batas tegangan <code>24 V</code>.</p>
  <h4>Batas Cakupan</h4><p>Jembatan antara teori metrik dan fisik mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14 tentang studi kasus motor.</p>
  <h4>Kesalahan umum</h4><p>Mengira mempercepat <code>t_s</code> sepuluh kali lipat selalu gratis tanpa dampak ke ukuran motor.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Orde Satu versus Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai perbedaan bentuk awal kurva (<code>dy/dt|_{t=0}</code>) untuk mengenali orde sistem dari grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai perbedaan bentuk awal kurva (<code>dy/dt|_{t=0}</code>) untuk mengenali orde sistem dari grafik.</p>
  <h4>Poin bahasan</h4><p>Pada sistem <strong>orde satu</strong>, kurva langsung menanjak tajam di <code>t = 0</code> dengan kemiringan non-nol (<code>K/τ</code>). Pada sistem <strong>orde dua</strong> tanpa zero, kurva mulai landai berbentuk <strong>S</strong> dengan kemiringan awal <strong>nol</strong> (<code>dy/dt|_{t=0} = 0</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema nilai awal pada <code>s·Y(s)</code> memastikan <code>y&#x27;(0) = lim_{s→∞} s²Y(s) = 0</code> untuk orde dua tanpa zero (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati grafik langkah. 2. Kemiringan awal datar → minimal orde dua. 3. Kemiringan awal tegak → orde satu (atau ada zero).</p>
  <h4>Contoh &amp; latihan</h4><p>Ciri visual cepat ini membantu teknisi membedakan model fisik tepat saat menganalisis rekaman osiloskop. Latihan: mengapa tangki berantai dua tahap selalu memiliki respons berbentuk S?</p>
  <h4>Batas Cakupan</h4><p>Identifikasi model awal dari grafik eksperimen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan model orde satu pada kurva eksperimen yang jelas memiliki bentuk S landai di awal.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas Metrik terhadap Perubahan Parameter Plant</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengevaluasi seberapa kuat <code>%OS</code> dan <code>t_s</code> berubah jika beban massa atau gesekan sedikit bergeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi seberapa kuat <code>%OS</code> dan <code>t_s</code> berubah jika beban massa atau gesekan sedikit bergeser.</p>
  <h4>Poin bahasan</h4><p>Dalam operasi nyata, massa beban robot atau kekentalan fluida dapat berubah ±20%. Desain yang baik memastikan pole tetap berada jauh di dalam wilayah spesifikasi meski parameter plant bergeser.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas relatif <code>S_p^M = (∂M/∂p) × (p/M)</code> mengukur kepekaan metrik <code>M</code> terhadap parameter <code>p</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika <code>ω_n = √(k/m)</code> dan massa <code>m</code> naik <code>44%</code>, maka <code>ω_n</code> turun menjadi <code>1/1,2 = 83,3%</code> (<code>t_s</code> ikut melambat).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji sudut ekstrem (<em>worst-case corner</em>) selalu menjadi langkah wajib sebelum menerapkan parameter desain di mesin produksi. Latihan: jika <code>m</code> naik <code>2×</code>, bagaimana perubahan rasio redaman <code>ζ = c/(2√km)</code>?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan konsep ketegaran (<em>robustness</em>) domain waktu.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh desain Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengevaluasi metrik transien pada satu nilai massa beban nominal saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Efek Penambahan Zero pada Respons Langkah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana sebuah zero di paruh kiri atau paruh kanan bidang-s mengubah lonjakan overshoot dan respons awal.</p>
  <details>
  <summary><h3>A. Zero di Paruh Kiri (Left-Half Plane, LHP Zero)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan mengapa zero riil negatif mempercepat rise time sekaligus menaikkan overshoot secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa zero riil negatif mempercepat rise time sekaligus menaikkan overshoot secara drastis.</p>
  <h4>Poin bahasan</h4><p>Menambah faktor <code>(1 + s/z)</code> pada pembilang sama artinya menambahkan suku <strong>turunan masukan</strong> <code>(1/z)·y&#x27;(t)</code> ke respons langkah asli. Efeknya respons naik lebih cepat namun <strong>overshoot melonjak</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Respons total: <code>y_z(t) = y_0(t) + (1/z) · y_0&#x27;(t)</code>, dengan <code>z lebih dari 0</code> jarak zero di sumbu riil kiri (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pole <code>σ = 2</code>. 2. Jika zero jauh (<code>z = 20</code>, rasio 10×), efeknya kecil. 3. Jika zero dekat (<code>z = 2</code>), overshoot melonjak besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Semakin dekat LHP zero ke sumbu imajiner dibanding pole dominan, semakin besar kesalahan rumus <code>%OS</code> orde dua murni. Latihan: mengapa rumus standar <code>%OS</code> hanya berbasis <code>ζ</code> tidak akurat bila terdapat zero dekat?</p>
  <h4>Batas Cakupan</h4><p>Analisis orde dua dengan satu zero LHP.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke kasus zero RHP subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Mengira penambahan zero selalu memperbaiki respons tanpa memperbesar overshoot.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Rasio Jarak Zero terhadap Pole Dominan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan patokan praktis untuk memutuskan kapan sebuah zero boleh diabaikan atau wajib dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan patokan praktis untuk memutuskan kapan sebuah zero boleh diabaikan atau wajib dihitung.</p>
  <h4>Poin bahasan</h4><p>Apabila letak LHP zero berada minimal <strong>5× lebih jauh ke kiri</strong> daripada bagian riil pole dominan (<code>|z| ≥ 5|σ|</code>), efek overshoot tambahannya umumnya cukup kecil untuk diabaikan dalam estimasi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaruh rasio <code>a = z / (ζω_n)</code> sangat kuat untuk <code>a kurang dari 3</code> dan melemah drastis di atas <code>a = 5</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pole dominan di <code>s = −2 ± j3</code> (<code>σ = 2</code>). 2. Zero di <code>s = −12</code> (<code>a = 6</code>) → dapat diabaikan. 3. Zero di <code>s = −3</code> (<code>a = 1,5</code>) → wajib disimulasikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Patokan ini sering dimanfaatkan saat mereduksi model kontrol kompleks menjadi model orde dua sederhana. Latihan: hitung rasio <code>a</code> bila pole dominan di <code>−1 ± j2</code> dan zero di <code>−4</code>.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi praktis reduksi model.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8 tentang pole tambahan.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan zero yang berada tepat di antara sumbu imajiner dan pole dominan.</p>
  </details>
  <details>
  <summary><h3>C. Pembatalan Pole–Zero (<em>Pole–Zero Cancellation</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami kondisi kapan sebuah zero boleh membatalkan pole untuk menyederhanakan respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kondisi kapan sebuah zero boleh membatalkan pole untuk menyederhanakan respons.</p>
  <h4>Poin bahasan</h4><p>Apabila sebuah LHP zero sangat berdekatan atau berimpit dengan sebuah pole riil LHP, suku residunya mendekati nol sehingga mode eksponensial pole tersebut menghilang dari keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembatalan hanya diizinkan pada pole <strong>stabil di paruh kiri bidang-s</strong>; pembatalan pole tak stabil RHP sangat berbahaya (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = (s + 4,01) / ((s + 4)(s² + 2s + 5))</code>. 2. Residu pole <code>s = −4</code> sangat kecil sehingga respons mendekati orde dua murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam dunia nyata, pembatalan tidak pernah tepat 100%, sehingga mode lambat kecil tetap akan muncul jika pole berada dekat titik asal. Latihan: mengapa dilarang mencoba membatalkan pole tak stabil di <code>s = +2</code> dengan zero di <code>s = +2</code>?</p>
  <h4>Batas Cakupan</h4><p>Penyederhanaan model aljabar terkendali.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke stabilitas internal Buku 72.</p>
  <h4>Kesalahan umum</h4><p>Membatalkan pole di paruh kanan bidang-s tanpa menyadari mode internal tetap meledak.</p>
  </details>
  <details>
  <summary><h3>D. Zero di Paruh Kanan (RHP Zero) dan <em>Inverse Response</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali gejala respons awal bergerak ke arah berlawanan (<em>undershoot</em>) sebelum naik ke tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala respons awal bergerak ke arah berlawanan (<em>undershoot</em>) sebelum naik ke tujuan.</p>
  <h4>Poin bahasan</h4><p>Sistem <strong>non-minimum phase</strong> memiliki zero di paruh kanan bidang-s (<code>s = +z</code>). Suku turunan bertanda <strong>negatif</strong> (<code>−(1/z)·y&#x27;(t)</code>) memaksa keluaran turun dulu di bawah nol sebelum berbalik naik ke nilai akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Respons langkah: <code>y_rhp(t) = y_0(t) − (1/z) · y_0&#x27;(t)</code>, menghasilkan <em>initial undershoot</em> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Contoh klasik: level air boiler (<em>shrink and swell</em>), ketinggian ekor pesawat saat naik, dan sepeda motor saat belok (<em>countersteering</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Keberadaan RHP zero membatasi seberapa cepat sistem dapat dikendalikan secara fisik karena memaksa <code>t_r</code> tidak lebih cepat dari <code>~1/z</code>. Latihan: sebutkan gejala visual kurva langkah dari sistem dengan satu RHP zero.</p>
  <h4>Batas Cakupan</h4><p>Ciri khas sistem <em>non-minimum phase</em>.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke batas fisik kendali Buku 73.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memaksa sistem ber-RHP zero merespons jauh lebih cepat dari <code>1/z</code> hingga memicu <em>undershoot</em> ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Peran Zero pada Kontroler Proporsional–Derivatif (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat sekilas bagaimana menambahkan satu zero dari pengendali PD dapat meredam overshoot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat sekilas bagaimana menambahkan satu zero dari pengendali PD dapat meredam overshoot.</p>
  <h4>Poin bahasan</h4><p>Meski zero pada jalur maju dapat menaikkan overshoot, penempatan zero yang tepat di dalam loop tertutup justru mampu menarik pole ke kiri dan meningkatkan redaman sistem secara keseluruhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan kunci: zero jalur tertutup (<code>T(s)</code>) menaikkan overshoot, sedangkan zero jalur terbuka (<code>G(s)</code>) memodifikasi lokasi pole lup tertutup (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bedakan <code>G_c(s) = K_p + K_d s</code> (menambah zero di <code>G_c G</code>). 2. Evaluasi letak zero akhir pada <code>T(s)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembahasan perancangan kontroler PID penuh dilakukan di Buku 74; di sini cukup dipahami efek fisis zero terhadap kurva langkah. Latihan: mengapa efek zero pada <code>T(s)</code> berbeda dari dampaknya pada lokasi pole?</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan: desain kontroler penuh milik Buku 74 dan 76.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan zero Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan zero lup terbuka langsung dengan kenaikan overshoot tanpa memeriksa perubahan pole lup tertutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Efek Penambahan Pole Tambahan dan Aproksimasi Dominan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis bagaimana pole ketiga atau pole lebih lambat menggeser metrik waktu naik dan settling sistem.</p>
  <details>
  <summary><h3>A. Penambahan Pole Riil Ketiga pada Sistem Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengamati kecenderungan melambatnya <em>rise time</em> dan turunnya <em>overshoot</em> akibat pole ekstra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati kecenderungan melambatnya <em>rise time</em> dan turunnya <em>overshoot</em> akibat pole ekstra.</p>
  <h4>Poin bahasan</h4><p>Menambahkan sebuah pole riil stabil di <code>s = −p</code> ke sistem orde dua bertindak seperti filter <em>low-pass</em> tambahan: respons menjadi lebih lambat (<code>t_r</code> naik) dan lonjakan puncak (<code>%OS</code>) sedikit mereda.</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin dekat pole ketiga ke sumbu imajiner (<code>p</code> kecil), semakin dominan ia mengubah kurva respons (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan <code>T_0 = 25/(s²+6s+25)</code> (<code>σ = 3</code>) vs ditambah <code>5/(s+5)</code> (<code>p = 5</code>). 2. Kurva menjadi jelas lebih lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Efek perlambatan ini sering muncul nyata akibat dinamika aktuator atau filter sensor yang tidak dimodelkan pada tahap awal. Latihan: sebutkan perbedaan efek menambah LHP pole vs menambah LHP zero terhadap <code>%OS</code>.</p>
  <h4>Batas Cakupan</h4><p>Analisis sistem orde tinggi praktis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 tentang zero.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dinamika aktuator cepat selalu 100% tanpa pengaruh pada respon sistem lambat.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Aproksimasi Pole Dominan (<code>≥ 5×</code> Lebih Jauh)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan kriteria aman untuk mengabaikan pole cepat dan memakai rumus orde dua standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kriteria aman untuk mengabaikan pole cepat dan memakai rumus orde dua standar.</p>
  <h4>Poin bahasan</h4><p>Suatu pole riil di <code>s = −p</code> umumnya boleh diabaikan terhadap pasangan pole dominan <code>σ ± jω_d</code> apabila memenuhi <code>p ≥ 5 σ</code>, karena komponen eksponensial <code>e^(−pt)</code> sudah mati jauh sebelum pole dominan selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada <code>t = 4/σ</code>, suku <code>e^(−5σ·t) = e^(−20) ≈ 2×10⁻⁹</code> (nyaris nol mutlak) (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pole dominan di <code>−2 ± j4</code> (<code>σ = 2</code>). 2. Pole ketiga di <code>−15</code> (<code>7,5×</code> lebih jauh) → aman diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendekatan ini membuat rumus sederhana <code>t_p</code>, <code>%OS</code>, dan <code>t_s</code> tetap sangat berguna pada sistem industri orde 3–5. Latihan: periksa apakah pole di <code>−6</code> boleh diabaikan terhadap pole dominan <code>−2 ± j3</code>.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi berbasis waktu peluruhan eksponensial.</p>
  <h4>Keterkaitan</h4><p>Dipergunakan kembali pada analisis root locus Buku 72.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pole ketiga yang hanya <code>1,5×</code> lebih jauh dari pole dominan.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Gain Normalisasi saat Menambah Pole</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga agar gain DC tidak berubah ketika menyisipkan pole ekstra pada simulasi perbandingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga agar gain DC tidak berubah ketika menyisipkan pole ekstra pada simulasi perbandingan.</p>
  <h4>Poin bahasan</h4><p>Untuk membandingkan bentuk transien secara adil, faktor pole tambahan ditulis dalam bentuk <code>p / (s + p)</code> (gain DC = <code>1</code>), bukan <code>1 / (s + p)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi memastikan <code>lim_{s→0} [p/(s+p)] = 1</code> sehingga <code>y_ss</code> tetap identik (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tambah pole <code>p = 10</code> → kalikan <code>T_0(s)</code> dengan <code>10/(s+10)</code> agar nilai akhir tetap <code>1</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa normalisasi, penurunan nilai akhir sering keliru dibaca sebagai berkurangnya <em>overshoot</em>. Latihan: hitung gain DC jika seseorang keliru mengalikan <code>T_0(s)</code> dengan <code>1/(s+10)</code>.</p>
  <h4>Batas Cakupan</h4><p>Disiplin perbandingan kurva respons.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2 tentang gain statik.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua kurva langkah dengan nilai akhir <code>y_ss</code> berbeda secara langsung.</p>
  </details>
  <details>
  <summary><h3>D. Pasangan Pole Kompleks Tak Dominan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami kemunculan riak frekuensi tinggi kecil pada respons bila terdapat pasangan pole jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kemunculan riak frekuensi tinggi kecil pada respons bila terdapat pasangan pole jauh.</p>
  <h4>Poin bahasan</h4><p>Bila sistem orde empat memiliki dua pasang pole kompleks, pasangan yang jauh di kiri memunculkan <strong>riak osilasi kecil</strong> berfrekuensi tinggi di bagian awal kurva lalu segera lenyap.</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo riak ditentukan oleh jarak pasangan pole terhadap sumbu imajiner dan kedekatan zero di sekitarnya (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dominan: <code>−1 ± j2</code>. 2. Cepat: <code>−10 ± j20</code> (<code>σ</code> 10× lebih jauh). 3. Riak hilang dalam <code>&lt; 0,4 s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem fleksibel robotik, mode getaran struktur berfrekuensi tinggi harus dipastikan tidak berinteraksi dengan pita kendali. Latihan: sebutkan mengapa pasangan pole cepat tetap harus dipantau bila redamannya sangat kecil (<code>ζ ≈ 0,05</code>).</p>
  <h4>Batas Cakupan</h4><p>Batas validitas aproksimasi pole orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan resonansi mekanis Buku 26–28.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pasangan pole cepat yang nyaris tak teredam (<code>σ</code> sangat kecil meski <code>ω_d</code> besar).</p>
  </details>
  <details>
  <summary><h3>E. Tunda Waktu Murni (<em>Time Delay</em> <code>e^(−sT_d)</code>) Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali pergeseran waktu rata tanpa mengubah bentuk kurva pada respons terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pergeseran waktu rata tanpa mengubah bentuk kurva pada respons terbuka.</p>
  <h4>Poin bahasan</h4><p>Transportasi fluida di pipa atau jeda komputasi digital menciptakan <strong>dead time</strong> <code>e^(−sT_d)</code> yang menggeser seluruh kurva respons terbuka ke kanan sebesar <code>T_d</code> detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Di domain waktu: <code>L⁻¹{G(s)·e^(−sT_d)} = y(t − T_d)·u(t − T_d)</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pipa sepanjang <code>10 m</code> dengan aliran <code>2 m/s</code>. 2. Tunda waktu murni <code>T_d = 10 / 2 = 5 s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunda waktu murni di dalam lup tertutup sangat memperkecil kestabilan dan menuntut perlakuan khusus (seperti <em>Padé approximation</em>). Latihan: hitung <code>T_d</code> jika kecepatan sabuk konveyor <code>0,5 m/s</code> dan jarak sensor <code>2 m</code>.</p>
  <h4>Batas Cakupan</h4><p>Pengantar efek transportasi; kestabilan lanjut dibahas di Buku 73.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan efek dinamika tambahan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira <em>dead time</em> hanya dapat dimodelkan sebagai konstanta waktu orde satu biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Aproksimasi Sistem Orde Tinggi ke Model Orde Satu &amp; Dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metode praktis mereduksi model kompleks agar mudah dirancang dan diuji secara analitik.</p>
  <details>
  <summary><h3>A. Langkah Sistematis Reduksi Model Dominan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan seluruh pole dan zero untuk memilih kandidat model sederhana yang paling akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan seluruh pole dan zero untuk memilih kandidat model sederhana yang paling akurat.</p>
  <h4>Poin bahasan</h4><p>Prosedur dimulai dari menghitung semua pole/zero, membuang pasangan pole-zero berdekatan (<em>near cancellation</em>), lalu membuang pole cepat (<code>≥ 5×</code> jauh) sambil menjaga <strong>gain DC tetap identik</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat utama: <code>G_red(0) = G_asli(0)</code> agar nilai <em>steady-state</em> tidak berubah (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = 200 / ((s+2)(s+10)(s+20))</code> (rasio pole non-dominan: <code>10/2 = 5×</code> dan <code>20/2 = 10×</code>, memenuhi syarat <code>≥ 5×</code>). 2. Pertahankan <code>(s+2)</code> dominan dengan gain statik <code>K = 200 / (2×10×20) = 0,5</code>. 3. Diperoleh <code>G_red(s) = 0,5 / (0,5s + 1)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Reduksi model yang baik menghasilkan kurva langkah yang sangat berimpit pada rentang waktu settling meski berbeda tipis di milidetik pertama. Latihan: cari model reduksi DC-match untuk <code>G(s) = 60 / ((s+3)(s+20))</code>.</p>
  <h4>Batas Cakupan</h4><p>Metode analitik awal sebelum simulasi numerik penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghapus faktor <code>(s+10)</code> tanpa membagi pembilang dengan <code>10</code> sehingga gain DC melonjak 10×.</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi FOPDT (First-Order Plus Dead Time)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum kurva respons S-shape sistem industri menjadi tiga angka: <code>K</code>, <code>τ</code>, dan <code>θ</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum kurva respons S-shape sistem industri menjadi tiga angka: <code>K</code>, <code>τ</code>, dan <code>θ</code>.</p>
  <h4>Poin bahasan</h4><p>Model <strong>FOPDT</strong> <code>G(s) = K·e^(−θs) / (τs + 1)</code> sangat populer di kontrol proses industri karena mewakili sistem orde tinggi lewat tiga parameter grafis sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode dua titik: baca <code>t_28</code> (saat <code>y = 28,3% K</code>) dan <code>t_63</code> (<code>63,2% K</code>), maka <code>τ = 1,5(t_63 − t_28)</code> dan <code>θ = t_63 − τ</code> (Seborg et al., 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>K = 10</code>, <code>t_28 = 4 s</code>, <code>t_63 = 10 s</code>. 2. <code>τ = 1,5 × 6 = 9 s</code>. 3. <code>θ = 10 − 9 = 1 s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga angka <code>(K, τ, θ)</code> ini siap langsung dimasukkan ke tabel tuning PID Ziegler–Nichols atau Cohen–Coon pada Buku 74. Latihan: hitung <code>τ</code> dan <code>θ</code> jika <code>t_28 = 3 s</code> dan <code>t_63 = 7 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Metode empiris praktis untuk plant monotonik tanpa overshoot.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 71 ke tuning PID Buku 74.</p>
  <h4>Kesalahan umum</h4><p>Memakai metode FOPDT untuk plant yang memiliki osilasi kuat alami.</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Padé Orde Satu untuk Time Delay</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengubah fungsi transendental <code>e^(−sT_d)</code> menjadi fungsi rasional agar dapat dianalisis dengan polinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah fungsi transendental <code>e^(−sT_d)</code> menjadi fungsi rasional agar dapat dianalisis dengan polinomial.</p>
  <h4>Poin bahasan</h4><p><strong>Aproksimasi Padé orde satu</strong> mengganti <code>e^(−sT_d)</code> dengan <code>(1 − sT_d/2) / (1 + sT_d/2)</code> — menghasilkan satu pole LHP dan satu zero RHP.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi Padé mempertahankan gain magnitudo <code>1</code> pada semua frekuensi namun akurat fasenya hanya untuk <code>ω·T_d ≪ 2</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk <code>T_d = 0,4 s</code>: <code>e^(−0,4s) ≈ (1 − 0,2s) / (1 + 0,2s)</code> (zero RHP di <code>s = +5</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Munculnya zero RHP secara matematis menjelaskan mengapa sistem ber-dead time memperlihatkan <em>undershoot</em> saat disimulasikan dengan Padé. Latihan: tentukan letak pole dan zero dari aproksimasi Padé orde satu untuk <code>T_d = 1,0 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pita frekuensi rendah; gunakan Padé orde tinggi atau simulasi eksak untuk frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan RHP zero Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap zero RHP hasil Padé menunjukkan error simulasi padahal merupakan efek fisis fase lag.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Reduksi Model dengan Simulasi Numerik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan perbedaan metrik <code>t_r</code>, <code>%OS</code>, dan <code>t_s</code> antara model penuh dan model reduksi tetap kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan perbedaan metrik <code>t_r</code>, <code>%OS</code>, dan <code>t_s</code> antara model penuh dan model reduksi tetap kecil.</p>
  <h4>Poin bahasan</h4><p>Selalu bandingkan kurva langkah model asli versus model reduksi pada satu grafik. Jika selisih <code>%OS</code> atau <code>t_s</code> melebihi <code>10%–15%</code>, kembalikan pole/zero yang sebelumnya dihapus.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat puncak <code>e_max = max_t |y_asli(t) − y_red(t)|</code> menjadi ukuran kuantitatif mutu reduksi (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot kedua kurva di Python/Octave/MATLAB. 2. Cek selisih <code>t_s</code> dan <code>%OS</code>. 3. Pastikan di bawah batas toleransi desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Validasi grafis 1 menit menyelamatkan perancang dari keputusan tuning kontroler yang melenceng jauh di mesin asli. Latihan: mengapa perbandingan selalu wajib mencakup fase transien awal hingga tunak?</p>
  <h4>Batas Cakupan</h4><p>Tahap kendali mutu analisis model.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh simulasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerima model reduksi hanya karena nilai akhirnya cocok tanpa melihat bentuk transien.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Aproksimasi Tidak Boleh Dipakai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali situasi kritis di mana model orde tinggi penuh wajib dipertahankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi kritis di mana model orde tinggi penuh wajib dipertahankan.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi pole dominan <strong>gagal</strong> saat terdapat: resonansi mekanis beredaman rendah (<code>ζ kurang dari 0,1</code>), zero dekat sumbu imajiner, atau <code>dead time</code> besar dibanding <code>τ</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam kasus tersebut, gunakan simulasi numerik eksak langsung terhadap model lengkap (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek <code>ζ</code> seluruh pole cepat. 2. Cek rasio <code>T_d / τ</code>. 3. Bila <code>T_d / τ lebih dari 1</code>, pertahankan model penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan robot fleksibel sering memiliki pole getaran cepat yang langsung tereksitasi oleh kontroler terlalu agresif. Latihan: sebutkan dua kondisi fisik yang membuat model orde dua murni tidak akurat.</p>
  <h4>Batas Cakupan</h4><p>Disiplin kesadaran batas model.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian analisis transien Bab 1–8.</p>
  <h4>Kesalahan umum</h4><p>Mereduksi model struktur jembatan fleksibel menjadi sistem orde satu sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengantar Steady-State Error dan Tipe Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengawali analisis ketepatan pelacakan keadaan tunak (<code>e_ss</code>) menggunakan <em>Final Value Theorem</em> dan tipe sistem.</p>
  <details>
  <summary><h3>A. Definisi Error Sinyal dan Umpan Balik Satuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menurunkan ekspresi Laplace <code>E(s)</code> pada lup tertutup dengan umpan balik satuan (<code>H(s) = 1</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspresi Laplace <code>E(s)</code> pada lup tertutup dengan umpan balik satuan (<code>H(s) = 1</code>).</p>
  <h4>Poin bahasan</h4><p><strong>Error pelacakan</strong> adalah selisih antara masukan perintah <code>R(s)</code> dengan keluaran aktual <code>Y(s)</code>: <code>E(s) = R(s) − Y(s)</code>. Untuk lup tertutup umpan balik satuan, <code>E(s) = R(s) / (1 + G(s))</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan <em>Final Value Theorem</em> (syarat sistem stabil): <code>e_ss = lim_{s→0} [s·R(s) / (1 + G(s))]</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = 10/(s+2)</code>, <em>unit step</em> <code>R(s) = 1/s</code>. 2. <code>e_ss = 1 / (1 + 5) = 1/6 ≈ 0,167</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Rumus elegan ini langsung menghubungkan penguatan lup terbuka <code>G(s)</code> dengan ketepatan akhir sistem tanpa menghitung <code>y(t)</code>. Latihan: hitung <code>e_ss</code> untuk <code>G(s) = 9/(s+3)</code> diberi masukan langkah satuan.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk umpan balik satuan <code>H(s) = 1</code> dan sistem stabil.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 10 (konstanta error).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus <code>E(s)</code> umpan balik satuan secara langsung pada sistem ber-<code>H(s) ≠ 1</code>.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Tipe Sistem (Type 0, Type 1, Type 2)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan tipe sistem dari jumlah integrator murni (<code>1/s</code>) di jalur lup terbuka <code>G(s)</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tipe sistem dari jumlah integrator murni (<code>1/s</code>) di jalur lup terbuka <code>G(s)</code>.</p>
  <h4>Poin bahasan</h4><p><strong>Tipe sistem (<code>N</code>)</strong> adalah pangkat <code>s</code> di penyebut lup terbuka <code>G(s) = K·Π(s+z_i) / [s^N · Π(s+p_j)]</code>. <strong>Type 0</strong>: tanpa integrator; <strong>Type 1</strong>: satu integrator (<code>1/s</code>); <strong>Type 2</strong>: dua integrator (<code>1/s²</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin tinggi tipe sistem <code>N</code>, semakin kompleks sinyal masukan yang mampu dilacak dengan error tunak nol (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = 5/(s+1)</code> → <strong>Type 0</strong>. 2. <code>G(s) = 5/[s(s+1)]</code> → <strong>Type 1</strong>. 3. <code>G(s) = 5/[s²(s+1)]</code> → <strong>Type 2</strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan beda antara <strong>orde</strong> (pangkat tertinggi <code>s</code> di penyebut) dan <strong>tipe</strong> (jumlah pole tepat di titik asal <code>s = 0</code>). Latihan: tentukan orde dan tipe dari <code>G(s) = 10(s+2) / [s(s+3)(s+5)]</code>.</p>
  <h4>Batas Cakupan</h4><p>Ditentukan dari fungsi alih <strong>lup terbuka</strong> <code>G(s)</code>, bukan lup tertutup <code>T(s)</code>.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar tabel error Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menentukan tipe sistem dari jumlah pole di titik asal pada fungsi alih lup tertutup <code>T(s)</code>.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Mutlak Kestabilan Sebelum Menghitung <code>e_ss</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari jebakan menghasilkan angka <code>e_ss</code> palsu pada sistem yang sebenarnya tidak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari jebakan menghasilkan angka <code>e_ss</code> palsu pada sistem yang sebenarnya tidak stabil.</p>
  <h4>Poin bahasan</h4><p><em>Final Value Theorem</em> <strong>tidak berlaku</strong> bila fungsi <code>s·E(s)</code> memiliki pole di paruh kanan bidang-s atau pole ganda/kompleks di sumbu imajiner. Menghitung limit pada sistem tak stabil selalu menghasilkan angka menyesatkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Wajib periksa seluruh akar <code>1 + G(s) = 0</code> berada di LHP sebelum mengevaluasi <code>e_ss</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek akar <code>1 + G(s) = 0</code> (pakai Routh–Hurwitz di Buku 72). 2. Jika ada pole di kanan → <code>e_ss = ∞</code> (tak terdefinisi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh klasik: <code>G(s) = 1/(s−2)</code> memberi hasil aljabar <code>e_ss</code> terhingga yang 100% salah karena sistem meledak eksponensial. Latihan: mengapa pemeriksaan kestabilan selalu mendahului optimasi error?</p>
  <h4>Batas Cakupan</h4><p>Jembatan wajib menuju Buku 72.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2 tentang teorema nilai akhir.</p>
  <h4>Kesalahan umum</h4><p>Langsung mensubstitusi <code>s = 0</code> tanpa memverifikasi kestabilan sistem lup tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Error terhadap Gangguan (<em>Disturbance</em>) Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai kemampuan umpan balik menekan gangguan beban <code>D(s)</code> seperti torsi luar atau perubahan suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kemampuan umpan balik menekan gangguan beban <code>D(s)</code> seperti torsi luar atau perubahan suhu ruang.</p>
  <h4>Poin bahasan</h4><p>Jika gangguan <code>D(s)</code> masuk di antara kontroler <code>G_1(s)</code> dan plant <code>G_2(s)</code>, keluaran akibat gangguan adalah <code>Y_d(s) = [G_2(s) / (1 + G_1 G_2)]·D(s)</code>. Menaikkan gain kontroler <code>G_1</code> memperkecil efek gangguan.</p>
  <h4>Definisi &amp; notasi</h4><p>Error gangguan tunak: <code>e_d_ss = −lim_{s→0} [s·G_2(s)·D(s) / (1 + G_1(s)G_2(s))]</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G_1 = K</code>, <code>G_2 = 1/(s+1)</code>, gangguan langkah <code>D = 1/s</code>. 2. <code>e_d_ss = −1 / (1 + K)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan integrator (<code>1/s</code>) pada <code>G_1</code> di depan titik masuk gangguan membuat galat gangguan tunak menjadi <strong>tepat nol</strong>. Latihan: mengapa integrator yang diletakkan <em>setelah</em> titik gangguan tidak mampu menghapus error gangguan langkah?</p>
  <h4>Batas Cakupan</h4><p>Evaluasi penolakan gangguan langkah dasar.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada kontrol PID Buku 74.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem ber-error perintah nol otomatis pasti juga menolak semua gangguan beban.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Umpan Balik Non-Satuan (<code>H(s) ≠ 1</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung error dengan benar ketika sensor pengukur memiliki penguatan <code>H(s) ≠ 1</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung error dengan benar ketika sensor pengukur memiliki penguatan <code>H(s) ≠ 1</code>.</p>
  <h4>Poin bahasan</h4><p>Saat <code>H(s) ≠ 1</code>, error penggerak <code>E_a(s) = R(s) − H(s)Y(s)</code> tidak lagi sama dengan error fisik sejati <code>E(s) = R(s) − Y(s)</code>. Konversi <code>R(s)</code> ke satuan sensor diperlukan agar perbandingan adil.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika <code>H(0) = H_0</code>, gunakan blok umpan balik ekuivalen <code>G_eq = G / (1 + G(H − 1))</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G = 10</code>, <code>H = 0,5</code>. 2. <code>Y/R = 10 / (1 + 5) = 1,667</code> → error <code>E = 1 − 1,667 = −0,667</code> (bukan error penggerak).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor memiliki penguatan <code>H_0 = 2</code>, masukan referensi <code>R</code> wajib diskalakan dengan <code>H_0</code> agar skala suhu/kecepatan sesuai. Latihan: sebutkan syarat agar <code>E_a(s)</code> sama persis dengan <code>E(s)</code>.</p>
  <h4>Batas Cakupan</h4><p>Batas penting untuk sistem dengan penguatan sensor.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar error Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyalahartikan error penggerak <code>R − H·Y</code> sebagai error fisik sesungguhnya pada <code>H ≠ 1</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Konstanta Error Statik: Kp, Kv, dan Ka</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan ketiga konstanta kesalahan keadaan tunak (<code>K_p</code>, <code>K_v</code>, <code>K_a</code>) untuk mengevaluasi sistem tipe 0, 1, dan 2.</p>
  <details>
  <summary><h3>A. Konstanta Error Posisi (<code>K_p</code>) untuk Masukan Langkah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung kesalahan keadaan tunak ketika sistem diberi perintah posisi konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kesalahan keadaan tunak ketika sistem diberi perintah posisi konstan.</p>
  <h4>Poin bahasan</h4><p><strong>Konstanta posisi</strong> didefinisikan sebagai <code>K_p = lim_{s→0} G(s)</code>. Untuk masukan <em>unit step</em> (<code>R(s) = 1/s</code>), error tunaknya adalah <code>e_ss = 1 / (1 + K_p)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem <strong>Type 0</strong> memiliki <code>K_p</code> berhingga (error lebih dari 0); <strong>Type 1 dan Type 2</strong> memiliki <code>K_p = ∞</code> sehingga <code>e_ss = 0</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = 12 / (s + 3)</code> (Type 0). 2. <code>K_p = 12 / 3 = 4</code>. 3. <code>e_ss = 1 / (1 + 4) = 0,2</code> (20%).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menekan error langkah pada sistem Type 0 hingga di bawah 1%, diperlukan <code>K_p ≥ 99</code> yang berisiko menggoyangkan kestabilan. Latihan: hitung <code>K_p</code> dan <code>e_ss</code> untuk <code>G(s) = 40 / ((s+2)(s+5))</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada umpan balik satuan stabil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengantar tipe sistem Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira <code>K_p</code> konstanta error posisi selalu sama dengan gain proporsional kontroler <code>K_p</code>.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta Error Kecepatan (<code>K_v</code>) untuk Masukan Ramp</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung keterlambatan posisi tunak ketika sistem melacak perintah berkecepatan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keterlambatan posisi tunak ketika sistem melacak perintah berkecepatan konstan.</p>
  <h4>Poin bahasan</h4><p><strong>Konstanta kecepatan</strong> didefinisikan sebagai <code>K_v = lim_{s→0} s·G(s)</code>. Untuk masukan <em>unit ramp</em> (<code>R(s) = 1/s²</code>), error tunaknya adalah <code>e_ss = 1 / K_v</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Type 0 memberi <code>K_v = 0</code> (<code>e_ss = ∞</code>); <strong>Type 1</strong> memberi <code>K_v</code> berhingga; <strong>Type 2</strong> memberi <code>K_v = ∞</code> (<code>e_ss = 0</code>) (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = 20 / [s(s + 4)]</code> (Type 1). 2. <code>K_v = 20 / 4 = 5 s⁻¹</code>. 3. <code>e_ss = 1 / 5 = 0,2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai <code>K_v</code> makin besar berarti jarak tertinggalnya posisi servo terhadap perintah kecepatan makin kecil. Latihan: berapa <code>K_v</code> minimum agar error pelacakan <em>unit ramp</em> tidak melebihi <code>0,05</code>?</p>
  <h4>Batas Cakupan</h4><p>Kritis untuk kontrol lintasan CNC dan pelacak radar.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus servo Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis rumus <code>e_ss = 1/(1+K_v)</code> untuk masukan <em>ramp</em> padahal seharusnya <code>1/K_v</code>.</p>
  </details>
  <details>
  <summary><h3>C. Konstanta Error Percepatan (<code>K_a</code>) untuk Masukan Parabola</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai kemampuan sistem tipe 2 mengikuti perintah percepatan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kemampuan sistem tipe 2 mengikuti perintah percepatan konstan.</p>
  <h4>Poin bahasan</h4><p><strong>Konstanta percepatan</strong> didefinisikan sebagai <code>K_a = lim_{s→0} s²·G(s)</code>. Untuk masukan parabola <code>½t²·u(t)</code> (<code>R(s) = 1/s³</code>), error tunaknya adalah <code>e_ss = 1 / K_a</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Type 0 dan Type 1 menghasilkan <code>K_a = 0</code> (<code>e_ss = ∞</code>); hanya <strong>Type 2</strong> memiliki <code>K_a</code> berhingga (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = 100 / [s²(s + 5)]</code> (Type 2). 2. <code>K_a = 100 / 5 = 20 s⁻²</code>. 3. <code>e_ss = 1 / 20 = 0,05</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem tipe 2 jarang dipakai tanpa kompensator khusus karena dua integrator murni menciptakan pergeseran fase <code>−180°</code> yang rawan tak stabil. Latihan: tentukan <code>e_ss</code> untuk <code>G(s) = 50 / [s²(s+2)(s+5)]</code> diberi masukan <code>½t²</code>.</p>
  <h4>Batas Cakupan</h4><p>Relevan untuk pelacakan lintasan percepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan kestabilan Buku 72.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan masukan <code>t²</code> (<code>R = 2/s³</code>) namun lupa mengalikan hasil <code>1/K_a</code> dengan faktor <code>2</code>.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Ringkas Error Tunak Tipe 0, 1, dan 2</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum seluruh pasangan tipe sistem dan sinyal uji standar dalam satu acuan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh pasangan tipe sistem dan sinyal uji standar dalam satu acuan cepat.</p>
  <h4>Poin bahasan</h4><p>Tipe 0: Step <code>1/(1+K_p)</code>, Ramp <code>∞</code>, Parabola <code>∞</code>. Tipe 1: Step <code>0</code>, Ramp <code>1/K_v</code>, Parabola <code>∞</code>. Tipe 2: Step <code>0</code>, Ramp <code>0</code>, Parabola <code>1/K_a</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu integrator ekstra menghapus error pada derajat sinyal saat ini dan menurunkan satu tingkat di atasnya (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi tipe <code>N</code> lup terbuka. 2. Identifikasi pangkat sinyal masukan. 3. Pilih sel tabel yang tepat dan hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Acuan tabel ini mempercepat evaluasi awal kelayakan arsitektur kontroler sebelum simulasi numerik. Latihan: tipe sistem minimum berapa yang diperlukan agar error <em>unit ramp</em> tepat nol?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan analitik utama Bab 9–10.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada perencanaan desain Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tabel error pada sistem yang belum terjamin kestabilan lup tertutupnya.</p>
  </details>
  <details>
  <summary><h3>E. Penskalakan Amplitudo Masukan pada Error Tunak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyesuaikan rumus error standar ketika sinyal uji nyata memiliki amplitudo <code>A ≠ 1</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan rumus error standar ketika sinyal uji nyata memiliki amplitudo <code>A ≠ 1</code>.</p>
  <h4>Poin bahasan</h4><p>Karena sistem bersifat linier, jika sinyal uji memiliki amplitudo <code>A</code> (misal langkah <code>A = 50°</code> atau ramp <code>10 rad/s</code>), maka nilai error keadaan tunak cukup dikalikan langsung dengan <code>A</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Linearitas: <code>e_ss(A·r) = A × e_ss(r)</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sistem Type 1 dengan <code>K_v = 10 s⁻¹</code> diberi ramp <code>20°/s</code>. 2. <code>e_ss = 20 / 10 = 2,0°</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jangan lupa mencantumkan satuan fisik nyata (derajat, mm, °C) pada hasil akhir error tunak. Latihan: hitung error sudut bila <code>K_p = 9</code> diberi langkah target <code>180°</code>.</p>
  <h4>Batas Cakupan</h4><p>Penerapan praktis pada satuan teknik nyata.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor pengali amplitudo <code>A</code> saat menghitung error dari perintah non-satuan.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Error Tipe 0, 1, 2 pada Grafik Waktu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memvisualisasikan perbedaan kurva error <code>e(t)</code> yang meluruh ke nol, menetap konstan, atau tumbuh tanpa batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvisualisasikan perbedaan kurva error <code>e(t)</code> yang meluruh ke nol, menetap konstan, atau tumbuh tanpa batas.</p>
  <h4>Poin bahasan</h4><p>Pada masukan <em>unit ramp</em>, sistem <strong>Type 0</strong> memiliki <code>e(t)</code> menanjak linier ke <code>∞</code>; <strong>Type 1</strong> mendatar pada nilai <code>1/K_v</code>; dan <strong>Type 2</strong> meluruh hingga tepat <code>0</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Plot <code>e(t) = r(t) − y(t)</code> mempermudah verifikasi visual tipe sistem dalam sekejap (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri perintah <em>ramp</em> <code>r(t) = t</code> selama <code>10 s</code>. 2. Bila jarak celah antara <code>r(t)</code> dan <code>y(t)</code> tetap konstan → Type 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Meninjau langsung kurva error jauh lebih jelas dibandingkan menebak selisih kecil antara dua grafik <code>r(t)</code> dan <code>y(t)</code> yang sama-sama menanjak. Latihan: bagaimana bentuk kurva error sistem Type 1 saat diberi masukan parabola?</p>
  <h4>Batas Cakupan</h4><p>Visualisasi ketepatan pelacakan keadaan tunak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi matriks error Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira jarak celah konstan pada grafik <em>ramp</em> berarti sistem memiliki kesalahan yang terus membesar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengaruh Loop Gain terhadap Error dan Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dilema fundamental menaikkan penguatan <code>K</code> demi mengecilkan error versus menjaga redaman.</p>
  <details>
  <summary><h3>A. Menaikkan Loop Gain (<code>K</code>) untuk Menekan <code>e_ss</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung seberapa besar <code>K</code> harus dinaikkan agar error posisi atau kecepatan turun di bawah target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung seberapa besar <code>K</code> harus dinaikkan agar error posisi atau kecepatan turun di bawah target.</p>
  <h4>Poin bahasan</h4><p>Karena <code>K_p</code>, <code>K_v</code>, dan <code>K_a</code> berbanding lurus terhadap gain lup terbuka <code>K</code>, menggandakan <code>K</code> memangkas error <em>ramp</em> hingga setengahnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem Type 1: <code>K_req = 1 / (e_ss_max × G_0)</code>, dengan <code>G_0 = lim_{s→0} [s·G(s)/K]</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = K / [s(s + 5)]</code>, target <code>e_ss_ramp ≤ 0,1</code>. 2. <code>K_v = K/5 ≥ 10 → K ≥ 50</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada praktiknya, kita selalu mencari <code>K</code> terkecil yang masih memenuhi batas error agar energi aktuator tidak boros. Latihan: hitung <code>K</code> minimum pada <code>G(s) = K / [s(s + 4)]</code> agar error <em>unit ramp</em> ≤ <code>0,05</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku selama sistem tetap stabil di nilai <code>K</code> tersebut.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi analisis root locus Buku 72.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan <code>K</code> menuju tak terhingga dengan harapan error selalu nol tanpa batas.</p>
  </details>
  <details>
  <summary><h3>B. Efek Samping Kenaikan Gain terhadap Rasio Redaman (<code>ζ</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan bagaimana memperbesar <code>K</code> menurunkan <code>ζ</code> dan memicu lonjakan overshoot pada orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana memperbesar <code>K</code> menurunkan <code>ζ</code> dan memicu lonjakan overshoot pada orde dua.</p>
  <h4>Poin bahasan</h4><p>Pada sistem <code>G(s) = K / [s(s + a)]</code>, persamaan karakteristik lup tertutup adalah <code>s² + as + K = 0</code>. Maka <code>ω_n = √K</code> dan <code>ζ = a / (2√K)</code> — menaikkan <code>K</code> selalu menurunkan <code>ζ</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan langsung: <code>K↑ → ω_n↑, ζ↓, %OS↑</code>, sementara <code>σ = a/2</code> (dan <code>t_s</code>) tetap konstan! (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>a = 4</code>, <code>K = 4</code> → <code>ζ = 1,0</code> (tanpa OS). 2. Naikkan <code>K = 16</code> → <code>ζ = 0,5</code> (<code>%OS ≈ 16,3%</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Kontradiksi inilah yang disebut <em>fundamental trade-off</em> penguatan proporsional: error turun namun osilasi membengkak. Latihan: hitung <code>%OS</code> jika <code>a = 4</code> dan <code>K</code> dinaikkan ke <code>64</code>.</p>
  <h4>Batas Cakupan</h4><p>Analisis khusus sistem orde dua standar tipe 1.</p>
  <h4>Keterkaitan</h4><p>Mendasari kebutuhan kontroler PI/PID dan lead-lag (Buku 74 &amp; 76).</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan penguatan <code>K</code> juga selalu mempercepat <em>settling time</em> <code>t_s</code> pada orde dua tipe 1.</p>
  </details>
  <details>
  <summary><h3>C. Batas Kestabilan saat Menaikkan Gain Orde Tiga</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali mengapa sistem orde tiga ke atas dapat menjadi tak stabil bila <code>K</code> dinaikkan terlalu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa sistem orde tiga ke atas dapat menjadi tak stabil bila <code>K</code> dinaikkan terlalu tinggi.</p>
  <h4>Poin bahasan</h4><p>Tidak seperti orde dua murni yang stabil untuk semua <code>K lebih dari 0</code>, sistem orde tiga (<code>G(s) = K / [s(s+a)(s+b)]</code>) akan <strong>berosilasi tak terbatas lalu meledak</strong> ketika <code>K</code> melampaui ambang kritis <code>K_max</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk penyebut <code>s³ + (a+b)s² + ab·s + K</code>, syarat stabil menuntut <code>0 kurang dari K kurang dari ab(a+b)</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>a = 2</code>, <code>b = 4</code>. 2. <code>K_max = 2 × 4 × (2 + 4) = 48</code>. 3. Di <code>K ≥ 48</code>, sistem tidak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengetahui batas atas <code>K_max</code> langsung menjadi pintu masuk utama ke kriteria kestabilan Routh–Hurwitz di <strong>Buku 72</strong>. Latihan: hitung <code>K_max</code> untuk <code>G(s) = K / [s(s+1)(s+3)]</code>.</p>
  <h4>Batas Cakupan</h4><p>Pengantar batas stabilitas; metode umum lengkap dibahas di Buku 72.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9 tentang syarat FVT.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus <code>e_ss</code> pada sistem orde tiga dengan nilai <code>K lebih dari K_max</code>.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Error terhadap Variasi Penguatan Plant</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat keuntungan umpan balik gain tinggi dalam meredam perubahan performa akibat penuaan alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat keuntungan umpan balik gain tinggi dalam meredam perubahan performa akibat penuaan alat.</p>
  <h4>Poin bahasan</h4><p>Pada lup tertutup <code>T(s) = K·G / (1 + K·G)</code>, semakin besar loop gain <code>K·G</code>, semakin kebal keluaran <code>T(s)</code> terhadap perubahan kecil pada penguatan plant <code>G</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas lup tertutup <code>S_G^T = 1 / (1 + K·G)</code> (mengecil tajam saat <code>K·G ≫ 1</code>) (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika <code>K·G = 9</code>, sensitivitas <code>S = 0,1</code> (perubahan plant <code>20%</code> hanya menggeser keluaran <code>2%</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Penguatan tinggi tidak hanya menekan error dan gangguan, tetapi juga menstabilkan kinerja meski efisiensi motor turun oleh panas. Latihan: hitung perubahan keluaran bila <code>K·G = 19</code> dan gain plant turun <code>10%</code>.</p>
  <h4>Batas Cakupan</h4><p>Keunggulan struktural sistem <em>closed-loop</em>.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 tentang sensitivitas.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sensitivitas sistem lup terbuka (<code>S = 1</code>) dengan sistem lup tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Penambahan Integrator untuk Memutus Trade-Off</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa aksi integral (<code>1/s</code>) menaikkan tipe sistem tanpa memaksa gain proporsional raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa aksi integral (<code>1/s</code>) menaikkan tipe sistem tanpa memaksa gain proporsional raksasa.</p>
  <h4>Poin bahasan</h4><p>Daripada menaikkan gain <code>K</code> tinggi-tinggi pada sistem Type 0, menyisipkan satu integrator murni mengubahnya menjadi <strong>Type 1</strong> sehingga error <em>step</em> langsung menjadi <strong>tepat nol</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Aksi integral menambah satu pole di <code>s = 0</code> pada lup terbuka <code>G(s)</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plant pemanas Type 0 → <code>e_ss_step = 1/(1+K)</code>. 2. Tambah aksi PI (<code>K_p + K_i/s</code>) → <code>e_ss_step = 0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengaturan parameter PI/PID secara lengkap agar transien tetap lincah dipelajari pada Buku 74. Latihan: sebutkan kerugian utama bila integrator ditambahkan terlalu besar ke loop kendali.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan: desain kompensator penuh dibahas di Buku 74 &amp; 76.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis error dan gain Bab 9–11.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu integrator saja langsung menghilangkan error pada masukan <em>ramp</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Analisis Respons pada Gangguan dan Perubahan Beban</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penilaian metrik waktu terhadap gangguan langkah eksternal serta pemulihan (<em>recovery time</em>).</p>
  <details>
  <summary><h3>A. Metrik <em>Maximum Deviation</em> dan <em>Recovery Time</em> Gangguan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur kinerja kendali saat mesin terkena kejutan beban tiba-tiba di titik kerja tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kinerja kendali saat mesin terkena kejutan beban tiba-tiba di titik kerja tunak.</p>
  <h4>Poin bahasan</h4><p>Selain perintah <em>setpoint</em>, respons terhadap <strong>gangguan beban</strong> (<em>load disturbance</em>) dinilai dari <strong>deviasi maksimum</strong> (<code>|e_max|</code>) dan <strong>waktu pemulihan</strong> (<code>t_rec</code>, waktu kembali ke pita ±2% setpoint).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih gangguan tertutup <code>T_d(s) = G_p(s) / (1 + G_c(s)G_p(s))</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Motor berjalan stabil <code>1.500 RPM</code>. 2. Torsi beban mendadak naik → kecepatan turun sementara ke <code>1.440 RPM</code> (<code>e_max = 4%</code>) lalu pulih dalam <code>0,6 s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak proses industri (seperti generator listrik dan suhu ekstruder) jauh lebih mementingkan <em>recovery time</em> gangguan dibanding <em>rise time</em> perintah. Latihan: sebutkan dua metrik utama uji penolakan gangguan.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi domain waktu terhadap gangguan deterministik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9 tentang error gangguan.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji kinerja sistem pada perubahan <em>setpoint</em> tanpa menyuntikkan uji gangguan beban.</p>
  </details>
  <details>
  <summary><h3>B. Peran Mode Pengukuran terhadap Regulator versus Servo</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan tujuan desain sistem yang menjaga nilai konstan (<em>regulator</em>) vs melacak perintah (<em>servo</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan desain sistem yang menjaga nilai konstan (<em>regulator</em>) vs melacak perintah (<em>servo</em>).</p>
  <h4>Poin bahasan</h4><p>Sistem <strong>regulator</strong> (pemanas ruang, governor turbin) fokus menolak gangguan pada <em>setpoint</em> tetap. Sistem <strong>servo</strong> (lengan robot, sumbu CNC) fokus mengikuti perubahan <em>setpoint</em> cepat dengan error kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua tujuan dapat dioptimalkan terpisah memakai arsitektur <em>2-Degree-of-Freedom</em> (2-DOF) (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Regulator: utamakan <code>t_rec</code> singkat dan <code>e_d_ss = 0</code>. 2. Servo: utamakan <code>t_r</code> cepat, <code>%OS</code> rendah, dan <code>K_v</code> tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Memahami tipe sistem mencegah insinyur memakai kriteria desain servo yang tidak cocok pada proses regulator. Latihan: klasifikasikan pengendali kecepatan (<em>cruise control</em>) mobil sebagai regulator atau servo.</p>
  <h4>Batas Cakupan</h4><p>Kerangka pemilihan metrik domain waktu.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan studi kasus Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu metrik tunggal <code>%OS</code> untuk menilai semua jenis mesin industri.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Lokasi Gangguan terhadap Error Tunak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis mengapa gangguan masukan plant berbeda efeknya dari gangguan keluaran (derau sensor).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa gangguan masukan plant berbeda efeknya dari gangguan keluaran (derau sensor).</p>
  <h4>Poin bahasan</h4><p>Gangguan <strong>masukan</strong> (<em>input/load disturbance</em>) ditekan baik pada frekuensi rendah oleh gain tinggi <code>G_c</code>, sedangkan gangguan <strong>keluaran</strong> (<em>measurement noise</em>) hanya ditekan bila penguatan loop turun di frekuensi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah sensitivitas dan sensitivitas komplementer selalu tepat satu: <code>S(s) + T(s) = 1</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Frekuensi rendah: <code>|S|</code> kecil (tolak gangguan beban). 2. Frekuensi tinggi: <code>|T|</code> kecil (tolak derau sensor).</p>
  <h4>Contoh &amp; latihan</h4><p>Identitas <code>S + T = 1</code> menegaskan mengapa penguatan tak mungkin dibuat raksasa di seluruh frekuensi. Latihan: sebutkan dampak membiarkan gain loop tinggi pada frekuensi derau sensor <code>1 kHz</code>.</p>
  <h4>Batas Cakupan</h4><p>Keseimbangan dasar penolakan gangguan vs derau.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 71 ke analisis frekuensi Buku 73.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan penguatan kontroler berlebihan hingga memperkuat derau pengukuran ke aktuator.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Kurva Respons Gangguan dengan Superposisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung keluaran total sistem linier saat perintah <em>setpoint</em> dan gangguan terjadi bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keluaran total sistem linier saat perintah <em>setpoint</em> dan gangguan terjadi bersamaan.</p>
  <h4>Poin bahasan</h4><p>Pada sistem LTI, keluaran total adalah jumlah respons akibat perintah <code>R(s)</code> ditambah respons akibat gangguan <code>D(s)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan: <code>Y(s) = T(s)·R(s) + T_d(s)·D(s)</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>y_r(t)</code> dari langkah <code>R</code>. 2. Hitung <code>y_d(t)</code> dari langkah <code>D</code> tertunda <code>t_0</code>. 3. Jumlahkan <code>y(t) = y_r(t) + y_d(t)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sifat superposisi mempermudah pengujian terpisah di laboratorium sebelum menguji kondisi gabungan penuh. Latihan: mengapa analisis ini hanya tepat bila aktuator tidak mengalami saturasi?</p>
  <h4>Batas Cakupan</h4><p>Hanya sah untuk sistem linear tanpa kejenuhan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1 tentang superposisi.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan dua respons yang masing-masing sudah membuat aktuator jenuh di batas 100%.</p>
  </details>
  <details>
  <summary><h3>E. Mengukur <em>Settling</em> dari Simulasi vs Pengukuran Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menangani derau pita kecil di laboratorium saat membaca <code>t_s(2%)</code> secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani derau pita kecil di laboratorium saat membaca <code>t_s(2%)</code> secara otomatis.</p>
  <h4>Poin bahasan</h4><p>Pada osiloskop nyata, derau sensor kecil bisa membuat angka keluar-masuk garis <code>±2%</code> berkali-kali. Gunakan perataan ringan atau definisikan batas praktis di atas <em>noise floor</em> (<code>±3σ</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Metode pembacaan mundur: cari waktu <strong>terakhir</strong> sinyal berada di luar pita toleransi (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rekam respons selama <code>10 × τ</code>. 2. Pindai dari ujung kanan ke kiri. 3. Titik pertama melanggar batas adalah <code>t_s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknik pemindaian mundur memastikan puncak osilasi kedua yang melampaui 2% tidak terlewat. Latihan: mengapa pemindaian maju dari <code>t = 0</code> sering memberikan nilai <code>t_s</code> terlalu optimistis?</p>
  <h4>Batas Cakupan</h4><p>Praktik evaluasi data eksperimen nyata.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan gangguan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengambil titik pertama kurva menyentuh nilai akhir (<code>t_r</code>) sebagai nilai <code>t_s</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pendekatan Metrik Desain dan Contoh Perancangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu langkah sistematis mengubah kebutuhan fisis mesin menjadi spesifikasi <code>ζ</code>, <code>ω_n</code>, dan gain <code>K</code>.</p>
  <details>
  <summary><h3>A. Alur Sistematis dari Kebutuhan Proses ke Parameter Pole</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan bahasa pengguna akhir menjadi angka matematika <code>ζ</code>, <code>ω_n</code>, <code>σ</code>, dan <code>ω_d</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan bahasa pengguna akhir menjadi angka matematika <code>ζ</code>, <code>ω_n</code>, <code>σ</code>, dan <code>ω_d</code>.</p>
  <h4>Poin bahasan</h4><p>Mulai dari dua batas waktu utama: lonjakan aman (<code>%OS_max</code> → batas minimum <code>ζ</code>) dan batas waktu selesai (<code>t_s_max</code> → batas minimum <code>σ = ζω_n</code>). Hitung <code>ω_n</code> dan <code>ω_d</code> dari kedua nilai tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah: (1) <code>ζ</code> dari <code>%OS</code>; (2) <code>σ = 4/t_s(2%)</code>; (3) <code>ω_n = σ/ζ</code>; (4) <code>ω_d = ω_n√(1−ζ²)</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Target <code>%OS ≤ 5%</code> (<code>ζ ≥ 0,69</code>) dan <code>t_s(2%) ≤ 1,0 s</code> (<code>σ ≥ 4</code>). 2. <code>ω_n ≥ 4 / 0,69 ≈ 5,8 rad/s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Selalu tambahkan margin <code>10%–20%</code> (misal targetkan <code>%OS ≤ 4%</code> dan <code>t_s ≤ 0,85 s</code>) agar tetap lulus saat beban berubah. Latihan: tentukan <code>ζ</code>, <code>σ</code>, dan <code>ω_n</code> untuk <code>%OS ≤ 16,3%</code> dan <code>t_s(2%) ≤ 2,0 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Resep standar perancangan orde dua.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Mengambil tepat nilai batas maksimum tanpa margin keamanan sedikit pun.</p>
  </details>
  <details>
  <summary><h3>B. Desain Gain <code>K</code> pada Sistem Orde Dua Tipe 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan nilai penguatan proporsional <code>K</code> tunggal untuk memenuhi spesifikasi <code>%OS</code> dan <code>K_v</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai penguatan proporsional <code>K</code> tunggal untuk memenuhi spesifikasi <code>%OS</code> dan <code>K_v</code>.</p>
  <h4>Poin bahasan</h4><p>Pada <code>G(s) = K / [s(s + a)]</code>, periksa apakah rentang <code>K</code> yang memenuhi <code>%OS_max</code> bertumpang tindih dengan rentang <code>K</code> yang memenuhi error <code>e_ss_max</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat irisan: <code>K_min_error ≤ K ≤ K_max_overshoot</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G(s) = K/[s(s+10)]</code>. 2. Error <em>ramp</em> <code>≤ 0,2</code> → <code>K ≥ 50</code>. 3. <code>ζ ≥ 0,5</code> → <code>K ≤ 100</code>. 4. Rentang sah: <code>50 ≤ K ≤ 100</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila rentang <code>K</code> kosong (misal <code>K_min lebih dari K_max</code>), maka gain proporsional tunggal tidak cukup dan diperlukan kompensator (Buku 74/76). Latihan: periksa apakah ada solusi <code>K</code> untuk <code>a = 4</code>, <code>%OS ≤ 16,3%</code>, dan <code>e_ss_ramp ≤ 0,1</code>.</p>
  <h4>Batas Cakupan</h4><p>Penilaian kelayakan desain proporsional murni.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai <code>K</code> hanya dari syarat error tanpa memeriksa apakah <code>%OS</code> masih dalam batas aman.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan Indeks Kinerja Integral (IAE, ISE, ITAE)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum mutu seluruh kurva waktu menjadi satu angka tunggal untuk optimasi otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum mutu seluruh kurva waktu menjadi satu angka tunggal untuk optimasi otomatis.</p>
  <h4>Poin bahasan</h4><p>Indeks integral menilai luas kesalahan terhadap waktu: <strong>IAE</strong> (<code>∫|e|dt</code>), <strong>ISE</strong> (<code>∫e²dt</code>, menghukum error besar), dan <strong>ITAE</strong> (<code>∫t|e|dt</code>, menghukum error yang menetap lama).</p>
  <h4>Definisi &amp; notasi</h4><p>Optimasi <strong>ITAE</strong> umumnya menghasilkan respons langkah cepat dengan overshoot kecil (<code>ζ ≈ 0,7</code>) (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan dua tuning berbeda lewat nilai ITAE numerik. 2. Tuning dengan ITAE terkecil memberi transien paling rapi.</p>
  <h4>Contoh &amp; latihan</h4><p>Indeks integral sangat cocok sebagai fungsi objektif pada skrip optimasi numerik (Python/MATLAB) untuk sistem orde tinggi. Latihan: mengapa <strong>ISE</strong> cenderung memberi respons lebih cepat tetapi overshoot sedikit lebih besar daripada <strong>ITAE</strong>?</p>
  <h4>Batas Cakupan</h4><p>Pendekatan optimasi berbasis metrik tunggal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi metrik Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira indeks integral dapat dibandingkan adil bila durasi simulasi kedua kurva berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Redaman &amp; <code>ω_n</code> dari Pengujian Langkah Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi parameter orde dua sistem fisik langsung dari grafik <code>%OS</code> dan <code>t_p</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi parameter orde dua sistem fisik langsung dari grafik <code>%OS</code> dan <code>t_p</code>.</p>
  <h4>Poin bahasan</h4><p>Jika respons langkah mesin nyata menunjukkan osilasi teredam, hitung <code>ζ</code> dari rasio puncak pertama (<code>%OS</code>), lalu hitung <code>ω_d = π / t_p</code> dan <code>ω_n = ω_d / √(1−ζ²)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus invers: <code>ζ = −ln(%OS/100) / √(π² + ln²(%OS/100))</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terukur <code>%OS = 16,3%</code> (<code>ζ ≈ 0,5</code>) dan <code>t_p = 0,628 s</code>. 2. <code>ω_d = 5 rad/s</code>. 3. <code>ω_n = 5 / 0,866 ≈ 5,77 rad/s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran cepat ini menjadi langkah validasi model paling populer di lantai produksi maupun laboratorium. Latihan: tentukan <code>ζ</code> dan <code>ω_n</code> bila terukur <code>%OS = 9,5%</code> dan <code>t_p = 1,0 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk kurva mendekati orde dua murni.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus motor Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai <code>t_p</code> dari puncak kedua bukan puncak pertama.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Spesifikasi Desain Waktu Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan seluruh parameter domain waktu tertulis kuantitatif sebelum masuk ke perancangan kontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh parameter domain waktu tertulis kuantitatif sebelum masuk ke perancangan kontroler.</p>
  <h4>Poin bahasan</h4><p>Dokumen spesifikasi wajib memuat: sinyal uji acuan, <code>%OS_max</code>, <code>t_r_max</code> (sebutkan <code>0–100%</code> atau <code>10–90%</code>), <code>t_s_max</code> (sebutkan <code>2%</code> atau <code>5%</code>), <code>e_ss_max</code>, <code>t_rec</code> gangguan, serta batas saturasi aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi tanpa toleransi atau definisi pita yang jelas tidak dapat diuji secara objektif (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis <code>t_s(2%) ≤ 1,2 s</code>, <code>%OS ≤ 8%</code>, <code>e_ss_step = 0</code>. 2. Verifikasi kelayakan aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu halaman spesifikasi tegas menghindarkan perdebatan panjang saat uji penerimaan mesin (<em>FAT/SAT</em>). Latihan: sebutkan dua ambiguitas jika spesifikasi hanya menulis &#x27;sistem cepat dan akurat&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Gerbang akhir sebelum desain kontroler.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan studi kasus Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Menulis <code>t_s ≤ 1 s</code> tanpa mencantumkan apakah pita toleransi yang dimaksud adalah <code>2%</code> atau <code>5%</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 1: Analisis Respons Posisi Motor Servo DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh rumus orde dua, konstanta error, dan kompromi gain pada posisi sudut motor servo DC.</p>
  <details>
  <summary><h3>A. Model Fungsi Alih Posisi Motor Servo DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun model lup terbuka motor DC <code>θ(s)/V(s)</code> dalam bentuk baku tipe 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun model lup terbuka motor DC <code>θ(s)/V(s)</code> dalam bentuk baku tipe 1.</p>
  <h4>Poin bahasan</h4><p>Dengan mengabaikan induktansi jangkar kecil, model posisi sudut motor DC menjadi <code>G_p(s) = K_m / [s(τ_m s + 1)]</code>, suatu sistem <strong>orde dua Type 1</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Di bawah kontrol proporsional <code>K_p</code>, fungsi alih lup tertutup adalah <code>T(s) = (K_p K_m / τ_m) / [s² + (1/τ_m)s + K_p K_m / τ_m]</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil <code>K_m = 4 rad/(s·V)</code>, <code>τ_m = 0,25 s</code>. 2. <code>G_p(s) = 16 / [s(s + 4)]</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Model sederhana ini langsung menghubungkan tegangan perintah dengan posisi sudut rotor secara analitik. Latihan: tentukan tipe dan orde dari <code>G_p(s)</code> tersebut.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan induktansi <code>L_a</code> yang konstanta waktunya jauh lebih kecil dari <code>τ_m</code>.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi alih kecepatan motor (Type 0) identik dengan fungsi alih posisi motor (Type 1).</p>
  </details>
  <details>
  <summary><h3>B. Analisis Transien Motor untuk Tiga Nilai Penguatan <code>K_p</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan respons <em>overdamped</em>, <em>critically damped</em>, dan <em>underdamped</em> pada motor yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan respons <em>overdamped</em>, <em>critically damped</em>, dan <em>underdamped</em> pada motor yang sama.</p>
  <h4>Poin bahasan</h4><p>Dari <code>s² + 4s + 16 K_p = 0</code>: <code>ω_n = 4√K_p</code> dan <code>ζ = 0,5 / √K_p</code>. Mengubah <code>K_p</code> langsung menggeser bentuk kurva respons langkah sudut motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai <code>t_s(2%) = 4 / σ = 4 / 2 = 2,0 s</code> konstan pada semua <code>K_p ≥ 0,25</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>K_p = 0,25</code> → <code>ζ = 1,0</code> (tanpa OS). 2. <code>K_p = 1,0</code> → <code>ζ = 0,5</code> (<code>%OS ≈ 16,3%</code>). 3. <code>K_p = 4,0</code> → <code>ζ = 0,25</code> (<code>%OS ≈ 44,4%</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan ini memperjelas secara visual bagaimana menaikkan penguatan mempercepat rise time namun menaikkan overshoot drastis. Latihan: hitung nilai <code>K_p</code> agar <code>%OS</code> tepat sebesar <code>4,3%</code> (<code>ζ = 0,707</code>).</p>
  <h4>Batas Cakupan</h4><p>Analisis linier sebelum mempertimbangkan batas tegangan driver.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Bab 4 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan <code>K_p</code> terlalu tinggi sehingga arus awal motor melampaui batas driver.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Error Posisi dan Kecepatan (<code>K_v</code>) Servo</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung galat pelacakan sudut pada perintah langkah dan perintah putar konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat pelacakan sudut pada perintah langkah dan perintah putar konstan.</p>
  <h4>Poin bahasan</h4><p>Karena <code>G_p(s)</code> bertipe 1, error terhadap langkah sudut konstan selalu <strong>nol (<code>e_ss_step = 0</code>)</strong>. Untuk perintah <em>ramp</em> kecepatan konstan <code>ω_ref</code>, error posisi tunak adalah <code>ω_ref / K_v</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta kecepatan: <code>K_v = lim_{s→0} s·K_p G_p(s) = 4 K_p</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>K_p = 1,0</code> → <code>K_v = 4 s⁻¹</code>. 2. Perintah ramp <code>2 rad/s</code> → posisi tertinggal <code>0,5 rad</code> (<code>28,6°</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memangkas error pelacakan menjadi <code>0,1 rad</code> pada kecepatan yang sama, <code>K_p</code> harus dinaikkan menjadi <code>5,0</code> (yang menaikkan overshoot!). Latihan: hitung <code>e_ss</code> pada ramp <code>1 rad/s</code> saat <code>K_p = 2,0</code>.</p>
  <h4>Batas Cakupan</h4><p>Menerapkan Bab 10 pada parameter servo nyata.</p>
  <h4>Keterkaitan</h4><p>Memotivasi kontroler PID/Lead pada Buku 74 &amp; 76.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan error posisi tunak nol saat motor mengikuti target berkecepatan konstan tanpa aksi integral kedua.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Gangguan Torsi Beban pada Poros Motor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung penurunan posisi sudut ketika beban mekanis mendadak menggantung di lengan servo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan posisi sudut ketika beban mekanis mendadak menggantung di lengan servo.</p>
  <h4>Poin bahasan</h4><p>Dengan pengendali proporsional murni (<code>K_p</code>), gangguan torsi langkah konstan <code>T_L</code> menghasilkan <strong>error posisi permanen</strong> yang sebanding dengan <code>T_L / K_p</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Error gangguan statis <code>e_ss_dist = −(T_L · R_a) / (K_t · K_p)</code>, dengan <code>T_L</code> torsi beban konstan, <code>R_a</code> hambatan jangkar, dan <code>K_t</code> konstanta torsi motor (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beban lengan konstan menimbulkan error statis <code>5°</code> pada <code>K_p = 1</code>. 2. Naikkan <code>K_p = 5</code> → error turun jadi <code>1°</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan aksi integral (PI/PID) menghapus error gravitasi tersebut secara penuh hingga <code>0°</code>. Latihan: mengapa gangguan gravitasi konstan pada lengan robot disebut <em>steady-state droop</em>?</p>
  <h4>Batas Cakupan</h4><p>Penerapan Bab 12 pada servo nyata.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem Type 1 otomatis kebal terhadap error gangguan torsi beban langkah.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Kurva Eksperimen versus Model Simulasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencocokkan kurva <code>θ(t)</code> simulasi dengan data encoder nyata di bangku uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan kurva <code>θ(t)</code> simulasi dengan data encoder nyata di bangku uji.</p>
  <h4>Poin bahasan</h4><p>Jika respons nyata menunjukkan waktu naik lebih lambat atau sedikit <em>deadband</em> di sekitar nol, penyebab tersering adalah <strong>gesekan statis (stiction)</strong> dan <strong>saturasi tegangan driver</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan <code>t_r</code>, <code>%OS</code>, dan <code>t_s</code> dari rekaman encoder terhadap prediksi analitik (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri perintah langkah kecil <code>10°</code> dan besar <code>90°</code>. 2. Bila <code>90°</code> jauh lebih lambat → driver jenuh di <code>V_max</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji langkah dua amplitudo berbeda adalah trik tercepat untuk mendeteksi ketidaklinieran aktuator. Latihan: mengapa gesekan statis membuat motor sulit mencapai tepat <code>0°</code> error pada <code>K_p</code> kecil?</p>
  <h4>Batas Cakupan</h4><p>Menutup studi kasus pertama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori domain waktu ke perangkat fisik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih besar akibat saturasi driver sebagai kesalahan rumus transformasi Laplace.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus 2: Sistem Termal Oven Industri (Orde Satu &amp; FOPDT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis respons pemanasan lambat, tunda waktu transportasi, serta pemetaan FOPDT pada oven industri.</p>
  <details>
  <summary><h3>A. Identifikasi Konstanta Waktu (<code>τ</code>) dan Gain (<code>K</code>) Oven</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan parameter orde satu oven dari rekaman kurva pemanasan langkah terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan parameter orde satu oven dari rekaman kurva pemanasan langkah terbuka.</p>
  <h4>Poin bahasan</h4><p>Oven atau tangki pemanas yang teraduk rata memiliki dinamika dominan <strong>orde satu</strong> dengan <code>τ</code> bernilai puluhan detik hingga beberapa menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Gain <code>K = ΔT_akhir / Δu</code> (°C/% daya) dan <code>τ = t_63 − θ</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Naikkan daya heater dari <code>20%</code> ke <code>40%</code> (<code>Δu = 20%</code>). 2. Suhu naik dari <code>50 °C</code> ke <code>130 °C</code> (<code>ΔT = 80 °C</code>) → <code>K = 4,0 °C/%</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai <code>K</code> yang besar menandakan oven sangat terisolasi baik sehingga butuh sedikit daya untuk menjaga suhu tinggi. Latihan: hitung <code>K</code> jika <code>Δu = 10%</code> menghasilkan kenaikan suhu <code>25 °C</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rentang linear di sekitar titik kerja nominal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung gain <code>K</code> memakai suhu total <code>130 °C</code> alih-alih selisih <code>ΔT = 80 °C</code>.</p>
  </details>
  <details>
  <summary><h3>B. Ekstraksi Parameter FOPDT dari Kurva S-Shape</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengambil <code>t_28</code> dan <code>t_63</code> dari log sensor suhu untuk mendapatkan model FOPDT lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil <code>t_28</code> dan <code>t_63</code> dari log sensor suhu untuk mendapatkan model FOPDT lengkap.</p>
  <h4>Poin bahasan</h4><p>Jarak antara elemen pemanas dan termokopel selalu menimbulkan <strong>tunda waktu (<code>θ</code>)</strong> yang membuat kurva suhu berbentuk huruf S datar di awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode dua titik: <code>τ = 1,5(t_63 − t_28)</code> dan <code>θ = t_63 − τ</code> (Seborg et al., 2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dari log sensor suhu awal <code>T₀ = 25 °C</code> dengan perubahan daya pemanas <code>Δu = 100 W</code> menuju <code>T_ss = 75 °C</code> (<code>ΔT = 50 °C</code>), catat <code>t_28 = 45 s</code> dan <code>t_63 = 95 s</code>. 2. Terapkan rumus dua titik pada Bab 8/B: <code>τ = 1,5 × (95 − 45) = 75 s</code>. 3. Hitung <em>dead time</em>: <code>θ = 95 − 75 = 20 s</code> dan gain statik <code>K = 50 / 100 = 0,5 °C/W</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio <code>θ / τ</code> menentukan tingkat kesulitan kendali oven: makin besar <code>θ / τ</code>, makin sulit mencegah overshoot. Latihan: hitung <code>τ</code>, <code>θ</code>, dan rasio <code>θ/τ</code> bila <code>t_28 = 50 s</code> dan <code>t_63 = 110 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Identifikasi praktis tanpa bongkar alat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tuning PID Buku 74.</p>
  <h4>Kesalahan umum</h4><p>Membaca <code>t_28</code> dari <code>28,3%</code> suhu mutlak bukan <code>28,3%</code> dari kenaikan <code>ΔT</code>.</p>
  </details>
  <details>
  <summary><h3>C. Asimetri Pemanasan versus Pendinginan Pasif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa kurva naik (heater aktif) lebih cepat daripada kurva turun (pendinginan alami).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa kurva naik (heater aktif) lebih cepat daripada kurva turun (pendinginan alami).</p>
  <h4>Poin bahasan</h4><p>Oven industri umumnya memakai pemanas aktif berdaya besar namun hanya mengandalkan <strong>pendinginan pasif</strong> lewat insulasi dinding. Akibatnya, jika suhu mengalami <em>overshoot</em>, waktu kembali turun sangat lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu pemanasan dan pendinginan dapat berbeda hingga <code>2×–5×</code> lipat (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Naik <code>10 °C</code> memakan <code>20 s</code>. 2. Turun <code>10 °C</code> memakan <code>90 s</code> akibat kehilangan panas kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Oleh sebab itu, spesifikasi oven proses hampir selalu menuntut <code>%OS ≈ 0%</code> (<code>ζ ≥ 1</code>) demi melindungi mutu produk dari hangus. Latihan: mengapa <code>%OS = 10%</code> jauh lebih merugikan pada oven dibanding pada motor servo?</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan fisik aktuator satu arah (<em>unidirectional</em>).</p>
  <h4>Keterkaitan</h4><p>Terkait dengan Bab 5 tentang kompromi metrik.</p>
  <h4>Kesalahan umum</h4><p>Memakai tuning agresif ber-overshoot 15% pada oven yang tidak memiliki pendingin aktif.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Error Suhu pada Kontrol Proporsional Lup Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung <em>steady-state offset</em> pada sistem pemanas tipe 0 tanpa aksi integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>steady-state offset</em> pada sistem pemanas tipe 0 tanpa aksi integral.</p>
  <h4>Poin bahasan</h4><p>Dengan kontrol proporsional murni <code>K_p</code>, loop gain menjadi <code>K_p × K</code>. Error suhu tunak adalah <code>ΔT_ref / (1 + K_p K)</code>, yang tidak pernah benar-benar nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: <code>K = 4,0 °C/%</code>, <code>K_p = 2,0 %/°C</code> → <code>K_p K = 8</code> → error <code>1 / 9 ≈ 11,1%</code> (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Target kenaikan <code>90 °C</code>. 2. Dengan <code>K_p K = 8</code>, suhu berhenti sekitar <code>80 °C</code> (meleset <code>10 °C</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan tetap inilah alasan utama semua pengendali suhu industri memakai <strong>aksi PI atau PID</strong> (Buku 74). Latihan: berapa <code>K_p</code> yang dibutuhkan agar error langkah suhu turun ke <code>2%</code> tanpa integral?</p>
  <h4>Batas Cakupan</h4><p>Menerapkan Bab 10 pada sistem termal nyata.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus kedua.</p>
  <h4>Kesalahan umum</h4><p>Menunggu suhu oven menyentuh tepat setpoint memakai kontroler proporsional murni.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Akurasi Model Orde Satu vs Padé FOPDT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa selisih prediksi overshoot antara model tanpa delay dan model FOPDT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa selisih prediksi overshoot antara model tanpa delay dan model FOPDT.</p>
  <h4>Poin bahasan</h4><p>Menghilangkan dead time <code>θ</code> saat merancang kontroler memberi gambaran terlalu optimistis. Simulasi memakai <strong>Padé orde satu</strong> segera menampakkan efek fase lag dan potensi osilasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaruh tunda waktu makin terasa saat rasio <code>θ / τ lebih dari 0,2</code> (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan kurva langkah dengan <code>θ = 0</code> vs <code>θ = 20 s</code>. 2. Catat pergeseran <code>%OS</code> dan <code>t_s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Validasi silang ini mencegah perancang terkejut saat oven nyata mulai berosilasi di lantai produksi. Latihan: sebutkan gejala visual pada respons lup tertutup jika <code>θ</code> diabaikan saat memilih <code>K_p</code> besar.</p>
  <h4>Batas Cakupan</h4><p>Kewaspadaan terhadap dead time proses.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8 tentang Padé.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan dead time <code>θ = 30 s</code> pada sistem ber-<code>τ = 60 s</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Simulasi Respons Langkah dengan Python/MATLAB</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum langkah praktis memverifikasi perhitungan analitik menggunakan skrip simulasi numerik standar.</p>
  <details>
  <summary><h3>A. Mendefinisikan Fungsi Alih dengan <code>python-control</code> atau <code>scipy</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menuliskan pembilang dan penyebut <code>G(s)</code> secara rapi lalu menampilkan kurva langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan pembilang dan penyebut <code>G(s)</code> secara rapi lalu menampilkan kurva langkah.</p>
  <h4>Poin bahasan</h4><p>Gunakan koefisien polinomial pangkat menurun <code>[b_m, ..., b_0]</code> dan <code>[a_n, ..., a_0]</code> untuk membangun objek <code>tf(num, den)</code>, lalu jalankan fungsi <code>step_response()</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu cek ulang <code>pole</code> dan <code>zero</code> numerik untuk memastikan tidak ada salah ketik koefisien (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>G = ctrl.tf([16], [1, 4, 16])</code>. 2. <code>t, y = ctrl.step_response(G)</code>. 3. Plot dan cek <code>y_akhir = 1,0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi 5 baris kode langsung memvalidasi seluruh hasil ekspansi pecahan parsial manual dalam hitungan milidetik. Latihan: tuliskan vektor <code>num</code> dan <code>den</code> untuk <code>G(s) = (2s + 5) / (s³ + 6s² + 11s + 6)</code>.</p>
  <h4>Batas Cakupan</h4><p>Alat bantu verifikasi komputasional.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seluruh bab analitik sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan koefisien polinomial dalam urutan pangkat menaik padahal pustaka meminta menurun.</p>
  </details>
  <details>
  <summary><h3>B. Ekstraksi Otomatis Metrik <code>t_r</code>, <code>t_p</code>, <code>%OS</code>, dan <code>t_s</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memakai fungsi bawaan <code>step_info()</code> untuk membaca keempat spesifikasi secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai fungsi bawaan <code>step_info()</code> untuk membaca keempat spesifikasi secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Fungsi <code>step_info()</code> (di MATLAB maupun <code>python-control</code>) mengembalikan kamus berisi <code>RiseTime</code>, <code>Peak</code>, <code>PeakTime</code>, <code>Overshoot</code>, dan <code>SettlingTime</code> secara eksak dari data vektor waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan vektor waktu <code>t</code> cukup panjang (<code>≥ 10 × τ</code> atau <code>≥ 3 × t_s</code>) dan cukup rapat agar puncak tidak terpotong (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Panggil <code>info = ctrl.step_info(G, T=np.linspace(0, 10, 2000))</code>. 2. Cetak metrik <code>%OS</code> dan <code>SettlingTime</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Membandingkan angka <code>step_info()</code> terhadap rumus tangan segera memperlihatkan dampak zero atau pole ketiga. Latihan: apa yang terjadi pada nilai <code>Overshoot</code> bila vektor waktu <code>t</code> terlalu singkat?</p>
  <h4>Batas Cakupan</h4><p>Validasi silang numerik cepat.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan langkah waktu <code>dt</code> terlalu kasar sehingga titik puncak <code>t_p</code> terlewat.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan Multi-Kurva (Sweeping <code>ζ</code>, <code>ω_n</code>, atau <code>K</code>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun satu grafik perbandingan multi-kurva untuk menyajikan trade-off desain secara visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu grafik perbandingan multi-kurva untuk menyajikan trade-off desain secara visual.</p>
  <h4>Poin bahasan</h4><p>Melakukan <em>loop</em> atas daftar nilai <code>ζ</code> (misal <code>[0.2, 0.4, 0.7, 1.0, 1.5]</code>) dalam satu kanvas grafik membuat efek parameter terhadap overshoot dan kecepatan langsung tampak jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Visualisasi parametrik mempercepat pemilihan titik operasi optimal sebelum masuk pengujian fisik (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Loop <code>for z in [0.2, 0.5, 0.707, 1.0]</code>. 2. Plot kurva dengan legenda jelas. 3. Tandai pita <code>±2%</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik sapuan parameter sangat efektif saat mempresentasikan keputusan desain kepada tim mekanik maupun manajemen proyek. Latihan: parameter apa yang tepat disapu untuk melihat perubahan <code>e_ss</code> pada tipe 1?</p>
  <h4>Batas Cakupan</h4><p>Komunikasi hasil analisis teknis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 tentang kompromi.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan lima grafik terpisah ber-skala sumbu berbeda sehingga sulit dibandingkan.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Masukan Ramp, Parabola, dan Gangguan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa pelacakan error tunak secara langsung menggunakan fungsi <code>forced_response()</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa pelacakan error tunak secara langsung menggunakan fungsi <code>forced_response()</code>.</p>
  <h4>Poin bahasan</h4><p>Selain <em>step</em>, gunakan <code>forced_response(T, t, r)</code> untuk menyuntikkan sinyal <em>ramp</em> (<code>r = t</code>), <em>parabola</em> (<code>r = 0.5 * t**2</code>), maupun gabungan gangguan beban langkah bertunda.</p>
  <h4>Definisi &amp; notasi</h4><p>Plot kurva error <code>e(t) = r(t) − y(t)</code> untuk memverifikasi rumus <code>1/K_v</code> dan <code>1/K_a</code> secara langsung (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bentuk <code>r = t</code>. 2. Hitung <code>t, y = ctrl.forced_response(T, t, r)</code>. 3. Cek nilai akhir <code>r[-1] - y[-1]</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi numerik sinyal <em>ramp</em> langsung membuktikan apakah sistem Type 1 benar-benar melacak sejajar dengan galat <code>1/K_v</code>. Latihan: bagaimana cara menyuntikkan gangguan langkah pada <code>t = 5 s</code> dalam skrip simulasi?</p>
  <h4>Batas Cakupan</h4><p>Uji menyeluruh respons domain waktu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menguji respons <em>ramp</em> dengan memanggil <code>step_response()</code> pada fungsi alih yang belum dikalikan <code>1/s</code>.</p>
  </details>
  <details>
  <summary><h3>E. Menyertakan Saturasi Aktuator pada Simulasi Realistis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengecek perbedaan kurva linier ideal terhadap respons fisik ketika output kontroler dibatasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek perbedaan kurva linier ideal terhadap respons fisik ketika output kontroler dibatasi.</p>
  <h4>Poin bahasan</h4><p>Model linier mengizinkan tegangan kontrol melonjak tak terbatas. Tambahkan blok <strong>saturasi (<code>np.clip(u, u_min, u_max)</code>)</strong> di simulasi waktu diskret untuk melihat gejala pelambatan nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan <code>t_r</code> dan <code>t_s</code> linier vs tersaturasi; bila beda besar, kecilkan <code>ω_n</code> atau perbesar aktuator (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>u(t)</code> pada langkah penuh. 2. Cek apakah <code>max(|u|) lebih dari u_max</code>. 3. Bila ya, simulasi ulang dengan klip batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah sederhana ini menghindari kekecewaan klasik ketika mesin nyata bergerak jauh lebih lambat dari hasil grafik MATLAB linier. Latihan: sebutkan dampak saturasi terhadap nilai <em>overshoot</em> pada sistem ber-integrator.</p>
  <h4>Batas Cakupan</h4><p>Validasi batas dunia nyata.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan simulasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan grafik simulasi linier tanpa memeriksa apakah tegangan aktuator tetap dalam batas fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum Analisis Domain Waktu dan Cara Mengatasinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan paling sering ditemui dalam menghitung metrik transien, error, serta aproksimasi.</p>
  <details>
  <summary><h3>A. Salah Satuan Sudut (Derajat vs Radian) pada Rumus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari error numerik fatal ketika menghitung <code>t_r</code> dan <code>y(t)</code> dari sudut <code>ϕ = arccos(ζ)</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari error numerik fatal ketika menghitung <code>t_r</code> dan <code>y(t)</code> dari sudut <code>ϕ = arccos(ζ)</code>.</p>
  <h4>Poin bahasan</h4><p>Dalam rumus <code>t_r = (π − ϕ) / ω_d</code> dan <code>sin(ω_d t + ϕ)</code>, nilai <code>ϕ</code> wajib dalam radian. Memasukkan nilai derajat (misal <code>60°</code>) membuat hasil waktu naik bernilai negatif atau meleset jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi tegas: <code>rad = deg × (π / 180)</code>; contoh <code>60° = π/3 ≈ 1,047 rad</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. <code>ζ = 0,5</code> → <code>ϕ = arccos(0,5) = 1,047 rad</code>. 2. <code>π − ϕ = 2,094 rad</code> (bukan <code>3,14 − 60</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Selalu cantumkan satuan di samping setiap hasil antara (<code>rad</code>, <code>rad/s</code>, <code>detik</code>) saat menurunkan rumus tangan. Latihan: perbaiki kesalahan seseorang yang menghitung <code>t_r = (3,14 − 45) / 5</code>.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan error kalkulasi dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai <code>π</code> (radian) dengan sudut <code>arccos(ζ)</code> dari kalkulator mode DEG.</p>
  </details>
  <details>
  <summary><h3>B. Salah Menerapkan Rumus Orde Dua pada Orde Tinggi atau Zero</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari batas keberlakuan rumus <code>%OS</code>, <code>t_p</code>, dan <code>t_s</code> saat terdapat dinamika tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari batas keberlakuan rumus <code>%OS</code>, <code>t_p</code>, dan <code>t_s</code> saat terdapat dinamika tambahan.</p>
  <h4>Poin bahasan</h4><p>Rumus baku <code>%OS = 100·exp(−ζπ/√(1−ζ²))</code> hanya <strong>eksak</strong> untuk orde dua murni tanpa zero. Bila terdapat LHP zero dekat atau pole ketiga lambat, gunakan simulasi numerik penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek selalu dua syarat: rasio zero <code>≥ 5×</code> dan pole tambahan <code>≥ 5×</code> dari <code>σ</code> dominan (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung semua pole dan zero <code>T(s)</code>. 2. Bila ada zero di <code>−1,5</code> dan <code>σ = 2</code>, jangan percaya rumus <code>%OS</code> polos.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengenali kapan sebuah rumus sederhana berhenti berlaku adalah ciri utama insinyur kendali yang matang. Latihan: apa yang terjadi pada perkiraan <code>%OS</code> jika LHP zero berada tepat di <code>−σ</code>?</p>
  <h4>Batas Cakupan</h4><p>Disiplin batas validitas model.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 6, 7, dan 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung <code>%OS</code> memakai <code>ζ</code> saja dari fungsi alih ber-zero pembilang tanpa simulasi.</p>
  </details>
  <details>
  <summary><h3>C. Mencampur Fungsi Alih Lup Terbuka <code>G(s)</code> dan Lup Tertutup <code>T(s)</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan rumus yang tepat selalu dipasang ke fungsi alih yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan rumus yang tepat selalu dipasang ke fungsi alih yang sesuai.</p>
  <h4>Poin bahasan</h4><p><strong>Tipe sistem</strong> dan konstanta <code>K_p, K_v, K_a</code> dibaca dari <strong>lup terbuka</strong> <code>G(s)</code>. Sebaliknya, <strong>pole transien</strong>, <code>ζ</code>, <code>ω_n</code>, dan <code>%OS</code> dibaca dari <strong>lup tertutup</strong> <code>T(s)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan umpan balik satuan: <code>T(s) = G(s) / (1 + G(s))</code> (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Diberi <code>G(s) = 10/[s(s+2)]</code> → tipe 1, <code>K_v = 5</code>. 2. Bentuk <code>T(s) = 10/(s²+2s+10)</code> → <code>ω_n = √10</code>, <code>ζ = 1/√10</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Tertukar antara <code>G(s)</code> dan <code>T(s)</code> merupakan sumber kesalahan nomor satu pada ujian maupun analisis awal proyek. Latihan: jika diberi <code>T(s) = 9/(s²+3s+9)</code>, cari <code>G(s)</code> umpan balik satuannya terlebih dahulu sebelum menentukan <code>K_v</code>.</p>
  <h4>Batas Cakupan</h4><p>Kejelasan pemakaian fungsi alih.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 3, 4, 9, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai <code>ω_n</code> langsung dari penyebut lup terbuka <code>G(s)</code> untuk memprediksi respons langkah tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan Syarat Kestabilan Sebelum Teorema Nilai Akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari perhitungan <code>e_ss</code> keliru yang berujung pada keputusan desain tak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari perhitungan <code>e_ss</code> keliru yang berujung pada keputusan desain tak stabil.</p>
  <h4>Poin bahasan</h4><p>Teorema nilai akhir (<em>FVT</em>) hanya sah bila seluruh pole <code>s·E(s)</code> berada di paruh kiri bidang-s. Selalu lakukan pengecekan cepat tanda koefisien atau kriteria Routh–Hurwitz (Buku 72) terlebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ada pole di <code>σ ≥ 0</code> (selain pole tunggal <code>s = 0</code> di <code>E(s)</code>), maka <code>e_ss</code> tidak terdefinisi/tak hingga (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Polinomial karakteristik <code>s² − 2s + 5 = 0</code> (koefisien negatif!). 2. Tak stabil → langsung nyatakan <code>e_ss = ∞</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan tanda koefisien penyebut <code>T(s)</code> dalam 2 detik menyelamatkan banyak analisis dari kesalahan fatal. Latihan: mengapa <code>1 / (s² + 4)</code> tidak boleh diuji memakai teorema nilai akhir?</p>
  <h4>Batas Cakupan</h4><p>Keterkaitan wajib ke kestabilan formal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Buku 72.</p>
  <h4>Kesalahan umum</h4><p>Mensubstitusi <code>s = 0</code> ke ekspresi <code>s·E(s)</code> milik sistem yang memiliki pole di <code>s = +3</code>.</p>
  </details>
  <details>
  <summary><h3>E. Salah Menafsirkan Definisi Pita <code>t_s</code> dan Rentang <code>t_r</code></h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyamakan konvensi pengukuran sebelum membandingkan angka performa antar laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyamakan konvensi pengukuran sebelum membandingkan angka performa antar laporan.</p>
  <h4>Poin bahasan</h4><p>Pastikan selalu tidak tercampur antara <code>t_s(2%)</code> (<code>4/σ</code>)<strong> vs <code>t_s(5%)</code> (<code>3/σ</code>)</strong>, serta <code>t_r (0–100%)</code> vs <code>t_r (10–90%)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan pita <code>2%</code> ke <code>5%</code> menggeser angka waktu settling sekitar <code>33%</code> (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada <code>σ = 2 rad/s</code>: <code>t_s(5%) = 1,5 s</code> vs <code>t_s(2%) = 2,0 s</code>. 2. Tulis eksplisit pita toleransi pada setiap laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesepakatan definisi yang tertulis tegas di awal proyek mencegah konflik penilaian performa saat serah terima mesin. Latihan: ubah spesifikasi <code>t_s(5%) = 3,0 s</code> menjadi estimasi <code>t_s(2%)</code> yang setara.</p>
  <h4>Batas Cakupan</h4><p>Standarisasi pelaporan teknis.</p>
  <h4>Keterkaitan</h4><p>Menutup katalog kesalahan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan <code>t_s(5%)</code> saat kontrak pengujian mensyaratkan <code>t_s(2%)</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Rangkuman Sintesis dan Jembatan Menuju Kestabilan (Buku 72)</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur analisis domain waktu utuh dan menyiapkan transisi ke kriteria Routh–Hurwitz dan Root Locus.</p>
  <details>
  <summary><h3>A. Peta Utuh Analisis Respons Domain Waktu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyatukan seluruh konsep orde satu, orde dua, pole/zero, dan error tunak ke satu diagram alur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan seluruh konsep orde satu, orde dua, pole/zero, dan error tunak ke satu diagram alur.</p>
  <h4>Poin bahasan</h4><p>Langkah terpadu: (1) Susun model <code>G(s)</code> &amp; <code>T(s)</code>; (2) Periksa stabilitas dasar; (3) Evaluasi parameter dominan (<code>τ</code> atau <code>ζ, ω_n</code>); (4) Hitung metrik transien (<code>t_r, t_p, %OS, t_s</code>); (5) Evaluasi <code>K_p/K_v/K_a</code> dan <code>e_ss</code>; (6) Validasi simulasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur enam tahap ini membentuk kerangka standar setiap evaluasi performa domain waktu (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ikuti keenam langkah secara berurutan pada satu contoh sistem baru. 2. Bandingkan hasil tangan dengan <code>step_info()</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutan baku ini memastikan tidak ada satu pun syarat penting (seperti kestabilan atau zero dekat) yang terlewat. Latihan: urutkan mana yang wajib dicek lebih dulu: <code>%OS</code> atau kestabilan pole?</p>
  <h4>Batas Cakupan</h4><p>Sintesis seluruh 18 bab Buku 71.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung menghitung metrik transien tanpa memeriksa apakah sistem stabil.</p>
  </details>
  <details>
  <summary><h3>B. Tabel Referensi Cepat Rumus Utama Buku 71</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan lembar contekan (<em>cheat sheet</em>) rumus orde satu, orde dua, dan error tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan lembar contekan (<em>cheat sheet</em>) rumus orde satu, orde dua, dan error tunak.</p>
  <h4>Poin bahasan</h4><p>Orde 1: <code>t_r ≈ 2,2τ</code>, <code>t_s(2%) ≈ 4τ</code>, <code>t_s(5%) ≈ 3τ</code>. Orde 2: <code>ω_d = ω_n√(1−ζ²)</code>, <code>t_p = π/ω_d</code>, <code>%OS = 100·e^(−ζπ/√(1−ζ²))</code>, <code>t_s(2%) ≈ 4/(ζω_n)</code>. Error: <code>K_p, K_v, K_a</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Hanya digunakan setelah syarat linier, stabil, dan tanpa zero/pole dekat dipastikan terpenuhi (Ogata, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan tabel untuk estimasi awal cepat di meja desain. 2. Konfirmasi akhir memakai simulasi numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Memiliki acuan ringkas membuat proses tinjauan desain berjalan cepat dan konsisten lintas tim. Latihan: tentukan metrik mana saja yang berubah bila <code>ω_n</code> digandakan sementara <code>ζ</code> tetap.</p>
  <h4>Batas Cakupan</h4><p>Referensi ringkas pra-komputasi.</p>
  <h4>Keterkaitan</h4><p>Menunjang pembelajaran Buku 72.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus tanpa mengingat syarat batas berlakunya masing-masing persamaan.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Kapan Analisis Domain Waktu Saja Tidak Cukup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami batas Buku 71 sebelum memasuki analisis kestabilan formal dan domain frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas Buku 71 sebelum memasuki analisis kestabilan formal dan domain frekuensi.</p>
  <h4>Poin bahasan</h4><p>Analisis waktu ideal bekerja kuat pada sistem ber-orde rendah yang sudah diketahui stabil. Namun untuk menentukan rentang gain stabil pada sistem orde 4–5 atau menilai <em>margin kestabilan</em> terhadap tunda waktu, kita membutuhkan <strong>Routh–Hurwitz / Root Locus (Buku 72)</strong> dan <strong>Bode / Nyquist (Buku 73)</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap domain analisis (waktu, s-plane, frekuensi) memberi sudut pandang saling melengkapi (Franklin et al., 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Buku 71 untuk menetapkan target <code>%OS</code>, <code>t_s</code>, <code>e_ss</code>. 2. Gunakan Buku 72 untuk memastikan pole tetap aman di LHP.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendekatan multi-domain inilah yang membedakan perancang sistem kendali andal dari pendekatan coba-coba. Latihan: sebutkan satu pertanyaan desain yang lebih mudah dijawab oleh domain s-plane (Buku 72) daripada uji langkah biasa.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan batas cakupan antar buku seri.</p>
  <h4>Keterkaitan</h4><p>Transisi langsung ke Buku 72.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari rentang gain stabil <code>K</code> orde 5 hanya dengan menebak-nebak simulasi langkah.</p>
  </details>
  <details>
  <summary><h3>D. Persiapan Prasyarat untuk Buku 72 (Routh–Hurwitz &amp; Root Locus)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan penguasaan materi kunci yang langsung dipakai pada bab pertama Buku 72.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan penguasaan materi kunci yang langsung dipakai pada bab pertama Buku 72.</p>
  <h4>Poin bahasan</h4><p>Pastikan pembaca sudah lancar memfaktorkan polinomial karakteristik <code>1 + G(s)H(s) = 0</code>, memetakan koordinat <code>σ ± jω_d</code>, serta menerjemahkan batas <code>%OS</code> dan <code>t_s</code> menjadi daerah bidang-s.</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah spesifikasi (<code>θ</code>, <code>σ</code>, <code>ω_d</code>) dari Buku 71 langsung menjadi area target kurva <em>Root Locus</em> pada Buku 72 (Dorf &amp; Bishop, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah <code>%OS ≤ 10%</code> dan <code>t_s(2%) ≤ 2 s</code> menjadi batas daerah di bidang-s. 2. Gunakan daerah itu pada latihan Buku 72.</p>
  <h4>Contoh &amp; latihan</h4><p>Keterkaitan erat ini membuat transisi antar buku terasa mulus tanpa mengulang materi dasar dari nol. Latihan: gambarkan daerah pole untuk <code>ζ ≥ 0,6</code> dan <code>σ ≥ 2</code>.</p>
  <h4>Batas Cakupan</h4><p>Jembatan pedagogis seri Kendali.</p>
  <h4>Keterkaitan</h4><p>Tautan resmi ke Buku 72.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari aturan Root Locus tanpa memahami arti fisis posisi pole di bidang-s.</p>
  </details>
  <details>
  <summary><h3>E. Proyek Mini Terpadu: Evaluasi Lengkap Satu Plant Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengajak pembaca menutup buku dengan satu studi kasus lengkap dari identifikasi hingga laporan metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajak pembaca menutup buku dengan satu studi kasus lengkap dari identifikasi hingga laporan metrik.</p>
  <h4>Poin bahasan</h4><p>Pilih satu model nyata (motor DC, pemanas, atau pegas-peredam), tentukan fungsi alih lup terbuka &amp; tertutup, hitung seluruh metrik transien dan <code>e_ss</code> secara manual, lalu validasi memakai skrip simulasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi ganda (analitik + numerik) membangun intuisi desain yang tahan banting di lingkungan industri (Nise, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung manual <code>t_r, t_p, %OS, t_s, e_ss</code>. 2. Jalankan <code>step_info()</code>. 3. Dokumentasikan selisih dan batas model.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek mini 1 halaman ini menyatukan seluruh teori Buku 71 menjadi keterampilan analisis siap pakai. Latihan: susun satu laporan singkat 3 paragraf berisi perbandingan hasil analitik vs simulasi plant pilihan Anda.</p>
  <h4>Batas Cakupan</h4><p>Penutup terapan Buku 71.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian 18 bab secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan buku secara pasif tanpa pernah memvalidasi hitungan tangan dengan simulasi.</p>
  </details>
</details>
