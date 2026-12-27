<h1>Ketika Cor Gagal: Cacat dan Inspeksinya</h1>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN — Cabang 06. Teknik Produksi dan Manufaktur — Rumpun Pengecoran, Tempa, dan Pembentukan Logam — Buku 34.</p>
<p><strong>Batas Cakupan:</strong> Cacat pengecoran: penyusutan (shrinkage cavity/porosity), gas porosity/blowhole, cold shut, misrun, inklusi terak, retak panas; penyebab dan pencegahan; inspeksi visual dan indikasi cacat permukaan; standar penerimaan cacat cor sekilas (ASTM E446). Prinsip dan aplikasi detail metode NDT ada di Buku 49 (Material dan Metalurgi); konfirmasi laboratorium merujuk ke rumpun Pengujian Material dan Analisis Kegagalan. TIDAK membahas teknik NDT detail dan cara baca instrumen (milik Buku 49), tidak membahas mode kegagalan mesin umum (milik Rekayasa Terapan dan Keandalan), dan tidak membahas mekanisme korosi cor (milik rumpun Korosi dan Proteksi Permukaan).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Campbell, J. (2015). <em>Complete Casting Handbook: Metal Casting Processes, Metallurgy, Techniques and Design</em> (2nd ed.). Butterworth-Heinemann / Elsevier, ISBN <code>978-0-444-63509-9</code> (<em>shrinkage porosity</em>, <em>gas porosity</em>, <em>hot tearing</em>, oksida <em>bifilm</em>, dan diagnosis akar cacat).</li>
  <li><strong>[S2]</strong> Heine, R. W., Loper, C. R., &amp; Rosenthal, P. C. (1967, 2nd ed., repr. TMH 2013). <em>Principles of Metal Casting</em> (2nd ed.). McGraw-Hill, ISBN <code>978-0-07-099348-8</code> (klasifikasi cacat pengecoran pasir/cetakan logam, penyebab operasional, dan tindakan perbaikan).</li>
  <li><strong>[S3]</strong> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson Education Limited, ISBN <code>978-1-292-42224-4</code> (ringkasan cacat pengecoran, inspeksi visual, dan pencegahan desain).</li>
  <li><strong>[S4]</strong> ASTM E446 — <em>Standard Reference Radiographs for Steel Castings up to 2 in. (50.8 mm) in Thickness</em> (pengelompokan diskontinuitas cor baja dan tingkat keparahan 1–5 untuk gas, inklusi, susut, retak, dan robek panas).</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Cacat Pengecoran dan Bahasa Diagnosis</h2></summary>
<p><strong>Catatan:</strong> Menyamakan definisi antara diskontinuitas dan cacat, serta memetakan peran Buku 34 terhadap Buku 32, 33, dan 49.</p>
  <details>
  <summary><h3>A. Diskontinuitas vs Cacat (Discontinuity vs Defect)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketidaksesuaian mikro/makro yang masih lolos standar dari cacat penolakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan suatu indikasi berubah status menjadi reject berdasarkan spesifikasi pelanggan.</p>
  <h4>Poin bahasan</h4>
  <p>Diskontinuitas = gangguan kontinuitas fisik; cacat = diskontinuitas yang melampaui batas penerimaan fungsi atau standar (mis. ASTM E446 Level 3) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Acceptance limit: batas maksimum ukuran, jumlah, atau sebaran diskontinuitas yang masih diizinkan [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur ukuran dan sebaran indikasi. 2) Cek zona (kritis vs non-kritis). 3) Bandingkan dengan batas penerimaan tertulis [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pori tunggal diameter 1,0 mm di rusuk non-kritis masih diterima pada batas $\le 2{,}0$ mm, namun ditolak di muka segel hidrolik (batas 0 mm) [S4]. Latihan: sebutkan perbedaan singkat antara diskontinuitas dan cacat (jawaban: diskontinuitas adalah ketidaksempurnaan fisik; cacat adalah diskontinuitas yang melanggar kriteria penerimaan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan teori mekanika retak (fracture mechanics).</p>
  <h4>Keterkaitan</h4>
  <p>Pintu masuk seluruh Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak seluruh benda cor yang memiliki satu pori mikro tanpa membaca spesifikasi penerimaan.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Tujuh Keluarga Cacat Pengecoran</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan cacat berdasarkan akar fisika agar diagnosis tidak acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali tujuh kelompok: rongga susut, rongga gas, gagal isi/sambung, inklusi, retak/distorsi, cacat cetakan/dimensi, dan cacat permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Taksonomi cepat berdasarkan waktu terjadinya cacat: saat cair/mengisi, saat membeku, atau saat pendinginan padat [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Defect taxonomy: pengelompokan sistematis untuk mempersempit akar masalah ke satu tahap proses [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan fase lahirnya cacat (pengisian vs solidifikasi vs pendinginan). 2) Arahkan pemeriksaan ke variabel tahap tersebut [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misrun lahir saat pengisian (cek suhu/waktu tuang); retak panas lahir saat akhir pembekuan (cek collapsibility/desain sudut) [S1]. Latihan: termasuk keluarga mana blowhole berbentuk bulat mengilap (jawaban: rongga gas).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada cacat pengecoran (bukan cacat las atau tempa).</p>
  <h4>Keterkaitan</h4>
  <p>Kerangka utama urutan Bab 2–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan semua lubang hitam ke kategori 'porositas' tanpa membedakan gas vs susut.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Cacat pada Kinerja, Keamanan, dan Biaya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya nyata reject internal maupun pengembalian dari pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung Cost of Poor Quality (COPQ) sederhana pada satu lini produksi cor.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh rongga terhadap kebocoran, kekuatan lelah, dan ketahanan korosi; perbandingan biaya deteksi dini saat shakeout vs setelah selesai dibubut CNC [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan 1–10–100: biaya cacat membesar berlipat bila baru ditemukan di pemesinan atau di pelanggan [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung biaya benda cor reject. 2) Tambah biaya CNC yang terbuang bila terdeteksi terlambat. 3) Prioritaskan inspeksi di hulu [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: reject 10 rumah pompa saat shakeout merugikan Rp 2 jt; jika baru ketahuan setelah bubut CNC (tambah Rp 150.000/unit), kerugian naik menjadi Rp 3,5 jt [S3]. Latihan: berapa kerugian tambahan bila 20 unit lolos ke pelanggan dengan ongkos klaim Rp 500.000/unit (jawaban: Rp 10 jt).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan analisis akuntansi biaya kualitas ISO lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan ekonomi bagi Bab 11–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong biaya inspeksi visual awal sehingga ratusan unit rusak telanjur dibubut.</p>
  </details>
  <details>
  <summary><h3>D. Pembagian Peran: Buku 34 vs Buku 32, Buku 33, dan Buku 49</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan agar tidak mengulang teori dasar proses maupun prosedur NDT rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengarahkan setiap kebutuhan teknis ke buku yang tepat dalam seri Stepping-Stone.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 32/33 = pencegahan lewat desain cetakan &amp; pemilihan proses; Buku 34 = identifikasi cacat, akar masalah, dan inspeksi visual/standar sekilas; Buku 49 = prosedur laboratorium VT, PT, MT, UT, RT [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inspection interface: titik serah terima dari indikasi visual (Buku 34) ke konfirmasi NDT (Buku 49) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kenali gejala visual di Buku 34. 2) Rujuk Buku 49 bila perlu uji penetrant/radiografi resmi. 3) Kembalikan koreksi desain ke Buku 32/33 [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pola retak jaring di siku flens difoto &amp; dicatat di Buku 34, lalu dikonfirmasi panjang retaknya memakai PT di Buku 49 [S2]. Latihan: buku mana yang membahas cara mengatur kV mesin sinar-X radiografi (jawaban: Buku 49).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas mekanisme korosi coran (milik rumpun Korosi dan Proteksi Permukaan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kerapian antarmuka seri Buku 32–34–49.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menetapkan hasil lolos radiografi hanya dari pengamatan mata telanjang.</p>
  </details>
  <details>
  <summary><h3>E. Peralatan Dasar Inspeksi Visual dan Pencatatan Bukti</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan alat sederhana agar temuan cacat dapat diukur dan dilacak ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan senter LED, kaca pembesar, kaliper, mistar, dan penggaris skala foto.</p>
  <h4>Poin bahasan</h4>
  <p>Pencahayaan miring (raking light) untuk menonjolkan retak tipis; foto selalu disertai skala milimeter; tag identifikasi heat/cetakan [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Raking light: penyinaran menyamping bersudut rendah ($15^\circ$–$30^\circ$) agar bayangan cacat permukaan terlihat jelas [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bersihkan permukaan dari debu pasir. 2) Sorot dengan cahaya miring. 3) Foto makro dengan penggaris skala dan tulis kode lot [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pencahayaan lurus $90^\circ$ sering menyembunyikan lipatan cold shut dangkal sedalam 0,3 mm, sedangkan raking light $20^\circ$ langsung membentuk garis bayangan tegas [S2]. Latihan: sebutkan satu hal wajib di dekat cacat saat memotret bukti (jawaban: penggaris/skala ukuran dan nomor komponen/heat).</p>
  <h4>Batas Cakupan</h4>
  <p>Spesifikasi lux meter laboratorium VT resmi dibahas di Buku 49.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada seluruh bab inspeksi Bab 11–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotret cacat dengan lampu kilat langsung dari jarak jauh tanpa skala ukuran.</p>
  </details>
  <details>
  <summary><h3>F. Cara Memotong Sampel (Sectioning) untuk Konfirmasi Internal</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan penampang silang pada benda cor gagal guna membedakan gas vs susut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih lokasi potong tepat melalui zona cacat dan menghaluskannya untuk inspeksi makro.</p>
  <h4>Poin bahasan</h4>
  <p>Pemotongan gergaji pita atau abrasive cut-off berpendingin air; pengamplasan bertahap hingga grit 240–400; hindari pelelehan tepi pori [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Macro-sectioning: pemotongan sampel benda cor untuk mengamati bentuk rongga internal dengan mata telanjang/lup $10\times$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai garis potong melewati pusat indikasi. 2) Potong perlahan dengan pendingin. 3) Amplas rata dan tiup kering sebelum diamati [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pori yang tampak bulat dari luar setelah dibelah ternyata memiliki cabang dendritik tajam di dalamnya → terkonfirmasi sebagai porositas susut, bukan gas [S1]. Latihan: mengapa pemotongan tidak boleh memakai obor las/potong termal (jawaban: panas obor melelehkan permukaan dan menghapus bentuk asli rongga).</p>
  <h4>Batas Cakupan</h4>
  <p>Metalografi mikroskopik ASTM E112/E45 dibahas di rumpun Pengujian Material.</p>
  <h4>Keterkaitan</h4>
  <p>Alat verifikasi praktis bagi Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggerinda terlalu kasar pada potongan sehingga rongga halus tertutup olesan logam.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Cacat Penyusutan (Shrinkage Cavity dan Porosity)</h2></summary>
<p><strong>Catatan:</strong> Membahas rongga akibat kontraksi cair–padat saat riser gagal mencatu logam susut.</p>
  <details>
  <summary><h3>A. Mekanisme Terjadinya Susut Cair dan Susut Solidifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa logam yang mengeras pasti membutuhkan cadangan cairan tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung volume penyusutan cair–padat kasar pada besi cor, aluminium, dan baja.</p>
  <h4>Poin bahasan</h4>
  <p>Susut volumetrik solidifikasi: baja $\approx 4$–$7\%$, aluminium $\approx 5$–$7\%$, besi cor kelabu sangat kecil (bahkan sedikit mengembang karena grafit) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Volumetric shrinkage ($\beta$): persen penurunan volume saat berubah dari cair ke padat [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus estimasi volume susut: $V_s = \beta \cdot V_{\text{cor}}$ (sebagai kebutuhan minimum pencatuan riser) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok baja $V = 2.000\ \text{cm}^3$ dengan $\beta = 6\%$ mengalami defisit volume $V_s = 120\ \text{cm}^3$ jika tidak dicatu [S1]. Latihan: hitung $V_s$ untuk coran aluminium $1.500\ \text{cm}^3$ dengan $\beta = 6{,}5\%$ (jawaban: $97{,}5\ \text{cm}^3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perhitungan termodinamika kurva entalpi pembekuan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke perhitungan riser Buku 32 Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua logam menyusut dengan persentase volume yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Mengenali Shrinkage Cavity (Makro) vs Micro-Porosity (Interdendritik)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lubang besar berlubang corong dari pori tersebar seperti spons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi ciri morfologi kedua jenis susut pada permukaan potong.</p>
  <h4>Poin bahasan</h4>
  <p>Makro-cavity/pipe berbentuk corong kasar di puncak hot spot (khas paduan rentang beku sempit); micro-porosity berupa pori berliku tajam di antara dendrit (paduan rentang beku lebar) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dendritic/spongy shrinkage: rongga bersudut runcing tidak beraturan di batas kristal terakhir membeku [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Amati dengan lup $10\times$. 2) Dinding kasar kusam/kristalin menandakan susut. 3) Cek lokasi: selalu di zona paling tebal/panas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bos flens tebal 35 mm yang disambung dinding 10 mm menunjukkan rongga spons $8 \times 12$ mm tepat di tengah bos → porositas susut akibat hot spot terisolasi [S1]. Latihan: ciri visual mana yang langsung membedakan rongga susut dari pori gas (jawaban: dinding kasar/dendritik bersudut runcing, bukan bulat halus mengilap).</p>
  <h4>Batas Cakupan</h4>
  <p>Konfirmasi radiografi/CT dirujuk ke Buku 49.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan Bab 3.A (gas porosity).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai warna hitam kusam di tengah potongan sebagai inklusi pasir tanpa mengecek bentuk dendrit.</p>
  </details>
  <details>
  <summary><h3>C. Centerline Shrinkage pada Pelat dan Dinding Memanjang</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa rongga tipis bisa memanjang tepat di sumbu tengah pelat rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah jarak jangkauan riser (feeding distance) telah terlampaui.</p>
  <h4>Poin bahasan</h4>
  <p>Terjadi saat dua dinding beku kiri dan kanan bertemu di tengah pelat sebelum cairan sempat sampai dari riser terjauh [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Centerline shrinkage: rongga memanjang tipis di bidang tengah dinding paralel [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek perbandingan jarak riser terhadap $4{,}5\,T$. 2) Gunakan chill di titik tengah atau tambah riser kedua [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat baja tebal $T = 20$ mm memiliki satu riser di ujung sepanjang 250 mm; karena $FD \approx 4{,}5 \times 20 = 90$ mm, muncul susut memanjang di zona 100–160 mm [S2]. Latihan: berapa $FD$ maksimum pelat tebal 25 mm (jawaban: $112{,}5$ mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Perlakuan panas HIP penutup pori mikro tidak dibahas detail.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke Buku 32 Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbesar diameter satu riser saja tanpa menambah jumlah riser di bentang panjang.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Susut: Riser, Chill, dan Desain Tebal Seragam</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan langkah perbaikan dari yang paling murah hingga modifikasi pola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih tindakan korektif tepat untuk kasus susut di bos tebal maupun persimpangan.</p>
  <h4>Poin bahasan</h4>
  <p>Tambah modulus riser ($M_r \ge 1{,}2 M_c$); perbesar leher riser; pasang chill logam di hot spot; tambahkan fillet atau lubang inti pelonggar; kurangi superheat berlebih [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Thermal gradient: perbedaan suhu yang mengarahkan pembekuan menuju riser [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Konfirmasi lokasi hot spot. 2) Cek apakah leher riser beku lebih dulu. 3) Pilih antara chill (murah) vs riser tambahan (turunkan yield) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti bos tebal 40 mm menjadi 28 mm atau memasang chill besi di sisi bawah menghilangkan rongga susut tanpa menurunkan yield [S2]. Latihan: jika riser saat ini $M_r = 12$ mm dan $M_c = 12$ mm, berapa $M_r$ minimum baru (jawaban: $14{,}4$ mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail ukuran riser berada di Buku 32 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus umpan balik ke Buku 32.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan suhu tuang saat terjadi susut padahal panas berlebih justru memperparah defisit cair.</p>
  </details>
  <details>
  <summary><h3>E. Sink Mark dan Depresi Permukaan (External Shrinkage)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali cekungan dangkal di kulit luar tepat di atas bagian tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sink mark eksternal dari cacat pasir rontok atau cetakan melendut.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika kulit luar tipis belum cukup kaku saat logam dalam menyusut, tekanan atmosfer mendorong kulit masuk membentuk cekungan halus [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Surface sink: cekungan mulus tanpa sudut patah di dinding atas bagian tebal [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek ketebalan lokal tepat di balik cekungan. 2) Raba apakah permukaan mulus mengikuti kulit logam. 3) Tambah riser/chill pada titik tersebut [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cekungan sedalam 1,5 mm tepat di atas persimpangan T pada bodi katup aluminium hilang setelah dipasang chill pelat 10 mm di bawah simpangan [S2]. Latihan: sebutkan perbedaan tekstur permukaan sink mark vs bekas pasir jatuh (jawaban: sink mark halus dan mulus, sedangkan bekas pasir jatuh berlubang kasar/bertekstur pasir).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan cacat penyok mekanis saat transportasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kelompok cacat susut.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerok cetakan lebih dalam untuk 'mengompensasi' sink mark alih-alih memberi pencatuan panas.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Cacat Gas: Porositas Gas, Pinhole, dan Blowhole</h2></summary>
<p><strong>Catatan:</strong> Membahas rongga bulat akibat gas yang terjebak secara mekanis maupun lepas dari larutan saat pembekuan.</p>
  <details>
  <summary><h3>A. Membedakan Blowhole, Gas Porosity, dan Pinhole</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tiga skala rongga gas berdasarkan ukuran dan lokasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan rongga bulat berdasarkan sumber gas (mekanis cetakan vs terlarut di logam).</p>
  <h4>Poin bahasan</h4>
  <p>Blowhole: rongga besar halus terisolasi (sering di permukaan atas/dekat inti); pinhole: bintik bulat kecil $&lt; 2$ mm tersebar merata (khas hidrogen di aluminium atau nitrogen di baja); subsurface porosity tepat di bawah kulit [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Smooth-walled cavity: rongga berdinding bulat mulus dan terkadang mengilap akibat tekanan gas [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur diameter rata-rata pori. 2) Cek sebaran (terlokalisasi dekat inti vs merata seluruh penampang). 3) Tentukan sumber gas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sekelompok pori bulat diameter 4–8 mm tepat di atas core print menandakan gas inti buntu; ribuan bintik $\le 1$ mm merata di seluruh potongan menandakan hidrogen terlarut [S2]. Latihan: sumber gas mana yang paling mungkin bila pori hanya muncul di sisi atas dekat inti (jawaban: ventilasi inti tersumbat atau inti lembap).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kimia kandungan gas dalam ppm dibahas di laboratorium metalurgi.</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tambahan riser untuk mengobati blowhole akibat inti lembap.</p>
  </details>
  <details>
  <summary><h3>B. Sumber Gas dari Cetakan dan Inti (Kadar Air &amp; Permeabilitas)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana uap air dan pembakaran binder masuk ke dalam logam cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hubungan cepat antara kadar air pasir, permeabilitas, dan risiko blowhole.</p>
  <h4>Poin bahasan</h4>
  <p>Uap air dari green sand terlalu basah; gas organik dari binder resin no-bake/inti belum kering; kurangnya lubang vent; pemadatan terlalu keras [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Core blow: semburan gas dari inti ke dalam rongga logam cair saat suhu naik drastis [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa kadar air pasir &amp; pengeringan inti/wash. 2) Pastikan vent inti tembus keluar flask. 3) Cek angka permeabilitas AFS [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kadar air naik dari 3,0% ke 4,5% menaikkan volume uap hingga 50% lebih banyak saat permeabilitas justru turun → memicu blowhole di cope [S2]. Latihan: sebutkan dua langkah pencegahan tercepat untuk core blow (jawaban: pastikan inti kering penuh dan buka/tambahkan saluran ventilasi inti hingga keluar cetakan).</p>
  <h4>Batas Cakupan</h4>
  <p>Resep pasir detail dirujuk ke Buku 32 Bab 2–3.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung Buku 34 ↔ Buku 32.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyumbat ujung core print dengan pasir baru saat merapikan cope.</p>
  </details>
  <details>
  <summary><h3>C. Gas Terlarut dalam Logam Cair (Hidrogen di Aluminium)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa kelarutan hidrogen anjlok tajam saat aluminium berubah dari cair ke padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pencegahan pinhole lewat degassing gas inert dan kontrol kelembapan.</p>
  <h4>Poin bahasan</h4>
  <p>Aluminium cair menyerap H dari kelembapan udara dan bahan bakar tungku; saat membeku, kelarutan jatuh drastis sehingga gelembung keluar sebagai pinhole [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Degassing: penggelembungan gas argon/nitrogen kering melalui logam cair untuk menyapu hidrogen keluar [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Panaskan kering seluruh scrap dan peralatan. 2) Hindari suhu tungku terlalu tinggi. 3) Lakukan rotary degassing terukur sebelum menuang [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suhu tuang aluminium diturunkan dari $760\ ^\circ\text{C}$ ke $705\ ^\circ\text{C}$ memangkas serapan hidrogen dan menurunkan pinhole hingga $&gt; 60\%$ [S1]. Latihan: sebutkan satu cara sederhana memanaskan ladle/skim sebelum kontak aluminium cair (jawaban: memanaskan sampai kering sempurna di atas suhu $150$–$200\ ^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva kelarutan Sieverts dibahas di rumpun Ilmu dan Rekayasa Material.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan LPDC Buku 33 Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan logam scrap aluminium basah/beroli langsung masuk ke kolam cair.</p>
  </details>
  <details>
  <summary><h3>D. Blister pada Die Casting dan Perlakuan Panas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tonjolan gas di bawah kulit tipis hasil HPDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan udara terjebak saat fast shot dengan munculnya blister pasca-T6.</p>
  <h4>Poin bahasan</h4>
  <p>Pada HPDC konvensional, udara bertekanan terjebak dekat permukaan; saat komponen dipanaskan (mis. T6), tekanan naik dan menggembungkan kulit logam [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Blister: benjolan kubah tipis di permukaan coran akibat ekspansi kantung gas sub-permukaan [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah blister muncul langsung setelah ejeksi atau baru setelah pemanasan. 2) Bersihkan vent die dan kurangi semprotan air pelumas [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen A380 lulus visual setelah keluar die, tetapi memunculkan 15 blister setelah dipanaskan pada $500\ ^\circ\text{C}$ selama 2 jam [S1]. Latihan: sebutkan satu solusi proses dari Buku 33 agar komponen HPDC aman dipanaskan (jawaban: beralih ke vacuum-assisted HPDC atau LPDC).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan profil plunger HPDC rinci berada di Buku 33 dan 40.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung Buku 34 ↔ Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan suhu T6 sedikit tanpa menyingkirkan udara terjebak di die.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Diagnosis Cepat Cacat Gas</h3></summary>
  <p><strong>Catatan:</strong> Alur lima pertanyaan pemilah antara gas logam, gas cetakan, dan udara turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan akar cacat gas dalam 5 menit di lantai produksi.</p>
  <h4>Poin bahasan</h4>
  <p>1) Bentuk bulat halus? 2) Sebaran merata atau lokal? 3) Dekat inti/cope? 4) Ada sisa kelembapan? 5) Apakah saluran tuang mengisap udara? [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Decision tree: alur ya/tidak untuk mempersempit penyebab gas secara terstruktur [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti kelima pertanyaan sebelum mengubah parameter tungku atau komposisi pasir [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pori bulat hanya muncul di atas inti baru yang tidak dipanggang ulang → langsung menuju perbaikan pengeringan inti, bukan degassing tungku [S2]. Latihan: jika pori merata di seluruh cetakan pasir kering maupun cetakan logam, sumber gas paling mungkin berasal dari mana (jawaban: gas terlarut di dalam logam cair itu sendiri).</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi radiografi penuh dirujuk ke Buku 49.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan tiga perubahan sekaligus sehingga penyebab sebenarnya tidak pernah diketahui.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Cacat Aliran dan Pembekuan Dini: Misrun dan Cold Shut</h2></summary>
<p><strong>Catatan:</strong> Membahas kegagalan logam mengisi rongga secara utuh atau menyatu dengan baik.</p>
  <details>
  <summary><h3>A. Mengenali Misrun (Kurang Isi) dan Cold Shut (Sambungan Dingin)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ujung coran membulat tidak penuh dari garis lipatan dua arus logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kedua cacat secara visual tanpa alat pembesar mahal.</p>
  <h4>Poin bahasan</h4>
  <p>Misrun: rongga tidak terisi penuh dengan tepi membulat halus; cold shut: dua muka logam bertemu tetapi gagal menyatu karena sudah membentuk kulit oksida/dingin [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cold shut: bidang ketidakpaduan berupa garis gelap halus menyerupai retak bertepi tumpul [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa ujung terjauh dinding tipis (rawan misrun). 2) Periksa area pertemuan dua arus ingate (rawan cold shut) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rusuk tipis 2,5 mm berhenti 15 mm sebelum tepi dengan ujung bundar mulus → misrun; garis lurus halus memotong tengah pelat di antara 2 ingate → cold shut [S2]. Latihan: ciri tepi mana yang membedakan cold shut dari retak panas (jawaban: cold shut bertepi halus/membulat karena aliran dingin, sedangkan retak panas bertepi bergerigi tajam).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian penetrant untuk cold shut sangat tipis dirujuk ke Buku 49.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan fluiditas Buku 32 Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelaskan kembali garis cold shut dangkal tanpa memeriksa apakah tembus ke dalam.</p>
  </details>
  <details>
  <summary><h3>B. Penyebab Utama: Suhu Tuang, Waktu Tuang, dan Tekanan Metalostatik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lima faktor yang menurunkan fluiditas efektif logam di rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung apakah tinggi tekan dan kecepatan isi mencukupi tebal dinding.</p>
  <h4>Poin bahasan</h4>
  <p>Superheat terlalu rendah; penuangan terlalu lambat atau terputus-putus; ladle terlalu dingin; tinggi sprue kurang; ingate terlalu kecil [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Interrupted pour: jeda aliran saat mengganti ladle yang memicu kulit oksida pembatas [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur suhu tuang aktual dengan termokopel di ladle (bukan hanya di tungku). 2) Cek durasi tuang terhadap $t = b\sqrt{W}$. 3) Pastikan tuang kontinu tanpa putus [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target suhu tuang besi cor $1.380\ ^\circ\text{C}$, tetapi karena menunggu antrean 4 menit di ladle dingin, suhu jatuh ke $1.290\ ^\circ\text{C}$ → misrun di dinding 4 mm [S2]. Latihan: jika laju turun suhu ladle $20\ ^\circ\text{C/menit}$, berapa suhu setelah jeda 3 menit dari $1.400\ ^\circ\text{C}$ (jawaban: $1.340\ ^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Diagram sifat fluiditas paduan dirujuk ke Ilmu dan Rekayasa Material.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke operasi penuangan Buku 32 Bab 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan perkiraan warna merah logam dengan mata tanpa termokopel.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Geometri Dinding Tipis dan Udara Terjebak (Backpressure)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa misrun tetap bisa terjadi walau logam sudah cukup panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kantung buntu tanpa ventilasi yang menahan laju maju logam cair.</p>
  <h4>Poin bahasan</h4>
  <p>Tebal dinding di bawah batas proses (mis. $&lt; 3$ mm di green sand); sudut teratas rongga tanpa vent sehingga tekanan udara balik menghentikan logam [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Backpressure: tekanan udara/gas yang terperangkap di ujung buntu rongga dan menahan pengisian [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah lokasi misrun selalu sama di titik tertinggi/ujung buntu. 2) Tambahkan lubang vent di titik tersebut. 3) Verifikasi tebal dinding sesuai batas Buku 32/33 [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rusuk atas tutup pompa gagal mengisi 10 mm terakhir karena tidak ada vent; setelah diberi vent diameter 3 mm, seluruh 20 cetakan terisi penuh tanpa menaikkan suhu [S2]. Latihan: sebutkan dua penyebab misrun non-termal (jawaban: udara terjebak tanpa vent dan ketebalan dinding terlalu tipis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas simulasi aliran CFD.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan pembuangan udara Buku 32 Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan suhu tuang ekstrem untuk memaksa logam masuk ke kantung udara buntu.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Misrun/Cold Shut pada Investment dan Die Casting</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan langkah koreksi khusus cetakan keramik dan baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih variabel utama yang berbeda dari pengecoran pasir.</p>
  <h4>Poin bahasan</h4>
  <p>Pada investment casting: naikkan suhu preheat cangkang &amp; kurangi jeda pindah dari tungku. Pada HPDC: naikkan suhu die &amp; percepat fase fast shot [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Flow lines: jejak gelombang dingin dangkal di permukaan HPDC sebelum menjadi cold shut penuh [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek waktu transfer cangkang/suhu die. 2) Cek posisi overflow di titik pertemuan arus. 3) Pastikan pelumas die tidak menumpuk dingin [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada HPDC aluminium, menaikkan suhu die dari $160\ ^\circ\text{C}$ ke $210\ ^\circ\text{C}$ menghilangkan garis flow line di sudut terjauh bodi sensor [S3]. Latihan: sebutkan batas waktu umum cangkang investment keluar tungku sebelum dituang (jawaban: sekitar 30–60 detik agar tidak dingin berlebih).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain gate/overflow detail HPDC ada di Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 34 ↔ Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari penyebab misrun HPDC hanya pada komposisi paduan tanpa mengecek suhu permukaan die.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Praktis dari Sisi Desain Saluran</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki distribusi ingate agar arus bertemu selagi masih panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih perubahan kecil pada runner/ingate yang menuntaskan cold shut.</p>
  <h4>Poin bahasan</h4>
  <p>Memperpendek jarak aliran terjauh; menambah ingate sekunder; menjaga satu arah pengisian mulus; menghilangkan jeda ladle [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fill distance: panjang lintasan terpanjang dari ingate menuju titik akhir pengisian [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur jarak tempuh terjauh di pola. 2) Bila terlalu jauh, geser ingate ke tengah atau tambah cabang seimbang [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan 1 ingate dari ujung kanan ke tengah memotong jarak aliran maksimum dari 400 mm menjadi 200 mm (turun 50%) [S2]. Latihan: jika waktu isi tetap 6 detik, apa efek membagi aliran lewat 2 ingate terhadap kecepatan pendinginan ujung (jawaban: logam mencapai ujung terjauh lebih cepat sehingga masih lebih panas).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan luas choke tetap mengacu Buku 32 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah ingate sembarangan tanpa menjaga keseimbangan rasio aliran.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Inklusi Non-Logam: Terak, Pasir, dan Film Oksida (Bifilm)</h2></summary>
<p><strong>Catatan:</strong> Membahas benda asing yang terjebak di dalam coran dan melemahkan penampang maupun mematahkan pahat bubut.</p>
  <details>
  <summary><h3>A. Inklusi Terak (Slag Inclusion) dan Dross</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gumpalan kaca gelap atau kerak oksida yang tertahan di permukaan atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan inklusi terak dari pasir lepas dan mencegahnya masuk ke pouring basin.</p>
  <h4>Poin bahasan</h4>
  <p>Terak dari tungku/ladle ikut tertuang akibat skimming buruk atau tidak memakai teapot ladle; dross aluminium terbentuk di permukaan turbulen [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Slag/dross inclusion: benda non-logam hasil oksidasi logam atau fluks yang terjebak di coran [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Skim permukaan ladle tepat sebelum menuang. 2) Pakai teapot ladle atau skimmer dam di basin. 3) Jaga basin tetap penuh agar terak mengambang [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cek visual di muka flens atas menunjukkan bintik gelap rapuh seperti kaca yang mematahkan pahat karbida saat dibubut → terak ikut masuk dari ladle [S2]. Latihan: mengapa menuang sambil membiarkan pouring basin kosong separuh memicu inklusi terak (jawaban: pusaran menarik terak terapung turun ke dalam sprue).</p>
  <h4>Batas Cakupan</h4>
  <p>Kimia fluks peleburan tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan penanganan ladle Buku 32 Bab 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyalahkan kualitas pasir saat mata bubut tumpul oleh terak logam.</p>
  </details>
  <details>
  <summary><h3>B. Inklusi Pasir (Sand Inclusion) dan Erosi Cetakan</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi butiran pasir yang lepas akibat aliran deras atau pembersihan rongga buruk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah pasir berasal dari serpihan jatuh (loose sand) atau pengikisan aliran (wash/cut).</p>
  <h4>Poin bahasan</h4>
  <p>Loose sand terkumpul di kantung bawah akibat tiupan pembersih kurang; erosi (wash/cut) muncul di depan ingate akibat kecepatan terlalu tinggi atau kekuatan pasir rendah [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sand wash/cut: pengikisan dinding cetakan pasir oleh aliran logam berkecepatan tinggi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah inklusi berada tepat di depan mulut ingate (tanda erosi). 2) Periksa sudut tajam runner dan GCS pasir. 3) Bersihkan rongga sebelum ditutup [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasir terkumpul di bawah drag di area jauh dari ingate → akibat jatuh dari tepi pola saat cope ditutup, bukan erosi [S2]. Latihan: sebutkan dua perbaikan jika ditemukan bekas gerusan pasir tepat di depan ingate (jawaban: turunkan kecepatan ingate/perbesar luasnya dan tingkatkan kekuatan/pemadatan pasir di zona tersebut).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat kekuatan pasir rinci di Buku 32 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung Buku 34 ↔ Buku 32.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan binder resin mahal padahal pasir hanya jatuh saat operator menutup cope miring.</p>
  </details>
  <details>
  <summary><h3>C. Film Oksida Lipat (Bifilm) — Cacat Tersembunyi Campbell</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa lapisan oksida super tipis yang terlipat berperan seperti retak siap terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan turbulensi pengisian terhadap melemahnya keuletan aluminium cor.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika kecepatan logam melampaui $v_{\text{krit}} \approx 0{,}5\text{ m/s}$, permukaan teroksidasi melipat ke dalam membawa lapisan udara tipis di tengahnya [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bifilm: dua lapis film oksida kering yang saling berhadapan membentuk celah retak mikro tersembunyi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hindari jatuh bebas logam dari tinggi $&gt; 20$ mm pada paduan rentan oksida. 2) Gunakan sprue tirus dan bottom-gating. 3) Pasang filter keramik 10–30 ppi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua sampel aluminium berkomposisi identik menghasilkan perpanjangan (elongation) 8% saat bottom-gated vs hanya 2% saat top-gated penuh percikan [S1]. Latihan: berapa kecepatan ambang kritis umum aluminium agar oksida tidak melipat (jawaban: $\approx 0{,}5\text{ m/s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengamatan SEM bifilm dibahas di rumpun Pengujian Material.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep inti Campbell dari Buku 32 Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aluminium bebas cacat hanya karena sinar-X biasa tidak melihat oksida super tipis.</p>
  </details>
  <details>
  <summary><h3>D. Peran Filter Busa Keramik dan Runner Extension</h3></summary>
  <p><strong>Catatan:</strong> Menangkap inklusi di dalam saluran gating sebelum memasuki rongga produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih posisi dan kerapatan pori filter yang sesuai jenis logam.</p>
  <h4>Poin bahasan</h4>
  <p>Filter 10–20 ppi untuk besi/baja dan 20–30 ppi untuk aluminium; runner extension menampung gelombang kotor pertama [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PPI (pores per inch): kerapatan pori filter keramik; makin tinggi ppi makin halus saringan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang filter tegak setelah sprue well atau di runner. 2) Pastikan luas filter 3–4× luas choke agar aliran tidak tercekik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika luas choke $200\ \text{mm}^2$, gunakan filter dengan luas efektif minimum $600$–$800\ \text{mm}^2$ (mis. blok $50 \times 50$ mm terpotong efektif) [S1]. Latihan: sebutkan satu risiko bila memasang filter terlalu kecil di runner (jawaban: aliran tersumbat sehingga memicu misrun atau pecah filter).</p>
  <h4>Batas Cakupan</h4>
  <p>Komposisi sintering filter keramik tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Buku 32 Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang filter tanpa menyediakan runner extension atau dudukan rapat sehingga logam menerobos samping.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Inklusi terhadap Pemesinan dan Uji Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Mengapa satu inklusi pasir kecil bisa merusak mata pahat CNC dan membocorkan dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung risiko kebocoran ketika inklusi membentang lebih dari 50% tebal dinding.</p>
  <h4>Poin bahasan</h4>
  <p>Partikel silika ($\text{SiO}_2$) jauh lebih keras dari baja pahat biasa sehingga langsung menyerpihkan sisipan karbida; inklusi tembus menjadi jalur rembes fluida [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Through-wall inclusion: inklusi atau jaringan pori yang menghubungkan sisi dalam dan luar dinding fluida [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan keluhan pahat patah ke investigasi inklusi pasir/terak. 2) Periksa area jalur rembes dengan lupa atau uji tekan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dinding pompa tebal 6 mm, satu serpihan pasir 4 mm di bawah permukaan mengurangi ketebalan efektif menjadi hanya 2 mm dan langsung bocor saat uji 6 bar [S2]. Latihan: mengapa mata bubut lebih cepat pecah terkena inklusi silika daripada terkena rongga gas (jawaban: pasir silika sangat keras dan abrasif sedangkan gas tidak memberi hambatan padat).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan grade sisipan karbida dibahas di cabang Pemesinan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengganti pahat bubut baru tanpa melacak sumber pasir lepas di foundry.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Retak Panas (Hot Tearing), Retak Dingin, dan Distorsi</h2></summary>
<p><strong>Catatan:</strong> Membahas patahan akibat hambatan penyusutan saat logam masih rapuh maupun setelah padat penuh.</p>
  <details>
  <summary><h3>A. Mekanisme dan Ciri Visual Retak Panas (Hot Tearing)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa logam retak tepat sebelum membeku penuh pada sudut terhambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola retak bergerigi gelap teroksidasi pada lokasi tegangan tarik tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Terjadi pada zona suhu koherensi akhir ketika butir sudah saling menyentuh namun sisa cairan antar-butir tipis; celah retak teroksidasi karena suhu masih sangat tinggi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hot tear: sobekan tidak beraturan antar-butir yang terjadi saat akhir pembekuan akibat hambatan susut cetakan/inti [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Amati warna permukaan retak: gelap/teroksidasi = retak panas. 2) Periksa sudut tajam atau inti terlalu keras di antara dua flens [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa berflens di kedua ujung yang dicetak dengan inti resin super keras mengalami sobekan bergerigi di leher flens karena pasir inti menolak menyusut [S1]. Latihan: warna permukaan retak mana yang menunjukkan retak terjadi saat masih panas tinggi (jawaban: gelap/teroksidasi dan berpola bergerigi kasar).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis tegangan elemen hingga termal berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan collapsibility Buku 32 Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan hot tear dengan retak dingin akibat pukulan palu saat shakeout.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Retak Dingin (Cold Crack) dari Retak Panas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali retak lurus bersih yang lahir jauh di bawah suhu solidus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah retak dipicu tegangan sisa, kejut pendinginan, atau salah penanganan.</p>
  <h4>Poin bahasan</h4>
  <p>Retak dingin berjalur lurus/tajam dengan permukaan logam cerah (minim oksida); dipicu pembukaan shakeout terlalu dini atau beda tebal dinding ekstrem [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cold crack: patahan getas setelah logam padat sempurna akibat tegangan sisa atau benturan termal/mekanis [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek jalur retak (lurus/tajam). 2) Cek suhu shakeout aktual dan kecepatan pendinginan. 3) Periksa apakah terjadi benturan saat mematahkan riser [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: besi cor dibuka dari cetakan saat masih merah ($&gt; 700\ ^\circ\text{C}$) dan terkena hembusan kipas angin langsung memunculkan retak dingin lurus melintang rusuk tipis [S2]. Latihan: sebutkan satu cara mencegah retak dingin akibat pembongkaran terlalu cepat (jawaban: biarkan benda cor mendingin lebih lama di dalam cetakan pasir hingga suhu aman).</p>
  <h4>Batas Cakupan</h4>
  <p>Perlakuan stress-relief annealing dibahas di rumpun Perlakuan Panas.</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah fillet saja untuk memperbaiki retak dingin akibat memukul riser terlalu keras.</p>
  </details>
  <details>
  <summary><h3>C. Hambatan Cetakan/Inti dan Kekuatan Kolapsibilitas</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi gaya tarik pada coran selama proses penyusutan padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih aditif pasir atau desain batang penguat inti agar tidak mengunci susut.</p>
  <h4>Poin bahasan</h4>
  <p>Inti resin terlalu tinggi dosisnya, arbor baja terlalu kaku, atau cetakan kering terlalu keras menahan penyusutan antara dua bos [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mold/core restraint: gaya tahan mekanis dari cetakan atau inti keras terhadap kontraksi linier logam [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kurangi dosis binder secukupnya atau tambah tepung kayu. 2) Jauhkan batang rangka besi (arbor) dari dinding coran. 3) Beri alur pelemas pasir bila perlu [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang coran baja $L = 600$ mm menyusut $\approx 12$ mm ($2\%$); jika kedua ujung dikunci mati cetakan keras, regangan tarik melampaui batas retak [S2]. Latihan: hitung besar kontraksi linier baja cor untuk panjang 400 mm pada $s = 2\%$ (jawaban: 8,0 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kimia aditif khusus resin.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung Buku 34 ↔ Buku 32 Bab 2.E dan 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan besi tulang lurus tepat di tengah rongga inti di antara dua flens.</p>
  </details>
  <details>
  <summary><h3>D. Distorsi dan Warping (Pelengkungan Geometri)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pelat tipis lebar atau rangka huruf U sering bengkok setelah dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur kelengkungan dan memilih antara modifikasi rusuk atau camber pola.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan kecepatan pendinginan antara sisi tipis dan tebal menciptakan tegangan tarik–tekan tak seimbang sehingga benda melengkung [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Warping: perubahan bentuk permanen (melengkung/memuntir) dari dimensi rencana akibat pendinginan tak merata [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Letakkan benda di pelat rata dan ukur celah maksimum dengan feeler gauge. 2) Seragamkan tebal dinding atau tambahkan rusuk pengaku. 3) Terapkan camber berlawanan pada pola bila perlu [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat panjang 1.000 mm melengkung naik 4 mm di tengah; pola dapat diberi camber balik sebesar 3–4 mm setelah uji konfirmasi dua siklus [S2]. Latihan: jika toleransi kerataan pelat $\pm 1{,}5$ mm dan hasil ukur 3,2 mm, apa status komponen (jawaban: ditolak / perlu koreksi atau pelurusan terkontrol).</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik pelurusan mesin tekan dibahas singkat di Buku 33 Bab 4.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 dengan kelonggaran distorsi Buku 32 Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membengkokkan balik besi cor kelabu getas dengan palu sehingga patah.</p>
  </details>
  <details>
  <summary><h3>E. Peran Fillet, Rusuk Pelemas, dan Jeda Pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum langkah desain termudah untuk menekan konsentrasi tegangan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur kecukupan radius dalam sudut T/L guna mencegah sobekan panas.</p>
  <h4>Poin bahasan</h4>
  <p>Radius dalam $r \ge 0{,}5\,T$; penambahan bracket pengikat tipis (tie bar) sementara yang dipotong saat fettling untuk menahan bentuk dan menyerap regangan awal [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Crack-prevention rib/bracket: rusuk penguat tipis melintang sudut rawan retak panas yang bersifat sementara atau permanen [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti sudut tajam dengan fillet $0{,}5\,T$–$1{,}0\,T$. 2) Evaluasi pemasangan tie bar tipis di sudut terbuka yang rawan melengkung [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sudut siku $r = 0$ mm pada dinding $T = 16$ mm diberi fillet $r = 8$ mm dan 2 tie bar tebal 4 mm sehingga retak panas turun dari 15% menjadi 0% [S2]. Latihan: hitung radius fillet $0{,}5\,T$ untuk $T = 20$ mm (jawaban: 10 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan perhitungan kekuatan lelah struktur.</p>
  <h4>Keterkaitan</h4>
  <p>Tautan DFM kembali ke Buku 32 Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan ketebalan dinding seluruhnya sehingga justru memicu hot spot baru.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Cacat Cetakan, Dimensi, dan Permukaan Pasir</h2></summary>
<p><strong>Catatan:</strong> Menguraikan cacat akibat ketidaksempurnaan mekanis atau termal dinding cetakan pasir.</p>
  <details>
  <summary><h3>A. Flash (Fin), Mismatch (Shift), dan Core Shift</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tiga cacat pergeseran dan kebocoran bidang pisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan penyebab berdasarkan posisi garis sirip atau perbedaan tebal dinding.</p>
  <h4>Poin bahasan</h4>
  <p>Flash: sirip logam tipis akibat klem/pemberat kurang; mismatch: geser kiri-kanan cope terhadap drag akibat pin flask aus; core shift: inti bergeser akibat gaya apung [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mismatch/shift: ketidaksejajaran sumbu belahan atas dan bawah coran pada bidang pisah [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur selisih tepi di bidang pisah dengan kaliper. 2) Cek kelonggaran pin &amp; bushing flask. 3) Cek chaplet dan dudukan core print [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa memiliki tebal dinding kiri 7 mm dan kanan 13 mm (target 10 mm) → terkonfirmasi core shift sebesar 3 mm ke kiri [S2]. Latihan: bila dinding atas 6 mm dan bawah 14 mm (target 10 mm), ke arah mana inti terangkat (jawaban: ke atas sebesar 4 mm akibat gaya apung).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail perbaikan bushing pin dibahas di Buku 32 Bab 12.E.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung Buku 34 ↔ Buku 32 Bab 6.E dan 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menggerinda sirip flash tebal tanpa memperbaiki pin atau menambah pemberat.</p>
  </details>
  <details>
  <summary><h3>B. Penetrasi Logam (Metal Penetration) dan Burning-In</h3></summary>
  <p><strong>Catatan:</strong> Menangani permukaan kasar berkerak akibat logam meresap di sela butir pasir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan penetrasi mekanis dari reaksi kimia pada suhu tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Pasir terlalu kasar (GFN rendah), pemadatan kurang rapat, tekanan metalostatik tinggi, atau ketiadaan core/mold wash tahan panas [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Metal penetration: masuknya logam cair ke celah antar-butir pasir sehingga membentuk kerak campuran logam-pasir yang sangat keras [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek GFN pasir dan kekerasan cetakan (mold hardness). 2) Gunakan facing sand lebih halus atau wash zirkon/grafit. 3) Turunkan superheat bila berlebihan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: area dalam rumah pompa besi cor mengalami penetrasi pasir kasar; beralih dari GFN 40 ke GFN 55 + lapisan wash grafit menuntaskan kerak tersebut [S2]. Latihan: sebutkan satu dampak penetrasi pasir saat pembersihan fettling (jawaban: waktu gerinda/shot blast melonjak dan merusak alat potong).</p>
  <h4>Batas Cakupan</h4>
  <p>Reaksi kimia silikat besi tingkat lanjut dirujuk ke Ilmu dan Rekayasa Material.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung Buku 34 ↔ Buku 32 Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan waktu shot blast berkali-kali lipat tanpa mengganti lapisan facing sand.</p>
  </details>
  <details>
  <summary><h3>C. Scab, Buckle, dan Rat-Tail (Cacat Ekspansi Pasir)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kerak menonjol atau alur lekukan akibat lonjakan volume kuarsa di $573\ ^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan cacat ekspansi pasir dengan pemadatan berlebihan dan kurangnya aditif.</p>
  <h4>Poin bahasan</h4>
  <p>Lapisan pasir permukaan memuai lalu terangkat dan terkelupas saat terkena radiasi panas logam sebelum tertutupi penuh; rat-tail berupa garis dangkal memanjang [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Scab: tonjolan logam tipis kasar akibat terkelupasnya lapisan pasir muka saat ekspansi termal [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah kekerasan cetakan berlebihan. 2) Tambahkan tepung kayu/seacoal atau turunkan kadar air. 3) Percepat pengisian agar radiasi terbuka singkat [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat datar lebar menampakkan alur garis tipis sepanjang 120 mm (rat-tail); menambah 1,5% tepung kayu meredam ekspansi kuarsa dan menghilangkan cacat [S2]. Latihan: pada suhu berapa kuarsa silika mengalami lonjakan ekspansi kristal (jawaban: sekitar $573\ ^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mineralogi transisi $\alpha$-$\beta$ kuarsa dibahas di Ilmu dan Rekayasa Material.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan aditif Buku 32 Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memadatkan pasir makin keras saat muncul scab padahal pemadatan tinggi justru memperburuk ekspansi.</p>
  </details>
  <details>
  <summary><h3>D. Swell (Menggelembung) dan Drop (Runtuh)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi pembesaran dinding akibat pasir lembek maupun tonjolan akibat atap cope runtuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki kekerasan pemadatan serta penguatan gantung (gagger/rod) bila diperlukan.</p>
  <h4>Poin bahasan</h4>
  <p>Swell: dinding vertikal/bawah menggelembung karena pasir lunak ditekan kolom logam berat; Drop: serpihan pasir cope jatuh sebelum/saat tuang meninggalkan tonjolan di atas dan cekungan di bawah [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mold swell: pembesaran rongga cetak secara lokal akibat deformasi dinding pasir basah [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur mold hardness (target green sand 75–90 skala B). 2) Pastikan kelembapan dan lempung seimbang. 3) Beri gagger pada kantung pasir menggantung [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bobot rumah pompa melonjak dari 18 kg menjadi 19,5 kg (+8,3%) akibat dinding bawah menggelembung karena ramming kurang padat [S2]. Latihan: hitung persen kenaikan massa jika target 20 kg dan aktual 21,2 kg (jawaban: $+6{,}0\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan mesin squeeze dibahas di Buku 32 Bab 12.B.</p>
  <h4>Keterkaitan</h4>
  <p>Indikator cepat dari pencatatan berat Buku 32 Bab 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan berat coran as-cast padahal menjadi tanda dini mold swell.</p>
  </details>
  <details>
  <summary><h3>E. Rough Surface (Permukaan Kasar) dan Vein/Finning</h3></summary>
  <p><strong>Catatan:</strong> Menangani kekasaran menyeluruh serta urat tipis logam masuk ke retak inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kombinasi pasir halus, coating, atau aditif anti-veining.</p>
  <h4>Poin bahasan</h4>
  <p>Rough surface menyeluruh akibat pasir terlalu kasar atau logam terlalu panas; veining akibat inti pasir silika retak termal diisi logam cair tipis [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Veining: sirip tipis tidak beraturan di permukaan rongga dalam akibat retak ekspansi inti pasir [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika hanya di dalam lubang inti, fokus pada retak termal inti (aditif oksida besi/ganti pasir non-silika). 2) Jika di luar seluruh benda, cek GFN dan suhu tuang [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saluran air rumah pompa dipenuhi sirip veining tipis setinggi 3 mm; mengganti 20% pasir silika inti dengan pasir kromit menghilangkan retak ekspansi [S2]. Latihan: sebutkan perbedaan lokasi khas veining vs flash (jawaban: flash ada di bidang pisah luar cetakan, sedangkan veining ada di permukaan rongga inti).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemolesan mekanis cermin.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian cacat cetakan pasir.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggerinda paksa veining di saluran dalam sempit tanpa mengganti campuran pasir inti.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Cacat Khusus Proses Presisi dan Die Casting</h2></summary>
<p><strong>Catatan:</strong> Merangkum cacat khas yang tidak dijumpai di pengecoran pasir biasa.</p>
  <details>
  <summary><h3>A. Soldering dan Die Erosion pada HPDC</h3></summary>
  <p><strong>Catatan:</strong> Mengenali penempelan aluminium pada baja die dan pengikisan permukaan rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan soldering (gumpalan/sobek permukaan) dari heat-check imprint.</p>
  <h4>Poin bahasan</h4>
  <p>Soldering terjadi di area panas berkecepatan tinggi di depan gate; erosi menggerus baja sehingga ukuran coran perlahan membesar [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Soldering: ikatan difusi lokal antara aluminium cair dan permukaan baja die H13 [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek suhu die lokal dan kecepatan ingate. 2) Periksa kecukupan pelumas/draft angle. 3) Jadwalkan polishing die sebelum parah [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: muncul garis kasar terseret (drag mark) di sepanjang dinding sejajar arah ejeksi → tanda soldering awal yang merobek permukaan aluminium [S3]. Latihan: sebutkan satu cara mencegah soldering di titik panas die (jawaban: optimasi pendinginan air lokal, semprotan pelumas, atau pelapisan permukaan die).</p>
  <h4>Batas Cakupan</h4>
  <p>Rekayasa pelapisan PVD die dibahas di Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Buku 33 Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa ejeksi produk saat masih lengket hingga merusak pin ejektor.</p>
  </details>
  <details>
  <summary><h3>B. Heat Checking Imprint (Jejak Jaring Retak Die)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola urat menonjol berulang di permukaan luar benda die casting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan kapan die perlu direkondisi atau diganti.</p>
  <h4>Poin bahasan</h4>
  <p>Jaringan retak termal mikro pada baja die tercetak sebagai urat timbul tipis pada produk aluminium/zinc [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Heat-check pattern: jaringan garis timbul tipis menyerupai jaring laba-laba pada permukaan coran [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan posisi pola pada dua shot berurutan (pasti identik). 2) Ukur tinggi tonjolan terhadap batas kosmetik. 3) Rencanakan rekondisi/skimming die [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tonjolan jaring 0,08 mm di sisi non-kosmetik masih diterima hingga 100.000 shot, namun wajib direkondisi saat menembus 0,15 mm [S3]. Latihan: mengapa pola heat checking selalu muncul di posisi yang sama persis pada setiap produk (jawaban: karena mencetak retak permanen di permukaan baja die).</p>
  <h4>Batas Cakupan</h4>
  <p>Metalurgi kelelahan termal baja H13 di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas visual dengan umur die Buku 33.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka jejak jaring sebagai retak pada produk padahal berupa tonjolan cetak dari die.</p>
  </details>
  <details>
  <summary><h3>C. Drag Marks dan Deformasi Ejeksi</h3></summary>
  <p><strong>Catatan:</strong> Menangani goresan tarik dan lengkungan akibat pin ejektor tidak seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi sudut draft, kekasaran die, dan waktu tunda ejeksi.</p>
  <h4>Poin bahasan</h4>
  <p>Draft kurang atau pendinginan terlalu lama menyebabkan coran mencengkeram inti baja; ejeksi terlalu cepat saat masih lunak membengkokkan rusuk [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Drag mark: goresan lurus sejajar arah bukaan cetakan akibat gesekan berlebih saat ejeksi [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa keseimbangan gerak pelat ejektor. 2) Cek sudut draft aktual. 3) Sesuaikan waktu tunda pendinginan sebelum membuka die [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dinding dalam 0,5° menunjukkan goresan parah sementara sisi 1,5° bersih mulus → indikasi kuat sudut draft terlalu tegak [S3]. Latihan: sebutkan dampak jika benda die casting diejeksi terlalu panas/dini (jawaban: melengkung atau berbekas cekung oleh pin ejektor).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan jumlah pin ejektor rinci ada di Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan Buku 33 Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan semprotan oli berlebihan untuk menutupi masalah draft yang kurang.</p>
  </details>
  <details>
  <summary><h3>D. Shell Cracking dan Ceramic Inclusion pada Investment Casting</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sirip logam tajam (flash keramik) dan serpihan refraktori di dalam baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan inklusi keramik dari inklusi pasir cetak biasa.</p>
  <h4>Poin bahasan</h4>
  <p>Cangkang retak saat dewaxing atau firing diisi logam membentuk fin tajam; serpihan lepas saat penuangan masuk sebagai bintik putih/keras non-logam [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ceramic inclusion: partikel silika/zirkon/alumina dari cangkang investment yang terjebak di benda cor [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa prosedur autoclave dewaxing dan pengeringan antar-lapis. 2) Tiup bersih cangkang setelah firing sebelum tuang [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: muncul satu sirip tajam melintang di sudut pohon lilin → bukti retak cangkang saat pemanasan terlalu cepat [S1]. Latihan: mengapa debu keramik sangat merusak saat masuk ke komponen medis (jawaban: menjadi titik awal retak lelah dan mengikis pahat/permukaan sendi).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail autoclave dibahas di Buku 33 Bab 3.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keterkaitan mutu investment casting.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan ketebalan lapis backup coat demi menghemat biaya keramik hingga cangkang pecah.</p>
  </details>
  <details>
  <summary><h3>E. Cacat Khas Centrifugal Casting (Segregasi dan Lap Dalam)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari dinding dalam tak merata, getaran banding, dan inklusi ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan kecepatan putar (G-factor) yang salah dengan mutu dinding pipa.</p>
  <h4>Poin bahasan</h4>
  <p>RPM terlalu rendah → dinding runtuh (raining); rpm terlalu tinggi → retak panas lingkar atau segregasi berat; terlalu banyak oksida → tebal allowance bubut dalam kurang [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banding: lapisan cincin melingkar berbeda komposisi/warna akibat getaran mesin atau kecepatan tuang tak stabil [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi getaran bantalan mesin dan kelurusan cetakan. 2) Periksa rpm terhadap target $GF = 60$–$80$. 3) Pastikan allowance bubut dalam cukup [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa $R = 0{,}10$ m diputar hanya 400 rpm ($GF \approx 18$, jauh di bawah 65) menyebabkan logam beriak dan dinding tidak rata [S2]. Latihan: hitung $GF$ pada $R = 0{,}10$ m dan $N = 763$ rpm (jawaban: $\approx 65$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan lengkap rpm ada di Buku 33 Bab 9.B.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi cakupan cacat lintas proses.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi allowance bubut dalam demi menghemat bahan hingga lapisan terak tersisa.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Inspeksi Visual Sistematis dan Pemetaan Zona Kritis</h2></summary>
<p><strong>Catatan:</strong> Menyusun prosedur inspeksi visual berulang agar hasil penilaian antar-inspektur seragam.</p>
  <details>
  <summary><h3>A. Pembagian Zona Kritis (Zona A, B, dan C) pada Gambar</h3></summary>
  <p><strong>Catatan:</strong> Tidak semua permukaan membutuhkan tingkat ketelitian visual sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan area beban tinggi/segel (Zona A) dari permukaan non-kritis (Zona C).</p>
  <h4>Poin bahasan</h4>
  <p>Zona A: muka segel, ulir, dudukan bantalan, area tegangan puncak; Zona B: permukaan luar umum; Zona C: bagian belakang/tertutup non-fungsional [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Critical zone mapping: zonasi tingkat penerimaan agar biaya inspeksi seimbang dengan risiko [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai Zona A–C pada lembar inspeksi. 2) Terapkan batas paling ketat hanya di Zona A. 3) Gunakan contoh batas (limit sample) untuk kesepakatan tim [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rumah pompa, muka segel mekanis adalah Zona A (0 pori), dinding luar volute Zona B (maks $\le 1{,}5$ mm), dan sisi bawah kaki cor Zona C ($\le 3$ mm) [S4]. Latihan: sebutkan satu kerugian menerapkan kriteria Zona A ke seluruh tubuh benda cor (jawaban: tingkat reject dan biaya inspeksi membengkak tanpa menambah keamanan).</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan analisis tegangan Zona A mengacu tim desain.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar penerapan standar ASTM di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan inspektur memutuskan sendiri mana area penting tanpa peta zona.</p>
  </details>
  <details>
  <summary><h3>B. Alur Lima Langkah Pemeriksaan Visual (VT Dasar)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan urutan gerak mata dan pencahayaan yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan pemeriksaan visual 100% tanpa melewatkan sudut tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <p>1) Bersihkan benda. 2) Cek kelengkapan geometri &amp; identitas heat. 3) Pindai Zona A dengan cahaya miring. 4) Pindai Zona B/C. 5) Catat &amp; tandai status [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Visual marking: penandaan cat kapur/spidol kontras untuk batas area cacat yang ditemukan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan jarak pandang 30–60 cm dengan pencahayaan memadai; beri tanda lingkaran jelas di sekitar indikasi mencurigakan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu VT rata-rata rumah pompa 90 detik/unit → 1 inspektur mampu memeriksa $420\text{ mnt}/1{,}5\text{ mnt} = 280$ unit per shift [S2]. Latihan: berapa unit terperiksa per shift 420 menit bila waktu VT 2 menit/unit (jawaban: 210 unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Sertifikasi personel VT Level II/III merujuk Buku 49.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung sebelum keputusan lanjut ke NDT.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa komponen kotor penuh debu kerak sehingga retak tipis tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Limit Sample (Boundary Samples)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan perdebatan subjektif antar-shift saat menilai cacat kosmetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan sepasang sampel batas 'Lulus Maksimum' dan 'Gagal Minimum'.</p>
  <h4>Poin bahasan</h4>
  <p>Dua benda fisik ditandatangani manajer mutu dan pelanggan sebagai acuan cepat di meja inspeksi [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit sample: spesimen referensi fisik batas penerimaan visual [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih sampel batas dari produksi aktual. 2) Beri label hijau (terima) dan merah (tolak). 3) Simpan di meja inspeksi dengan penerangan standar [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keraguan atas bekas ejektor 0,2 mm langsung terjawab dalam 5 detik saat disandingkan dengan limit sample hijau 0,25 mm [S2]. Latihan: sebutkan manfaat utama limit sample bagi operator baru (jawaban: menyamakan persepsi kualitas tanpa bergantung tafsiran teks yang kabur).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk atribut permukaan, bukan cacat internal.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap penting Zona A–C Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menulis kalimat umum 'permukaan harus mulus dan bebas cacat' tanpa contoh batas.</p>
  </details>
  <details>
  <summary><h3>D. Mengukur Ukuran, Kedalaman, dan Sebaran Indikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pengamatan kualitatif menjadi data angka yang bisa diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang indikasi linier, diameter pori, dan kepadatan per luas area.</p>
  <h4>Poin bahasan</h4>
  <p>Indikasi linier ($L/W &gt; 3$) dinilai jauh lebih berbahaya daripada indikasi bulat ($L/W \le 3$) karena konsentrasi tegangan ujung retak [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Linear vs rounded indication: rasio panjang terhadap lebar $&gt; 3$ diklasifikasikan linier (berisiko tinggi) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur panjang $L$ dan lebar $W$. 2) Hitung rasio $L/W$. 3) Catat jarak antar-indikasi terdekat (alignment) [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: indikasi berukuran $L = 6$ mm dan $W = 1$ mm memiliki rasio $L/W = 6 &gt; 3$ (linier → curigai retak/cold shut); indikasi $3 \times 2$ mm memiliki rasio $1{,}5 \le 3$ (bulat) [S4]. Latihan: klasifikasikan indikasi $4 \times 1$ mm (jawaban: linier, $L/W = 4 &gt; 3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria rinci ASME/ASTM untuk indikasi PT/MT dibahas di Buku 49.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengukuran visual ke evaluasi ASTM Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai panjang pori tanpa memperhatikan apakah tiga pori berjajar rapat menjadi jalur retak.</p>
  </details>
  <details>
  <summary><h3>E. Lembar Catatan Inspeksi dan Peta Lokasi Cacat (Defect Map)</h3></summary>
  <p><strong>Catatan:</strong> Merekam lokasi pasti cacat untuk menemukan pola berulang antar-cetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat sketsa sederhana benda cor dan menandai titik cacat selama 10 tuangan.</p>
  <h4>Poin bahasan</h4>
  <p>Konsentrasi titik cacat di area sama membuktikan masalah desain metode (gate/riser/vent); titik acak membuktikan variasi bahan/operator [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Defect heat map: penumpukan titik temuan dari banyak sampel pada satu sketsa produk [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Siapkan gambar siluet 2D produk. 2) Beri satu titik tiap temuan cacat. 3) Setelah 10–20 unit, cari klaster terpadat untuk diperbaiki [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 9 dari 10 titik blowhole menumpuk di kuadran kanan atas dekat core print → masalah pasti lokal (vent inti), bukan kualitas logam keseluruhan [S2]. Latihan: bila titik terak tersebar acak di 15 lokasi berbeda, apa kesimpulan awalnya (jawaban: sumber masalah acak dari penanganan ladle/skimming, bukan satu titik cetakan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perangkat lunak SPC penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat jembatan ke analisis Pareto Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang barang gagal tanpa mencatat lokasinya sehingga masalah terulang terus.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Standar Penerimaan Cacat Cor Sekilas (ASTM E446) dan Antarmuka NDT</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan cara kerja standar radiografi referensi cor baja dan kapan wajib mengirim sampel ke Buku 49.</p>
  <details>
  <summary><h3>A. Konsep Film Referensi Radiografi (ASTM E446)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa standar tidak menuntut 100% sempurna mutlak, melainkan tingkat keparahan terkontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali enam kategori diskontinuitas dan skala keparahan 1 sampai 5 pada ASTM E446.</p>
  <h4>Poin bahasan</h4>
  <p>ASTM E446 berlaku untuk coran baja tebal hingga 2 inci (50,8 mm); kategori: A (gas porosity), B (sand/slag inclusions), C (shrinkage), D (cracks), E (hot tears), F (inserts/mottling) pada Level 1 (paling ringan) hingga 5 (terparah) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Severity level: tingkat 1–5 hasil pembandingan film produksi terhadap gambar referensi standar [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek ketebalan dinding (untuk $&gt; 50{,}8$ mm gunakan standar lain mis. E186/E280). 2) Tentukan kategori indikasi. 3) Bandingkan dengan batas maksimum pada spesifikasi gambar [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spesifikasi pelanggan menyatakan 'Kategori A (gas) maks Level 2, Kategori C (susut) maks Level 1, Kategori D/E (retak/robek) = TIDAK DIIZINKAN' [S4]. Latihan: jika ditemukan hot tear ringan pada coran baja tersebut, apa putusannya (jawaban: ditolak karena Kategori E tidak diizinkan).</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur penyinaran dan pembacaan film radiografi rinci berada di Buku 49.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh nyata kriteria penerimaan Bab 1.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai standar ASTM E446 untuk aluminium atau besi cor tebal 100 mm.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Cukup Visual dan Kapan Wajib Rujuk NDT (Buku 49)</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode uji pelengkap berdasarkan lokasi cacat (permukaan vs internal) dan bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rujukan tepat di antara PT, MT, UT, dan RT pada Buku 49.</p>
  <h4>Poin bahasan</h4>
  <p>PT (Liquid Penetrant): cacat terbuka permukaan pada semua logam non-pori; MT (Magnetic Particle): retak permukaan/dekat permukaan khusus feromagnetik (besi/baja); UT (Ultrasonic): cacat dalam tebal; RT (Radiography): rongga gas/susut/inklusi dalam [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Surface vs volumetric NDT: PT/MT memeriksa permukaan, sedangkan UT/RT menembus isi dalam dinding [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah cacat mungkin tersembunyi di dalam. 2) Cek apakah logam bersifat feromagnetik. 3) Ajukan metode uji sesuai Buku 49 [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memastikan bebas retak halus di permukaan aluminium cast, ajukan PT (bukan MT karena aluminium non-magnetik) [S3]. Latihan: metode NDT mana yang paling tepat untuk mendeteksi rongga gas internal pada rumah katup baja (jawaban: RT/Radiography atau UT/Ultrasonic sesuai Buku 49).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan rumus akustik UT atau eksposur kV RT (milik Buku 49).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan resmi menuju Buku 49.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan uji MT untuk komponen aluminium atau baja tahan karat austenitik non-magnetik.</p>
  </details>
  <details>
  <summary><h3>C. Disposisi Barang Tidak Sesuai: Terima, Perbaiki, atau Scrap</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan keputusan resmi pasca-inspeksi agar barang cacat tidak lolos tak sengaja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan syarat ketat kategori 'Use-As-Is' dan 'Repair/Rework'.</p>
  <h4>Poin bahasan</h4>
  <p>Empat opsi disposisi: Accept (lolos), Rework (sesuai gambar awal, mis. gerinda flash), Repair (perbaikan butuh persetujuan desain, mis. las/impregnasi), Scrap (lebur ulang) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MRB (Material Review Board): tim lintas fungsi (Mutu, Desain, Produksi) pemutus disposisi barang non-kritis [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karantina produk gagal. 2) Klasifikasikan tingkat keparahan. 3) Keputusan Repair/Use-As-Is wajib tertulis dari otoritas desain [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumah pompa dengan bocor pori mikro di dinding tekanan tidak boleh di-impregnasi resin sebelum izin tertulis MRB dan uji ulang tekanan [S2]. Latihan: sebutkan perbedaan antara rework dan repair (jawaban: rework mengembalikan benda memenuhi 100% spesifikasi awal; repair membuatnya layak pakai namun tidak identik dengan gambar asli).</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek hukum liabilitas produk tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin mutu Bab 9–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan operator melas sendiri lubang porositas besar lalu mengirim sebagai barang normal.</p>
  </details>
  <details>
  <summary><h3>D. Rencana Pengambilan Sampel Dasar vs Inspeksi 100%</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan risiko lolosnya cacat dengan biaya dan waktu uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan sampling diperbolehkan dan kapan 100% wajib dilakukan.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen keselamatan (rem, katup tekan tinggi, implan medis) umumnya wajib 100% uji kritis; komponen non-kritis stabil dapat memakai sampling [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Risk-based inspection: ketatnya frekuensi inspeksi sebanding dengan akibat kegagalan produk [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi konsekuensi kegagalan. 2) Evaluasi kestabilan historis proses. 3) Terapkan 100% bila risiko tinggi atau proses masih baru [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 50 coran pertama dari pola baru diperiksa 100%; setelah 10 lot berturut-turut reject $&lt; 1\%$, pemeriksaan internal diturunkan ke sampling per heat [S2]. Latihan: mengapa komponen rem mobil tetap diuji 100% meski reject rata-rata sangat rendah (jawaban: kegagalan satu unit berisiko fatal bagi keselamatan jiwa).</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel AQL ISO 2859-1 rinci berada di cabang Manajemen Mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung perencanaan biaya mutu Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sampling kecil pada 10 produk pertama pola baru yang belum pernah teruji.</p>
  </details>
  <details>
  <summary><h3>E. Peran Konfirmasi Laboratorium (Pengujian Material)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan cacat pengecoran memerlukan bantuan mikroskop atau analisis kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan sampel dan pertanyaan teknis jelas saat mengirim ke laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Analisis mikrostruktur (grafite flake, dendrit), uji tarik/kekerasan di sekitar cacat, dan identifikasi kimia inklusi (EDS) merujuk ke rumpun Pengujian Material dan Analisis Kegagalan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Root-cause escalation: pengajuan bukti laboratorium hanya ketika inspeksi makro/visual belum cukup [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kirim sampel berpasangan (gagal dan bagus) dari heat sama. 2) Lampirkan foto lokasi sebelum dipotong. 3) Tulis pertanyaan spesifik (mis. komposisi inklusi) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inklusi keras misterius dipotong dan dikirim ke lab untuk memastikan apakah berasal dari pasir $\text{SiO}_2$ atau terak tungku kaya CaO/MgO [S2]. Latihan: sebutkan satu alasan mengirim sampel 'bagus' sebagai pembanding (jawaban: membantu lab melihat perbedaan mikrostruktur atau kimia yang benar-benar memicu kegagalan).</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur SEM/EDS dan metalografi lengkap milik rumpun Pengujian Material.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup antarmuka eksternal Buku 34.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim potongan kecil acak tanpa konteks lokasi atau nomor heat ke laboratorium.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Analisis Akar Masalah dan Perbaikan Berkelanjutan</h2></summary>
<p><strong>Catatan:</strong> Mengubah data inspeksi menjadi tindakan korektif permanen menggunakan alat mutu sederhana.</p>
  <details>
  <summary><h3>A. Diagram Pareto untuk Memprioritaskan Jenis Cacat Terbesar</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan 80/20 agar tim fokus pada satu–dua cacat paling merugikan dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun urutan persentase kumulatif dari catatan reject bulanan.</p>
  <h4>Poin bahasan</h4>
  <p>Urutkan jenis cacat dari frekuensi atau kerugian rupiah terbesar; tangani 2 penyebab teratas terlebih dahulu [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pareto chart: grafik batang berurutan menurun yang dilengkapi kurva persentase kumulatif [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rekap jumlah reject per jenis cacat selama 30 hari. 2) Hitung persen masing-masing dan kumulatifnya. 3) Fokus proyek perbaikan pada cacat nomor 1 [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 100 unit reject: susut 48 unit (48%), blowhole 32 unit (kumulatif 80%), misrun 10 unit, terak 6 unit, lainnya 4 unit → fokus utama pada susut dan blowhole [S3]. Latihan: jika susut bernilai Rp 1 jt/unit dan blowhole Rp 500.000/unit, hitung total kerugian keduanya (jawaban: Rp 48 jt + Rp 16 jt = Rp 64 jt).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas uji hipotesis statistik lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan log inspeksi Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi tenaga tim merata untuk mengejar cacat minor 2% sementara cacat 48% dibiarkan.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Tulang Ikan (Ishikawa 4M+1E) Khusus Foundry</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh kemungkinan penyebab secara terstruktur sebelum mengambil kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan dugaan akar masalah ke dalam Man, Machine, Material, Method, dan Environment.</p>
  <h4>Poin bahasan</h4>
  <p>Man (gaya ramming, skimming), Machine (pin aus, pompa vakum), Material (kadar air, scrap basah), Method (rasio gating, suhu tuang), Environment (kelembapan udara ruang) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ishikawa diagram: peta sebab-akibat visual untuk sesi brainstorming akar cacat [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis satu cacat spesifik di kepala ikan (mis. blowhole di atas inti). 2) Isi kemungkinan penyebab pada tiap cabang. 3) Verifikasi dengan data aktual satu per satu [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk kasus blowhole, cabang Material diisi 'kadar air &gt; 4%', Method diisi 'vent inti tertutup', Environment diisi 'kelembapan ruang simpan inti 85%' [S2]. Latihan: sebutkan cabang yang tepat untuk masalah 'pin pemandu flask aus 2 mm' (jawaban: Machine/Tooling).</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik statistik DoE (Design of Experiments) dibahas di cabang Manajemen Mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Pareto Bab 11.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu dugaan pertama tanpa memverifikasi dengan data lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Metode 5-Why Menuju Akar Masalah yang Dapat Dikendalikan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perbaikan tambal sulam yang hanya mengobati gejala luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rantai sebab-akibat hingga menemukan perubahan SOP atau alat yang permanen.</p>
  <h4>Poin bahasan</h4>
  <p>Melangkah melewati alasan 'kelalaian operator' menuju celah sistem yang memungkinkan kesalahan terjadi [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>5-Why analysis: pertanyaan berulang 'mengapa' hingga akar proses yang bisa dikendalikan ditemukan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari cacat terkonfirmasi. 2) Tanya 'mengapa' secara berbasis bukti fisik. 3) Tetapkan tindakan pencegahan di level akar [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blowhole muncul → (1) inti lembap → (2) disimpan terbuka semalam → (3) pintu oven rusak → (4) tidak ada jadwal cek segel pintu → Akar: tambah cek segel bulanan &amp; rak tertutup [S2]. Latihan: sebutkan perbaikan jangka panjang pada contoh tersebut dibanding hanya memarahi operator (jawaban: memperbaiki pintu oven dan memasang rak simpan kering + checklist bulanan).</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan memaksa harus tepat 5 kali bila akar sudah tercapai di langkah ke-4 atau ke-6.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke umpan balik methoding Buku 32.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengakhiri analisis 5-Why dengan kalimat 'operator kurang teliti'.</p>
  </details>
  <details>
  <summary><h3>D. Uji Coba Terkontrol (Satu Variabel per Waktu)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kebingungan sebab-akibat saat memvalidasi perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang percobaan kecil pada 5–10 cetakan sebelum mengubah seluruh produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Ubah hanya satu parameter kunci (mis. ukuran riser atau kadar air), catat seluruh variabel lain konstan, bandingkan hasil terhadap baseline [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline comparison: membandingkan tingkat cacat batch uji terhadap batch kontrol sebelumnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kunci seluruh parameter lain. 2) Terapkan satu perubahan pada 10 cetakan. 3) Potong/uji dan bandingkan angka cacatnya [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila dari 10 cetakan uji dengan tambahan vent inti reject blowhole turun dari 4/10 menjadi 0/10, perubahan disetujui untuk diterapkan penuh [S2]. Latihan: mengapa mengubah suhu tuang, kadar air, dan ukuran gate serentak pada satu uji buruk bagi diagnosis (jawaban: tidak dapat diketahui faktor mana yang benar-benar memperbaiki atau merusak).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji faktorial multi-variabel penuh berada di luar lingkup buku dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan perbaikan tahan uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti seluruh pola produksi sebelum uji coba skala kecil terbukti.</p>
  </details>
  <details>
  <summary><h3>E. Mengunci Perbaikan ke dalam SOP dan Methoding Sheet</h3></summary>
  <p><strong>Catatan:</strong> Mencegah cacat yang sudah sembuh muncul kembali enam bulan kemudian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbarui dokumen metode Buku 32/33 setelah perbaikan terbukti berhasil.</p>
  <h4>Poin bahasan</h4>
  <p>Pencatatan revisi bernomor (Rev A → Rev B); pelatihan ulang singkat operator; verifikasi ulang pada 3 lot berikutnya [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sustainment: langkah pembakuan dokumen dan audit rutin agar perbaikan tidak luntur [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Perbarui methoding sheet &amp; gambar pola. 2) Simpan arsip foto sebelum–sesudah. 3) Pantau metrik selama 30 hari [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah vent inti ditambah dan reject turun dari 12% ke 1%, tambahkan gambar lokasi vent ke lembar kerja inti Rev B agar tidak terlupakan saat ganti shift [S2]. Latihan: sebutkan satu akibat jika perbaikan hanya disampaikan lisan (jawaban: cacat akan kembali saat operator baru bertugas atau beberapa bulan kemudian).</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem kontrol dokumen ISO penuh berada di cabang Manajemen Mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus perbaikan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Merayakan turunnya reject minggu ini tanpa memperbarui SOP atau methoding sheet.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Studi Kasus Diagnosis Cacat Terpadu</h2></summary>
<p><strong>Catatan:</strong> Menerapkan alur identifikasi, pemotongan sampel, akar masalah, dan pencegahan pada empat kasus nyata.</p>
  <details>
  <summary><h3>A. Kasus 1: Rumah Pompa Bocor saat Uji Tekan</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis rembesan halus di sambungan bos flens dengan dinding volute.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan bocor akibat porositas susut vs core shift vs inklusi terak.</p>
  <h4>Poin bahasan</h4>
  <p>Dinding 10 mm bertemu bos 28 mm; hasil uji tekan 6 bar merembes di dekat bos; pemotongan mengungkap spons interdendritik tajam [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hot-spot leakage: rembesan fluida menembus jaringan pori susut di pertemuan tebal–tipis [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai titik gelembung uji tekan. 2) Potong melintang titik bocor. 3) Konfirmasi morfologi spons → tambah chill/riser dan fillet transisi [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasangan chill besi di sisi bawah bos menghilangkan porositas sehingga tingkat lulus uji tekan melonjak dari 78% menjadi 98% [S2]. Latihan: hitung kenaikan poin persen kelulusan uji tekan tersebut (jawaban: $+20$ poin persen).</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur uji tekan air rinci di Buku 33 Bab 13.D.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 2, 9, dan 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyuruh operator memoles lem sealant pada setiap rumah pompa bocor.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Blowhole Berulang di Atas Inti Blok Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri cacat rongga bulat mulus berulang pada kuadran atas benda cor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dampak kelembapan inti dan saluran ventilasi tersumbat.</p>
  <h4>Poin bahasan</h4>
  <p>Pori bulat mengilap diameter 5–10 mm tepat di atas sisi inti; tidak ditemukan di sisi bawah maupun di coran tanpa inti [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Localized gas trap: gelembung gas terjebak saat naik dan membeku di kulit atas rongga [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek defect heat map (terkumpul di atas inti). 2) Cek kekeringan inti dan jalur vent. 3) Buka saluran vent hingga menembus keluar cope [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 18 dari 200 blok mengalami blowhole (9%); setelah jalur vent dibuka ulang dan inti dipanggang kering, reject turun menjadi 2/200 (1%) [S2]. Latihan: hitung penurunan tingkat reject absolut dan jumlah unit diselamatkan per 200 blok (jawaban: turun 8 poin persen, 16 blok terselamatkan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas formula kimia binder inti.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 3 dan 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah jenis paduan logam padahal masalah berada pada kelembapan dan ventilasi inti.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Cold Shut &amp; Misrun pada Tutup Aluminium Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menangani garis sambung dingin di tengah komponen die casting 1,5 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan temperatur die dingin dan jeda fase fast shot dengan kegagalan isi.</p>
  <h4>Poin bahasan</h4>
  <p>Tampak garis halus memotong antara dua cabang aliran terjauh; terjadi paling sering pada 15 shot pertama setiap pagi [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cold-die startup defect: reject awal akibat die belum mencapai keseimbangan termal [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek waktu terjadinya reject (pola pagi hari!). 2) Panaskan die lebih merata sebelum produksi. 3) Cek kebersihan overflow di pertemuan aliran [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memperpanjang pemanasan awal (preheating) 15 menit hingga suhu permukaan die mencapai $200\ ^\circ\text{C}$ memangkas reject pagi dari 14 unit menjadi 2 unit/shift [S3]. Latihan: bila 1 unit bernilai Rp 60.000, berapa penghematan per shift (jawaban: Rp 720.000/shift).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan termal die rinci berada di Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 4 dan 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutak-atik kecepatan plunger permanen hanya karena melihat reject pada shot dingin pagi hari.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Retak Panas di Sudut Tajam Rangka Baja</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan sobekan bergerigi gelap yang muncul di sudut persimpangan flens.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan pelemasan cetakan inti dan penambahan fillet sudut.</p>
  <h4>Poin bahasan</h4>
  <p>Baja cor ($s = 2\%$); jarak antar-flens 400 mm terkunci inti resin keras; sudut dalam $r = 1$ mm; patahan gelap berkarat [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Restrained contraction: pemendekan termal yang dihalangi inti keras pada sudut konsentrasi tegangan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Konfirmasi oksidasi gelap pada patahan (hot tear). 2) Naikkan fillet sudut menjadi $0{,}5\,T$. 3) Kurangi kekerasan inti di zona penyusutan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak 400 mm baja menyusut 8 mm; setelah sudut diberi fillet $r = 10$ mm dan inti diberi celah kolapsibilitas, reject retak panas turun dari 22% ke 0% [S2]. Latihan: hitung besar kontraksi bila jarak antar-flens adalah 500 mm dengan $s = 2\%$ (jawaban: 10 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Metalurgi sulfur/fosfor pemicu hot shortness dirujuk ke Ilmu dan Rekayasa Material.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 6 dan 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menambal retak panas dengan las elektroda tanpa mengubah radius sudut.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Pola Diagnosis Keempat Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri kunci agar pembaca cepat mencocokkan gejala lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan lokasi, tekstur, dan langkah perbaikan pertama dari keempat kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Susut = spons kasar di hot spot; Blowhole = bulat halus di atas inti; Cold shut = garis halus di pertemuan aliran; Hot tear = sobekan gelap di sudut terkunci [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagnostic fingerprint: sidik jari visual unik tiap cacat utama pengecoran [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ringkasan empat ciri ini sebagai langkah penyaringan awal saat menerima laporan reject [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari satu foto makro retak bergerigi gelap di sudut $r = 0$, dugaan pertama langsung mengarah ke hot tear (bukan cold shut atau susut) [S2]. Latihan: jika ditemukan rongga bulat mengilap tepat di bawah kulit atas di atas inti, cacat mana yang paling cocok (jawaban: blowhole/gas).</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi lanjutan tetap mengikuti alur Bab 10 bila komponen kritis.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis seluruh Bab 2–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan satu solusi tunggal (mis. menaikkan suhu tuang) untuk semua jenis cacat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Pencegahan Cacat Lewat Desain dan Kontrol Proses</h2></summary>
<p><strong>Catatan:</strong> Membalik pendekatan dari 'membuang barang gagal' menjadi 'mencegah cacat sebelum lahir'.</p>
  <details>
  <summary><h3>A. Lima Aturan Emas Pencegahan dari Sisi Desain Produk</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan DFM yang langsung memangkas peluang lahirnya cacat cor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa gambar produk terhadap lima kriteria pencegahan dasar.</p>
  <h4>Poin bahasan</h4>
  <p>1) Dinding seragam; 2) Fillet proporsional; 3) Hindari simpang X masif; 4) Sediakan draft memadai; 5) Pastikan jalur pencatuan menuju bagian tebal [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Design-out defects: menghilangkan akar geometri cacat sejak tahap gambar CAD [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau 5 kriteria ini bersama foundry sebelum menyetujui pembuatan pola atau die [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memodifikasi persimpangan X menjadi dua simpang T berjarak menurunkan diameter lingkaran panas dari 17 mm ke 12 mm dan mencegah porositas susut [S3]. Latihan: sebutkan dua cacat yang langsung berkurang jika sudut tajam diberi fillet cukup (jawaban: hot tear dan erosi pasir).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis kekuatan beban elemen mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Tautan kembali ke Buku 32 Bab 14 dan Buku 33 Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan gambar CAD masuk ke produksi tanpa tinjauan pencegahan cacat.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Gerbang Kendali Proses di Lantai Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan pemeriksaan tepat sebelum titik yang tak bisa dibatalkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan tiga titik kontrol: Pra-Tuang, Saat Tuang, dan Pasca-Shakeout.</p>
  <h4>Poin bahasan</h4>
  <p>Gerbang 1 (Pasir/Inti kering &amp; klem); Gerbang 2 (Suhu tuang &amp; skimming kontinu); Gerbang 3 (Inspeksi visual dini sebelum bubut) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Error-proofing gate: pemeriksaan cepat pencegahan cacat sebelum nilai tambah berikutnya masuk [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahan aliran ke gerbang berikutnya jika satu syarat kritis gagal (mis. suhu di bawah batas minimum) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menahan ladle $25\ ^\circ\text{C}$ terlalu dingin di Gerbang 2 menghindarkan 10 cetakan dari misrun massal [S2]. Latihan: sebutkan satu item wajib di Gerbang 1 untuk mencegah flash dan run-out (jawaban: kelengkapan pemberat/klem pada flask).</p>
  <h4>Batas Cakupan</h4>
  <p>Disesuaikan dengan ukuran dan jenis tungku bengkel.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 34 ke Buku 32 Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh inspeksi hanya di gerbang akhir setelah pemesinan selesai.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan 10 Aturan Campbell untuk Coran Andal (Tingkat Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan intisari prinsip rekayasa logam cair modern secara praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara singkat mengapa pengisian tenang dan leburan bersih menurunkan hampir semua cacat.</p>
  <h4>Poin bahasan</h4>
  <p>Leburan bersih, hindari kecepatan kritis turbulen, jangan hentikan/balikkan aliran, cegah gelembung, cegah semburan inti, hindari susut, kendalikan segregasi, tekan tegangan sisa, dan tetapkan datum [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Campbell's 10 Rules: sepuluh kaidah desain sistem pengecoran untuk meminimalkan bifilm dan cacat internal [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar ringkas ini sebagai audit kesehatan sistem gating pada komponen baru [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menerapkan aturan hindari kecepatan kritis ($\le 0{,}5\text{ m/s}$) dan bottom-gating secara serentak menekan oksida bifilm dan erosi pasir [S1]. Latihan: sebutkan satu aturan yang secara khusus bertujuan mencegah core blow (jawaban: cegah gelembung/semburan gas dari inti dengan pengeringan dan ventilasi memadai).</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan metalurgi penuh berada di rujukan asli [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Benang merah Buku 32, 33, dan 34.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan prinsip aliran tenang saat menggambar saluran tuang komponen aluminium.</p>
  </details>
  <details>
  <summary><h3>D. Pelatihan Operator dan Budaya Pelaporan Dini</h3></summary>
  <p><strong>Catatan:</strong> Memastikan masalah kecil segera diketahui tanpa takut disalahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun kebiasaan mencatat cacat aktual secara jujur tiap shift.</p>
  <h4>Poin bahasan</h4>
  <p>Poster foto cacat di dinding lantai kerja; pelaporan anomali suhu/pasir secara instan; rapat tinjau reject mingguan 15 menit [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Visual factory board: papan ringkas berisi foto contoh cacat dan target reject mingguan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang foto 6 cacat utama beserta label benarnya. 2) Catat reject apa adanya. 3) Diskusikan 1 masalah teratas setiap minggu [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: papan visual membantu operator shift malam langsung membedakan cold shut dari retak panas sehingga laporan Pareto makin akurat [S2]. Latihan: sebutkan satu akibat jika operator takut melaporkan produk cacat (jawaban: produk gagal disembunyikan/dibuang diam-diam dan akar masalah tidak pernah diperbaiki).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori psikologi organisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Pendukung berkelanjutan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan pekerja atas cacat akibat desain cetakan atau peralatan yang aus.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Tren Scrap Rate untuk Deteksi Pergeseran Dini</h3></summary>
  <p><strong>Catatan:</strong> Menangkap lonjakan cacat sebelum berubah menjadi krisis pengiriman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan memplot persentase reject mingguan terhadap batas peringatan.</p>
  <h4>Poin bahasan</h4>
  <p>Garis target (mis. $\le 4\%$) dan batas peringatan ($&gt; 6\%$); bila 2 minggu berturut-turut melampaui batas peringatan, aktifkan investigasi Bab 11 [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Scrap trend trigger: ambang lonjakan persentase reject yang otomatis memicu evaluasi metode [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $r = (\text{gagal}/\text{total}) \times 100\%$ tiap minggu. 2) Pisahkan per jenis cacat. 3) Eskalasi bila menembus ambang [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: minggu 1: 3,0%, minggu 2: 3,5%, minggu 3: 6,2%, minggu 4: 7,0% → memicu investigasi sebelum pengiriman bulan berikutnya [S2]. Latihan: hitung scrap rate jika minggu ke-5 terdapat 12 gagal dari 240 unit (jawaban: $5{,}0\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bagan kendali statistik p-chart formal dibahas di cabang Manajemen Mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke KPI Buku 32 Bab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru menghitung reject setahun sekali saat audit keuangan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Kartu Referensi Cepat Diagnosis Cacat (Troubleshooting Guide)</h2></summary>
<p><strong>Catatan:</strong> Menyediakan tabel pencarian cepat berdasarkan gejala visual menuju penyebab paling mungkin dan solusi.</p>
  <details>
  <summary><h3>A. Panduan Cepat: Rongga dan Lubang (Susut vs Gas)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan dalam 30 detik apakah lubang berasal dari defisit cair atau gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan pasangan ciri dinding kasar/halus dan lokasi sebagai pembeda utama.</p>
  <h4>Poin bahasan</h4>
  <p>Kasar/dendritik + hot spot = susut; Bulat halus + dekat inti = blowhole inti; Bintik halus merata = gas terlarut logam; Tonjolan kulit HPDC = blister [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Symptom-to-action table: pemetaan langsung ciri fisik ke langkah perbaikan pertama [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Amati dinding rongga dengan lup $10\times$. 2) Tandai lokasi. 3) Eksekusi 1 perbaikan paling mungkin [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rongga bulat mengilap 6 mm hanya di sisi atas dekat inti mengarah ke cek pengeringan dan ventilasi inti [S2]. Latihan: jika ditemukan rongga tajam berspons di pusat bos tebal, perbaikan pertama apa yang dipilih (jawaban: tambah modulus riser/chill atau kurangi tebal bos).</p>
  <h4>Batas Cakupan</h4>
  <p>Konfirmasi internal tebal tetap memakai RT/UT di Buku 49.</p>
  <h4>Keterkaitan</h4>
  <p>Ringkasan operasional Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak penyebab tanpa melihat tekstur dinding dalam rongga.</p>
  </details>
  <details>
  <summary><h3>B. Panduan Cepat: Garis, Sobekan, dan Retak</h3></summary>
  <p><strong>Catatan:</strong> Membedakan cold shut, retak panas, retak dingin, dan jejak heat checking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih tindakan perbaikan tepat dari bentuk dan warna garis permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Tepi halus membulat = cold shut; Bergerigi gelap = hot tear; Lurus cerah = cold crack; Jaring timbul berulang = heat checking die [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Edge &amp; color cue: petunjuk tepi dan warna oksidasi untuk menentukan suhu lahirnya cacat [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah berupa celah ke dalam atau tonjolan ke luar. 2) Cek apakah bertepi halus atau bergerigi. 3) Cek warna permukaan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis gelap bergerigi di sudut siku $r = 0$ langsung teridentifikasi sebagai retak panas, bukan cold shut [S2]. Latihan: bila garis berupa tonjolan tipis berpola jaring di lokasi persis sama pada setiap shot HPDC, apa namanya (jawaban: heat checking imprint).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi kedalaman retak kritis wajib dirujuk ke PT/MT Buku 49.</p>
  <h4>Keterkaitan</h4>
  <p>Ringkasan operasional Bab 4, 6, dan 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelompokkan semua garis sebagai 'retak' tanpa mengecek apakah berupa tonjolan atau lipatan.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Cepat: Benda Asing dan Cacat Permukaan Pasir</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi terak, pasir, penetrasi, scab, dan veining.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengarahkan koreksi ke ladle, pasir, atau sistem gating secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Kaca gelap rapuh di atas = terak; Pasir kasar di depan gate = erosi; Pasir lepas di dasar = loose sand; Kerak campur logam = penetrasi; Sirip tipis di lubang inti = veining [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Surface defect cue: lokasi relatif terhadap ingate dan inti menentukan mekanisme pembentuk [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah cacat melekat kuat atau mudah lepas. 2) Cek jaraknya dari ingate. 3) Tindak lanjuti ke sumber ladle/pasir/inti [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: butiran pasir keras terjebak di dinding tepat di seberang ingate → erosi pasir (cek kecepatan ingate dan kekuatan pasir) [S2]. Latihan: jika sirip tipis muncul hanya di dinding dalam rongga inti, apa nama cacatnya (jawaban: veining).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kimia inklusi mikro berada di rumpun Pengujian Material.</p>
  <h4>Keterkaitan</h4>
  <p>Ringkasan operasional Bab 5 dan 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan waktu gerinda tanpa memeriksa sumber terak atau pasir.</p>
  </details>
  <details>
  <summary><h3>D. Panduan Cepat: Ketidaksesuaian Bentuk dan Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menangani mismatch, core shift, swell, sink mark, dan warping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan penyimpangan bentuk ke akurasi perkakas atau gaya hidrostatik.</p>
  <h4>Poin bahasan</h4>
  <p>Geser di parting line = mismatch; Dinding tak simetris = core shift; Massa naik lokal = swell; Cekungan mulus = sink mark; Pelat bengkok = warping [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensional cue: pengukuran kaliper dan timbangan mengungkap masalah perkakas sejak awal [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Timbang massa benda cor. 2) Ukur simetri dinding di kedua sisi. 3) Cek pin flask, pemberat, atau dudukan inti [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kenaikan massa coran 7% disertai dinding bawah menonjol mengarah langsung ke mold swell akibat pemadatan rendah [S2]. Latihan: jika satu sisi flens bergeser 2 mm terhadap sisi lawannya di garis pisah, komponen perkakas mana yang pertama dicek (jawaban: pin dan bushing pemandu flask/die).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran CMM penuh berada di cabang Metrologi.</p>
  <h4>Keterkaitan</h4>
  <p>Ringkasan operasional Bab 2.E, 6.D, dan 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ulang program CNC untuk mengejar pergeseran yang berubah-ubah tiap cetakan.</p>
  </details>
  <details>
  <summary><h3>E. Panduan Cepat: Urutan Eskalasi dari Visual ke Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Merangkum jalur pengambilan keputusan ketika cacat belum terselesaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih apakah cukup diperbaiki di lantai, butuh NDT Buku 49, atau butuh lab material.</p>
  <h4>Poin bahasan</h4>
  <p>Level 1: jelas secara visual (selesaikan via Buku 32–34); Level 2: butuh deteksi dalam/halus (Buku 49); Level 3: butuh komposisi/mikrostruktur (Pengujian Material) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Escalation ladder: tiga tingkat kedalaman investigasi cacat berdasarkan kompleksitas bukti [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu mulai dari Level 1 yang cepat dan murah sebelum naik ke Level 2 atau Level 3 [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sirip flash selesai di Level 1; kecurigaan porositas dalam rumah tekan naik ke Level 2 (RT Buku 49); identifikasi inklusi asing keras naik ke Level 3 (EDS lab) [S2]. Latihan: di level mana pemeriksaan blowhole permukaan dengan memotong sampel termasuk (jawaban: Level 1 di lantai/bengkel).</p>
  <h4>Batas Cakupan</h4>
  <p>Menghormati batas cakupan antar-buku seri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian panduan praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membayar uji laboratorium mahal sebelum mengecek log pasir atau suhu tuang.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Latihan Identifikasi dan Analisis Kasus</h2></summary>
<p><strong>Catatan:</strong> Memberikan lima soal kasus pendek agar pembaca terbiasa mendiagnosis cacat secara mandiri.</p>
  <details>
  <summary><h3>A. Latihan 1: Klasifikasi Indikasi Linier vs Bulat</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengukuran sederhana sesuai kaidah penerimaan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rasio $L/W$ dan status empat indikasi permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Batas klasifikasi linier $L/W &gt; 3$; pada zona kritis indikasi linier langsung dicurigai retak/cold shut [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aspect ratio ($L/W$): perbandingan panjang terhadap lebar indikasi [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $L/W$ tiap indikasi lalu putuskan kategori bulat atau linier [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: indikasi 1 ($9 \times 2$ mm) → $L/W = 4{,}5 &gt; 3$ (linier). Latihan: klasifikasikan indikasi 2 ($5 \times 2$ mm) dan indikasi 3 ($7 \times 1{,}5$ mm) (jawaban: indikasi 2 bulat $2{,}5$; indikasi 3 linier $4{,}67$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penilaian radiografi akhir tetap mengacu film referensi ASTM E446.</p>
  <h4>Keterkaitan</h4>
  <p>Pengujian praktis Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lebar saat menilai bahaya sebuah indikasi.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Menyusun Prioritas Pareto dari Data Reject</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan dua fokus perbaikan utama dari catatan 30 hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung persentase tiap cacat dan urutan kumulatifnya.</p>
  <h4>Poin bahasan</h4>
  <p>Data reject total 200 unit: gas 70, susut 60, misrun 30, terak 20, mismatch 14, lainnya 6 [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cumulative share: penjumlahan persen dari kategori terbesar ke terkecil [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan menurun → hitung persen → hitung kumulatif → pilih kategori hingga sekitar 80% [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gas $70/200 = 35\%$, susut $60/200 = 30\%$ (kumulatif $65\%$) [S3]. Latihan: berapa persen kumulatif bila misrun ditambahkan (jawaban: $65\% + 15\% = 80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pertimbangkan juga biaya per unit jika harga reject tidak seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Pengujian praktis Bab 11.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai proyek perbaikan dari mismatch (7%) sambil membiarkan gas dan susut (65%).</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Diagnosa Foto Deskriptif dari Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Melatih penalaran dari deskripsi gejala tertulis menjadi hipotesis utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan nama cacat dan satu tindakan perbaikan pertama dari tiga deskripsi.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus A: tepi membulat tidak terisi di rusuk tipis; Kasus B: pori bergerigi tajam di tengah bos tebal; Kasus C: sirip tipis sepanjang garis pisah luar [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hypothesis-first diagnosis: merumuskan dugaan paling mungkin sebelum menguji bukti lanjutan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan tiap deskripsi terhadap sidik jari visual Bab 14 [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kasus A adalah misrun → cek suhu tuang dan ventilasi ujung [S2]. Latihan: tentukan nama cacat dan perbaikan pertama untuk Kasus B dan C (jawaban: B = shrinkage porosity → tambah riser/chill; C = flash → perbaiki klem/pemberat dan kerataan parting line).</p>
  <h4>Batas Cakupan</h4>
  <p>Di lapangan wajib dilengkapi foto berskala dan pemeriksaan langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Pengujian praktis Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur perbaikan flash ke masalah misrun.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Menghitung Dampak Kerugian Deteksi Terlambat</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembuktian nilai ekonomi inspeksi dini di foundry.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penghematan rupiah bila cacat tertahan sebelum masuk mesin CNC.</p>
  <h4>Poin bahasan</h4>
  <p>Coran mentah Rp 200.000; ongkos CNC Rp 180.000; 30 unit gagal karena blowhole tersembunyi [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Avoided processing cost: biaya nilai tambah yang berhasil diselamatkan lewat deteksi hulu [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan jumlah unit cacat dengan biaya CNC yang terhindar bila tertahan sebelum pemesinan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila seluruh 30 unit lolos ke CNC lalu baru ditolak, kerugian tambahan $= 30 \times \text{Rp } 180.000 = \text{Rp } 5{,}4\text{ jt}$ [S3]. Latihan: berapa total kerugian bahan+CNC pada 30 unit tersebut (jawaban: $30 \times \text{Rp } 380.000 = \text{Rp } 11{,}4\text{ jt}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum termasuk biaya pengiriman balik atau denda keterlambatan.</p>
  <h4>Keterkaitan</h4>
  <p>Pengujian praktis Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai inspeksi awal hanya sebagai beban biaya tanpa menghitung kerugian CNC yang dicegah.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Menentukan Rujukan Uji NDT (Buku 49)</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemilihan metode uji tepat berdasarkan bahan dan lokasi cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara VT, PT, MT, UT, dan RT pada tiga komponen berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen 1: retak permukaan baja karbon; Komponen 2: pori internal coran aluminium; Komponen 3: retak permukaan coran aluminium [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Material-location matching: pemilihan NDT ditentukan sifat magnetik bahan dan kedalaman cacat [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan permukaan vs dalam → cek feromagnetik vs non-feromagnetik → pilih metode [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Komponen 1 (baja feromagnetik, permukaan) dapat diperiksa cepat dengan MT (atau PT) [S3]. Latihan: pilih metode paling tepat untuk Komponen 2 dan Komponen 3 (jawaban: Komponen 2 = RT/UT untuk internal; Komponen 3 = PT karena non-magnetik dan permukaan).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail parameter penyinaran dan sensitivitas ada di Buku 49.</p>
  <h4>Keterkaitan</h4>
  <p>Pengujian praktis Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih MT untuk komponen aluminium non-magnetik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Dokumentasi Mutu dan Templat Laporan Cacat</h2></summary>
<p><strong>Catatan:</strong> Menyediakan format ringkas agar pelaporan, investigasi, dan audit ulang berjalan rapi.</p>
  <details>
  <summary><h3>A. Format Laporan Ketidaksesuaian (NCR) Satu Halaman</h3></summary>
  <p><strong>Catatan:</strong> Membakukan data wajib setiap kali ditemukan lot coran gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis NCR yang lengkap dan mudah ditindaklanjuti tanpa ambigu.</p>
  <h4>Poin bahasan</h4>
  <p>Isi minimum: nomor barang, nomor heat/lot, jumlah diperiksa vs gagal, jenis cacat, zona (A/B/C), foto berskala, disposisi sementara, dan penanggung jawab [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NCR (Non-Conformance Report): dokumen resmi pencatat ketidaksesuaian mutu [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis fakta terukur tanpa opini. 2) Lampirkan foto skala. 3) Tetapkan batas waktu tindak lanjut [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: NCR mencatat 6/40 unit gagal (15%), Kategori blowhole, Zona A, Heat #H24-09, status karantina [S2]. Latihan: sebutkan satu data wajib yang membuat NCR bisa dilacak kembali ke tungku (jawaban: nomor heat/batch peleburan dan tanggal tuang).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti perangkat lunak e-QMS pabrik besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang arsip mutu Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis deskripsi kabur 'barang jelek, banyak lubang' tanpa jumlah atau nomor heat.</p>
  </details>
  <details>
  <summary><h3>B. Templat Log Disposisi dan Persetujuan Repair</h3></summary>
  <p><strong>Catatan:</strong> Mencegah produk perbaikan lolos tanpa catatan teknis dan jejak persetujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merekam hasil uji ulang pasca-repair sebelum pengiriman.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: nomor NCR, jenis tindakan (rework/repair/scrap), pemberi izin, bukti uji ulang (mis. uji tekan/PT), dan tanggal tutup [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Closure verification: bukti uji ulang yang menutup satu laporan NCR [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan ubah status lot menjadi 'siap kirim' sebelum kolom bukti uji ulang terisi dan ditandatangani [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lot rumah pompa yang di-impregnasi resin wajib dilampiri hasil uji tekan 6 bar ulang 100% sebelum status ditutup [S2]. Latihan: sebutkan siapa yang berwenang menyetujui repair komponen Zona A (jawaban: tim desain/MRB atau pelanggan sesuai kontrak).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengikuti prosedur mutu pelanggan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim barang repair tanpa tanda uji ulang tertulis.</p>
  </details>
  <details>
  <summary><h3>C. Templat Laporan Ringkas Akar Masalah (8D Sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan temuan tim lintas fungsi ke satu lembar pembelajaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengisi langkah containment, akar masalah, tindakan korektif, dan pencegahan berulang.</p>
  <h4>Poin bahasan</h4>
  <p>Versi ringkas: gejala → pengamanan stok → bukti akar masalah → uji coba 10 cetakan → pembakuan SOP → verifikasi 30 hari [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Corrective vs preventive action: tindakan menghilangkan penyebab saat ini vs mencegah kejadian serupa di produk lain [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tutup kebocoran stok dulu. 2) Buktikan akar lewat data. 3) Terapkan pelajaran ke komponen serupa lain [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah perbaikan vent inti berhasil pada Rumah Pompa A, periksa juga Rumah Pompa B yang memakai pola inti serupa (pencegahan lintas produk) [S2]. Latihan: mengapa containment harus dilakukan sebelum investigasi akar selesai (jawaban: agar barang cacat yang sudah telanjur dibuat tidak terlanjur dikirim ke pelanggan).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar 8D otomotif penuh dibahas di cabang Manajemen Mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghimpun seluruh Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi dokumen 8D hanya untuk formalitas audit tanpa memverifikasi hasil di lapangan.</p>
  </details>
  <details>
  <summary><h3>D. Arsip Foto Referensi Internal (Casting Defect Atlas)</h3></summary>
  <p><strong>Catatan:</strong> Membangun katalog foto asli bengkel sendiri dari pengalaman nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun koleksi foto yang selalu dibandingkan ulang saat pelatihan operator baru.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap halaman atlas memuat foto makro, foto potongan silang, nama baku, akar terbukti, dan nomor methoding revisi [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Internal defect atlas: pustaka visual khusus produk dan paduan yang diproduksi perusahaan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambahkan satu halaman baru setiap kasus besar tuntas. 2) Kelompokkan per 7 keluarga cacat Bab 1. 3) Gunakan saat briefing operator [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 20 halaman atlas lokal lebih cepat dipahami operator dibanding 100 foto buku teks asing karena memperlihatkan warna paduan dan pola nyata bengkel [S2]. Latihan: sebutkan dua komponen wajib di setiap halaman atlas internal (jawaban: foto berskala permukaan/potongan dan ringkasan akar masalah + solusinya).</p>
  <h4>Batas Cakupan</h4>
  <p>Jaga kerahasiaan gambar produk pelanggan bila diperlukan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pelatihan Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan foto cacat di ponsel pribadi tanpa label hingga hilang.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Audit Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan bukti dokumen yang paling sering diminta saat kunjungan audit mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keterlacakan dari sertifikat logam hingga hasil uji akhir.</p>
  <h4>Poin bahasan</h4>
  <p>5 bukti utama: log pasir/parameter proses, catatan heat, daftar NCR &amp; penutupan, limit sample terbaru, dan bukti kalibrasi alat ukur/termokopel [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Traceability audit: penelusuran satu unit acak ke seluruh riwayat pembuatannya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan simulasi telusur 1 komponen secara acak setiap kuartal untuk memastikan tidak ada rantai putus [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: auditor memilih 1 rumah pompa jadi → tim dalam 5 menit menunjukkan heat #H24-09, suhu tuang $1.375\ ^\circ\text{C}$, hasil VT lulus, dan uji tekan 6 bar lulus [S2]. Latihan: sebutkan satu alat penting di lantai tuang yang wajib dikalibrasi berkala (jawaban: termokopel pengukur suhu tuang atau timbangan/pressure gauge uji bocor).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan persiapan sertifikasi ISO 9001 resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup operasional dokumentasi mutu.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru mencari catatan suhu dan heat sehari sebelum auditor datang.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Glosarium Ringkas dan Padanan Istilah Cacat</h2></summary>
<p><strong>Catatan:</strong> Menyatukan istilah Indonesia dan Inggris industri yang sering muncul pada laporan mutu dan standar.</p>
  <details>
  <summary><h3>A. Padanan Istilah Rongga Susut dan Gas</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan penyebutan antara lantai produksi, insinyur desain, dan dokumen ASTM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan istilah serupa agar tidak salah diagnosis dalam rapat lintas tim.</p>
  <h4>Poin bahasan</h4>
  <p>Shrinkage cavity (rongga susut makro), spongy/micro-porosity (porositas susut spons), centerline shrinkage (susut sumbu tengah), blowhole (rongga gas besar), pinhole (pori jarum), blister (lepuh gas) [S1][S2][S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terminology alignment: keseragaman istilah pada gambar, NCR, dan RFQ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cantumkan istilah Inggris dalam kurung bila berkomunikasi dengan pemasok/auditor internasional [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membedakan blowhole (gas tunggal besar) dari pinhole (banyak gas mikro tersebar) mencegah salah pilih solusi [S2]. Latihan: padanan Inggris untuk 'rongga susut sumbu tengah' adalah apa (jawaban: centerline shrinkage).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup istilah cacat las.</p>
  <h4>Keterkaitan</h4>
  <p>Referensi cepat seluruh Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut semua jenis rongga di dalam laporan hanya dengan satu kata 'porositas'.</p>
  </details>
  <details>
  <summary><h3>B. Padanan Istilah Aliran, Inklusi, dan Retak</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan penamaan untuk kegagalan isi, benda asing, dan sobekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan istilah tepat saat mengutip kategori ASTM E446.</p>
  <h4>Poin bahasan</h4>
  <p>Misrun (kurang isi), cold shut (sambungan dingin), slag/dross inclusion (inklusi terak), sand wash (erosi pasir), bifilm (film oksida lipat), hot tear (retak panas), cold crack (retak dingin) [S1][S2][S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Consistent labeling: penamaan baku yang mempermudah penghitungan Pareto [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar istilah tetap di dropdown laporan NCR [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memisahkan hot tear (Kategori E) dari cold crack (Kategori D) wajib dilakukan sesuai ASTM E446 [S4]. Latihan: apa padanan Inggris untuk 'sambungan dingin' (jawaban: cold shut).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar rujukan berbeda dapat memakai singkatan lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Referensi cepat Bab 4–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'retak' untuk garis lipatan cold shut.</p>
  </details>
  <details>
  <summary><h3>C. Padanan Istilah Cetakan, Dimensi, dan Die Casting</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi kosakata teknis pengecoran pasir dan cetakan baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali istilah khusus lapangan pada kedua keluarga proses.</p>
  <h4>Poin bahasan</h4>
  <p>Flash/fin (sirip bidang pisah), mismatch (pergeseran cetakan), core shift (geser inti), scab (kelupas pasir ekspansi), rat-tail (alur ekspansi), veining (sirip retak inti), soldering (lengket die), heat checking (retak termal die) [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Process-specific glossary: istilah cacat yang hanya muncul pada jenis cetakan tertentu [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kecocokan istilah dengan prosesnya sebelum menerbitkan laporan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: istilah soldering dan heat checking khusus muncul pada cetakan logam die casting, bukan green sand [S3]. Latihan: sebutkan perbedaan singkat antara veining dan scab (jawaban: veining adalah sirip tipis akibat retak termal inti pasir; scab adalah kerak menonjol akibat terkelupasnya pasir muka saat ekspansi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup istilah cacat rol atau tempa.</p>
  <h4>Keterkaitan</h4>
  <p>Referensi cepat Bab 7–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut semua tonjolan logam tipis sebagai 'flash' tanpa memeriksa apakah itu veining atau heat checking.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan Standar Rujukan yang Sering Disebut</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan nama standar dalam konteks cakupan sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan standar radiografi baja tipis vs tebal dan standar NDT terkait.</p>
  <h4>Poin bahasan</h4>
  <p>ASTM E446 (baja cor $\le 50{,}8$ mm); sebutan sekilas ASTM E186/E280 (baja cor lebih tebal) dan ASTM E155 (aluminium/magnesium); detail pelaksanaan NDT berada di Buku 49 [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Scope check: selalu verifikasi rentang ketebalan dan jenis logam sebelum menerapkan standar [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek jenis paduan. 2) Cek ketebalan dinding maksimum. 3) Verifikasi edisi aktif yang diminta kontrak pelanggan [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: coran aluminium 20 mm tidak dinilai memakai ASTM E446 melainkan dirujuk ke standar radiografi aluminium (mis. ASTM E155) bersama tim Buku 49 [S4]. Latihan: berapa batas tebal maksimum standar ASTM E446 (jawaban: 2 inci atau 50,8 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Selalu konfirmasi edisi standar terbaru di dokumen kontrak.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip nama ASTM E446 secara otomatis untuk segala jenis logam dan ketebalan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Ringkas Verifikasi Penulisan Laporan</h3></summary>
  <p><strong>Catatan:</strong> Lima pertanyaan pengecekan akhir sebelum mengirim analisis cacat ke manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan laporan akurat, terukur, dan terhubung ke tindakan nyata.</p>
  <h4>Poin bahasan</h4>
  <p>1) Apakah ciri fisik diukur dengan angka? 2) Apakah foto berskala dilampirkan? 3) Apakah akar dibedakan dari gejala? 4) Apakah tindakan dicatat di methoding sheet? 5) Apakah rujukan ke Buku 49/Lab sudah jelas? [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Report completeness check: audit mandiri sebelum dokumen disirkulasikan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang kelima poin sebelum menutup tiket investigasi [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan yang memuat foto berskala + potongan silang + uji 10 cetakan langsung disetujui manajer tanpa bolak-balik klarifikasi [S2]. Latihan: sebutkan satu item penting yang sering terlupa saat melampirkan foto cacat (jawaban: skala penggaris dan penandaan lokasi/nomor heat).</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari pengulangan template birokratis.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup referensi cepat Buku 34.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim laporan penuh opini tanpa data hitung dan tanpa foto bukti.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Peta Jalan Penguasaan dan Transisi Rumpun Berikutnya</h2></summary>
<p><strong>Catatan:</strong> Merangkum perjalanan Buku 32–34 dan menghubungkannya dengan buku NDT serta analisis kegagalan.</p>
  <details>
  <summary><h3>A. Urutan Belajar Terpadu Trilogi Pengecoran (Buku 32–33–34)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan pengetahuan proses pasir, presisi/volume, dan diagnosis cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan kembali tiap gejala di Buku 34 ke pilihan proses Buku 32 atau 33.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 32 membangun dasar pasir, pola, gating, riser; Buku 33 membuka presisi &amp; volume; Buku 34 menutup lingkaran umpan balik lewat identifikasi cacat dan pencegahan [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Closed-loop mastery: memahami proses sekaligus cara mendeteksi dan mencegah kegagalannya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kuasai dasar fisika (Buku 32). 2) Bandingkan alternatif volume (Buku 33). 3) Asah kemampuan diagnosis (Buku 34) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah blister pada pelek kendaraan dapat ditelusuri utuh dari pemilihan HPDC vs LPDC (Buku 33) hingga akar gas/semprotan (Buku 34) [S1]. Latihan: bila seorang teknisi ingin merancang ulang ukuran riser blok mesin besi cor, buku mana yang dibuka (jawaban: Buku 32).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup proses pembentukan padat (tempa/rolling).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh trilogi pengecoran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari cacat pengecoran secara terpisah tanpa memahami cara kerja gating dan riser.</p>
  </details>
  <details>
  <summary><h3>B. Kesiapan Melangkah ke Buku 49 (NDT Laboratorium)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bekal yang sudah dimiliki pembaca saat masuk kelas pengujian non-destruktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana pemahaman morfologi cacat mempercepat belajar membaca hasil NDT.</p>
  <h4>Poin bahasan</h4>
  <p>Inspektur yang tahu di mana hot spot berada akan jauh lebih cepat menafsirkan bayangan gelap pada film RT atau pantulan UT di Buku 49 [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Informed NDT interpretation: pembacaan instrumen NDT yang dituntun pengetahuan proses pembuatan benda [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai zona rawan pada gambar sebelum uji NDT. 2) Serahkan informasi jenis paduan dan proses cor ke teknisi Buku 49 [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengetahui bahwa area sambung bos–dinding adalah lokasi rawan susut membantu teknisi UT memfokuskan sudut probe di zona tersebut [S2]. Latihan: informasi proses apa yang sangat membantu teknisi radiografi saat menilai film coran (jawaban: jenis proses cor, paduan, tebal dinding, dan lokasi riser/ingate).</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik kalibrasi blok standar UT/RT tetap dipelajari penuh di Buku 49.</p>
  <h4>Keterkaitan</h4>
  <p>Estafet langsung ke cabang Material dan Metalurgi.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminta teknisi NDT menilai film tanpa memberi tahu jenis logam maupun lokasinya.</p>
  </details>
  <details>
  <summary><h3>C. Sinergi dengan Rumpun Pengujian Material dan Analisis Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas transisi dari cacat manufaktur ke analisis kegagalan layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan benda yang retak saat dipakai harus dikirim ke analisis fraktografi.</p>
  <h4>Poin bahasan</h4>
  <p>Cacat cor (Buku 34) sering menjadi titik awal (crack initiator) bagi retak lelah (fatigue) di lapangan; pembuktian beach marks dilakukan di analisis kegagalan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Crack initiation site: cacat cor mikro/makro tempat retak layanan mulai merambat [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bila kegagalan terjadi di pemakaian lapangan, amankan patahan tanpa disentuh tangan/tergesek. 2) Cek apakah inti retak berawal dari pori/inklusi cor [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: patahan lengan ayun menunjukkan satu pori susut 3 mm tepat di sudut luar yang memicu garis kelelahan (fatigue striations) [S1]. Latihan: mengapa permukaan patahan komponen gagal lapangan tidak boleh dicocokkan ulang dengan saling digesekkan (jawaban: merusak jejak mikro fraktografi yang penting bagi analisis kegagalan).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail fraktografi SEM dan uji lelah berada di rumpun Pengujian Material.</p>
  <h4>Keterkaitan</h4>
  <p>Batas sehat lintas rumpun.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua komponen patah akibat salah beban tanpa memeriksa cacat awal cor.</p>
  </details>
  <details>
  <summary><h3>D. Peran Pemantauan Data untuk Perbaikan Pabrik Modern</h3></summary>
  <p><strong>Catatan:</strong> Gambaran ringkas bagaimana pencatatan cacat berkembang ke pemantauan digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai manfaat sederhana mencatat reject per heat di lembar spreadsheet atau basis data.</p>
  <h4>Poin bahasan</h4>
  <p>Korelasi sederhana antara suhu tuang, kadar air, dan tingkat reject mengungkap pola tersembunyi jauh lebih cepat dari ingatan manusia [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Data-driven foundry: pengambilan keputusan pencegahan berbasis riwayat terukur per heat [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat 5 parameter kunci tiap heat. 2) Hubungkan dengan jumlah reject akhir. 3) Tinjau grafik sederhana tiap akhir bulan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data 60 hari menunjukkan 75% kejadian misrun terjadi saat suhu tuang $&lt; 1.330\ ^\circ\text{C}$ → menetapkan batas tahan tegas $1.350\ ^\circ\text{C}$ [S2]. Latihan: hitung jumlah kejadian misrun tersebut jika total ada 40 kasus dalam 60 hari (jawaban: 30 kasus).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas arsitektur IIoT atau machine learning pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Tautan ringan ke manajemen operasi manufaktur.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumpulkan ribuan baris data produksi tanpa pernah mengaitkannya dengan angka reject.</p>
  </details>
  <details>
  <summary><h3>E. Penutup: Menjadikan Setiap Kegagalan Sumber Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Mengunci pola pikir teknis yang disiplin, jujur pada data, dan berorientasi pencegahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan siklus kenali → buktikan → perbaiki → bakukan pada setiap tantangan pengecoran berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Tidak ada bengkel cor ber-scrap nol selamanya, tetapi setiap cacat yang didiagnosis benar menjadi perbaikan permanen di buku metode [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Continuous improvement loop: siklus belajar tanpa henti dari bukti fisik benda cor [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kenali ciri visual (Bab 1–8). 2) Ukur &amp; petakan (Bab 9–10). 3) Cari akar &amp; uji terkontrol (Bab 11). 4) Bakukan SOP (Bab 16) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menurunkan reject tahunan dari 8% menjadi 3% pada produksi 1.000 ton menghemat 50 ton peleburan ulang beserta biaya fettling dan energi [S2]. Latihan: hitung penghematan biaya logam langsung bila biaya lebur &amp; rugi per ton Rp 15 jt untuk 50 ton (jawaban: Rp 750 jt/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup seluruh isi Buku 34.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 34 dengan rapi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memandang laporan cacat sebagai kegagalan pribadi alih-alih peluang menyempurnakan proses.</p>
  </details>
</details>
