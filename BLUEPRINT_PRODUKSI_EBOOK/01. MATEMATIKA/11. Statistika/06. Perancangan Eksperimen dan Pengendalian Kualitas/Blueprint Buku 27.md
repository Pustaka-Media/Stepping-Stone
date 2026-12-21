<h1>Pengendalian Kualitas Statistika</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> pengendalian kualitas statistika (<em>statistical process control</em>) &mdash; landasan variasi proses, peta kendali variabel ($\bar{X}$, $R$, $S$, $I\text{-MR}$), peta kendali atribut ($p$, $np$, $c$, $u$), aturan pola abnormal, analisis kapabilitas ($C_p$, $C_{pk}$, $C_{pm}$, $P_p$, $P_{pk}$), kurva OC dan ARL, penerapan kasus lini pengisian botol serta pengemasan, dan pengantar peta bermemori (CUSUM dan EWMA) pada tingkat pengantar hingga menengah terapan. Rancangan eksperimen faktorial dan optimasi permukaan respons (Buku 24&ndash;26), pemodelan deret waktu lanjut (Buku 34), serta peta multivariat tidak dicakup penuh di buku ini.</p>

<h2>Pustaka Utama</h2>
<ul>
  <li><strong>[S1]</strong> Montgomery, D. C. (2019). <em>Introduction to Statistical Quality Control</em> (8th ed.). Wiley. ISBN 978-1-119-39930-8.</li>
  <li><strong>[S2]</strong> Shewhart, W. A. (1931). <em>Economic Control of Quality of Manufactured Product</em>. D. Van Nostrand Company (reissue ASQC, 1980, ISBN 978-0-87389-076-2).</li>
  <li><strong>[S3]</strong> ISO (2023). <em>ISO 7870-2:2023 &mdash; Control charts &mdash; Part 2: Shewhart control charts</em> (2nd ed., menggantikan ISO 7870-2:2013).</li>
  <li><strong>[S4]</strong> NIST/SEMATECH (2012). <em>e-Handbook of Statistical Methods</em>, Chapter 6: <em>Process or Product Monitoring and Control</em>. https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm</li>
</ul>

<ol>
  <li>Bab 1: Gagasan Pengendalian Kualitas Statistika (5 subbab)</li>
  <li>Bab 2: Ragam Sebab Umum dan Sebab Khusus (5 subbab)</li>
  <li>Bab 3: Peta Kendali Rata-Rata (X̄) (6 subbab)</li>
  <li>Bab 4: Peta Kendali Rentang dan Simpangan Baku (R dan S) (5 subbab)</li>
  <li>Bab 5: Peta Kendali Proporsi Cacat (p dan np) (5 subbab)</li>
  <li>Bab 6: Peta Kendali Cacah Cacat (c dan u) (5 subbab)</li>
  <li>Bab 7: Membaca Pola Tak Wajar pada Peta Kendali (5 subbab)</li>
  <li>Bab 8: Kemampuan Proses (Process Capability) (5 subbab)</li>
  <li>Bab 9: Menghitung Indeks Kemampuan Proses (5 subbab)</li>
  <li>Bab 10: Menentukan Batas Kendali dari Data Operasional (5 subbab)</li>
  <li>Bab 11: Tabel Konstanta Peta Kendali (5 subbab)</li>
  <li>Bab 12: Kesalahan Umum dalam Pengendalian Mutu (5 subbab)</li>
  <li>Bab 13: Latihan Terstruktur Peta Rata-Rata (X̄-R dan X̄-S) (5 subbab)</li>
  <li>Bab 14: Latihan Terstruktur Peta Proporsi dan Cacat Atribut (5 subbab)</li>
  <li>Bab 15: Soal Cerita Pengendalian Pengisian Botol (5 subbab)</li>
  <li>Bab 16: Menaksir dan Meningkatkan Kemampuan Proses (5 subbab)</li>
  <li>Bab 17: Mutu, Kurva OC, ARL, dan Biaya Pemeriksaan (5 subbab)</li>
  <li>Bab 18: Kajian Kasus Peta Kendali Lini Pengemasan (5 subbab)</li>
  <li>Bab 19: Peta Kendali Jumlah Kumulatif (CUSUM) dan EWMA (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan Pengendalian Kualitas Statistika</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan landasan filosofis, sejarah Shewhart, siklus DMAIC, dan peta jalan pengendalian kualitas berbasis data sebelum memasuki peta kendali dan analisis kapabilitas.</p>
  <details>
  <summary><h3>A. Mutu sebagai Kesesuaian dan Pengurangan Variasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan definisi mutu klasik terhadap pengurangan variabilitas di sekitar nilai target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mutu secara operasional sebagai pengurangan variasi yang konsisten dari nilai nominal [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi mutu produk dan jasa (kinerja, keandalan, kesesuaian)</li>
    <li>Hubungan variasi dengan biaya kegagalan internal dan eksternal</li>
    <li>Pergeseran paradigma dari inspeksi akhir menuju pencegahan proses</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai karakteristik mutu $Y$, nilai target nominal $T$, batas spesifikasi bawah $\text{LSL}$, batas spesifikasi atas $\text{USL}$, dan simpangan baku proses $\sigma$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi mutu menggunakan perbandingan jarak rata-rata proses $\mu$ ke target $T$ serta rasio sebaran $6\sigma$ terhadap lebar toleransi $\text{USL}-\text{LSL}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua pemasok poros sama-sama memiliki rata-rata $50{,}0\text{ mm}$ dengan toleransi $49{,}5\text{–}50{,}5\text{ mm}$; pemasok A ($\sigma=0{,}10\text{ mm}$) unggul dibanding B ($\sigma=0{,}25\text{ mm}$). Latihan: hitung porsi di luar toleransi pemasok B pada distribusi normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsep dasar variasi mutu; perhitungan formal indeks $C_p$ dan $C_{pk}$ ditunda ke Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembuka seluruh buku dan terhubung langsung ke Bab 2 (ragam sebab umum dan sebab khusus) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap produk yang sekadar lolos batas spesifikasi otomatis memiliki mutu yang seragam tanpa memedulikan kedekatan ke target.</p>
  </details>
  <details>
  <summary><h3>B. Sejarah Peta Kendali Shewhart dan Evolusi SPC</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri gagasan Walter Shewhart di Bell Laboratories tahun 1924 hingga standar ISO 7870-2:2023.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan rasional historis batas kendali $3\sigma$ serta posisi SPC dalam standar mutu modern [S2][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontribusi Shewhart (1924, 1931) pada konsep kendali ekonomi</li>
    <li>Transisi dari inspeksi 100 persen ke pemantauan statistika berkelanjutan</li>
    <li>Ringkasan kerangka standar ISO 7870-2:2023 untuk peta Shewhart</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kendali atas $\text{UCL}$, garis tengah $\text{CL}$, batas kendali bawah $\text{LCL}$, serta kesalahan tipe I $\alpha$ sebesar kira-kira $0{,}27$ persen pada batas $\pm 3\sigma$ normal [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip keputusan Shewhart: pisahkan fluktuasi acak dari sinyal proses dengan meletakkan batas pada $\mu_w \pm 3\sigma_w$, tempat $w$ adalah statistik sampel [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada batas $\pm 3\sigma$ normal baku, peluang alarm palsu per titik ialah $2\Phi(-3)=0{,}0027$ (sekitar $1$ per $370$ subgrup). Latihan: hitung peluang alarm palsu jika batas dipersempit menjadi $\pm 2\sigma$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sejarah rinci manajemen mutu total (TQM) non-statistika di luar kebutuhan pemahaman SPC.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1A menuju pemilahan variasi proses pada Bab 2 dan kerangka standar di Bab 11 [S2][S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa batas $\pm 3\sigma$ dipilih karena selalu menjamin tingkat $\alpha=0{,}0027$ untuk data non-normal.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik Variabel dan Atribut dalam Proses</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan jenis pengukuran mutu untuk memastikan pemilihan keluarga peta kendali yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan data kontinu variabel dari data diskret atribut beserta implikasi distribusi probabilitasnya [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran kontinu (panjang, massa, waktu, tegangan)</li>
    <li>Data atribut biner (cacat/tidak cacat) dan cacah cacat per unit</li>
    <li>Perbedaan unit cacat (defective) versus ketidaksesuaian (defect)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah variabel $X \in \mathbb{R}$; cacah unit cacat $D \sim \text{Binomial}(n,p)$; cacah ketidaksesuaian $C \sim \text{Poisson}(\lambda)$ [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pemilahan: bila karakteristik dapat diukur pada skala kontinu dan biaya ukur wajar, pilih peta variabel ($\bar{X}\text{-}R$, $\bar{X}\text{-}S$, $I\text{-MR}$); bila hanya dihitung, pilih peta atribut ($p, np, c, u$) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diameter tutup botol ($28{,}0\text{ mm}$) adalah variabel, sedangkan status bocor/tidak bocor adalah atribut biner dan jumlah goresan per botol adalah cacah cacat. Latihan: klasifikasikan lima karakteristik mutu layanan pengiriman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan citra inspeksi otomatis atau sensor IoT secara perangkat keras.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi pemilihan peta di Bab 3–Bab 6 [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengonversi data pengukuran kontinu yang kaya informasi menjadi data biner lulus/gagal tanpa alasan biaya atau efisiensi.</p>
  </details>
  <details>
  <summary><h3>D. Siklus Pemantauan Fase I dan Fase II</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan tahap pembangunan batas kendali historis (Fase I) dari pemantauan proses berjalan (Fase II).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan tujuan, asumsi parameter, dan perlakuan titik keluar kendali pada Fase I versus Fase II [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis retrospektif Fase I untuk membersihkan data dan menaksir parameter</li>
    <li>Pemantauan prospektif Fase II menggunakan batas yang telah ditetapkan</li>
    <li>Kriteria stabilitas sebelum batas dipindahkan ke Fase II</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah subgrup awal $m$ (umumnya $20\text{–}25$ subgrup), ukuran subgrup $n$, parameter sejati $(\mu_0,\sigma_0)$ versus taksiran $(\hat{\mu},\hat{\sigma})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dua fase: (1) kumpulkan $m$ subgrup awal, (2) plot peta awal, (3) selidiki sebab khusus dan revisi batas bila terkonfirmasi, (4) terapkan batas final pada Fase II [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari $25$ subgrup awal, subgrup ke-12 menunjukkan lonjakan karena pergantian bahan baku yang terdokumentasi; hapus hanya subgrup ke-12 lalu hitung ulang batas Fase I. Latihan: jelaskan mengapa titik anomali tanpa bukti sebab khusus tidak boleh langsung dihapus.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian komputasi batas revisi Fase I dikerjakan penuh pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep SPC dengan Bab 10 (penetapan batas dari data) dan Bab 18 (kasus lini pengemasan) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung batas kendali Fase II dari data historis yang masih memuat lonjakan sebab khusus tanpa verifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Peran SPC dalam Kerangka Perbaikan DMAIC</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan alat pengendalian kualitas statistika secara tepat pada fase Measure, Analyze, dan Control.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan penggunaan peta kendali dan analisis kapabilitas ke dalam siklus perbaikan proses [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi peta kendali pada fase Control untuk menjaga capaian perbaikan</li>
    <li>Peran kapabilitas dasar pada fase Measure sebagai tolok ukur awal</li>
    <li>Batas peran SPC dibanding perancangan eksperimen (DOE)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus DMAIC: Define, Measure, Analyze, Improve, Control; indikator kinerja kunci (CTQ) dan rencana kendali (control plan) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja: identifikasi CTQ $\to$ verifikasi kestabilan via peta kendali $\to$ ukur kapabilitas $\to$ eksperimen DOE (Buku 24–26) bila perlu perbaikan rata-rata/variansi $\to$ kunci perbaikan via Fase II SPC [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pabrik obat menemukan variasi berat tablet tinggi pada fase Measure; SPC membuktikan proses tidak stabil sebelum DOE dilakukan. Latihan: susun urutan penggunaan alat SPC pada proyek penurunan keterlambatan pengemasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode DOE faktorial ataupun manajemen proyek Six Sigma (dibahas pada Buku 24–26).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 24–26 (perancangan eksperimen) dengan Buku 27 (pemantauan dan kendali kualitas) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan optimasi DOE saat proses masih penuh gangguan sebab khusus yang belum disingkirkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ragam Sebab Umum dan Sebab Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas anatomi variasi proses, konsep kestabilan statistika, subgrup rasional, serta risiko kesalahan keputusan tipe I dan II pada pemantauan.</p>
  <details>
  <summary><h3>A. Anatomi Sebab Umum (Common Cause) dan Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan variasi inheren sistem yang tetap hadir meski proses berjalan dalam kendali statistika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan proses dalam kendali statistika dan implikasinya bagi tindakan manajerial [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat acak dan stasioner variasi sebab umum</li>
    <li>Keterprediksian distribusi keluaran saat proses stabil</li>
    <li>Perbedaan tindakan pada sistem versus tindakan pada operator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model pengamatan stabil: $X_{ij}=\mu+\varepsilon_{ij}$ dengan $\varepsilon_{ij}\sim\text{i.i.d. }(0,\sigma^2)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji diagnostik kualitatif: titik tersebar acak di dalam batas kendali tanpa pola run, tren, atau siklus, menunjukkan hanya sebab umum yang bekerja [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fluktuasi suhu oven sebesar $\pm 0{,}5^\circ\text{C}$ akibat toleransi termostat standar adalah sebab umum. Latihan: sebutkan tiga sumber sebab umum pada antrean loket rumah sakit.</p>
  <h4>Batas Cakupan</h4>
  <p>Penaksiran numerik variansi sebab umum dibahas dalam konteks peta kendali di Bab 3 dan Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat bagi pemahaman kondisi terkendali pada seluruh peta kendali Bab 3–Bab 6 [S1][S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ulang mesin setiap kali muncul fluktuasi normal sebab umum (tampering) yang justru memperbesar variansi.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi Sebab Khusus (Assignable Cause)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan gangguan spesifik di luar perilaku normal sistem yang harus dilacak dan dihilangkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ciri statistika sebab khusus dan menyusun catatan tindakan korektif (out-of-control action plan) [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran rata-rata, lonjakan variansi, dan pencilan tunggal</li>
    <li>Prinsip dokumentasi waktu kejadian pada log proses</li>
    <li>Pemisahan sebab khusus merugikan versus temuan perbaikan tak terduga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model terganggu: $X_{ij}=\mu+\delta+\varepsilon_{ij}$ dengan $\delta\neq 0$ atau perubahan skala $\sigma'=k\sigma$ ($k>1$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur investigasi: catat waktu titik sinyal $\to$ periksa perubahan 5M (material, mesin, metode, manusia, lingkungan) $\to$ verifikasi akar masalah $\to$ catat tindakan permanen [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keausan mata bor setelah $500$ kali pengeboran menyebabkan tren kenaikan diameter lubang secara konsisten. Latihan: susun daftar periksa investigasi untuk lonjakan cacat solder pada shift malam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode statistik forensik atau analisis kegagalan akar masalah mekanis tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembacaan pola abnormal pada Bab 7 [S1][S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sinyal sebab khusus yang mengarah pada penurunan cacat padahal dapat dijadikan standar baru proses.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Pembentukan Subgrup Rasional</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara mengelompokkan sampel agar variasi dalam-subgrup mencerminkan sebab umum saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skema pengambilan subgrup rasional sesuai laju produksi dan potensi gangguan [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Meminimalkan variasi di dalam subgrup (homogenitas sesaat)</li>
    <li>Memaksimalkan peluang deteksi pergeseran antar-subgrup</li>
    <li>Bahaya pencampuran beberapa mesin atau shift dalam satu subgrup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran subgrup $n$ (umumnya $4\text{–}6$), selang pengambilan $h$, komponen variansi dalam-subgrup $\sigma_W^2$ dan antar-subgrup $\sigma_B^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: ambil $n$ unit berurutan secara waktu (instantaneous sampling) untuk mendeteksi pergeseran cepat, bukan mencampur acak sepanjang shift penuh [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada mesin pengisian $4$-kepala (multi-stream), pengambilan 1 botol per kepala dalam satu subgrup memperbesar $R$ semu; pisahkan pemantauan per kepala. Latihan: rancang subgrup rasional untuk lini pengelasan dua shift.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan ANOVA komponen variansi acak dipelajari pada buku perancangan eksperimen (Buku 24–25).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan keabsahan garis tengah dan batas kendali pada Bab 3, Bab 4, dan Bab 10 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan keluaran dua mesin berbeda dalam satu subgrup sehingga melebarkan batas kendali dan menyamarkan kerusakan mesin.</p>
  </details>
  <details>
  <summary><h3>D. Overadjustment dan Eksperimen Corong Deming</h3></summary>
  <p><strong>Catatan:</strong> Membahas dampak penyetelan berlebih terhadap proses stabil menggunakan analogi corong Deming.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara matematis bahwa kompensasi naif pada proses stabil menggandakan variansi keluaran [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan kompensasi naif $u_t = -e_{t-1}$ pada gangguan acak putih</li>
    <li>Peningkatan variansi dari $\sigma^2$ menjadi $2\sigma^2$</li>
    <li>Kapan pengendalian umpan balik teknik (EPC) dibenarkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gangguan acak $\varepsilon_t\sim N(0,\sigma^2)$, penyetelan naif menghasilkan keluaran $Y_t = \varepsilon_t - \varepsilon_{t-1}$ dengan $\text{Var}(Y_t)=2\sigma^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti ringkas: karena $\varepsilon_t$ dan $\varepsilon_{t-1}$ saling bebas, $\text{Var}(\varepsilon_t-\varepsilon_{t-1})=\text{Var}(\varepsilon_t)+\text{Var}(\varepsilon_{t-1})=2\sigma^2$, sehingga simpangan baku naik $\sqrt{2}\approx 1{,}414$ kali [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator menggeser katup sebesar $-2\text{ g}$ setelah satu bungkus terbaca $+2\text{ g}$ dari target saat proses stabil ($\sigma=1{,}0\text{ g}$); simpangan baku efektif melonjak ke $1{,}41\text{ g}$. Latihan: hitung variansi bila operator menerapkan koreksi parsial $u_t=-0{,}5\,e_{t-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengendalian teknik otomatis (PID/EPC) dibahas pada literatur sistem kendali, bukan fokus utama buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan statistika di balik aturan 'jangan intervensi tanpa sinyal' pada Bab 3–Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan penyetelan reaktif pada gangguan sebab umum dengan respons korektif atas sinyal sebab khusus.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Tipe I, Tipe II, dan Biaya Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan risiko alarm palsu terhadap risiko gagal mendeteksi pergeseran proses nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan lebar batas $L\sigma$ dengan probabilitas $\alpha$, $\beta$, dan konsekuensi ekonomi [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan tipe I (false alarm, $\alpha$) dan biaya inspeksi sia-sia</li>
    <li>Kesalahan tipe II (gagal deteksi, $\beta$) dan biaya produk cacat lolos</li>
    <li>Trade-off antara lebar batas $L$ dan ukuran subgrup $n$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\alpha=P(\text{sinyal}\mid H_0\text{ benar})$, $\beta=P(\text{tanpa sinyal}\mid H_1\text{ benar})$, daya deteksi $1-\beta$, dan ukuran subgrup $n$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada batas $\pm L\sigma$ dan pergeseran $\delta\sigma$: $\beta = \Phi(L-\delta\sqrt{n}) - \Phi(-L-\delta\sqrt{n})$, sedangkan $\alpha = 2\Phi(-L)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $L=3$, $\alpha=0{,}0027$; menurunkan $L$ ke $2{,}5$ menaikkan $\alpha$ ke $0{,}0124$ (lebih dari $4{,}5$ kali lebih banyak alarm palsu). Latihan: bandingkan dampak menaikkan $n$ dari $4$ ke $9$ terhadap $\beta$ saat $\delta=1{,}0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan lengkap kurva OC dan ARL disajikan khusus pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan probabilistik bagi Bab 3 dan Bab 17 (mutu, OC, dan biaya pemeriksaan) [S1][S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memperkecil batas kendali hanya untuk meningkatkan sensitivitas tanpa memperhitungkan lonjakan biaya alarm palsu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Peta Kendali Rata-Rata (X̄)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi, asumsi distribusi, interpretasi, dan evaluasi kepekaan peta kendali rata-rata subgrup $\bar{X}$ baik saat $\sigma$ diketahui maupun ditaksir.</p>
  <details>
  <summary><h3>A. Konstruksi Peta X̄ dengan Standar Diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas kendali peta $\bar{X}$ ketika parameter $\mu_0$ dan $\sigma_0$ telah diketahui secara teoretis atau historis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\text{UCL}$, $\text{CL}$, dan $\text{LCL}$ peta $\bar{X}$ untuk ukuran subgrup $n$ sembarang [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema batas pusat bagi rata-rata subgrup $\bar{X}$</li>
    <li>Penurunan galat baku $\sigma_{\bar{X}}=\sigma_0/\sqrt{n}$</li>
    <li>Interpretasi ketiga garis peta kendali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata subgrup $\bar{X}_i=\frac{1}{n}\sum_{j=1}^{n}X_{ij}$, rata-rata standar $\mu_0$, simpangan baku standar $\sigma_0$, dan koefisien $A=3/\sqrt{n}$ [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{UCL}=\mu_0+3\sigma_0/\sqrt{n}$, $\text{CL}=\mu_0$, $\text{LCL}=\mu_0-3\sigma_0/\sqrt{n}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $\mu_0=500{,}0\text{ g}$, $\sigma_0=2{,}5\text{ g}$, $n=5$: $\text{UCL}=500{,}0+3(2{,}5)/\sqrt{5}=503{,}35\text{ g}$ dan $\text{LCL}=496{,}65\text{ g}$. Latihan: hitung ulang batas jika $n=9$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku ketika $\mu_0$ dan $\sigma_0$ telah ditetapkan terpercaya; kasus penaksiran dibahas pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2E ke bentuk operasional pertama peta variabel [S1][S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan simpangan baku individu $\sigma_0$ langsung tanpa membagi $\sqrt{n}$ saat membentuk batas peta rata-rata.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Peta X̄ Berbasis Rentang (X̄-R)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas kendali $\bar{X}$ menggunakan rata-rata rentang $\bar{R}$ dan konstanta $A_2$ pada Fase I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memakai rumus peta $\bar{X}$ berbasis rentang rata-rata subgrup [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan penaksir tak bias $\hat{\sigma}=\bar{R}/d_2$</li>
    <li>Asal-usul konstanta $A_2=3/(d_2\sqrt{n})$</li>
    <li>Penggunaan praktis pada subgrup kecil ($n\le 10$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata keseluruhan $\bar{\bar{X}}=\frac{1}{m}\sum_{i=1}^m \bar{X}_i$, rata-rata rentang $\bar{R}=\frac{1}{m}\sum_{i=1}^m R_i$, konstanta $d_2$ dan $A_2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{UCL}=\bar{\bar{X}}+A_2\bar{R}$, $\text{CL}=\bar{\bar{X}}$, $\text{LCL}=\bar{\bar{X}}-A_2\bar{R}$, dengan $A_2=3/(d_2\sqrt{n})$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari $m=25$ subgrup ($n=5$, $A_2=0{,}577$, $d_2=2{,}326$), $\bar{\bar{X}}=500{,}0$ dan $\bar{R}=6{,}0$ memberi $\text{UCL}=503{,}462$, $\text{LCL}=496{,}538$, dan $\hat{\sigma}=2{,}580$. Latihan: hitung batas untuk $n=4$ ($A_2=0{,}729$) dengan nilai $\bar{\bar{X}}$ dan $\bar{R}$ sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Keabsahan penaksiran $\bar{R}$ mengharuskan peta $R$ (Bab 4) berada dalam kendali terlebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan Bab 4A–B (peta $R$) dan Bab 11 (tabel konstanta) [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca peta $\bar{X}$ sebelum memastikan kestabilan variansi pada peta $R$.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Peta X̄ Berbasis Simpangan Baku (X̄-S)</h3></summary>
  <p><strong>Catatan:</strong> Membangun batas peta $\bar{X}$ dengan konstanta $A_3$ dan rata-rata simpangan baku $\bar{S}$ untuk subgrup lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan peta $\bar{X}$ berbasis $\bar{S}$ ketika $n\ge 8$ atau komputasi otomatis tersedia [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efisiensi penaksir $\bar{S}/c_4$ dibanding $\bar{R}/d_2$</li>
    <li>Rumus konstanta $A_3=3/(c_4\sqrt{n})$</li>
    <li>Kelebihan peta $\bar{X}\text{-}S$ untuk ukuran subgrup besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan baku sampel subgrup $S_i$, rata-rata $\bar{S}=\frac{1}{m}\sum S_i$, faktor koreksi bias $c_4$, dan $A_3$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\hat{\sigma}=\bar{S}/c_4$, $\text{UCL}=\bar{\bar{X}}+A_3\bar{S}$, $\text{CL}=\bar{\bar{X}}$, $\text{LCL}=\bar{\bar{X}}-A_3\bar{S}$ [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=5$ ($A_3=1{,}427$, $c_4=0{,}9400$), $\bar{\bar{X}}=500{,}0$ dan $\bar{S}=2{,}5$ memberi $\hat{\sigma}=2{,}660$, $\text{UCL}=503{,}567$, dan $\text{LCL}=496{,}433$. Latihan: bandingkan efisiensi relatif jika $n=10$ ($A_3=0{,}975$).</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi batas peta $S$ sendiri dibahas pada Bab 4C.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3B sebagai alternatif yang lebih efisien ketika $n$ membesar [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $\bar{S}$ langsung dengan $\sqrt{n}$ tanpa koreksi faktor tak bias $c_4$.</p>
  </details>
  <details>
  <summary><h3>D. Ketegaran terhadap Non-Normalitas dan Efek Autokorelasi</h3></summary>
  <p><strong>Catatan:</strong> Menilai keandalan batas $\pm 3\sigma$ pada distribusi miring serta bahaya data berautokorelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kapan teorema batas pusat melindungi peta $\bar{X}$ dan kapan korelasi serial merusak batas kendali [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh ukuran subgrup $n$ terhadap keampuhan batas $\bar{X}$</li>
    <li>Dampak autokorelasi positif terhadap lonjakan alarm palsu</li>
    <li>Pengenalan uji kenormalan dan plot autokorelasi (ACF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien kemencengan $\gamma_1$, autokorelasi lag-1 $\rho_1=\text{Corr}(\bar{X}_t,\bar{X}_{t-1})$ [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: uji ACF lag-1 pada rata-rata subgrup; bila $|\rho_1|>2/\sqrt{m}$, jangan gunakan batas Shewhart biasa tanpa pemodelan residual deret waktu [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $m=25$, ambang signifikansi autokorelasi kasar ialah $2/\sqrt{25}=0{,}40$; nilai $\rho_1=0{,}65$ menandakan proses kimia berautokorelasi. Latihan: jelaskan efeknya pada estimasi $\bar{R}$ yang menjadi terlalu sempit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan ARIMA/deret waktu penuh dibahas pada Rumpun 08 (Buku 34), bukan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi catatan kehati-hatian bagi penerapan peta di Bab 10 dan Bab 18 [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap alarm pada proses aliran kontinu berautokorelasi sebagai gangguan sebab khusus.</p>
  </details>
  <details>
  <summary><h3>E. Peta X̄ untuk Ukuran Subgrup Tak Sama</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan batas kendali dan perhitungan rata-rata berbobot ketika ukuran sampel $n_i$ berubah antar-subgrup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas kendali bertangga (variable limits) untuk peta $\bar{X}\text{-}S$ dengan $n_i$ bervariasi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata terbobot $\bar{\bar{X}}$ dan simpangan baku gabungan $S_{\text{gab}}$</li>
    <li>Batas kendali $\text{UCL}_i/\text{LCL}_i$ per subgrup</li>
    <li>Kapan pendekatan rata-rata $n$ masih aman digunakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran subgrup $n_i$, total pengamatan $N=\sum_{i=1}^m n_i$, rata-rata berbobot $\bar{\bar{X}}=\frac{\sum n_i\bar{X}_i}{N}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$S_{\text{gab}}=\sqrt{\frac{\sum (n_i-1)S_i^2}{\sum (n_i-1)}}$, lalu $\text{UCL}_i=\bar{\bar{X}}+3\hat{\sigma}/\sqrt{n_i}$ dengan $\hat{\sigma}=S_{\text{gab}}/c_4$ pada $df=\sum(n_i-1)$ (atau pendekatan $A_3(n_i)\bar{S}$) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $n_1=4$ dan $n_2=9$ dengan $\hat{\sigma}=2{,}0$, setengah lebar batas untuk $n_1$ ialah $3{,}00$ sedangkan untuk $n_2$ ialah $2{,}00$. Latihan: hitung $\bar{\bar{X}}$ untuk dua subgrup ($n_1=4, \bar{X}_1=10{,}0$; $n_2=8, \bar{X}_2=13{,}0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan batas datar sebaiknya dipakai hanya jika semua $n_i$ berada dalam $\pm 20$ persen dari rata-rata $\bar{n}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode batas bertangga yang paralel dengan peta $p$ tak sama pada Bab 5C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata aritmetika polos dari $\bar{X}_i$ padahal bobot sampel $n_i$ jauh berbeda.</p>
  </details>
  <details>
  <summary><h3>F. Interpretasi Gabungan Peta Lokasi dan Sebaran</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan pembacaan peta $\bar{X}$ dan pasangan dispersinya secara hierarkis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan urutan evaluasi: stabilitas dispersi mendahului evaluasi rata-rata [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa lonjakan rentang membuat batas $\bar{X}$ tidak sah</li>
    <li>Skema 4 kondisi kombinasi (stabil/tidak stabil pada $\bar{X}$ dan $R$)</li>
    <li>Pencatatan tindakan korektif terpadu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan statistik $(\bar{X}_i, R_i)$ atau $(\bar{X}_i, S_i)$ pada subgrup ke-$i$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan wajib: (1) plot dan evaluasi peta $R$ atau $S$, (2) revisi batas bila sebab khusus dispersi ditemukan, (3) baru evaluasi peta $\bar{X}$ terhadap batas valid [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada subgrup ke-9, $R_9$ menembus $\text{UCL}_R$ sementara $\bar{X}_9$ masih di dalam batas; proses tetap dinyatakan tidak terkendali karena variansi melonjak. Latihan: tafsirkan kondisi ketika $R$ stabil namun $\bar{X}$ bergeser.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan pola run dan zona di dalam batas diperdalam pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung dari Bab 3 menuju Bab 4 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memuji kestabilan rata-rata subgrup meski peta $R$ atau $S$ menunjukkan ketidakstabilan nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Peta Kendali Rentang dan Simpangan Baku (R dan S)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemantauan variabilitas dalam-subgrup melalui peta $R$ dan peta $S$, termasuk alasan matematis pemotongan batas bawah pada nol.</p>
  <details>
  <summary><h3>A. Konstruksi dan Asumsi Peta Kendali Rentang (R)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan garis tengah dan batas kendali $\pm 3\sigma_R$ peta rentang menggunakan konstanta $D_3$ dan $D_4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun peta $R$ Fase I dan Fase II untuk subgrup $n\le 10$ [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rentang $R_i=\max(X_{ij})-\min(X_{ij})$</li>
    <li>Hubungan $\mu_R=d_2\sigma$ dan $\sigma_R=d_3\sigma$</li>
    <li>Penurunan $D_3=1-3d_3/d_2$ dan $D_4=1+3d_3/d_2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang subgrup $R_i$, rata-rata $\bar{R}$, konstanta $d_2, d_3, D_3, D_4$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{UCL}_R=D_4\bar{R}$, $\text{CL}_R=\bar{R}$, $\text{LCL}_R=D_3\bar{R}$ (nilai negatif dibulatkan ke $0$ untuk $n\le 6$) [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=5$ ($D_3=0$, $D_4=2{,}114$) dan $\bar{R}=6{,}0$, $\text{UCL}_R=12{,}684$ dan $\text{LCL}_R=0{,}000$. Latihan: hitung batas peta $R$ untuk $n=8$ ($D_3=0{,}136$, $D_4=1{,}864$) bila $\bar{R}=10{,}0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta $R$ kehilangan efisiensi statistika untuk $n>10$ karena hanya memanfaatkan nilai ekstrem.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang validitas batas peta $\bar{X}$ pada Bab 3B [S1][S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik $R_i$ yang sangat rendah di bawah $\text{LCL}_R$ (saat $n\ge 7$) bukan sinyal sebab khusus yang perlu diselidiki.</p>
  </details>
  <details>
  <summary><h3>B. Penjelasan Pemotongan LCL_R pada Nol untuk n ≤ 6</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara matematis mengapa $D_3=0$ saat $n\le 6$ dan implikasinya terhadap deteksi penurunan variansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa rumus $1-3d_3/d_2$ bernilai negatif bagi $n\le 6$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio $d_3/d_2$ pada sampel normal kecil</li>
    <li>Implikasi batas bawah nol terhadap daya deteksi penurunan sebaran</li>
    <li>Penggunaan batas probabilitas eksak bila diperlukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien $d_2(n)$ dan $d_3(n)$ dari distribusi rentang terstandar $W=R/\sigma$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $n=5$: $1 - 3(0{,}864)/2{,}326 = -0{,}114 < 0$, sehingga $\text{LCL}_R$ ditetapkan nol karena rentang tak mungkin negatif [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=7$, $d_2=2{,}704$ dan $d_3=0{,}833$ memberi $D_3=1-3(0{,}833)/2{,}704=0{,}076>0$, batas bawah mulai aktif. Latihan: verifikasi nilai $D_3$ untuk $n=6$ ($d_2=2{,}534, d_3=0{,}848$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas kuantil probabilitas eksak (mis. $\alpha=0{,}001$) hanya diulas konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan interpretasi konstanta Bab 4A dan tabel Bab 11 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat $\text{LCL}_R$ negatif pada laporan produksi seolah rentang bernilai di bawah nol dapat terjadi.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Peta Simpangan Baku (S)</h3></summary>
  <p><strong>Catatan:</strong> Membangun peta variabilitas berbasis $S_i$ dengan konstanta $B_3$ dan $B_4$ yang lebih efisien daripada rentang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas peta $S$ untuk subgrup sedang hingga besar ($n\ge 6$) [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat bias kecil pada $S$ terhadap $\sigma$ dan faktor koreksi $c_4$</li>
    <li>Rumus batas $\text{UCL}_S=B_4\bar{S}$ dan $\text{LCL}_S=B_3\bar{S}$</li>
    <li>Kelebihan saat $n\ge 10$ dibanding peta $R$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan baku sampel $S_i=\sqrt{\frac{1}{n-1}\sum (X_{ij}-\bar{X}_i)^2}$, konstanta $c_4, B_3, B_4$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$B_3=\max\left(0,\;1-\frac{3\sqrt{1-c_4^2}}{c_4}\right)$, $B_4=1+\frac{3\sqrt{1-c_4^2}}{c_4}$, $\text{CL}_S=\bar{S}$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=5$ ($B_3=0$, $B_4=2{,}089$) dan $\bar{S}=2{,}5$, $\text{UCL}_S=5{,}223$ dan $\text{LCL}_S=0{,}000$. Latihan: hitung batas peta $S$ untuk $n=10$ ($B_3=0{,}284$, $B_4=1{,}716$) bila $\bar{S}=2{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan peta variansi $S^2$ berbasis distribusi $\chi^2$ tidak diperdalam pada subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan peta $\bar{X}$ berbasis $\bar{S}$ pada Bab 3C [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembagi $n$ alih-alih $n-1$ pada $S_i$ lalu tetap memakai konstanta $c_4, B_3, B_4$ tabel standar.</p>
  </details>
  <details>
  <summary><h3>D. Peta S dengan Ukuran Subgrup Berubah</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan garis batas peta $S$ secara tepat ketika jumlah pengamatan $n_i$ berubah di setiap periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas kendali bertangga dan simpangan baku gabungan terbobot pada peta $S$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan $S_{\text{gab}}$ berbasis derajat kebebasan $n_i-1$</li>
    <li>Pembaruan $B_3(n_i)$ dan $B_4(n_i)$ per subgrup</li>
    <li>Alasan tidak memakai peta $R$ untuk ukuran subgrup yang berubah-ubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Derajat kebebasan total $df=\sum_{i=1}^m (n_i-1)$, konstanta $B_3(n_i), B_4(n_i)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{UCL}_{S,i}=B_4(n_i)\bar{S}$, $\text{LCL}_{S,i}=B_3(n_i)\bar{S}$, dengan $\bar{S}$ dihitung dari rata-rata tertimbang derajat kebebasan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua subgrup ($n_1=5, S_1=2{,}0$; $n_2=10, S_2=3{,}0$) memberi $S_{\text{gab}}=\sqrt{(4\cdot 4 + 9\cdot 9)/13}=2{,}732$. Latihan: hitung $\text{UCL}_S$ bagi $n_1=5$ dan $n_2=10$ menggunakan $S_{\text{gab}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode standardisasi $Z$-score pada peta $S$.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3E untuk pemantauan variabilitas sampel tak sama [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung $R_i$ antar-subgrup berbeda ukuran padahal ekspektasi rentang meningkat terhadap $n_i$.</p>
  </details>
  <details>
  <summary><h3>E. Sinyal Peningkatan dan Penurunan Variabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan implikasi operasional titik di atas $\text{UCL}$ maupun titik di bawah $\text{LCL}$ pada peta dispersi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil tindakan diagnostik yang tepat atas lonjakan maupun penyempitan sebaran proses [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab umum lonjakan $R/S$ (kelonggaran mesin, variasi bahan baku)</li>
    <li>Penyebab penurunan semu (pembulatan kasar, alat ukur macet, manipulasi data)</li>
    <li>Verifikasi peluang perbaikan bila penurunan terbukti nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Statistik dispersi $R_i$ atau $S_i$ serta resolusi ukur $\Delta$ (aturan diskriminasi minimal) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit: bila $S_i<\text{LCL}_S$, periksa dulu apakah operator membulatkan bacaan terlalu kasar atau menyalin data sebelum menyimpulkan proses membaik [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ketebalan kertas hanya dicatat per $1\text{ mm}$ padahal $\sigma=0{,}3\text{ mm}$, banyak subgrup menghasilkan $R=0$. Latihan: sebutkan tiga hal yang diperiksa bila $R$ turun mendadak selama 6 subgrup.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sistem pengukuran formal (Gage R&R) dibahas terpisah pada literatur metrologi dan Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas dispersi di Bab 4 ke pembacaan pola sistematis di Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan pemeriksaan titik di bawah $\text{LCL}_S$ karena mengira variasi kecil selalu bebas masalah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Peta Kendali Proporsi Cacat (p dan np)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemantauan mutu atribut biner menggunakan distribusi binomial melalui peta proporsi cacat $p$ dan cacah unit cacat $np$.</p>
  <details>
  <summary><h3>A. Konstruksi Peta Proporsi Cacat (p)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan garis tengah dan batas kendali $\pm 3\sigma_{\hat{p}}$ berdasarkan model binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peta $p$ untuk sampel berukuran tetap $n$ dan memverifikasi kelayakan aproksimasi normal [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi independensi Bernoulli dan peluang cacat konstan $p$</li>
    <li>Rumus galat baku $\sqrt{\bar{p}(1-\bar{p})/n}$</li>
    <li>Pemotongan $\text{LCL}_p$ ke nol bila negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cacah cacat $D_i$, ukuran sampel $n$, proporsi $\hat{p}_i=D_i/n$, rata-rata $\bar{p}=\sum D_i/(mn)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{UCL}_p=\bar{p}+3\sqrt{\frac{\bar{p}(1-\bar{p})}{n}}$, $\text{CL}_p=\bar{p}$, $\text{LCL}_p=\max\left(0,\;\bar{p}-3\sqrt{\frac{\bar{p}(1-\bar{p})}{n}}\right)$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=200$ dan $\bar{p}=0{,}04$, $\text{SE}=0{,}0139$, $\text{UCL}_p=0{,}0816$, dan $\text{LCL}_p=0{,}0000$. Latihan: hitung batas peta $p$ untuk $n=100, \bar{p}=0{,}08$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila $n\bar{p}<5$, aproksimasi normal lemah dan batas probabilitas binomial eksak lebih tepat.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan klasifikasi atribut pada Bab 1C menuju pemantauan operasional [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus proporsi cacat ketika satu unit dapat memiliki banyak cacat sekaligus (seharusnya peta $c$ atau $u$).</p>
  </details>
  <details>
  <summary><h3>B. Peta Cacah Unit Cacat (np)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah peta $p$ menjadi skala cacah unit cacat langsung untuk sampel konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan peta $np$ sebagai padanan peta $p$ yang lebih mudah dibaca operator lini [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat mutlak ukuran sampel $n$ konstan di seluruh periode</li>
    <li>Konversi skala $\text{CL}=n\bar{p}$</li>
    <li>Kelebihan komunikasi bagi tim produksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cacah unit tidak sesuai $D_i=n\hat{p}_i$, rata-rata $\overline{np}=n\bar{p}=\frac{1}{m}\sum D_i$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{UCL}_{np}=n\bar{p}+3\sqrt{n\bar{p}(1-\bar{p})}$, $\text{CL}_{np}=n\bar{p}$, $\text{LCL}_{np}=\max\left(0,\;n\bar{p}-3\sqrt{n\bar{p}(1-\bar{p})}\right)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $n=200$ dan $\bar{p}=0{,}04$, diperoleh $\text{CL}_{np}=8{,}0$, $\text{UCL}_{np}=16{,}31$, dan $\text{LCL}_{np}=0{,}00$. Latihan: ubah batas latihan Bab 5A menjadi skala $np$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dapat digunakan bila jumlah inspeksi harian $n_i$ berubah-ubah.</p>
  <h4>Keterkaitan</h4>
  <p>Padanan langsung Bab 5A untuk kondisi $n$ tetap [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung peta $np$ ketika ukuran lot inspeksi harian berubah dari $100$ menjadi $250$ unit.</p>
  </details>
  <details>
  <summary><h3>C. Peta p dengan Ukuran Sampel Tak Sama</h3></summary>
  <p><strong>Catatan:</strong> Menangani variasi jumlah unit yang diperiksa antar-periode melalui batas bertangga atau peta $p$ terstandar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\bar{p}$ berbobot, batas kendali $\text{UCL}_{p,i}$, serta skor $Z_i$ terstandar [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata proporsi berbobot total cacat dibagi total inspeksi</li>
    <li>Konstruksi batas bertangga per subgrup</li>
    <li>Transformasi terstandar $Z_i=(\hat{p}_i-\bar{p})/\text{SE}_i$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran sampel $n_i$, cacah cacat $D_i$, $\bar{p}=\frac{\sum D_i}{\sum n_i}$, dan $Z_i=\frac{\hat{p}_i-\bar{p}}{\sqrt{\bar{p}(1-\bar{p})/n_i}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\bar{p}$ berbobot, lalu hitung $\text{UCL}_{p,i}=\bar{p}+3\sqrt{\bar{p}(1-\bar{p})/n_i}$ untuk tiap $i$; atau plot $Z_i$ terhadap batas konstan $\pm 3$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lot 1 ($n_1=100, D_1=6$) dan Lot 2 ($n_2=400, D_2=14$) memberi $\bar{p}=20/500=0{,}04$ (bukan rata-rata polos $0{,}0475$). Latihan: hitung $\text{UCL}_{p,1}$ dan $\text{UCL}_{p,2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan $\bar{n}$ hanya aman bila setiap $n_i$ menyimpang kurang dari $20$ persen dari $\bar{n}$.</p>
  <h4>Keterkaitan</h4>
  <p>Paralel metodologis dengan Bab 3E dan Bab 6C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata aritmetika polos dari proporsi $\hat{p}_i$ tanpa pembobotan $n_i$.</p>
  </details>
  <details>
  <summary><h3>D. Overdispersi dan Alternatif Peta p' Laney</h3></summary>
  <p><strong>Catatan:</strong> Mengenali situasi ukuran sampel sangat besar yang membuat batas binomial konvensional terlalu sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis overdispersi pada peta $p$ dan memahami koreksi faktor $\sigma_Z$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa $n$ puluhan ribu memicu alarm palsu terus-menerus</li>
    <li>Pengukuran rasio overdispersi melalui rata-rata rentang bergerak $Z_i$</li>
    <li>Koreksi lebar batas menggunakan $\sigma_Z$ (Laney, 2002)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Statistik terstandar $Z_i$, rata-rata rentang bergerak $\overline{MR}_Z$, faktor koreksi $\sigma_Z=\overline{MR}_Z/1{,}128$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas Laney: $\text{UCL}_{p',i}=\bar{p}+3\sigma_Z\sqrt{\bar{p}(1-\bar{p})/n_i}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sampel $n=50\,000$ faktur per hari dengan $\bar{p}=0{,}02$, $\text{SE}=0{,}00063$; variasi antar-hari kecil sebesar $0{,}2$ persen saja sudah melampaui $3\sigma$ jika tidak dikoreksi. Latihan: bila $\overline{MR}_Z=2{,}82$, hitung $\sigma_Z$.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi model beta-binomial berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari alarm palsu massal pada data transaksi berskala besar sebelum evaluasi kasus Bab 14 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa koreksi sebab khusus setiap hari ketika seluruh batas terlalu sempit akibat overdispersi.</p>
  </details>
  <details>
  <summary><h3>E. Ukuran Sampel Minimum dan Deteksi Pergeseran p</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran inspeksi yang diperlukan agar batas bawah positif dan probabilitas cacat terdeteksi baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $n$ minimum supaya $\text{LCL}_p>0$ dan peluang menangkap minimal 1 cacat tinggi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat aljabar $\text{LCL}_p>0 \iff n>9(1-p)/p$</li>
    <li>Peluang menemukan setidaknya satu unit cacat $1-(1-p)^n$</li>
    <li>Keseimbangan biaya inspeksi atribut versus sampel variabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi acuan $p$, ukuran sampel minimum $n_{\min}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari $\bar{p}-3\sqrt{\bar{p}(1-\bar{p})/n}>0$, diperoleh $n>9(1-\bar{p})/\bar{p}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $\bar{p}=0{,}05$, syarat $\text{LCL}_p>0$ membutuhkan $n>9(0{,}95)/0{,}05=171$ (minimal $172$ unit). Latihan: hitung $n_{\min}$ bila $\bar{p}=0{,}02$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ARL dan biaya optimal inspeksi diperdalam pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan perancangan peta proporsi pada Bab 14 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menginspeksi hanya $n=25$ unit saat tingkat cacat proses $1$ persen sehingga hampir semua subgrup bernilai nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Peta Kendali Cacah Cacat (c dan u)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemantauan jumlah ketidaksesuaian (cacat) per unit atau area inspeksi menggunakan distribusi Poisson melalui peta $c$ dan peta $u$.</p>
  <details>
  <summary><h3>A. Konstruksi Peta Cacah Cacat (c)</h3></summary>
  <p><strong>Catatan:</strong> Membangun batas kendali $\pm 3\sqrt{\bar{c}}$ untuk pemantauan cacat pada ukuran area inspeksi konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peta $c$ dan memeriksa asumsi proses Poisson homogen [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi kejadian jarang, independen, dan ruang inspeksi konstan</li>
    <li>Kesamaan rata-rata dan variansi pada distribusi Poisson</li>
    <li>Aplikasi pada gulungan kain, papan PCB, atau halaman dokumen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cacah ketidaksesuaian $C_i$ pada unit inspeksi ke-$i$, rata-rata $\bar{c}=\frac{1}{m}\sum C_i$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{UCL}_c=\bar{c}+3\sqrt{\bar{c}}$, $\text{CL}_c=\bar{c}$, $\text{LCL}_c=\max(0,\;\bar{c}-3\sqrt{\bar{c}})$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika rata-rata cacat cat per panel ialah $\bar{c}=4{,}0$, maka $\text{UCL}_c=10{,}0$ dan $\text{LCL}_c=0{,}0$. Latihan: hitung batas peta $c$ untuk $\bar{c}=12{,}0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika luas/jumlah peluang cacat identik di setiap subgrup.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan peta atribut Bab 5 ke skema cacah ketidaksesuaian [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai peta $c$ ketika jumlah panel yang diperiksa berubah dari $1$ menjadi $5$ panel per hari.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Peta Cacat per Unit (u)</h3></summary>
  <p><strong>Catatan:</strong> Menormalkan cacah cacat terhadap ukuran unit inspeksi $n$ untuk memantau laju ketidaksesuaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun peta $u$ untuk membandingkan laju cacat pada ukuran lot tetap maupun berubah [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi laju cacat per unit $u_i=C_i/n_i$</li>
    <li>Penurunan galat baku $\sqrt{\bar{u}/n_i}$</li>
    <li>Rata-rata terbobot $\bar{u}=\sum C_i/\sum n_i$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total cacat $C_i$, banyak unit inspeksi $n_i$, laju cacat $u_i=C_i/n_i$, rata-rata $\bar{u}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{UCL}_{u,i}=\bar{u}+3\sqrt{\frac{\bar{u}}{n_i}}$, $\text{CL}_u=\bar{u}$, $\text{LCL}_{u,i}=\max\left(0,\;\bar{u}-3\sqrt{\frac{\bar{u}}{n_i}}\right)$ [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $\bar{u}=1{,}5$ dan $n=4$ unit per lot, $\text{UCL}_u=3{,}337$ dan $\text{LCL}_u=0{,}000$. Latihan: hitung batas ketika lot membesar menjadi $n=16$ unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila cacat saling mengelompok (clustering), variansi melampaui Poisson dan batas terlalu sempit.</p>
  <h4>Keterkaitan</h4>
  <p>Padanan fleksibel peta $c$ (Bab 6A) yang sejajar dengan peta $p$ tak sama (Bab 5C) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi cacat dengan jumlah unit lalu tetap memakai $\sqrt{\bar{u}}$ tanpa membagi $\sqrt{n_i}$.</p>
  </details>
  <details>
  <summary><h3>C. Batas Bertangga dan Terstandar pada Peta u</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan visualisasi laju cacat ketika jumlah unit yang diperiksa berubah tajam antar-periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memplot peta $u$ terstandar $Z_i$ maupun batas bertangga secara tepat [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan $\bar{u}$ terbobot pada data inspeksi tak seimbang</li>
    <li>Konversi laju $u_i$ ke skor $Z_i$ berbatas datar $\pm 3$</li>
    <li>Pemilihan cara penyajian terbaik bagi manajemen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran inspeksi $n_i$, skor $Z_i=(u_i-\bar{u})/\sqrt{\bar{u}/n_i}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas bertangga saat perubahan $n_i$ perlu terlihat langsung di grafik; gunakan $Z_i$ saat variasi $n_i$ sangat lebar [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lot 1 ($n_1=4, C_1=10, u_1=2{,}5$) dengan $\bar{u}=1{,}5$ memberi $Z_1=(2{,}5-1{,}5)/\sqrt{1{,}5/4}=1{,}63$ (di dalam batas). Latihan: hitung $Z_2$ untuk lot $n_2=25, C_2=55$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan regresi Poisson untuk kovariat penyebab cacat.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan konsistensi metode standardisasi antara Bab 5C dan Bab 6C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata tak terbobot dari $u_i$ yang memberi bobot sama pada lot kecil dan lot besar.</p>
  </details>
  <details>
  <summary><h3>D. Overdispersi Poisson dan Validasi Asumsi Independen</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi ketidaksesuaian terhadap asumsi variansi sama dengan rata-rata pada data cacah cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan rasio dispersi empiris dan mengenali gejala pengelompokan cacat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indikasi pengelompokan cacat (mis. goresan beruntun)</li>
    <li>Uji rasio variansi terhadap rata-rata ($s_c^2/\bar{c}$)</li>
    <li>Konsekuensi terhadap batas kendali $u'$ Laney</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variansi sampel $s_c^2$, rata-rata $\bar{c}$, rasio dispersi $\phi=s_c^2/\bar{c}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $\phi\gg 1$ (mis. $\phi>2$), selidiki ketergantungan antar-cacat atau heterogenitas unit sebelum memasang peta $c/u$ standar [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $20$ rol kain tercatat $\bar{c}=5{,}0$ tetapi $s_c^2=18{,}0$ ($\phi=3{,}6$); peta $c$ biasa memberi batas terlalu sempit. Latihan: sebutkan dua penyebab fisik pengelompokan cacat pada jalur pengecatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Model regresi binomial negatif berada di luar cakupan pengantar SPC ini.</p>
  <h4>Keterkaitan</h4>
  <p>Paralel langsung dengan isu overdispersi binomial di Bab 5D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai peta $c$ pada jumlah cacat akibat 1 kegagalan mesin besar yang menghasilkan puluhan bintik sekaligus.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Demerit dan Pembobotan Tingkat Keparahan Cacat</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan beberapa kelas keparahan cacat (kritis, mayor, minor) ke dalam satu indeks pemantauan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun statistik demerit $D_i$ dan batas kendalinya untuk audit produk kompleks [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi cacat kritis, mayor, dan minor</li>
    <li>Pembobotan skor demerit standar (mis. 100, 50, 10, 1)</li>
    <li>Interpretasi variansi komposit $\sigma_u^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cacah cacat kelas $k$ yaitu $c_{ik}$, bobot $w_k$, indeks demerit total $D_i=\sum w_k c_{ik}$, dan demerit per unit $u_i=D_i/n_i$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{CL}_u=\sum w_k\bar{u}_k$, $\hat{\sigma}_u=\sqrt{\frac{\sum w_k^2\bar{u}_k}{n_i}}$, dan batas $\text{CL}_u\pm 3\hat{\sigma}_u$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bobot $(10, 1)$ dengan $\bar{u}_1=0{,}1$ (mayor) dan $\bar{u}_2=1{,}0$ (minor) pada $n=1$ memberi $\text{CL}_u=2{,}0$ dan $\hat{\sigma}_u=\sqrt{100(0{,}1)+1(1{,}0)}=3{,}317$. Latihan: hitung $\text{UCL}_u$ untuk $n=5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan bobot harus disepakati lintas fungsi mutu dan rekayasa sebelum pemantauan dimulai.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perangkat pemantauan atribut sebelum beralih ke pola abnormal Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor kuadrat bobot $w_k^2$ saat menghitung variansi indeks demerit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Membaca Pola Tak Wajar pada Peta Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan pendeteksian pola non-acak (run rules), batas peringatan, serta diagnosis fisik di balik tren, siklus, pergeseran, dan stratifikasi.</p>
  <details>
  <summary><h3>A. Aturan Zona Western Electric dan Nelson</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pembagian zona $1\sigma$, $2\sigma$, dan $3\sigma$ untuk menangkap pergeseran sedang lebih cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan keempat aturan dasar Western Electric dan aturan utama Nelson secara akurat [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian peta menjadi Zona A ($2\text{–}3\sigma$), B ($1\text{–}2\sigma$), dan C ($0\text{–}1\sigma$)</li>
    <li>Aturan 1 titik $>3\sigma$, 2 dari 3 $>2\sigma$, 4 dari 5 $>1\sigma$, 8 berturut di satu sisi</li>
    <li>Peningkatan sensitivitas terhadap lonjakan laju alarm palsu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar zona $1\sigma_w=(\text{UCL}-\text{CL})/3$, indikator biner pelanggaran aturan ke-$r$ [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit: tandai titik yang memicu aturan 1–4 pada sisi yang sama dari garis tengah; jangan campurkan titik atas dan bawah untuk aturan 2 dari 3 atau 4 dari 5 [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $\text{CL}=50, \text{UCL}=56$ ($1\sigma=2$), tiga titik berurutan $54{,}5;\,52{,}1;\,55{,}0$ memicu aturan 2 dari 3 di Zona A atas ($>54$). Latihan: periksa apakah 8 titik $50{,}2;\,50{,}5;\,50{,}1;\,51{,}0;\,50{,}3;\,50{,}4;\,50{,}2;\,50{,}6$ memicu aturan run.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengaktifkan semua 8 aturan Nelson sekaligus menaikkan laju alarm palsu jauh melampaui $0{,}27$ persen.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan daya deteksi peta Bab 3–Bab 6 sebelum memasuki analisis kapabilitas Bab 8 [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan zona pada peta dengan batas asimetris atau pada peta $p/c$ kecil tanpa kewaspadaan.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Pola Tren, Pergeseran, dan Siklus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bentuk kurva waktu peta kendali dengan mekanisme fisik penyebab di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan pola tren naik/turun, lompatan level, dan osilasi periodik ke hipotesis akar masalah [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tren monotonik (keausan alat, degradasi katalis, penyumbatan filter)</li>
    <li>Pergeseran mendadak (lot bahan baru, operator baru, kalibrasi ulang)</li>
    <li>Pola siklus (variasi suhu siang/malam, kelelahan kerja, pergantian shift)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang tren (mis. 6 titik menaik/menurun berturut-turut), frekuensi osilasi periodik $f$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan stempel waktu awal perubahan pada peta terhadap buku catatan produksi untuk mempersempit kandidat sebab khusus [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kenaikan diameter poros sebanyak $0{,}002\text{ mm}$ per jam selama 7 jam berturut-turut konsisten dengan keausan pahat. Latihan: sebutkan dua penyebab potensial pola osilasi naik-turun tiap $4$ subgrup.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis spektral Fourier untuk deteksi periodisitas kompleks dibahas pada deret waktu lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan diagnostik operasional untuk kajian kasus Bab 18 [S1][S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti mesin saat melihat tren kecil tanpa memeriksa drift sensor ukur terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Pola Stratifikasi (Hugging the Center Line)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi saat titik terlalu rapat di dekat garis tengah sebagai indikasi masalah pengambilan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala stratifikasi (15 titik berurutan di Zona C) dan menelusuri sumbernya [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna statistik terlalu sedikit titik di Zona A dan B</li>
    <li>Sumber paling lazim: pencampuran dua populasi stabil dalam satu subgrup</li>
    <li>Perbaikan skema subgrup rasional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas Zona C yaitu $\text{CL}\pm 1\sigma_w$; pada distribusi normal peluang titik di Zona C ialah $68{,}27$ persen [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $15$ titik berurutan jatuh seluruhnya dalam Zona C ($P\approx 0{,}6827^{15}\approx 0{,}0033$), periksa apakah rata-rata subgrup menutupi perbedaan sistematis antar-mesin di dalam subgrup [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga mesin pengisian bekerja paralel (rata-rata $498, 500, 502\text{ g}$); mencampur 1 botol tiap mesin menghasilkan $\bar{X}\approx 500\text{ g}$ namun $R$ sangat lebar. Latihan: hitung peluang $14$ titik berturut di dalam Zona C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji variansi ANOVA terpisah (tersedia di Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan prinsip subgrup rasional di Bab 2C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan proses 'sangat presisi' hanya karena semua titik $\bar{X}$ berkumpul rapat di garis tengah.</p>
  </details>
  <details>
  <summary><h3>D. Pola Campuran (Mixture) dan Pola Dua Populasi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi ketiadaan titik di Zona C yang menandakan loncatan antara dua pusat proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola mixture (8 titik berturut di luar Zona C di kedua sisi garis tengah) [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi bimodal yang tergabung dalam satu peta kendali</li>
    <li>Ciri visual titik bergantian di Zona A/B atas dan bawah</li>
    <li>Strategi pemisahan peta (stratifikasi berdasarkan sumber)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak antar-pusat populasi $|\mu_1-\mu_2|$ dibanding simpangan baku dalam-populasi $\sigma$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan data berdasarkan kode pemasok, shift, atau lini; buat peta kendali terpisah untuk setiap strata yang teridentifikasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemasok A menghasilkan komponen rata-rata $10{,}4\text{ mm}$ dan pemasok B $9{,}6\text{ mm}$ sehingga gabungan berada di $10{,}0\text{ mm}$ dengan area tengah kosong. Latihan: sebutkan dampak pola mixture terhadap perhitungan indeks $C_p$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan Gaussian Mixture formal tidak dibahas pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7C dalam mencegah bias akibat heterogenitas sumber data [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kapasitas produksi menggunakan satu histogram tunggal yang sebenarnya merupakan gabungan dua distribusi.</p>
  </details>
  <details>
  <summary><h3>E. Efek Penggabungan Aturan Run terhadap Alarm Palsu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peningkatan probabilitas alarm palsu agregat ketika beberapa aturan sensitisasi dipakai bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami trade-off antara kepekaan deteksi pergeseran kecil dan beban investigasi palsu [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan laju $\alpha_{\text{gab}}$ dari $0{,}0027$ ke sekitar $0{,}01\text{–}0{,}02$</li>
    <li>Penurunan $\text{ARL}_0$ akibat aturan paralel</li>
    <li>Pedoman kapan memakai aturan tambahan secara selektif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata panjang larian terkendali $\text{ARL}_0$, laju alarm palsu aturan ke-$r$ ($\alpha_r$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebagai batas kasar independen, $1-\alpha_{\text{gab}}\approx\prod(1-\alpha_r)$; aktivasi 4 aturan Western Electric menurunkan $\text{ARL}_0$ dari $370$ ke sekitar $92$ subgrup [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hanya dua aturan aktif dengan $\alpha_1=0{,}0027$ dan $\alpha_2=0{,}005$, perkiraan kasar $\alpha_{\text{gab}}\le 0{,}0077$ (setidaknya $1$ alarm palsu tiap $\sim 130$ subgrup). Latihan: jelaskan mengapa peta CUSUM/EWMA (Bab 19) lebih rapi dibanding menumpuk banyak run rules.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan rantai Markov eksak untuk $\text{ARL}_0$ aturan run tidak diturunkan penuh di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pertimbangan transisi menuju Bab 19 (CUSUM & EWMA) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalakan seluruh aturan run default perangkat lunak tanpa menyadari meningkatnya alarm palsu empat kali lipat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kemampuan Proses (Process Capability)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan konsep stabilitas statistika dari kemampuan proses memenuhi batas spesifikasi pelanggan, beserta syarat normalitas dan analisis proporsi di luar toleransi.</p>
  <details>
  <summary><h3>A. Stabilitas vs Kemampuan Memenuhi Spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan suara proses (voice of the process) dari suara pelanggan (voice of the customer).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan proses ke dalam empat kuadran (stabil/tidak stabil vs mampu/tidak mampu) [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suara proses ($\pm 3\sigma$) dibanding batas spesifikasi ($\text{LSL},\text{USL}$)</li>
    <li>Mengapa proses terkendali masih dapat menghasilkan cacat tinggi</li>
    <li>Syarat mutlak stabilitas sebelum studi kapabilitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas spesifikasi bawah $\text{LSL}$, atas $\text{USL}$, sebaran alami $6\sigma$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks keputusan: bila proses belum stabil, kembali ke Bab 3–7; baru hitung metrik kapabilitas setelah bukti kestabilan terkonfirmasi [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proses pengisian stabil dengan $\mu=500\text{ g}, \sigma=2{,}0\text{ g}$ (sebaran $6\sigma=12\text{ g}$) tetapi spesifikasi pelanggan $496\text{–}504\text{ g}$ ($8\text{ g}$); proses terkendali namun tidak mampu. Latihan: gambar posisi sebaran terhadap toleransi dan hitung fraksi gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan angka indeks $C_p, C_{pk}, C_{pm}$ diperdalam penuh di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan konseptual dari pemantauan (Bab 3–7) ke evaluasi kapabilitas (Bab 9 & 16) [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas kendali $\text{UCL}/\text{LCL}$ dengan batas spesifikasi $\text{USL}/\text{LSL}$.</p>
  </details>
  <details>
  <summary><h3>B. Asumsi Normalitas dan Transformasi Data</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan asumsi normal sebelum menafsirkan sebaran $6\sigma$ sebagai cakupan $99{,}73$ persen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan pemeriksaan visual normal-probability plot dan mempertimbangkan transformasi bila miring [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan histogram kecil dibanding plot kuantil-kuantil (Q-Q plot)</li>
    <li>Dampak kemencengan pada estimasi proporsi cacat ekor</li>
    <li>Pengenalan transformasi Box-Cox dan pendekatan nonparametrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantil empiris $x_{(i)}$, probabilitas plot $p_i=(i-0{,}5)/n$, kuantil baku $z_i=\Phi^{-1}(p_i)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: plot $x_{(i)}$ terhadap $z_i$; bila menyimpang melengkung tajam (terutama pada data waktu tunggu atau kerataan), jangan terapkan rumus PPM normal langsung [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data waktu pengiriman memiliki ekor kanan panjang sehingga rata-rata bergeser di atas median; memakai $\mu\pm 3\sigma$ memberi batas bawah waktu negatif yang tidak masuk akal. Latihan: jelaskan mengapa transformasi $\ln(X)$ dapat membantu sebelum analisis.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian estimasi parameter maksimum likelihood Box-Cox berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Syarat keabsahan perhitungan PPM dan indeks di Bab 9 [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus kapabilitas normal pada karakteristik miring tajam seperti kebulatan atau konsentrasi pengotor.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir Sebaran Alami dan Batas Toleransi Alami</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan simpangan baku dalam-subgrup $\hat{\sigma}$ versus simpangan baku total $s_{\text{total}}$ secara benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapabilitas potensial jangka pendek ($\hat{\sigma}_{\text{within}}$) dari kinerja jangka panjang ($\hat{\sigma}_{\text{overall}}$) [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi $\hat{\sigma}_{\text{within}}=\bar{R}/d_2$ atau $\bar{S}/c_4$</li>
    <li>Estimasi $\hat{\sigma}_{\text{overall}}$ dari seluruh pengamatan</li>
    <li>Perbedaan makna $C_p/C_{pk}$ versus $P_p/P_{pk}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas toleransi alami: $\text{UNTL}=\mu+3\sigma$ dan $\text{LNTL}=\mu-3\sigma$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio $\hat{\sigma}_{\text{overall}}/\hat{\sigma}_{\text{within}}$; bila mendekati $1{,}0$, proses menunjukkan konsistensi baik antar-subgrup [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $\hat{\sigma}_{\text{within}}=1{,}2$ dan $\hat{\sigma}_{\text{overall}}=2{,}1$, terjadi pergeseran rata-rata antar-shift sebesar $\sqrt{2{,}1^2-1{,}2^2}=1{,}72$. Latihan: tafsirkan kondisi ketika kedua estimasi bernilai identik.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis selang kepercayaan indeks $P_{pk}$ dibahas singkat pada Bab 9E.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan sumber perbedaan penyebut indeks di Bab 9 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $s_{\text{total}}$ untuk menghitung $C_p$ jangka pendek atau sebaliknya mencampur istilah $C_{pk}$ dan $P_{pk}$.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Peluang Produk di Luar Spesifikasi (PPM)</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi jarak rata-rata ke batas spesifikasi menjadi prediksi cacat per sejuta unit (PPM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fraksi gagal atas, bawah, dan total dalam satuan persen maupun PPM [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi skor-$Z$ ke $\text{USL}$ dan $\text{LSL}$</li>
    <li>Satuan persen, fraksi, dan parts per million (PPM)</li>
    <li>Interpretasi tingkat kinerja $3\sigma$, $4\sigma$, dan $6\sigma$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$Z_{\text{USL}}=(\text{USL}-\mu)/\sigma$, $Z_{\text{LSL}}=(\mu-\text{LSL})/\sigma$, $\text{PPM}=[\Phi(-Z_{\text{USL}})+\Phi(-Z_{\text{LSL}})]\times 10^6$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua skor-$Z$, cari luas ekor normal baku, jumlahkan, lalu kalikan $10^6$ untuk mendapatkan PPM prediksi [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\text{LSL}=494, \text{USL}=506, \mu=500{,}5, \sigma=1{,}5$: $Z_{\text{USL}}=3{,}67$ (123 PPM), $Z_{\text{LSL}}=4{,}33$ (7 PPM), total $\approx$ 130 PPM. Latihan: hitung PPM jika $\mu$ bergeser ke $501{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai PPM normal sensitif terhadap ketidakpastian ekor bila ukuran sampel kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi arti praktis pada indeks $C_{pk}$ yang dihitung pada Bab 9 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontribusi ekor sisi yang lebih jauh padahal pada pergeseran kecil kedua ekor turut menyumbang cacat.</p>
  </details>
  <details>
  <summary><h3>E. Merancang Studi Pengumpulan Data Kapabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah pengamatan, rentang waktu, dan pengendalian lingkungan studi kapabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol pengumpulan data kapabilitas yang representatif terhadap variasi normal [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran sampel minimal (umumnya $20\text{–}25$ subgrup $\times 4\text{–}5$ unit)</li>
    <li>Cakupan pergantian bahan baku, operator, dan kondisi operasi</li>
    <li>Verifikasi sistem pengukuran sebelum pengumpulan data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah total observasi $N=m\cdot n$, kesalahan baku taksiran simpangan baku $\text{SE}(\hat{\sigma})\approx\sigma/\sqrt{2(N-1)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun jadwal sampel tersebar pada beberapa shift, pastikan stabilitas lewat peta kendali terlebih dahulu, lalu lanjutkan estimasi kapabilitas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengambil $100$ komponen berturut-turut dalam $10$ menit hanya mengukur variasi sesaat mesin, bukan variasi operasional mingguan. Latihan: rancang rencana pengambilan $125$ sampel sepanjang 5 hari kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur validasi gage R&R lintas penguji dibahas terpisah pada literatur pengukuran industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat kualitas data sebelum mengerjakan analisis Bab 9 dan Bab 16 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim kemampuan jangka panjang pabrik dari data sampel kecil $n=15$ unit dari satu lot tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Menghitung Indeks Kemampuan Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi, perhitungan, perbandingan, dan ketidakpastian penaksiran indeks kapabilitas $C_p$, $C_{pk}$, $C_{pm}$, serta $P_p/P_{pk}$.</p>
  <details>
  <summary><h3>A. Indeks Kemampuan Potensial (Cp)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur perbandingan lebar jendela spesifikasi terhadap sebaran alami proses $6\sigma$ tanpa memperhitungkan pemusatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menginterpretasikan $C_p$ untuk spesifikasi dua sisi [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna geometris rasio $(\text{USL}-\text{LSL})/(6\sigma)$</li>
    <li>Kriteria industri umum ($C_p\ge 1{,}00$ dan $C_p\ge 1{,}33$)</li>
    <li>Kebutaan $C_p$ terhadap pergeseran rata-rata proses</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_p=\frac{\text{USL}-\text{LSL}}{6\sigma}$ dengan $\hat{\sigma}=\bar{R}/d_2$ atau $\bar{S}/c_4$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $\text{USL}, \text{LSL}$, dan $\hat{\sigma}$; interpretasikan nilai $1{,}00$ sebagai batas minimum ($6\sigma$ tepat memenuhi toleransi) [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $\text{USL}=506, \text{LSL}=494, \hat{\sigma}=1{,}5$, diperoleh $C_p=12/9=1{,}333$. Latihan: berapa $\hat{\sigma}$ maksimum yang dibutuhkan agar $C_p=1{,}67$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dapat dipakai untuk spesifikasi satu sisi atau untuk menilai ketepatan pemusatan.</p>
  <h4>Keterkaitan</h4>
  <p>Dilengkapi segera oleh $C_{pk}$ pada Subbab B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai $C_p=2{,}0$ sebagai bukti produk bebas cacat padahal rata-rata proses meleset keluar $\text{USL}$.</p>
  </details>
  <details>
  <summary><h3>B. Indeks Kemampuan Aktual (Cpk, Cpu, dan Cpl)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan aspek sebaran sekaligus pemusatan rata-rata terhadap batas spesifikasi terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $C_{pu}$, $C_{pl}$, dan $C_{pk}$ serta menafsirkan kesenjangan $C_p-C_{pk}$ [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks satu sisi atas $C_{pu}$ dan bawah $C_{pl}$</li>
    <li>Definisi $C_{pk}=\min(C_{pu}, C_{pl})$</li>
    <li>Kondisi ketika $C_{pk}=C_p$ dan ketika $C_{pk}<0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{pu}=\frac{\text{USL}-\mu}{3\sigma}$, $C_{pl}=\frac{\mu-\text{LSL}}{3\sigma}$, $C_{pk}=\min(C_{pu},C_{pl})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua indeks satu sisi, ambil nilai terkecil; periksa selisih $C_p-C_{pk}$ untuk mengukur besar kerugian akibat ketidaktepatan pemusatan [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $\text{LSL}=494, \text{USL}=506, \mu=500{,}5, \hat{\sigma}=1{,}5$: $C_{pu}=1{,}222$, $C_{pl}=1{,}444$, maka $C_{pk}=1{,}222$. Latihan: tentukan $C_{pk}$ apabila $\mu$ bergeser ke $503{,}0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai $C_{pk}$ tetap mengasumsikan stabilitas dan distribusi normal bila dipakai mengestimasi PPM.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan bersama $C_p$ pada Bab 15 dan Bab 16 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata $C_{pu}$ dan $C_{pl}$ (yang justru menghasilkan kembali $C_p$) alih-alih nilai minimum.</p>
  </details>
  <details>
  <summary><h3>C. Indeks Taguchi (Cpm) dan Penalti Deviasi dari Target</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan kerugian kuadratik akibat melesetnya rata-rata proses dari nilai target nominal $T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $C_{pm}$ dan membandingkan kepekaannya terhadap pergeseran target dibanding $C_{pk}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut berbasis mean squared deviation $\sqrt{\sigma^2+(\mu-T)^2}$</li>
    <li>Hubungan aljabar $C_{pm}=C_p/\sqrt{1+((\mu-T)/\sigma)^2}$</li>
    <li>Peran $C_{pm}$ pada spesifikasi yang tidak harus simetris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target nominal $T$, bias $\mu-T$, dan $C_{pm}=\frac{\text{USL}-\text{LSL}}{6\sqrt{\sigma^2+(\mu-T)^2}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi simpangan kuadratik dari target $T$ pada penyebut, lalu bandingkan $C_{pm}$ terhadap $C_p$ dan $C_{pk}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\text{LSL}=494, \text{USL}=506, T=500, \mu=500{,}5, \sigma=1{,}5$: $C_{pm}=1{,}265$ (lebih rendah dari $C_p=1{,}333$). Latihan: hitung $C_{pm}$ bila $\mu=502{,}0$ dan $\sigma=1{,}0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi fungsi rugi kuadratik Taguchi simetris mungkin kurang pas untuk batas sepihak kritis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya analisis kapabilitas dua sisi dari Bab 9B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $C_{pm}$ dan $C_{pk}$ selalu memberi peringkat identik saat dua proses memiliki variasi dan bias berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Indeks Kinerja Jangka Panjang (Pp dan Ppk)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan metrik kinerja keseluruhan $P_p, P_{pk}$ dengan indeks potensial $C_p, C_{pk}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penggunaan $\hat{\sigma}_{\text{overall}}$ pada $P_p/P_{pk}$ dan menafsirkan kesenjangan terhadap $C_p/C_{pk}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $P_p=(\text{USL}-\text{LSL})/(6s_{\text{total}})$</li>
    <li>Perbedaan makna antara kapabilitas potensial dan kinerja teramati</li>
    <li>Interpretasi praktis ketika $C_{pk}\approx P_{pk}$ versus $C_{pk}\gg P_{pk}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan baku keseluruhan sampel $s_{\text{total}}=\sqrt{\frac{1}{N-1}\sum (X_k-\bar{X})^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $P_p$ dan $P_{pk}$ memakai $s_{\text{total}}$ lalu bandingkan dengan $C_p, C_{pk}$ berbasis $\hat{\sigma}_{\text{within}}$ untuk mendeteksi ketidakstabilan antar-subgrup [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $C_{pk}=1{,}50$ tetapi $P_{pk}=0{,}95$, proses sebenarnya mampu secara sesaat namun mengalami pergeseran antar-shift atau antar-lot. Latihan: sebutkan tindakan perbaikan pertama yang paling tepat pada kondisi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas secara rinci standar otomotif AIAG PPAP di luar makna statistik dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pemisahan variasi pada Bab 8C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan $P_{pk}$ di kolom $C_{pk}$ tanpa menyebut jenis penaksir simpangan baku yang dipakai.</p>
  </details>
  <details>
  <summary><h3>E. Selang Kepercayaan bagi Taksiran Cp dan Cpk</h3></summary>
  <p><strong>Catatan:</strong> Menyertakan ketidakpastian sampling agar klaim kapabilitas tidak hanya bergantung pada satu angka titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selang kepercayaan $95$ persen untuk $C_p$ (distribusi $\chi^2$) dan aproksimasi $C_{pk}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa $\hat{C}_p$ dari sampel kecil berfluktuasi lebar</li>
    <li>Selang eksak $C_p$ melalui kuantil $\chi^2_{N-1}$</li>
    <li>Aproksimasi batas kepercayaan $C_{pk}$ (Bissell/Zhang)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Derajat kebebasan $\nu=N-1$, taksiran $\hat{C}_p$, $\hat{C}_{pk}$, dan kuantil $\chi^2_{\alpha/2,\nu}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>SK $(1-\alpha)$ untuk $C_p$: $\left[\hat{C}_p\sqrt{\frac{\chi^2_{\alpha/2,\nu}}{\nu}},\;\hat{C}_p\sqrt{\frac{\chi^2_{1-\alpha/2,\nu}}{\nu}}\right]$; aproksimasi SE untuk $\hat{C}_{pk}$: $\sqrt{\frac{1}{9N}+\frac{\hat{C}_{pk}^2}{2(N-1)}}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $N=50, \hat{C}_{pk}=1{,}33$, $\text{SE}\approx\sqrt{1/450+1{,}769/98}=0{,}142$, memberi SK $95$ persen sekitar $[1{,}05;\,1{,}61]$. Latihan: hitung lebar SK jika sampel diperbesar ke $N=200$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan eksak distribusi non-sentral-$t$ bagi $\hat{C}_{pk}$ hanya disebutkan sebagai referensi lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian estimasi titik kapabilitas Bab 9A–D dengan disiplin inferensi statistika [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim target pelanggan $C_{pk}\ge 1{,}33$ sudah terpenuhi saat batas bawah SK $95$ persen masih $1{,}05$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Menentukan Batas Kendali dari Data Operasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas alur kerja Fase I dari pengambilan data mentah, penghitungan batas percobaan, pembersihan berbasis bukti sebab khusus, hingga penguncian batas Fase II dan peta pengamatan tunggal ($I\text{-MR}$).</p>
  <details>
  <summary><h3>A. Tahap Pengumpulan Data dan Perhitungan Batas Percobaan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah sistematis pembangunan batas percobaan (trial control limits) dari $20\text{–}25$ subgrup awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas percobaan untuk pasangan peta variabel maupun peta atribut [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi $m\ge 20\text{–}25$ subgrup sebelum mengunci batas</li>
    <li>Pencatatan kronologis dan pelabelan kondisi operasi</li>
    <li>Perhitungan garis tengah dan batas percobaan awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah subgrup awal $m$, ukuran $n$, batas percobaan $\text{UCL}_0, \text{CL}_0, \text{LCL}_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel $m$ subgrup, hitung statistik per subgrup, hitung rata-rata menyeluruh, lalu pasang batas percobaan menggunakan konstanta Bab 11 [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $25$ subgrup pengisian botol ($n=5$), hitung $\bar{X}_i$ dan $R_i$ dulu, baru hitung $\bar{\bar{X}}$ dan $\bar{R}$ untuk batas percobaan. Latihan: sebutkan mengapa $m=5$ subgrup terlalu sedikit untuk batas awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas otomatisasi basis data pabrik atau skrip SQL.</p>
  <h4>Keterkaitan</h4>
  <p>Operasionalisasi langsung konsep Fase I (Bab 1D) dan rumus Bab 3–6 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas percobaan yang belum dievaluasi langsung sebagai standar tetap selama setahun.</p>
  </details>
  <details>
  <summary><h3>B. Investigasi dan Penghapusan Titik Sebab Khusus</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan objektif kapan titik keluar kendali boleh dihapus saat merevisi batas Fase I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penghapusan titik berbukti sebab khusus dari penghapusan sembarangan (cherry-picking) [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban adanya bukti lapangan terdokumentasi</li>
    <li>Prosedur iteratif hitung-ulang batas setelah penghapusan</li>
    <li>Dampak penyempitan batas pada tahap revisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan subgrup awal $m$, subgrup berbukti sebab khusus $k$, sisa subgrup $m'=m-k$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus hanya subgrup dengan akar masalah terverifikasi dan telah diperbaiki; hitung ulang $\bar{R}'$, $\bar{\bar{X}}'$, dan batas baru; ulangi pemeriksaan pada sisa data [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 2 dari 25 subgrup keluar batas dan hanya 1 punya catatan listrik padam, hapus hanya 1 subgrup itu ($m'=24$). Latihan: jelaskan risiko bias bila semua titik keluar batas dihapus tanpa bukti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik statistik robust (median/MAD) untuk Fase I penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pencemaran batas Fase II yang dibahas di Subbab C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus titik keluar kendali secara berulang-ulang sampai tidak ada lagi titik yang menembus garis batas.</p>
  </details>
  <details>
  <summary><h3>C. Penguncian dan Pembaruan Batas Fase II</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan masa berlaku batas terkendali serta kondisi pemicu perhitungan ulang di masa mendatang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan kebijakan peninjauan batas kendali berkala untuk proses yang terus berkembang [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan batas revisi sebagai standar pemantauan berjalan</li>
    <li>Pemicu revisi (perbaikan proses terkonfirmasi, penggantian mesin, bahan baru)</li>
    <li>Dokumentasi riwayat perubahan batas (change log)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas standar Fase II $(\text{CL}_{\text{II}}, \text{UCL}_{\text{II}}, \text{LCL}_{\text{II}})$ dan tanggal efektif berlaku [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan batas final tanpa mengubahnya karena fluktuasi harian biasa; revisi hanya setelah perubahan sistem resmi dan $20\text{–}25$ subgrup baru terkonfirmasi stabil [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah pergantian pompa pengisi menghasilkan pengurangan $\bar{R}$ sebesar $35$ persen selama 25 subgrup, batas kendali diperbarui resmi. Latihan: rancang kolom wajib log perubahan batas kendali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas algoritma adaptive control chart berbasis pembelajaran mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus Fase I $\to$ Fase II yang diperkenalkan di Bab 1D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang batas setiap minggu secara otomatis sehingga pergeseran lambat terserap ke dalam garis tengah.</p>
  </details>
  <details>
  <summary><h3>D. Peta Pengamatan Tunggal dan Rentang Bergerak (I-MR)</h3></summary>
  <p><strong>Catatan:</strong> Membangun peta kendali ketika setiap periode hanya menghasilkan satu pengukuran ($n=1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas peta $I$ dan $MR$ dengan konstanta $E_2=2{,}660$ dan $D_4=3{,}267$ [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi pemakaian (pengukuran mahal, destruktif, atau laju produksi lambat)</li>
    <li>Definisi rentang bergerak $MR_i=|X_i-X_{i-1}|$</li>
    <li>Penggunaan konstanta $n=2$ ($d_2=1{,}128, D_4=3{,}267$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengamatan tunggal $X_i$, $MR_i=|X_i-X_{i-1}|$, $\overline{MR}=\frac{1}{m-1}\sum_{i=2}^m MR_i$, $\hat{\sigma}=\overline{MR}/1{,}128$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{UCL}_I=\bar{X}+3\overline{MR}/1{,}128=\bar{X}+2{,}660\overline{MR}$, $\text{LCL}_I=\bar{X}-2{,}660\overline{MR}$; $\text{UCL}_{MR}=3{,}267\overline{MR}$, $\text{LCL}_{MR}=0$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $\bar{X}=20{,}0$ dan $\overline{MR}=1{,}6$, maka $\hat{\sigma}=1{,}418$, $\text{UCL}_I=24{,}256$, $\text{LCL}_I=15{,}744$, dan $\text{UCL}_{MR}=5{,}227$. Latihan: hitung ulang jika $\overline{MR}=2{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta $I\text{-MR}$ sensitif terhadap non-normalitas kuat karena tidak mendapat perlindungan teorema batas pusat.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif wajib bagi peta $\bar{X}\text{-}R$ saat subgrup $n=1$ [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung batas peta $I$ memakai simpangan baku total $s$ tanpa memeriksa stabilitas $MR$ terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Batas terhadap Data Baru dan Rekonsiliasi Shift</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan batas kendali yang telah dikunci ketika dipakai memantau beberapa shift berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah batas tunggal valid bagi lintas shift atau perlu dipisahkan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian proporsi alarm awal pada $30$ titik Fase II pertama</li>
    <li>Pola pergeseran sistematis antar-shift</li>
    <li>Kriteria pemisahan peta per lini atau operator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi sinyal di luar kendali empiris, rata-rata per shift $\bar{X}_A, \bar{X}_B$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila lebih dari $1\text{–}2$ titik dari $30$ pengamatan pertama memicu alarm tanpa gangguan nyata, audit ulang keseragaman antar-shift dan alat ukur [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Shift pagi selalu berada di atas $\text{CL}$ sedangkan shift malam di bawah $\text{CL}$; periksa perbedaan prosedur kalibrasi timbangan saat serah terima shift. Latihan: buat kriteria eskalasi bila 3 alarm muncul dalam 1 minggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji formal kesamaan rata-rata antar-shift dibahas pada ANOVA (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan penetapan batas operasional dengan pemantauan kasus Bab 18 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan data beberapa operator baru dan berpengalaman tanpa mengecek perbedaan sistematis di antara keduanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel Konstanta Peta Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendokumentasikan asal-usul matematis, cara pembacaan, interpolasi, dan validasi seluruh konstanta baku peta variabel ($A_2, A_3, B_3, B_4, D_3, D_4, d_2, d_3, c_4$).</p>
  <details>
  <summary><h3>A. Tabel Faktor Peta X̄-R (A2, D3, D4, d2, d3)</h3></summary>
  <p><strong>Catatan:</strong> Merinci nilai dan fungsi setiap konstanta peta rentang untuk ukuran subgrup $n=2$ hingga $n=10$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menerapkan lima faktor peta $\bar{X}\text{-}R$ dengan benar tanpa tertukar [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar nilai standar $n=2\text{–}10$</li>
    <li>Fungsi estimasi $\hat{\sigma}=\bar{R}/d_2$</li>
    <li>Hubungan antara $d_2, d_3$ dengan $A_2, D_3, D_4$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta $d_2(n)=E(R/\sigma)$, $d_3(n)=\text{SD}(R/\sigma)$, $A_2=3/(d_2\sqrt{n})$, $D_3=\max(0,1-3d_3/d_2)$, $D_4=1+3d_3/d_2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $n=4$: $d_2=2{,}059, d_3=0{,}880, A_2=0{,}729, D_3=0, D_4=2{,}282$. Untuk $n=5$: $d_2=2{,}326, d_3=0{,}864, A_2=0{,}577, D_3=0, D_4=2{,}114$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Verifikasi $A_2$ pada $n=4$: $3/(2{,}059\times\sqrt{4})=3/4{,}118=0{,}7285\approx 0{,}729$. Latihan: verifikasi $D_4$ pada $n=7$ ($d_2=2{,}704, d_3=0{,}833$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak disarankan memakai tabel peta $R$ untuk $n>10$ karena kehilangan efisiensi dibanding $S$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan numerik resmi bagi Bab 3, 4, 10, dan 13 [S1][S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca baris $n=4$ padahal setiap subgrup berisi $5$ sampel (atau sebaliknya).</p>
  </details>
  <details>
  <summary><h3>B. Tabel Faktor Peta X̄-S (A3, B3, B4, c4)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan konstanta tak bias simpangan baku beserta hubungannya dengan fungsi Gamma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan menghitung nilai $c_4, A_3, B_3, B_4$ untuk ukuran subgrup hingga besar [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi eksak $c_4=\sqrt{\frac{2}{n-1}}\frac{\Gamma(n/2)}{\Gamma((n-1)/2)}$</li>
    <li>Perbandingan konvergensi $c_4\to 1$ saat $n$ membesar</li>
    <li>Rumus $A_3, B_3, B_4$ untuk batas kendali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor koreksi bias $c_4(n)$, $A_3=3/(c_4\sqrt{n})$, $B_3=\max(0,1-3\sqrt{1-c_4^2}/c_4)$, $B_4=1+3\sqrt{1-c_4^2}/c_4$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aproksimasi cepat bila tabel tak tersedia untuk $n$ besar: $c_4\approx\frac{4(n-1)}{4n-3}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=10$, tabel memberi $c_4=0{,}9727$ sedangkan aproksimasi memberi $36/37=0{,}9730$ (selisih $<0{,}0004$). Latihan: verifikasi $A_3$ untuk $n=10$ dari $c_4=0{,}9727$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan $c_4$ hanya tepat bila data berasal dari distribusi normal.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang perhitungan Bab 3C, Bab 4C, dan Bab 4D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan konstanta $A_2$ pada persamaan berbasis $\bar{S}$ atau sebaliknya memakai $A_3$ pada $\bar{R}$.</p>
  </details>
  <details>
  <summary><h3>C. Konstanta Standar Diketahui (A, B5, B6, D1, D2)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan faktor batas Fase II ketika $\sigma_0$ telah diketahui terhadap faktor Fase I berbasis $\bar{R}$ atau $\bar{S}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan $A=3/\sqrt{n}$, $D_1/D_2$, dan $B_5/B_6$ tanpa tertukar dengan $A_2/A_3$ [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan $D_1=\max(0,d_2-3d_3)$ dan $D_2=d_2+3d_3$</li>
    <li>Penerapan $B_5=\max(0,c_4-3\sqrt{1-c_4^2})$ dan $B_6=c_4+3\sqrt{1-c_4^2}$</li>
    <li>Kapan standar diketahui sah dipakai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter standar $\sigma_0$, koefisien $A, B_5, B_6, D_1, D_2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila $\sigma_0$ diketahui: $\text{UCL}_R=D_2\sigma_0, \text{LCL}_R=D_1\sigma_0$; $\text{UCL}_S=B_6\sigma_0, \text{LCL}_S=B_5\sigma_0$ [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=5$ ($d_2=2{,}326, d_3=0{,}864$), $D_2=2{,}326+3(0{,}864)=4{,}918$; jika $\sigma_0=2{,}0$, $\text{UCL}_R=9{,}836$. Latihan: hitung $B_6$ untuk $n=5$ ($c_4=0{,}9400$).</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta $D_1, D_2, B_5, B_6$ mengasumsikan $\sigma_0$ bebas galat sampling.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3A untuk peta standar diketahui [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $\bar{R}$ dengan $D_2$ alih-alih $D_4$ (menghasilkan batas dua kali lipat terlalu lebar).</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Konstanta dengan Standar ISO 7870-2:2023</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesesuaian simbol dan pembulatan tabel konstanta Amerika (Montgomery/ASTM) terhadap ISO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyamakan notasi tabel buku teks dan tabel dokumen audit ISO 7870-2:2023 [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesesuaian nilai numerik hingga 3 angka desimal</li>
    <li>Perbedaan kecil pada pembulatan batas peringatan ($2\sigma$)</li>
    <li>Dokumentasi sumber tabel dalam laporan audit mutu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pembulatan 3 desimal, batas kendali $3\sigma$ (action limits), batas peringatan $2\sigma$ (warning limits) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap laporan SPC mencantumkan versi rujukan tabel (mis. Montgomery ed. 8 atau ISO 7870-2:2023) dan gunakan ketelitian konsisten sebelum pembulatan akhir [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $n=5$, $A_2=0{,}577$ identik di kedua standar; batas peringatan $2\sigma$ memakai $\frac{2}{3}A_2=0{,}385$. Latihan: tentukan batas peringatan peta $R$ untuk $n=5$ menggunakan $d_2, d_3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas tabel khusus ISO 7870-3 (peta penerimaan) atau 7870-4 (CUSUM).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori tabel di Bab 11 dengan kerangka regulasi mutu di Bab 1B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur batas peringatan $2\sigma$ dengan batas kendali tindakan $3\sigma$ tanpa pembedaan visual.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Konstanta Melalui Simulasi Monte Carlo</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara membuktikan nilai $d_2$ dan $d_3$ secara mandiri menggunakan komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi nilai konstanta peta kendali via simulasi sampel normal baku $N(0,1)$ [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembangkitan $B=100\,000$ subgrup berukuran $n$ dari $N(0,1)$</li>
    <li>Menghitung rata-rata dan simpangan baku rentang simulasi</li>
    <li>Memeriksa konvergensi galat baku simulasi $\propto 1/\sqrt{B}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak ulangan $B$, rentang terstandar $W_b=\max(Z_{b,1..n})-\min(Z_{b,1..n})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taksiran simulasi $\hat{d}_2=\bar{W}$ dan $\hat{d}_3=s_W$; bandingkan dengan nilai tabel Montgomery [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $n=5$ dan $B=100\,000$, rata-rata $W_b$ mendekati $2{,}326$ dengan selisih di bawah $0{,}005$. Latihan: tulis pseudocode untuk memverifikasi nilai $c_4$ pada $n=6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian integral ganda eksak distribusi rentang tidak dibahas dalam bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pemahaman praktis asal-usul angka tabel Bab 11A–B [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap konstanta $d_2, c_4$ bersifat universal untuk semua distribusi miring seperti eksponensial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum dalam Pengendalian Mutu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan konseptual dan operasional paling sering dijumpai pada praktik SPC industri beserta tindakan pencegahannya.</p>
  <details>
  <summary><h3>A. Mencampuradukkan Batas Kendali dan Batas Spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bahaya memplot $\text{USL}/\text{LSL}$ pada peta $\bar{X}$ seolah menggantikan batas kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa batas spesifikasi pada peta rata-rata subgrup menyesatkan secara statistika [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan skala individu ($X$) versus rata-rata subgrup ($\bar{X}$)</li>
    <li>Ilusi 'aman' ketika rata-rata masih di dalam $\text{USL}/\text{LSL}$ meski banyak unit cacat</li>
    <li>Cara benar membandingkan proses terhadap spesifikasi (histogram/kapabilitas)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi individu $\text{USL}-\text{LSL}$, sebaran rata-rata $\sigma/\sqrt{n}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas spesifikasi hanya pada peta pengamatan tunggal ($n=1$) atau histogram individu, jangan sebagai pengganti $\text{UCL}/\text{LCL}$ peta $\bar{X}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $\sigma=2{,}0, n=4$, dan batas spesifikasi $\pm 3{,}0$ dari target, batas $\bar{X}$ seharusnya $\pm 3(2/2)=\pm 3{,}0$, padahal $13{,}4$ persen unit individu sudah berada di luar spesifikasi. Latihan: hitung fraksi unit gagal tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas spesifikasi termodifikasi (modified control limits) diulas terbatas pada literatur lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pemisahan peran Bab 3 (kendali) dan Bab 8 (kapabilitas) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai garis spesifikasi pelanggan sebagai batas kendali harian operator pada peta $\bar{X}$.</p>
  </details>
  <details>
  <summary><h3>B. Penafsiran Keliru atas Sinyal dan Tidak Menindaklanjuti</h3></summary>
  <p><strong>Catatan:</strong> Mengulas kegagalan organisasi menjadikan grafik SPC sebagai alat tindakan nyata di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala 'wallpaper charting' dan merancang rencana tindakan terikat waktu [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya menumpuk grafik akhir bulan tanpa tinjauan real-time</li>
    <li>Menunda investigasi hingga muncul banyak titik keluar kendali</li>
    <li>Menghapus titik alarm tanpa catatan penyebab</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator waktu respons sinyal (time-to-action) dan kelengkapan entri OCAP [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan standar waktu respons maksimal per tingkat alarm dan wajibkan kolom 'Penyebab & Tindakan' terisi sebelum lot dilanjutkan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grafik dipasang di papan tetapi titik keluar kendali dibiarkan tanpa paraf supervisor selama 3 shift. Latihan: susun templat tabel OCAP ringkas berisi 4 kolom esensial.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas aspek psikologi perilaku manajemen mutu secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat prosedur Bab 2B dan Bab 10B [S1][S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung keberhasilan program SPC dari jumlah grafik yang dicetak alih-alih jumlah sebab khusus yang dieliminasi.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan Perubahan Alat Ukur dan Pembulatan Kasar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak resolusi instrumen yang buruk dan bias kalibrasi terhadap kepekaan peta kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa aturan resolusi minimum (minimal 10 tingkat bacaan) pada data subgrup [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala nilai rentang bernilai nol terlalu sering (chunky data)</li>
    <li>Pengaruh pergeseran kalibrasi yang tampak seperti pergeseran proses</li>
    <li>Pentingnya menjaga satu satuan bacaan konsisten</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi ukur $\Delta$, simpangan baku proses $\sigma$, rasio $\sigma/\Delta$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan paling sedikit $5$ nilai unik berbeda muncul di dalam rentang subgrup normal (atau $\Delta\le\sigma/4$) agar estimasi $R$ dan $S$ tidak terdistorsi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $\sigma=0{,}4\text{ mm}$ namun jangka sorong dibulatkan ke $1\text{ mm}$ terdekat, sebagian besar subgrup memberi $R=0$ sehingga $\text{UCL}_R$ terlalu sempit. Latihan: tentukan resolusi timbangan minimum untuk proses dengan $\sigma=0{,}25\text{ g}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi lengkap repeatability & reproducibility (Gage R&R) tidak diperluas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung evaluasi titik $\text{LCL}_S$ di Bab 4E [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan lonjakan rata-rata berasal dari bahan baku padahal alat ukur baru saja jatuh atau belum dikalibrasi.</p>
  </details>
  <details>
  <summary><h3>D. Salah Pilih Jenis Peta dan Salah Ukuran Subgrup</h3></summary>
  <p><strong>Catatan:</strong> Menginventarisasi kesalahan umum pencocokan jenis data dengan rumus peta kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit pemilihan peta yang salah dan mengoreksinya ke keluarga peta yang sah [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memakai peta $p$ untuk cacah cacat per unit (seharusnya $c/u$)</li>
    <li>Memakai peta $c$ ketika ukuran lot inspeksi berubah (seharusnya $u$)</li>
    <li>Memakai peta $\bar{X}\text{-}R$ untuk data tunggal $n=1$ (seharusnya $I\text{-MR}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jenis data, konstansi ukuran sampel $n$, satuan unit inspeksi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ulang daftar periksa tiga pertanyaan: (1) variabel atau atribut? (2) cacat biner atau hitung cacat majemuk? (3) $n$ konstan atau berubah? [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim QA memantau jumlah keluhan per bulan dengan peta $p$ padahal tidak ada penyebut jumlah transaksi yang jelas. Latihan: tentukan peta tepat bila penyebut transaksi bervariasi dari $800$ sampai $1\,500$ per bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta multivariat ($T^2$ Hotelling) berada di luar cakupan buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang penguasaan materi Bab 3–Bab 6 [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih peta semata karena fitur bawaan perangkat lunak tanpa memverifikasi asumsi distribusi.</p>
  </details>
  <details>
  <summary><h3>E. Bias Eksklusi dan Salah Penafsiran Kapabilitas</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji kesalahan melaporkan $C_{pk}$ tanpa stabilitas, tanpa normalitas, atau tanpa rentang ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun audit mutu ringkas terhadap klaim $C_{pk}$ dari pemasok maupun laporan internal [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klaim $C_{pk}$ tinggi dari proses belum terkendali</li>
    <li>Mengabaikan sampel kecil yang memberi lebar selang kepercayaan besar</li>
    <li>Membandingkan $C_{pk}$ antar-produk tanpa menyebut basis $\hat{\sigma}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesesuaian syarat stabilitas, normalitas, dan ukuran sampel minimal $N$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi 4 poin sebelum menyetujui angka $C_{pk}$: bukti peta kendali stabil, bukti plot normalitas, metode penaksir $\sigma$ (within vs overall), dan jumlah data $N$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemasok melampirkan $C_{pk}=1{,}6$ tanpa peta kendali; pemeriksaan ulang menunjukkan 3 lot terakhir berada di luar batas atas. Latihan: buat tiga pertanyaan audit cepat untuk laporan kapabilitas pemasok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sanksi kontraktual atau klaim hukum penjaminan mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kehati-hatian penerapan Bab 8–Bab 9 pada kajian kasus Bab 16 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima satu angka $C_{pk}$ dari pemasok sebagai jaminan mutlak tanpa memeriksa bukti kestabilannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terstruktur Peta Rata-Rata (X̄-R dan X̄-S)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian soal komputasi lengkap beserta prosedur pemeriksaan langkah demi langkah untuk peta variabel.</p>
  <details>
  <summary><h3>A. Latihan Penentuan Batas Percobaan X̄-R (n=4)</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan manual garis tengah dan batas kendali dari tabel subgrup pengisian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\bar{\bar{X}}, \bar{R}, \text{UCL}, \text{LCL}$ peta $\bar{X}\text{-}R$ tanpa kesalahan konstanta [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan konstanta $n=4$: $A_2=0{,}729, D_3=0, D_4=2{,}282$</li>
    <li>Evaluasi berurutan peta $R$ lalu peta $\bar{X}$</li>
    <li>Pembulatan akhir konsisten tiga desimal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $\bar{\bar{X}}, \bar{R}$, konstanta $A_2, D_3, D_4$ pada $n=4$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\text{UCL}_R=2{,}282\bar{R}$, $\text{LCL}_R=0$; kemudian $\text{UCL}_{\bar{X}}=\bar{\bar{X}}+0{,}729\bar{R}$ dan $\text{LCL}_{\bar{X}}=\bar{\bar{X}}-0{,}729\bar{R}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Dari $20$ subgrup ($n=4$) diperoleh $\bar{\bar{X}}=500{,}2$ dan $\bar{R}=2{,}4$, sehingga $\text{UCL}_R=5{,}477$, $\text{UCL}_{\bar{X}}=501{,}950$, $\text{LCL}_{\bar{X}}=498{,}450$. Latihan: uji status subgrup baru $(500{,}0;\,501{,}5;\,502{,}0;\,501{,}3)$ terhadap kedua peta.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh angka menggunakan asumsi stabilitas Fase I awal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan rumus Bab 3B, Bab 4A, dan tabel Bab 11A [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengevaluasi peta $\bar{X}$ saat subgrup ke-14 melampaui $\text{UCL}_R$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Revisi Batas Setelah Eliminasi Sebab Khusus</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan ulang $\bar{\bar{X}}'$, $\bar{R}'$, dan batas revisi saat subgrup berbukti sebab khusus dihapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbarui batas kendali secara akurat dari jumlah subgrup tersisa $m'$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan jumlah total subgrup $\sum \bar{X}_i$ dan $\sum R_i$</li>
    <li>Pembagian dengan $m'$ yang telah diperbarui</li>
    <li>Pemeriksaan ulang titik tersisa terhadap batas baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$m=20$, subgrup dihapus $k=1$ ($m'=19$), rata-rata revisi $\bar{\bar{X}}', \bar{R}'$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\bar{\bar{X}}'=(m\bar{\bar{X}}-\bar{X}_{\text{hapus}})/m'$, $\bar{R}'=(m\bar{R}-R_{\text{hapus}})/m'$, lalu hitung batas baru dengan konstanta sama [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Jika subgrup dengan $\bar{X}=502{,}2, R=6{,}2$ dihapus karena katup macet ($m'=19$), maka $\bar{\bar{X}}'=(20\cdot 500{,}2-502{,}2)/19=500{,}09$ dan $\bar{R}'=(20\cdot 2{,}4-6{,}2)/19=2{,}20$. Latihan: hitung $\text{UCL}'_{\bar{X}}$ dan $\text{UCL}'_R$ revisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghapus titik tanpa bukti tertulis dilarang dalam prosedur revisi.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung untuk aturan revisi Bab 10B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap membagi jumlah baru dengan $m=20$ alih-alih $m'=19$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Peta X̄-S untuk Subgrup Besar (n=10)</h3></summary>
  <p><strong>Catatan:</strong> Melatih transisi menuju peta berbasis simpangan baku sampel pada ukuran subgrup $10$ unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas peta $\bar{X}$ dan $S$ memakai $A_3, B_3, B_4$ pada $n=10$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan konstanta $n=10$: $A_3=0{,}975, B_3=0{,}284, B_4=1{,}716, c_4=0{,}9727$</li>
    <li>Penaksiran $\hat{\sigma}=\bar{S}/c_4$</li>
    <li>Identifikasi titik di bawah $\text{LCL}_S$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata $\bar{\bar{X}}, \bar{S}$, konstanta $n=10$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\text{UCL}_S=1{,}716\bar{S}$, $\text{LCL}_S=0{,}284\bar{S}$, $\text{UCL}_{\bar{X}}=\bar{\bar{X}}+0{,}975\bar{S}$, $\text{LCL}_{\bar{X}}=\bar{\bar{X}}-0{,}975\bar{S}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Dengan $\bar{\bar{X}}=25{,}0$ dan $\bar{S}=1{,}20$, diperoleh $\text{UCL}_S=2{,}059$, $\text{LCL}_S=0{,}341$, $\text{UCL}_{\bar{X}}=26{,}170$, $\text{LCL}_{\bar{X}}=23{,}830$, dan $\hat{\sigma}=1{,}234$. Latihan: cek status subgrup dengan $\bar{X}=25{,}5$ dan $S=0{,}25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan data mendekati normal untuk keabsahan faktor $c_4$.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penerapan Bab 3C dan Bab 4C pada kasus numerik [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa pada $n=10$, $\text{LCL}_S$ sudah positif sehingga $S=0{,}25$ adalah sinyal sebab khusus.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Peta Pengamatan Tunggal (I-MR)</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan rentang bergerak berpasangan serta penentuan batas peta $I$ dan $MR$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $MR_i$, $\overline{MR}$, dan kedua batas kendali dari deret pengamatan tunggal [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan tabel selisih absolut antar-pengamatan berurutan</li>
    <li>Penggunaan faktor $2{,}660$ dan $3{,}267$</li>
    <li>Pengecekan autokorelasi dasar secara visual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret $X_1, X_2, \dots, X_m$; rentang bergerak sebanyak $m-1$ buah [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\bar{X}$ dari seluruh $m$ titik, $\overline{MR}$ dari $m-1$ selisih, lalu $\text{UCL}_I=\bar{X}+2{,}660\overline{MR}$ dan $\text{UCL}_{MR}=3{,}267\overline{MR}$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Deret $10{,}2;\,10{,}5;\,10{,}1;\,10{,}8;\,10{,}4$ memiliki $\bar{X}=10{,}40$ dan $MR=0{,}3;\,0{,}4;\,0{,}7;\,0{,}4$ ($\overline{MR}=0{,}45$), memberi $\text{UCL}_I=11{,}60, \text{LCL}_I=9{,}20, \text{UCL}_{MR}=1{,}47$. Latihan: ulangi bila titik ke-6 adalah $12{,}1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Lima titik hanya untuk latihan hitungan manual; penerapan nyata tetap butuh $m\ge 20$.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan metode Bab 10D dalam format soal siap kerja [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi jumlah $MR$ dengan $m$ alih-alih $m-1$ saat menghitung $\overline{MR}$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Gabungan Aturan Zona Western Electric</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemeriksaan cepat 4 aturan zona pada satu urutan skor $\bar{X}_i$ yang sudah dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi secara tepat nomor aturan dan indeks subgrup pemicu alarm [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung batas zona $1\sigma, 2\sigma, 3\sigma$</li>
    <li>Menandai sisi atas (+) atau bawah (-) tiap titik</li>
    <li>Menemukan titik pertama pemicu sinyal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar zona $1\sigma_{\bar{X}}=A_2\bar{R}/3$ atau $\sigma_0/\sqrt{n}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi tiap titik menjadi skor $z_i=(\bar{X}_i-\text{CL})/\sigma_{\bar{X}}$, lalu periksa aturan 1 sampai 4 berurutan [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Urutan $z_i$: $+0{,}5, +1{,}2, +1{,}4, +0{,}8, +1{,}1, +1{,}5$ memicu aturan 4 dari 5 titik di atas $+1\sigma$ pada titik ke-6 ($+1{,}2, +1{,}4, +1{,}1, +1{,}5$ dalam jendela titik 2–6). Latihan: uji deret $+2{,}2, -2{,}3, +2{,}4$ apakah memicu aturan 2 dari 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pola aturan 2 dari 3 dan 4 dari 5 mensyaratkan titik berada pada sisi garis tengah yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih penerapan Bab 7A pada data numerik [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung pelanggaran $+2{,}2$ dan $-2{,}3$ sebagai satu pasangan alarm aturan 2 dari 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Terstruktur Peta Proporsi dan Cacat Atribut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan soal kerja terpandu bagi peta $p$, $np$, $p$ sampel tak sama, peta $c$, serta peta $u$ lengkap dengan verifikasi syarat aproksimasi.</p>
  <details>
  <summary><h3>A. Latihan Peta p Sampel Tetap</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan proporsi cacat gabungan, batas kendali, dan pemeriksaan titik anomali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas kendali peta $p$ dan mendiagnosis subgrup di luar batas [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $\bar{p}$ dari total cacat dibagi total inspeksi</li>
    <li>Pengecekan syarat $n\bar{p}\ge 5$</li>
    <li>Penafsiran perubahan batas bila satu lot bermasalah dihapus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lot $m$, ukuran lot $n$, cacah unit cacat $D_i$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $\text{UCL}_p=\bar{p}+3\sqrt{\bar{p}(1-\bar{p})/n}$ dan $\text{LCL}_p=\max(0,\bar{p}-3\sqrt{\bar{p}(1-\bar{p})/n})$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Untuk $n=150$ dan $\bar{p}=0{,}06$ ($n\bar{p}=9\ge 5$), $\text{SE}=0{,}0194$, $\text{UCL}_p=0{,}1182$, $\text{LCL}_p=0{,}0018$. Latihan: periksa apakah lot dengan $20$ unit cacat berada dalam kendali.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan aproksimasi normal karena $n\bar{p}=9\ge 5$.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5A pada soal operasional [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membulatkan $\text{LCL}_p$ negatif ke angka nol pada tingkat cacat sangat kecil.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Peta p dengan Ukuran Lot Berubah</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan batas bertangga dan skor $Z_i$ terstandar ketika jumlah unit diperiksa bervariasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\bar{p}$ berbobot dan mengevaluasi status setiap lot berbeda ukuran [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan total cacat $\sum D_i$ dan total unit $\sum n_i$</li>
    <li>Batas berbeda per lot sesuai $n_i$</li>
    <li>Pemeriksaan ekuivalensi lewat $|Z_i|>3$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan data $(n_i, D_i)$ dengan $n_i$ tidak identik [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\bar{p}=\sum D_i/\sum n_i$, lalu evaluasi $Z_i=(\hat{p}_i-\bar{p})/\sqrt{\bar{p}(1-\bar{p})/n_i}$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Lot A ($n=100, D=8$), Lot B ($n=250, D=10$), Lot C ($n=150, D=12$) memberi $\bar{p}=30/500=0{,}06$; $Z_A=+0{,}84$, $Z_B=-1{,}33$, $Z_C=+1{,}03$ (semua terkendali). Latihan: hitung batas atas eksplisit untuk Lot A dan Lot B.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan menekankan aritmetika berbobot dibanding rata-rata sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Operasionalisasi langsung Bab 5C [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan Lot C ($8$ persen) pasti paling buruk dibanding Lot A ($8$ persen) tanpa melihat perbedaan ukuran sampel.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Peta np dan Verifikasi Aproksimasi Binomial</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi batas proporsi ke cacah unit cacat serta pengecekan peluang eksak ekor atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi peta $np$ dan membandingkan ambang $3\sigma$ terhadap ekor binomial eksak [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat konstansi $n$</li>
    <li>Perhitungan $\text{UCL}_{np}$ dan $\text{LCL}_{np}$</li>
    <li>Uji probabilitas $P(D\ge \lceil\text{UCL}_{np}\rceil)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter binomial $(n,\bar{p})$, ambang bulat atas $d^*=\lceil\text{UCL}_{np}\rceil$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $n\bar{p}\pm 3\sqrt{n\bar{p}(1-\bar{p})}$; konfirmasikan jumlah unit cacat adalah bilangan bulat saat mengklasifikasikan sinyal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Untuk $n=150, \bar{p}=0{,}06$, $\text{CL}_{np}=9{,}0$, $\text{UCL}_{np}=17{,}73$, $\text{LCL}_{np}=0{,}27$. Latihan: sebutkan bilangan cacat terkecil yang memicu alarm atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila $\bar{p}<0{,}01$, pertimbangkan tabel Poisson atau batas binomial eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan terapan langsung Bab 5B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $\text{UCL}_{np}=17{,}73$ ke bawah menjadi $17$ sehingga memicu alarm lebih cepat dari batas $3\sigma$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Peta c pada Cacat Permukaan Konstan</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan garis tengah dan batas kendali Poisson untuk unit inspeksi berukuran seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas peta $c$ dan memeriksa status setiap panel/gulungan [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi konstansi luas inspeksi</li>
    <li>Perhitungan $\bar{c}\pm 3\sqrt{\bar{c}}$</li>
    <li>Evaluasi titik di bawah $\text{LCL}_c$ bila $\bar{c}>9$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cacah cacat $C_i$, rata-rata $\bar{c}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\text{UCL}_c=\bar{c}+3\sqrt{\bar{c}}$ dan $\text{LCL}_c=\max(0,\bar{c}-3\sqrt{\bar{c}})$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Rata-rata cacat pada $20$ gulungan kain ialah $\bar{c}=16{,}0$, memberi $\text{UCL}_c=28{,}0$ dan $\text{LCL}_c=4{,}0$. Latihan: cek status gulungan dengan $3$ cacat (apakah perlu diselidiki?).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bawah $\text{LCL}_c>0$ baru aktif saat $\bar{c}>9$.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 6A dalam perhitungan lengkap [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $3$ cacat pada contoh $\bar{c}=16{,}0$ tidak perlu dicek apakah metode inspeksi melemah.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Peta u pada Jumlah Inspeksi Tak Sama</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan $\bar{u}$ berbobot dan perbandingan rasio cacat per unit pada lot inspeksi beragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas kendali bertangga maupun $Z_i$ untuk peta $u$ [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung $\bar{u}=\sum C_i/\sum n_i$</li>
    <li>Batas atas/bawah berbeda untuk tiap $n_i$</li>
    <li>Interpretasi laju cacat per unit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan $(n_i, C_i)$, laju $u_i=C_i/n_i$, $\bar{u}$ berbobot [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{UCL}_{u,i}=\bar{u}+3\sqrt{\bar{u}/n_i}$, $\text{LCL}_{u,i}=\max(0,\bar{u}-3\sqrt{\bar{u}/n_i})$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Lot 1 ($n=4, C=6$), Lot 2 ($n=9, C=18$), Lot 3 ($n=12, C=26$) memberi $\bar{u}=50/25=2{,}00$; $\text{UCL}_{u,1}=4{,}12$, $\text{UCL}_{u,2}=3{,}41$, $\text{UCL}_{u,3}=3{,}22$. Latihan: hitung $u_i$ dan tentukan apakah ada lot yang melewati batas atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independensi cacat tetap berlaku di dalam setiap lot.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 6B–C secara numerik [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai $u_i$ lalu membaginya dengan $m$ saat $n_i$ tidak sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal Cerita Pengendalian Pengisian Botol</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan peta $\bar{X}\text{-}R$, revisi Fase I, evaluasi kapabilitas $C_p/C_{pk}$, dan estimasi PPM dalam satu studi kasus menyeluruh lini pengisian botol.</p>
  <details>
  <summary><h3>A. Pemetaan Proses dan Rancangan Subgrup Pengisian</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan karakteristik CTQ volume/massa pengisian serta skema subgrup rasional pada mesin multi-nozzle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sampling yang mencegah pencampuran variasi antar-nozzle di dalam satu subgrup [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi spesifikasi isi $500\pm 5\text{ mL}$ ($\text{LSL}=495, \text{USL}=505$)</li>
    <li>Pengambilan sampel berurutan per kepala pengisi</li>
    <li>Pencatatan log suhu cairan dan pergantian batch</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume target $T=500\text{ mL}$, ukuran subgrup $n=5$, interval 30 menit [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan nomor nozzle pada lembar data agar pergeseran satu nozzle tidak tertutup oleh rata-rata keseluruhan mesin [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada mesin 4-nozzle, pengambilan 1 botol tiap nozzle per subgrup mengaburkan kebocoran pada nozzle #3. Latihan: rancang kode identifikasi subgrup untuk 1 shift berdurasi 8 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan regresi kalibrasi sensor aliran tidak diulas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip subgrup Bab 2C pada kasus industri nyata [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur sampel sebelum dan sesudah penyetelan nosel ke dalam subgrup yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Peta X̄-R Fase I dan Investigasi Anomali</h3></summary>
  <p><strong>Catatan:</strong> Memproses data pengisian untuk menemukan anomali tekanan tangki serta merevisi batas Fase I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kestabilan peta $R$ lalu $\bar{X}$, serta mendokumentasikan sebab khusus terkonfirmasi [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan lonjakan $R$ akibat sumbatan katup</li>
    <li>Penghapusan terverifikasi dan perhitungan ulang batas</li>
    <li>Konfirmasi kestabilan data tersisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data awal $25$ subgrup ($n=5$), $\bar{\bar{X}}=500{,}4\text{ mL}, \bar{R}=2{,}79\text{ mL}$ ($\hat{\sigma}=1{,}20\text{ mL}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas $R$ ($\text{UCL}_R=2{,}114\times 2{,}79=5{,}90$) dan batas $\bar{X}$ ($500{,}4\pm 0{,}577\times 2{,}79$), lalu cocokkan titik anomali ke log tangki [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Diperoleh $\text{UCL}_{\bar{X}}=502{,}01$ dan $\text{LCL}_{\bar{X}}=498{,}79\text{ mL}$. Jika subgrup ke-17 tercatat $502{,}8\text{ mL}$ saat pompa cadangan aktif, tandai sebagai sebab khusus. Latihan: hitung revisi $\hat{\sigma}$ bila $\bar{R}$ turun menjadi $2{,}33\text{ mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi semua botol diukur pada suhu standar yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3B, Bab 4A, dan Bab 10B dalam satu narasi [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Meneruskan penghitungan kapabilitas meski subgrup gangguan tekanan belum diperiksa.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Kapabilitas Cp, Cpk, dan Prediksi Kurang Isi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kinerja lini pengisian terhadap batas toleransi $495\text{–}505\text{ mL}$ dan mengestimasi risiko botol kurang isi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $C_p, C_{pk}$, serta peluang pengisian di bawah $\text{LSL}$ [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi ketidaktepatan pemusatan $+0{,}4\text{ mL}$ dari target</li>
    <li>Prediksi PPM di bawah $\text{LSL}$ (risiko regulasi) dan di atas $\text{USL}$ (rugi giveaway)</li>
    <li>Perbandingan terhadap standar $C_{pk}\ge 1{,}33$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{LSL}=495, \text{USL}=505, \mu=500{,}4, \sigma=1{,}2\text{ mL}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $C_p=(\text{USL}-\text{LSL})/(6\sigma)$ dan $C_{pk}=\min((\text{USL}-\mu)/(3\sigma), (\mu-\text{LSL})/(3\sigma))$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $C_p=1{,}389$ dan $C_{pk}=1{,}278$ (kurang dari $1{,}33$). Peluang di atas $505$: $Z=3{,}83$ (63 PPM); di bawah $495$: $Z=4{,}50$ (3 PPM). Latihan: hitung kenaikan $C_{pk}$ bila rata-rata digeser tepat ke $500{,}0\text{ mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi regulasi label isi bersih (net content) antar-negara tidak diperluas secara hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 8D dan Bab 9B pada kasus pengisian [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menargetkan rata-rata terlalu tinggi ($+2\text{ mL}$) untuk menghindari kurang isi tanpa menghitung kerugian bahan baku (giveaway).</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Penghematan Biaya Giveaway via Pemusatan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penghematan cairan tahunan ketika variasi diperkecil dan target dipusatkan kembali secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan perbaikan statistik ($\mu$ dan $\sigma$) ke dampak finansial operasional [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya berlebih dari overfill rata-rata per botol</li>
    <li>Volume total pada produksi tahunan</li>
    <li>Evaluasi risiko kurang isi sebelum menurunkan setelan target</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata overfill $\Delta\mu=\mu-T$, produksi tahunan $Q$ botol, biaya per liter $c$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya giveaway tahunan $=Q\times (\Delta\mu/1000)\times c$ (dalam satuan liter dan mata uang konsisten) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Pada $Q=10\,000\,000$ botol/tahun dan biaya cairan Rp5.000/L, kelebihan rata-rata $0{,}4\text{ mL}$ memakan biaya Rp20.000.000/tahun. Latihan: hitung penghematan bila $\Delta\mu$ dipangkas separuh ke $0{,}2\text{ mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya modal modifikasi nozzle atau kalibrasi sensor.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan relevansi ekonomi pengurangan variasi Bab 1A [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan setelan pengisian langsung tanpa menurunkan $\sigma$ sehingga risiko botol kurang isi melonjak.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Kendali Fase II Harian untuk Operator</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan kerja ringkas bagi operator pengisian dalam memantau peta $\bar{X}\text{-}R$ dan eskalasi sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan tabel rencana kendali operasional lengkap [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi pengambilan sampel dan lokasi titik ukur</li>
    <li>Batas kendali terpasang dan aturan zona aktif</li>
    <li>Tindakan langsung dan jalur eskalasi supervisor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana kendali (control plan) mencakup CTQ, alat ukur, ukuran subgrup, batas, dan OCAP [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan alur: timbang 5 botol tiap 30 menit $\to$ plot $R$ dan $\bar{X}$ $\to$ bila keluar batas, tahan palet sejak titik terakhir aman dan panggil teknisi [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom penahan produk (quarantine) mendefinisikan pemeriksaan 100 persen hanya pada rentang $30$ menit terakhir sejak subgrup aman terakhir. Latihan: tambahkan aturan tindakan bila muncul 7 titik berurutan naik di bawah $\text{UCL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi otomatis ke sistem SCADA atau ERP pabrik berada di luar lingkup blueprint.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus penuh soal cerita dari sampling hingga pengendalian berjalan [S1][S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan operator mengubah setelan pompa hanya karena satu botol sedikit meleset dari $500\text{ mL}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir dan Meningkatkan Kemampuan Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji diagnostik terstruktur untuk menaksir kemampuan proses nyata, memisahkan sumber masalah pemusatan versus sebaran, serta merancang perbaikan bertahap.</p>
  <details>
  <summary><h3>A. Diagnostik Kesenjangan Cp terhadap Cpk</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan perbandingan $C_p$ dan $C_{pk}$ untuk menentukan prioritas perbaikan utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan apakah masalah utama bersumber dari pergeseran rata-rata atau lebarnya variasi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio $C_{pk}/C_p$ sebagai ukuran efisiensi pemusatan</li>
    <li>Strategi murah: penyesuaian target rata-rata bila $C_p$ sudah tinggi</li>
    <li>Strategi struktural: pengurangan variansi bila $C_p<1{,}00$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks $C_p, C_{pk}$, faktor deviasi pusat $k=\frac{|\mu-T|}{(\text{USL}-\text{LSL})/2}$, hubungan $C_{pk}=C_p(1-k)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $k$; bila $k>0{,}25$ dan $C_p\ge 1{,}33$, prioritaskan pemusatan; bila $C_p<1{,}33$, fokuskan perbaikan pada penurunan $\sigma$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika toleransi $100\pm 6$ (setengah lebar $6$), $\sigma=2{,}0$ ($C_p=1{,}00$), dan $\mu=101{,}0$ ($k=1/6$), maka $C_{pk}=1{,}00(1-1/6)=0{,}833$. Latihan: hitung $k$ jika $\mu$ bergeser ke $102{,}4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan $C_{pk}=C_p(1-k)$ berlaku tepat hanya untuk target $T$ di titik tengah toleransi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam penerapan metrik Bab 9A–B ke keputusan rekayasa [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan proyek rekayasa mahal untuk mengecilkan variansi padahal $C_p=1{,}8$ dan hanya perlu penyetelan offset.</p>
  </details>
  <details>
  <summary><h3>B. Menangani Data Kemampuan Proses Non-Normal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan prosedur alternatif penaksiran kapabilitas saat uji normalitas gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan metode nonparametrik berbasis persentil (Clements) untuk data miring [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan metode kuantil menggantikan $6\sigma$</li>
    <li>Rumus $C_{p,\text{np}}=(\text{USL}-\text{LSL})/(Q_{0{,}99865}-Q_{0{,}00135})$</li>
    <li>Kelebihan dan syarat sampel besar untuk kuantil ekstrem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persentil sampel $Q_{0{,}00135}$, median $Q_{0{,}50}$, dan persentil atas $Q_{0{,}99865}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan data; hitung $C_{pk,\text{np}}=\min\left(\frac{\text{USL}-Q_{0{,}50}}{Q_{0{,}99865}-Q_{0{,}50}},\;\frac{Q_{0{,}50}-\text{LSL}}{Q_{0{,}50}-Q_{0{,}00135}}\right)$ bila sampel cukup besar ($N\ge 200$) [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data waktu layanan memiliki $\text{LSL}=0, \text{USL}=30$, $Q_{0{,}50}=12$, $Q_{0{,}99865}=28$, maka $C_{pu,\text{np}}=(30-12)/(28-12)=1{,}125$. Latihan: jelaskan mengapa mengestimasi $Q_{0{,}99865}$ dari $N=30$ sangat tidak akurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk data terbatas ($N<100$), transformasi Box-Cox/Johnson umumnya lebih stabil daripada kuantil ekor.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan asumsi normalitas Bab 8B [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan metode kuantil Clements pada sampel kecil $N=25$ tanpa menyadari ketidakstabilan ekor.</p>
  </details>
  <details>
  <summary><h3>C. Menguraikan Komponen Variansi (Multi-Vari & ANOVA)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri asal terbesar $\sigma_{\text{total}}$ di antara variasi waktu, mesin, lot bahan, dan pengukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung porsi variansi masing-masing sumber sebelum merancang aksi perbaikan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip aditivitas variansi $\sigma_{\text{total}}^2=\sigma_{\text{proses}}^2+\sigma_{\text{ukur}}^2$</li>
    <li>Grafik multi-vari (within-piece, piece-to-piece, time-to-time)</li>
    <li>Prioritas pengurangan komponen variansi dominan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variansi total $\sigma_T^2$, variansi mesin $\sigma_M^2$, bahan $\sigma_B^2$, alat ukur $\sigma_G^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur persentase kontribusi $p_k=(\sigma_k^2/\sigma_T^2)\times 100$ persen; pangkas dulu komponen terbesar karena efeknya terhadap $\sigma_T$ paling signifikan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $\sigma_{\text{proses}}=1{,}2$ dan $\sigma_{\text{ukur}}=0{,}9$, maka $\sigma_T=\sqrt{1{,}44+0{,}81}=1{,}50$; memperbaiki alat ukur hingga nol menurunkan $\sigma_T$ sebesar $20{,}0$ persen. Latihan: hitung penurunan $\sigma_T$ bila $\sigma_{\text{ukur}}=0{,}3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji signifikansi komponen variansi acak formal merujuk pada Buku 24–25.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan bagaimana menaksir potensi perbaikan $C_p$ dari reduksi variansi [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan simpangan baku langsung secara linear ($\sigma_1+\sigma_2$) alih-alih variansinya.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Kapabilitas Ulang Pasca-Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan bukti statistika yang diperlukan untuk mengonfirmasi keberhasilan proyek peningkatan kapabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan studi kapabilitas sebelum dan sesudah perbaikan secara objektif [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengambilan ulang minimal $20\text{–}25$ subgrup baru</li>
    <li>Pengecekan stabilitas baru terlebih dahulu</li>
    <li>Perbandingan selang kepercayaan $C_{pk}$ sebelum vs sesudah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran awal $(\hat{C}_{pk,0}, \text{SK}_0)$ dan taksiran baru $(\hat{C}_{pk,1}, \text{SK}_1)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konfirmasi perbaikan bila peta kendali baru stabil, $\hat{C}_{pk,1}>\hat{C}_{pk,0}$, dan penurunan variansi bermakna secara praktis maupun statistik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum perbaikan $\hat{C}_{pk}=0{,}88$ (SK $[0{,}71;\,1{,}05]$); sesudah perbaikan $\hat{C}_{pk}=1{,}42$ (SK $[1{,}18;\,1{,}66]$), peningkatan jelas melampaui ketidakpastian sampling. Latihan: sebutkan mengapa durasi sampling kedua studi sebaiknya setara.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji hipotesis perbandingan dua indeks $C_{pk}$ eksak tidak dijabarkan penuh di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9E (selang kepercayaan) dengan siklus verifikasi perbaikan [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim proyek perbaikan berhasil berdasarkan kenaikan titik $C_{pk}$ dari $1{,}10$ ke $1{,}18$ pada $N=30$.</p>
  </details>
  <details>
  <summary><h3>E. Studi Pemasangan Target Kemampuan untuk Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Menyusun syarat penerimaan kapabilitas yang realistis dan berbasis bukti bagi pemasok komponen kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan persyaratan $C_{pk}$ dan ukuran bukti sampling yang adil [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi tingkat kekritisan karakteristik (kritis, mayor, minor)</li>
    <li>Persyaratan minimal umum ($C_{pk}\ge 1{,}33$ standar, $\ge 1{,}67$ kritis)</li>
    <li>Format laporan audit berkala pemasok</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah indeks wajib $C_{pk,\text{min}}$, dokumen bukti peta kendali dan normalitas [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan tiga syarat wajib dalam kontrak mutu: definisi metode $\hat{\sigma}$, bukti kestabilan 25 subgrup, serta ukuran sampel minimal untuk membatasi lebar SK [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Komponen rem keselamatan mewajibkan $C_{pk}\ge 1{,}67$ (kurang dari $0{,}6$ PPM dua sisi bila terpusat) dengan laporan kuartalan. Latihan: hitung tingkat PPM teoretis untuk $C_p=C_{pk}=1{,}33$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit sistem manajemen mutu ISO 9001 menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan aspek pencegahan cacat pada rantai pasok di atas dasar Bab 8–9 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut $C_{pk}\ge 2{,}0$ pada seluruh fitur kosmetik non-kritis sehingga membengkakkan biaya pengadaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Mutu, Kurva OC, ARL, dan Biaya Pemeriksaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji kuantifikasi kepekaan peta kendali melalui kurva karakteristik operasi (OC), panjang larian rata-rata (ARL), serta dasar analisis ekonomi pemeriksaan mutu.</p>
  <details>
  <summary><h3>A. Kurva Karakteristik Operasi (OC) Peta X̄</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang kegagalan deteksi $\beta$ sebagai fungsi besarnya pergeseran rata-rata $\delta$ dan ukuran subgrup $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung titik-titik kurva OC peta $\bar{X}$ dan membandingkan efek ukuran sampel $n$ [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi pergeseran terstandar $\delta=|\mu_1-\mu_0|/\sigma$</li>
    <li>Rumus $\beta=\Phi(L-\delta\sqrt{n})-\Phi(-L-\delta\sqrt{n})$</li>
    <li>Mengapa $n=5$ lambat menangkap pergeseran kecil ($\delta=0{,}5$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar batas $L$ (umumnya $3$), pergeseran $\delta$, ukuran subgrup $n$, peluang lolos deteksi $\beta$, daya deteksi $1-\beta$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $L, \delta, n$ ke rumus $\beta$; gunakan nilai $\Phi(-L-\delta\sqrt{n})\approx 0$ ketika pergeseran searah cukup besar [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $L=3, n=5, \delta=1{,}5$: $z_{\text{atas}}=-0{,}354$, $z_{\text{bawah}}=-6{,}354$, sehingga $\beta=0{,}3616$ dan daya deteksi 0{,}6384. Latihan: hitung $\beta$ bila $n$ diperbesar menjadi $9$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan variansi proses $\sigma$ tetap konstan saat rata-rata bergeser.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan hitungan presisi bagi prinsip Bab 2E [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai $\beta$ untuk pergeseran $1\sigma$ pada $n=1$ dengan $n=5$ (padahal akar $n$ sangat menentukan).</p>
  </details>
  <details>
  <summary><h3>B. Panjang Larian Rata-Rata (ARL0 dan ARL1)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kinerja peta kendali melalui rata-rata jumlah subgrup yang diperlukan hingga muncul sinyal pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\text{ARL}_0=1/\alpha$ dan $\text{ARL}_1=1/(1-\beta)$ beserta waktu rata-rata deteksi (ATS) [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi geometrik waktu tunggu sinyal pertama</li>
    <li>Perbedaan $\text{ARL}_0$ besar (baik) dan $\text{ARL}_1$ kecil (baik)</li>
    <li>Konversi ke Average Time to Signal: $\text{ATS}=\text{ARL}\times h$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval pengambilan sampel $h$ (jam), $\alpha$, $\beta$, $\text{ARL}_0$, $\text{ARL}_1$, $\text{ATS}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika parameter diketahui: $\text{ARL}_0=1/\alpha$ dan $\text{ARL}_1=1/(1-\beta)$; lalu $\text{ATS}_1=\text{ARL}_1\times h$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada batas $3\sigma$, $\text{ARL}_0=370{,}4$. Untuk $\delta=1{,}5, n=5$ (dari Bab 17A), $\text{ARL}_1=1{,}57$ subgrup; bila $h=1$ jam, $\text{ATS}_1\approx 1{,}57$ jam. Latihan: hitung $\text{ATS}_1$ jika $h=0{,}5$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus $\text{ARL}=1/p$ berlaku eksak hanya ketika parameter diketahui dan tidak ada aturan run tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur perbandingan kepekaan peta Shewhart vs CUSUM/EWMA (Bab 19) [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan $\text{ARL}_1=4{,}5$ sebagai kepastian sinyal muncul tepat pada subgrup ke-5 (sebaran geometrik sangat miring ke kanan).</p>
  </details>
  <details>
  <summary><h3>C. Desain Ekonomi Dasar: Biaya Alarm Palsu vs Cacat Lolos</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keseimbangan biaya total per jam antara inspeksi, alarm palsu, dan biaya kerusakan akibat deteksi terlambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun fungsi biaya sederhana untuk memilih interval sampling $h$ dan ukuran sampel $n$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya tetap dan variabel pengambilan sampel ($a_1+a_2 n$)</li>
    <li>Biaya investigasi alarm palsu ($a_3$)</li>
    <li>Biaya operasional saat proses di luar kendali ($a_4$ per jam)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju biaya pemeriksaan $C_{\text{ukur}}=(a_1+a_2 n)/h$, biaya alarm palsu $a_3/(\text{ARL}_0\cdot h)$, ekspektasi kerugian pergeseran [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi beberapa kombinasi $(n, h, L)$ secara tabulasi untuk menemukan skenario dengan biaya ekspektasi terendah sambil menjaga $\text{ATS}_1$ aman [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika biaya sampling $n=5$ tiap jam adalah $15$/jam dan menurunkannya ke tiap $30$ menit menggandakan biaya ke $30$/jam, pastikan pengurangan risiko cacat melampaui $15$/jam. Latihan: hitung biaya alarm palsu per $1\,000$ jam bila $a_3=200$, $h=1$ jam, $\text{ARL}_0=370$.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi model Duncan lengkap (rantai Markov kontinu) tidak diturunkan penuh di buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan metrik probabilitas Bab 17A–B dengan keputusan manajerial [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih frekuensi sampling paling rapat tanpa membandingkan biaya pemeriksaan terhadap biaya cacat.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Sampling Penerimaan (Acceptance Sampling)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan posisi sampling penerimaan lot-demi-lot sebagai alat penyaring sementara dibanding pencegahan SPC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung risiko produsen ($\alpha$) dan risiko konsumen ($\beta$) pada rencana sampel tunggal $(n,c)$ [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan sampling penerimaan (evaluasi pasca-produksi) vs SPC</li>
    <li>Parameter $(n,c)$, AQL, dan LTPD/RQL</li>
    <li>Kurva OC binomial/hipergeometrik rencana sampel tunggal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran lot $N$, sampel $n$, bilangan penerimaan $c$, probabilitas terima $P_a=\sum_{d=0}^c \binom{n}{d}p^d(1-p)^{n-d}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $P_a$ pada $p=\text{AQL}$ (harapkan $1-\alpha\ge 0{,}95$) dan pada $p=\text{LTPD}$ (harapkan $\beta\le 0{,}10$) [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rencana $(n=50, c=1)$ pada lot besar dengan $p=0{,}02$, $P_a=0{,}98^{50}+50(0{,}02)0{,}98^{49}=0{,}736$. Latihan: hitung $P_a$ bila tingkat cacat meningkat menjadi $p=0{,}08$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan tabel ANSI/ASQ Z1.4 atau rencana sampel ganda/sekuensial secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi lingkup biaya pemeriksaan mutu sebelum kajian kasus Bab 18 [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sampling penerimaan $100$ persen atau $(n,c)$ dapat 'membangun mutu' ke dalam produk cacat.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Inspeksi Variabel vs Inspeksi Atribut</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan ukuran sampel agar kedua pendekatan mencapai daya deteksi serupa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi penghematan sampel dengan mempertahankan pengukuran kontinu [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan informasi per unit variabel vs biner lulus/gagal</li>
    <li>Kapan biaya ukur tinggi membenarkan peta atribut</li>
    <li>Strategi transisi dari atribut ke variabel pada proyek kritis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran sampel variabel $n_v$ dan atribut $n_a$ pada $(\alpha, \beta)$ setara [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi biaya total $n_v\cdot c_v$ versus $n_a\cdot c_a$; peta variabel sering menghemat sampel $5\text{–}10$ kali lipat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mendeteksi pergeseran kecil $\delta=0{,}5$, peta $\bar{X}$ butuh sekitar $n=30$ sedangkan peta $p$ sering membutuhkan ratusan unit. Latihan: bila biaya ukur variabel $4\times$ lipat biaya atribut tetapi sampel $8\times$ lebih sedikit, mana yang lebih hemat?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi distribusi normal dipakai dalam perbandingan ukuran sampel variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan saran Bab 1C dan Bab 12D berbasis analisis biaya [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memilih peta atribut karena rumus lebih sederhana padahal biaya kerusakan uji destruktif sangat tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Peta Kendali Lini Pengemasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh perangkat SPC variabel, atribut, pola run, dan kapabilitas dalam satu simulasi diagnostik lini pengemasan otomatis.</p>
  <details>
  <summary><h3>A. Profil Lini Pengemasan dan Arsitektur Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan alur kerja lini pengemasan karton, titik kritis mutu, dan titik inspeksi terpasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan CTQ berat bersih (variabel) dan cacat segel (atribut) secara terintegrasi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CTQ 1: berat bersih $100\pm 2\text{ g}$ (diukur lewat checkweigher)</li>
    <li>CTQ 2: proporsi segel terlipat/bocor (inspeksi visual per shift)</li>
    <li>CTQ 3: cacah goresan label per palet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi berat $\text{LSL}=98, \text{USL}=102\text{ g}$; laju produksi $2\,400$ pak/jam [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan peta $\bar{X}\text{-}S$ ($n=10$) untuk berat, peta $p$ untuk segel rusak, dan peta $u$ untuk cacat label [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan berat dan status segel ke satu indeks tunggal justru menyembunyikan jenis kegagalan; pantau masing-masing dengan peta yang sesuai. Latihan: tentukan frekuensi sampling ideal untuk ketiga titik inspeksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas integrasi PLC checkweigher atau pemeliharaan mekanik mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan pemilahan jenis peta Bab 1C dan Bab 12D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memantau cacat segel akhir tanpa mengendalikan variabilitas pengisian yang menjadi akar kegagalan.</p>
  </details>
  <details>
  <summary><h3>B. Temuan Awal Lini: Ketidakstabilan dan Stratifikasi Shift</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pembacaan peta kendali awal yang menyingkap pergeseran antar-shift dan lonjakan cacat segel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan sinyal peta variabel dan atribut ke satu sebab khusus bersama [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lonjakan $S$ berat pada awal shift pagi (pemanasan mesin)</li>
    <li>Peningkatan cacat segel bertepatan dengan perubahan ketebalan plastik</li>
    <li>Penggunaan aturan zona untuk menangkap drift awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan metrik shift A vs B, waktu kejadian alarm, log perubahan gulungan film [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tumpuk garis waktu peta $\bar{X}\text{-}S$ dan peta $p$ untuk menguji koinsidensi waktu alarm antar-stasiun [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cacat segel melompat dari $2$ persen menjadi $9$ persen tepat $15$ menit setelah pergantian lot film plastik; temuan diverifikasi dari log pemasok. Latihan: jelaskan mengapa alarm berat saat start-up perlu dipisahkan dari performa operasi normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis korelasi silang multivariat formal (Hotelling $T^2$) berada di luar lingkup pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan diagnostik terpadu Bab 7A–C [S1][S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan operator shift malam tanpa memeriksa perbedaan suhu ruang dan jadwal pemanasan mesin.</p>
  </details>
  <details>
  <summary><h3>C. Tindakan Korektif dan Verifikasi Stabilitas Lini</h3></summary>
  <p><strong>Catatan:</strong> Mencatat langkah pemulihan, penghapusan terverifikasi titik start-up, serta penguncian batas baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi bukti pemulihan stabilitas pasca-intervensi pada dua peta sekaligus [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan prosedur pemanasan standar 15 menit sebelum produksi</li>
    <li>Pengetatan spesifikasi ketebalan film masuk</li>
    <li>Pencabutan titik gangguan start-up yang telah terkonfirmasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Status $25$ subgrup baru setelah tindakan korektif diterapkan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tidak ada pelanggaran batas $3\sigma$ maupun aturan zona utama selama $25$ subgrup berturut-turut sebelum menghitung kapabilitas [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sesudah pemanasan standar diberlakukan, $\bar{S}$ berat bersih turun dari $0{,}85\text{ g}$ menjadi $0{,}50\text{ g}$. Latihan: hitung rasio penurunan variansi $\sigma^2$ dari perubahan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas biaya investasi pemanas tambahan secara akuntansi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjalankan prosedur penguncian Fase II Bab 10C [S1][S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah batas kendali langsung saat baru memperoleh $4$ subgrup stabil pasca-perbaikan.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Kapabilitas Pasca-Stabilisasi Lini Pengemasan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung indeks $C_p, C_{pk}$, dan laju cacat akhir setelah lini terbukti terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah perbaikan yang dilakukan telah mencapai target mutu pelanggan [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $C_p, C_{pk}$ untuk berat $98\text{–}102\text{ g}$</li>
    <li>Perbandingan $\bar{p}$ segel sebelum vs sesudah</li>
    <li>Evaluasi selang kepercayaan $C_{pk}$ untuk pelaporan manajemen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{LSL}=98, \text{USL}=102, \bar{\bar{X}}=100{,}2\text{ g}, \hat{\sigma}=0{,}50\text{ g}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $C_p=(102-98)/(6\times 0{,}50)$ dan $C_{pk}=\min((102-100{,}2)/(3\times 0{,}50),(100{,}2-98)/(3\times 0{,}50))$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Diperoleh $C_p=1{,}333$ dan $C_{pk}=1{,}200$ (hanya kurang sedikit dari target $1{,}33$). Latihan: berapa target pengurangan bias rata-rata agar $C_{pk}$ melampaui $1{,}33$ tanpa mengubah $\hat{\sigma}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi mengasumsikan distribusi berat mendekati normal.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 9B dan Bab 16A dalam studi penutupan kasus [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan keberhasilan penuh meski $C_{pk}=1{,}20$ masih di bawah komitmen kontrak $1{,}33$.</p>
  </details>
  <details>
  <summary><h3>E. Standarisasi Laporan Kendali Mutu Lini</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan eksekutif satu halaman yang menyajikan status stabilitas, kapabilitas, dan risiko tersisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan hasil kajian SPC yang dapat ditindaklanjuti manajemen maupun operator [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan visual tiga peta kendali utama</li>
    <li>Tabel perbandingan KPI sebelum vs sesudah perbaikan</li>
    <li>Daftar tindakan pencegahan berkelanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik kunci: $\bar{\bar{X}}, \hat{\sigma}, C_p, C_{pk}$, $\bar{p}$, dan status kepatuhan OCAP [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun laporan dengan urutan: (1) status stabilitas terkini, (2) tren KPI 4 minggu terakhir, (3) nilai kapabilitas + ukuran sampel, (4) risiko terbuka [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan ringkasan menampilkan status hijau hanya bila semua peta stabil dan $C_{pk}\ge 1{,}33$. Latihan: susun poin keputusan untuk rapat tinjauan manajemen bulanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas integrasi dasbor BI otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup operasional kasus sebelum perluasan metode sensitivitas tinggi di Bab 19 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan grafik mentah tanpa mencantumkan catatan perubahan proses atau penjelasan lonjakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Peta Kendali Jumlah Kumulatif (CUSUM) dan EWMA</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan peta kendali bermemori untuk mendeteksi pergeseran rata-rata kecil ($0{,}5\sigma\text{–}1{,}5\sigma$) jauh lebih cepat daripada peta Shewhart.</p>
  <details>
  <summary><h3>A. Keterbatasan Peta Shewhart terhadap Pergeseran Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan matematis mengapa peta Shewhart lambat menangkap pergeseran kecil $\le 1\sigma$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan $\text{ARL}_1$ Shewhart terhadap kebutuhan pemantauan proses presisi tinggi [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat tanpa memori peta Shewhart (hanya memakai titik terbaru)</li>
    <li>Nilai $\text{ARL}_1\approx 44$ untuk pergeseran $1\sigma$ pada $n=1$</li>
    <li>Keuntungan menggabungkan informasi historis berurutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran kecil $\delta=0{,}5\text{–}1{,}5\sigma$, $\text{ARL}_1$ peta Shewhart vs peta bermemori [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $n=1, \delta=1{,}0$, $\beta=\Phi(2)-\Phi(-4)=0{,}9772$, sehingga $\text{ARL}_1=1/(1-0{,}9772)\approx 43{,}9$ pengamatan [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila pengamatan dilakukan harian, pergeseran $1\sigma$ baru terdeteksi rata-rata setelah $44$ hari pada peta $I$ biasa, sedangkan CUSUM menanganinya dalam $\sim 10$ hari. Latihan: hitung $\text{ARL}_1$ Shewhart untuk $n=1, \delta=0{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Shewhart tetap lebih baik untuk mendeteksi lonjakan besar mendadak ($\ge 3\sigma$).</p>
  <h4>Keterkaitan</h4>
  <p>Motivasi langsung transisi dari Bab 17B ke peta bermemori Bab 19B–E [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggantikan peta Shewhart sepenuhnya tanpa memantau lonjakan besar mendadak secara cepat.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Peta CUSUM Tabular Satu dan Dua Sisi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan statistik akumulasi $C_i^+$ dan $C_i^-$ beserta parameter acuan $K$ dan batas keputusan $H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tabel CUSUM tabular dari data berurutan dan mengidentifikasi titik alarm [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Statistik $C_i^+=\max[0,\,x_i-(\mu_0+K)+C_{i-1}^+]$</li>
    <li>Statistik $C_i^-=\max[0,\,(\mu_0-K)-x_i+C_{i-1}^-]$</li>
    <li>Nilai parameter standar $k=0{,}5$ dan $h=4$ atau $5$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai referensi $K=k\sigma$, batas keputusan $H=h\sigma$, kondisi awal $C_0^+=C_0^-=0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alarm berbunyi saat $C_i^+>H$ (pergeseran naik) atau $C_i^->H$ (pergeseran turun); catat titik awal larian ketika $C_i$ terakhir kali bernilai nol [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $\mu_0=100, \sigma=2{,}0$, standar $k=0{,}5, h=5$ memberi $K=1{,}0$ dan $H=10{,}0$. Jika $x_1=102{,}5, x_2=103{,}0$: $C_1^+=1{,}5$, $C_2^+=3{,}5$. Latihan: lanjutkan hingga $x_4$ bila $x_3=104{,}0, x_4=104{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk V-mask geometris klasik tidak dibahas rinci karena CUSUM tabular jauh lebih praktis dikomputasi.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif sensitif terhadap aturan zona kompleks Bab 7E [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mereset $C_i^+$ ke nol saat hasil perhitungan bernilai negatif sehingga menyamarkan lonjakan berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Parameter (k, h) dan Kinerja ARL CUSUM</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai $k$ dan $h$ berdasarkan ukuran pergeseran target $\delta$ yang paling ingin dideteksi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pasangan $(k,h)$ standar agar $\text{ARL}_0$ tetap tinggi dan $\text{ARL}_1$ minimal [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan optimal $k=\delta/2$</li>
    <li>Perbandingan $\text{ARL}_0$ pada $h=4$ ($\approx 168$) vs $h=5$ ($\approx 465$) saat $k=0{,}5$</li>
    <li>Fitur Head Start (FIR) untuk pendeteksian cepat saat mulai operasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target pergeseran $\delta\sigma$, $k=\delta/2$, $h$, nilai awal FIR $C_0^+=C_0^-=H/2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan pergeseran kritis $\delta$, pasang $k=\delta/2$, lalu pilih $h$ dari tabel ARL (umumnya $h=5$ agar $\text{ARL}_0\approx 465$ mendekati Shewhart) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menangkap pergeseran $\delta=1{,}0$ dengan cepat, gunakan $k=0{,}5, h=5$ yang memberi $\text{ARL}_1\approx 10{,}4$ (vs $43{,}9$ pada Shewhart). Latihan: jelaskan efek memilih $h=4$ terhadap alarm palsu dan kecepatan deteksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik integral Fredholm untuk tabel ARL eksak tidak dijabarkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan metrik ARL Bab 17B dengan desain parameter CUSUM [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan $k$ terlalu kecil ($0{,}1$) sambil mengharapkan tidak ada peningkatan alarm palsu.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi Peta Rata-Rata Bergerak Berbobot Eksponensial (EWMA)</h3></summary>
  <p><strong>Catatan:</strong> Membangun statistik pembobotan menurun eksponensial $Z_i$ untuk pemantauan proses yang mulus dan tahan non-normalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $Z_i$, batas kendali tepat-waktu, serta batas asimtotik peta EWMA [S1][S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus rekursif $Z_i=\lambda x_i + (1-\lambda)Z_{i-1}$</li>
    <li>Rentang umum parameter bobot $0{,}05\le\lambda\le 0{,}25$</li>
    <li>Batas kendali melebar bertahap hingga batas asimtotik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pemulusan $\lambda$, faktor lebar $L$, nilai awal $Z_0=\mu_0$, faktor $\frac{\lambda}{2-\lambda}[1-(1-\lambda)^{2i}]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{UCL}_i/\text{LCL}_i = \mu_0 \pm L\sigma\sqrt{\frac{\lambda}{2-\lambda}[1-(1-\lambda)^{2i}]}$; saat $i$ besar menjadi $\mu_0\pm L\sigma\sqrt{\frac{\lambda}{2-\lambda}}$ [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $\mu_0=100, \sigma=2{,}0, \lambda=0{,}2, L=3$, setengah lebar asimtotik ialah 2{,}000 (batas $[98{,}000;\,102{,}000]$). Latihan: hitung setengah lebar tepat untuk pengamatan pertama $i=1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta EWMA sangat robust terhadap distribusi tak normal saat $\lambda$ kecil (mis. $0{,}05\text{–}0{,}10$).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pilihan sejajar CUSUM untuk pemantauan deret kontinu [S1][S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai batas asimtotik sejak $i=1$ sehingga mengabaikan sinyal awal yang terjadi di subgrup pertama.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Shewhart, CUSUM, atau EWMA dalam Praktik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan keputusan pemilihan keluarga peta kendali berdasarkan sasaran deteksi dan kapasitas tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih satu atau kombinasi peta terbaik untuk skenario industri tertentu [S1][S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan Shewhart untuk kesederhanaan visual dan lonjakan besar</li>
    <li>Keunggulan CUSUM untuk melacak titik awal pergeseran kecil</li>
    <li>Keunggulan EWMA untuk ketegaran non-normalitas dan peramalan jangka pendek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran pergeseran target $\delta$, tingkat literasi operator, kebutuhan estimasi titik ubah [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema praktis: gunakan Shewhart sebagai peta utama lini produksi; tambahkan CUSUM atau EWMA di sistem supervisor untuk menangkap pergeseran kecil $\le 1{,}5\sigma$ secara dini [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pabrik farmasi menjalankan peta $\bar{X}\text{-}S$ di layar operator sekaligus EWMA ($\lambda=0{,}1$) pada server QA untuk mendeteksi pergeseran kadar zat aktif $0{,}5\sigma$. Latihan: rekomendasikan peta paling tepat untuk tiga skenario industri berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta multivariat (MEWMA, MCUSUM) dan pembelajaran mesin dipelajari pada mata kuliah lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan buku dengan peta jalan pemilihan metode pemantauan yang terpadu [S1][S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan CUSUM pada proses dengan variasi musiman besar yang belum dimodelkan.</p>
  </details>
</details>
