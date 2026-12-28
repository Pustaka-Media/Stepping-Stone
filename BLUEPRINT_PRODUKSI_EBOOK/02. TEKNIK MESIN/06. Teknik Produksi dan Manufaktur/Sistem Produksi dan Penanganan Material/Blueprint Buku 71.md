<h1>Simulasi Sistem Produksi: Mencoba Pabrik Sebelum Dibangun</h1>

<h2>Daftar Bab Buku 71</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN — Cabang 06. Teknik Produksi dan Manufaktur — Rumpun Sistem Produksi dan Penanganan Material — Buku 71.</p>
<p><strong>Batas Cakupan:</strong> Simulasi dan pemodelan sistem produksi: konsep discrete event simulation (DES); variabel dan parameter sistem (arrival rate, service time, queue, bottleneck); pengantar perangkat lunak simulasi (konsep tanpa tutorial vendor); kapan simulasi berguna (layout baru, bottleneck, kapasitas); verifikasi dan validasi model sederhana; contoh analisis pabrik mainan. TIDAK membahas riset operasi dan teori antrean matematis penuh (milik bidang 01 MATEMATIKA), tidak membahas pemrograman simulasi, dan tidak membahas desain layout detail (milik Buku 06 di cabang ini).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Law, A. M. (2015). <em>Simulation Modeling and Analysis</em> (5th ed.). McGraw-Hill Education, ISBN <code>978-0-07-340132-4</code> (<em>discrete-event simulation</em>, pemilihan distribusi input, <em>warm-up</em>, replikasi, verifikasi, dan validasi model manufaktur).</li>
  <li><strong>[S2]</strong> Hopp, W. J., &amp; Spearman, M. L. (2011). <em>Factory Physics</em> (3rd ed.). Waveland Press, ISBN <code>978-1-57766-739-1</code> (Hukum Little, pengaruh variabilitas terhadap waktu antre, utilisasi, <em>WIP</em>, dan identifikasi <em>bottleneck</em>).</li>
  <li><strong>[S3]</strong> Groover, M. P. (2022). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (5th ed.). Pearson, ISBN <code>978-0-13-751857-9</code> (metrik kinerja sistem produksi, kapasitas, keseimbangan lini, dan aplikasi simulasi sistem manufaktur).</li>
</ul>

<details>
<summary><h2>Bab 1: Mengapa Mencoba Pabrik di Model Sebelum Dibangun</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan nilai bisnis dan batas simulasi dibanding perhitungan rata-rata statis.</p>
  <details>
  <summary><h3>A. Kelemahan Perhitungan Rata-Rata Statis di Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Rata-rata kapasitas terlihat cukup namun antrean tetap menumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana variabilitas acak dan ketergantungan antar-stasiun merusak asumsi rata-rata.</p>
  <h4>Poin bahasan</h4>
  <p>Flaw of averages: jika waktu datang dan waktu proses bervariasi, utilisasi 90% pun memicu antrean panjang [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variability: penyebaran waktu antar-kejadian dari nilai rata-ratanya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan hitungan statis terhadap kondisi nyata. 2) Cek apakah dua stasiun saling menunggu (blocking/starving) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin berkapasitas 10 unit/jam menerima rata-rata 9 unit/jam (utilisasi 90%) tetap membentuk antrean panjang saat 5 unit tiba bersamaan [S2]. Latihan: hitung utilisasi jika laju datang 8 unit/jam dan kapasitas 10 unit/jam (jawaban: 80%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori probabilitas penuh Bidang 01.</p>
  <h4>Keterkaitan</h4>
  <p>Pembuka seluruh Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memercayai hitungan Excel statis bahwa pabrik berutilisasi 98% akan berjalan mulus.</p>
  </details>
  <details>
  <summary><h3>B. Batas Cakupan Buku 71 terhadap Matematika dan Desain Layout</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan pemodelan terapan dari teori antrean murni dan pemrograman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui kapan merujuk ke Bidang 01, pemrograman, atau Buku 06.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 71 membahas konsep DES, alur studi, validasi, dan studi kasus pabrik mainan tanpa coding mendalam atau tutorial vendor tertentu [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Conceptual modeling: merancang logika sistem sebelum memilih perangkat lunak [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rujuk Bidang 01 untuk derivasi teori antrean $M/M/1$ formal. 2) Rujuk Buku 06 untuk gambar layout lantai detail [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji apakah pabrik mainan butuh 2 atau 3 stasiun pengecatan masuk Buku 71; merancang dimensi meja dan lorong masuk Buku 06 [S1]. Latihan: di bidang mana pembuktian rumus antrean Markov formal berada (jawaban: Bidang 01 Matematika).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan kode Python/SimPy atau tutorial antarmuka vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kerapian seri.</p>
  <h4>Kesalahan umum</h4>
  <p>Membahas simulasi seolah-olah hanya pelajaran menulis kode.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Simulasi Benar-Benar Diperlukan (dan Kapan Tidak)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari membuang waktu membuat model untuk masalah sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilah proyek investasi besar yang wajib disimulasikan dari perbaikan cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Cocok: layout baru, pembelian mesin mahal, bottleneck kompleks, perubahan jadwal shift. Tidak perlu: hitung siklus 1 mesin tunggal sederhana [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Complexity threshold: batas saat interaksi antar-stasiun tidak lagi mudah ditebak akal sehat [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek biaya risiko salah keputusan. 2) Cek apakah sistem sudah ada atau belum dibangun. 3) Gunakan rumus cepat jika cukup [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: investasi lini otomatis Rp 5 miliar wajib disimulasikan dulu (biaya studi 1–2%), sedangkan memindah 1 kotak baut cukup dicoba langsung di lantai [S1]. Latihan: sebutkan satu kondisi saat eksperimen langsung di pabrik lebih tepat dari simulasi (jawaban: perubahan kecil berbiaya rendah dan mudah dibatalkan).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan alasan menunda keputusan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar seleksi Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun model simulasi rumit untuk menjawab pertanyaan 1 baris rumus.</p>
  </details>
  <details>
  <summary><h3>D. Tiga Jenis Pemodelan: Statis, Dinamis, dan Stokastik</h3></summary>
  <p><strong>Catatan:</strong> Memosisikan DES di peta besar teknik pemodelan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan model deterministik vs stokastik dan kontinu vs kejadian diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>DES memodelkan perubahan kondisi sistem pada titik waktu kejadian tertentu (mis. barang datang, mesin mulai, mesin selesai, rusak) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Discrete-event simulation (DES): simulasi berbasis loncatan waktu dari satu kejadian ke kejadian berikutnya [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi apakah perubahan terjadi per unit barang (diskrit) atau aliran fluida kontinu. 2) Masukkan unsur acak bila nyata [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: botol minuman tiba satu per satu di konveyor (diskrit), sedangkan pencampuran suhu tangki kimia berubah tiap milidetik (kontinu) [S1]. Latihan: klasifikasikan simulasi antrean perakitan pabrik mainan (jawaban: dinamis, stokastik, diskrit/DES).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi CFD atau FEA fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan model deterministik untuk memprediksi antrean pelanggan yang acak.</p>
  </details>
  <details>
  <summary><h3>E. Tujuh Langkah Baku Studi Simulasi (Mengacu Law)</h3></summary>
  <p><strong>Catatan:</strong> Alur disiplin agar studi simulasi menghasilkan keputusan yang dipercaya manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurutkan langkah dari perumusan masalah hingga rekomendasi implementasi.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah → Data &amp; model konseptual → Bangun model → Verifikasi → Validasi → Desain eksperimen → Analisis &amp; laporan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Study roadmap: panduan berurutan mencegah kesalahan fatal loncat langsung ke perangkat lunak [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sepakati pertanyaan keputusan dan KPI dengan manajemen sebelum membuka aplikasi simulasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyepakati target 'throughput ≥ 120 mainan/jam dan WIP ≤ 25 unit' sejak hari pertama menghindari perdebatan di akhir [S1]. Latihan: tahap mana yang memeriksa apakah model di komputer bekerja sesuai logika rancangan (jawaban: verifikasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Urutan boleh berulang saat ditemukan data baru.</p>
  <h4>Keterkaitan</h4>
  <p>Kerangka seluruh Buku 71.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menggambar animasi 3D indah tanpa merumuskan pertanyaan bisnis.</p>
  </details>
  <details>
  <summary><h3>F. Peta Jalan Buku 71 dari Konsep ke Kasus Pabrik Mainan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur bertahap buku bagi pemula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami hubungan teori dasar DES, variabel, validasi, dan studi kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Blok 1 (Bab 2–4): konsep DES, variabel, &amp; bottleneck; Blok 2 (Bab 5–6): data input, distribusi, &amp; pengantar software; Blok 3 (Bab 7–9): verifikasi, validasi, replikasi, &amp; desain eksperimen; Blok 4 (Bab 10–11): studi kasus pabrik mainan; Blok 5 (Bab 12–18): aplikasi material handling, faktor manusia, templat, latihan, &amp; digital twin [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Digital prototype: model virtual untuk menguji puluhan skenario 'bagaimana-jika' tanpa risiko [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pelajari tiap blok berurutan sambil melatih angka contoh pada pabrik mainan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji 4 skenario penambahan pekerja dalam 5 menit simulasi dibanding 4 minggu uji coba nyata di lantai [S1]. Latihan: sebutkan satu keunggulan utama 'uji skenario di komputer' (jawaban: biaya rendah dan nol gangguan pada produksi aktual).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar buku.</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke kesimpulan tanpa memahami validasi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Anatomi Discrete-Event Simulation (DES)</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan blok pembangun dasar yang selalu ada di semua aplikasi simulasi manufaktur.</p>
  <details>
  <summary><h3>A. Entitas, Atribut, dan Sumber Daya (Resources)</h3></summary>
  <p><strong>Catatan:</strong> Tiga objek utama yang bergerak dan bekerja di dalam model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan komponen nyata pabrik menjadi objek DES.</p>
  <h4>Poin bahasan</h4>
  <p>Entity = benda kerja/pesanan; Attribute = ciri khusus entitas (jenis produk, prioritas); Resource = mesin, operator, forklift berkapasitas terbatas [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entity vs Resource: entitas mengalir masuk–keluar sistem, sedangkan sumber daya melayani entitas [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar apa yang diproses (entitas). 2) Daftar apa yang terbatas (resource). 3) Tentukan atribut pembeda rute [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pabrik mainan, bodi truk plastik adalah entitas, warna 'merah/biru' adalah atribut, dan mesin cetak injeksi adalah resource [S1]. Latihan: pada antrean kasir, apa yang berperan sebagai entity dan resource (jawaban: pembeli = entity, kasir = resource).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks objek kode.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi seluruh Bab 3–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan semua pekerja sebagai resource tak terbatas sehingga tak ada antrean.</p>
  </details>
  <details>
  <summary><h3>B. Antrean (Queue), Status Sistem, dan Jam Simulasi</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana komputer melompat dari kejadian ke kejadian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbedaan simulasi waktu nyata dengan simulasi jam loncatan kejadian (next-event).</p>
  <h4>Poin bahasan</h4>
  <p>Future Event List (FEL) mencatat jadwal kejadian berikutnya; jam melompat langsung ke waktu kejadian terdekat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simulation clock: variabel waktu internal model yang maju tidak seragam antar-event [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inisialisasi $t=0$. 2) Ambil event paling awal dari FEL. 3) Perbarui status &amp; statistik. 4) Jadwalkan event baru [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila barang tiba di $t=2$ mnt dan selesai di $t=9$ mnt, jam simulasi melompat dari 2 ke 9 tanpa menghitung detik 3–8 [S1]. Latihan: sebutkan keuntungan loncatan next-event dibanding maju per detik tetap (jawaban: eksekusi komputer jauh lebih cepat untuk simulasi bulanan/tahunan).</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme internal mesin simulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Inti cara kerja DES [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira simulasi 1 tahun selalu butuh waktu tunggu 1 tahun.</p>
  </details>
  <details>
  <summary><h3>C. Kejadian Kedatangan, Mulai Proses, Selesai, dan Rusak</h3></summary>
  <p><strong>Catatan:</strong> Empat jenis kejadian utama dalam lini manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelusuri perubahan status mesin (idle ↔ busy ↔ down) secara manual.</p>
  <h4>Poin bahasan</h4>
  <p>Arrival menambah antrean; Start mengubah resource jadi sibuk; Departure membebaskan resource; Failure menghentikan sementara [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Machine state: status saat ini sebuah stasiun (Idle, Busy, Blocked, Starved, Down) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel telusur (trace table) 5–10 entitas pertama untuk mengerti logika sebelum pakai software [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika barang selesai tetapi meja setelahnya penuh, mesin berstatus Blocked (bukan Idle) [S3]. Latihan: apa status mesin yang menganggur karena stasiun sebelumnya belum mengirim barang (jawaban: Starved / kelaparan input).</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip trace manual.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu verifikasi Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan waktu Blocked dan Starved menjadi Idle sehingga penyebab lambat tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Alur Kerja Konseptual (Flowchart Proses)</h3></summary>
  <p><strong>Catatan:</strong> Menggambar peta sederhana sebelum membuka aplikasi apa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat diagram Create → Process → Decide → Dispose untuk satu lini.</p>
  <h4>Poin bahasan</h4>
  <p>Create (sumber kedatangan), Process (antrean + layanan), Decide (cabang inspeksi/rework), Dispose (keluar sistem) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Conceptual flowchart: diagram logika alur entitas tanpa terikat merek software [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari titik masuk bahan baku. 2) Tambah cabang uji mutu &amp; rework. 3) Tulis angka waktu di tiap kotak [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah pengecatan, Decide memisahkan 95% lulus ke pengemasan dan 5% cacat ke rework cat ulang [S1]. Latihan: jika 100 unit melewati Decide 92% lulus, berapa unit masuk ke jalur rework (jawaban: 8 unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas notasi BPMN bisnis kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah wajib sebelum Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan terlalu banyak detail mikro tak relevan sejak diagram pertama.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Antrean (Dispatching Rules): FIFO, LIFO, SPT, Prioritas</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana mesin memilih entitas berikutnya saat antrean berisi banyak barang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dampak aturan antrean terhadap waktu tunggu rata-rata.</p>
  <h4>Poin bahasan</h4>
  <p>FIFO (paling adil/umum); SPT (Shortest Processing Time — menekan rata-rata waktu tunggu); Prioritas (pesanan mendesak) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Queue discipline: aturan urutan pengambilan entitas dari buffer [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan FIFO sebagai baseline. 2) Uji SPT/Prioritas bila ada pesanan campuran [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua job berdurasi 10 mnt dan 2 mnt menunggu; urutan FIFO (10 lalu 2) memberi rata-rata selesai $(10+12)/2 = 11$ mnt, sedangkan SPT (2 lalu 10) memberi $(2+12)/2 = 7$ mnt [S2]. Latihan: hitung rata-rata waktu selesai jika urutan 3 job adalah 5, 3, dan 2 mnt memakai SPT (jawaban: $(2+5+10)/3 \approx 5{,}67$ mnt).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan penjadwalan pabrik kompleks ada di manajemen operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait ke Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan urutan antrean tidak berpengaruh terhadap keterlambatan pesanan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Variabel, Parameter Sistem, dan Hukum Little</h2></summary>
<p><strong>Catatan:</strong> Mengaitkan parameter masuk-keluar dengan hubungan matematis universal di semua lini produksi.</p>
  <details>
  <summary><h3>A. Laju Kedatangan (Arrival Rate) dan Waktu Antar-Kedatangan</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan bahasa antara unit per jam dan menit per unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi laju kedatangan $\lambda$ ke waktu antar-kedatangan $1/\lambda$.</p>
  <h4>Poin bahasan</h4>
  <p>Jika rata-rata 12 barang tiba tiap jam, maka rata-rata waktu antar-kedatangan adalah 5 menit [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arrival rate ($\lambda$): rata-rata entitas masuk per satuan waktu; interarrival time ($t_a = 1/\lambda$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan satuan waktu seragam (menit atau jam). 2) Hitung $t_a = 1/\lambda$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\lambda = 20$ unit/jam → $t_a = 60/20 = 3$ menit/unit [S2]. Latihan: hitung $\lambda$ (unit/jam) jika rata-rata barang tiba setiap 4 menit (jawaban: $60/4 = 15$ unit/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai rata-rata harus dilengkapi pola sebaran di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Input utama semua model DES.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka 15 unit/jam ke kolom interarrival time yang meminta menit.</p>
  </details>
  <details>
  <summary><h3>B. Waktu Layanan (Service Time) dan Laju Layanan ($\mu$)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur durasi kerja murni satu stasiun pada satu entitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kapasitas efektif satu maupun banyak mesin paralel.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk $c$ mesin paralel identik, kapasitas total adalah $c \cdot \mu$ (sebelum dikurangi downtime/setup) [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Service time ($t_s = 1/\mu$): lama pemrosesan satu entitas tanpa waktu antre [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur waktu proses bersih. 2) Konversi ke laju $\mu = 1/t_s$. 3) Kalikan jumlah mesin $c$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $t_s = 6$ menit/unit → $\mu = 10$ unit/jam per mesin; 3 mesin paralel memberi kapasitas $30$ unit/jam [S2]. Latihan: berapa kapasitas 2 mesin paralel jika $t_s = 4$ menit/unit (jawaban: $2 \times 15 = 30$ unit/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib dipisahkan dari waktu tunggu antrean.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar Bab 4 (bottleneck).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan waktu siklus total dengan waktu layanan murni mesin.</p>
  </details>
  <details>
  <summary><h3>C. Utilisasi ($\rho$) dan Batas Stabilitas Sistem</h3></summary>
  <p><strong>Catatan:</strong> Mengapa utilisasi tidak boleh melampaui 100% dalam jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\rho = \lambda / (c \mu)$ dan menafsirkan risiko antrean tak terbatas.</p>
  <h4>Poin bahasan</h4>
  <p>Saat $\rho \to 1$, waktu antre meledak naik secara non-linier bila ada variabilitas [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Traffic intensity / utilization ($\rho$): rasio beban datang terhadap kapasitas tersedia [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $\rho &lt; 1{,}0$ agar sistem stabil. 2) Waspadai bila $\rho &gt; 0{,}85$ di stasiun acak [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\lambda = 18$ unit/jam pada 2 mesin @ $\mu = 10$ unit/jam → $\rho = 18/20 = 0{,}90$ (90%, antrean mulai sensitif!) [S2]. Latihan: hitung $\rho$ bila ditambah 1 mesin menjadi 3 mesin (jawaban: $18/30 = 0{,}60 = 60\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus eksak antrean $M/M/c$ penuh dirujuk ke Bidang 01.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci analisis kapasitas Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Merencanakan lini baru dengan utilisasi desain 98% lalu terkejut saat antrean menumpuk.</p>
  </details>
  <details>
  <summary><h3>D. Hukum Little: Menghubungkan WIP, Throughput, dan Cycle Time</h3></summary>
  <p><strong>Catatan:</strong> Alat pemeriksaan cepat wajib untuk memvalidasi setiap hasil simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung salah satu metrik dari dua metrik lainnya memakai $WIP = TH \times CT$.</p>
  <h4>Poin bahasan</h4>
  <p>Berlaku umum untuk hampir semua sistem stabil tanpa bergantung pada bentuk distribusi acak [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>WIP: jumlah barang di sistem; TH: throughput (unit/jam); CT: waktu tinggal total dari masuk hingga keluar [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan ketiga variabel memakai satuan waktu konsisten. 2) Gunakan untuk mengecek apakah angka keluaran simulasi masuk akal [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: throughput $TH = 12$ unit/jam dan waktu siklus $CT = 2{,}5$ jam → rata-rata $WIP = 12 \times 2{,}5 = 30$ unit [S2]. Latihan: hitung $CT$ jika $WIP = 40$ unit dan $TH = 20$ unit/jam (jawaban: 2,0 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem harus dalam kondisi stabil (rata-rata masuk ≈ keluar).</p>
  <h4>Keterkaitan</h4>
  <p>Pemeriksa utama verifikasi Bab 7 dan kasus Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur TH dalam unit/jam dengan CT dalam menit.</p>
  </details>
  <details>
  <summary><h3>E. Variabel Keputusan vs Metrik Kinerja (Output)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan 'tuas yang bisa diubah' dari 'hasil yang diukur'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar input eksperimen dan KPI hasil sebelum menjalankan simulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Keputusan: jumlah operator, jumlah mesin, ukuran buffer, aturan jadwal. Output: TH, CT, WIP, utilisasi, % pesanan tepat waktu [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Decision variable: parameter terkendali yang diuji di tiap skenario simulasi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih 2–4 tuas realistis yang mungkin disetujui anggaran. 2) Tetapkan 3–5 KPI terukur [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keputusan = ukuran buffer antara cat &amp; rakit (5 vs 10 vs 15 unit); KPI = TH dan utilisasi pengecatan [S1]. Latihan: kelompokkan 'jumlah forklift' dan 'waktu tunggu rata-rata' ke input vs output (jawaban: jumlah forklift = keputusan/input; waktu tunggu = output/KPI).</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar Bab 11 (eksperimen).</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan presentasi hasil ke manajemen.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah seluruh variabel sekaligus sehingga tidak tahu mana yang berpengaruh.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Bottleneck, Buffer, dan Dinamika Lini Seri</h2></summary>
<p><strong>Catatan:</strong> Memahami mengapa kecepatan pabrik selalu ditentukan oleh satu titik tersempit.</p>
  <details>
  <summary><h3>A. Mengidentifikasi Stasiun Bottleneck</h3></summary>
  <p><strong>Catatan:</strong> Menemukan sumber daya dengan utilisasi tertinggi dan antrean terpanjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan bottleneck sejati dari stasiun yang sibuk sementara.</p>
  <h4>Poin bahasan</h4>
  <p>Bottleneck punya laju kerja efektif ($r_b$) terkecil; menambah kapasitas di non-bottleneck tidak menaikkan throughput pabrik [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bottleneck rate ($r_b$): kapasitas terendah di antara seluruh stasiun seri [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek utilisasi dan panjang antrean di tiap stasiun. 2) Uji dampak perbaikan hanya di titik tersempit [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini 4 stasiun berkapasitas 20, 15, 12, dan 18 unit/jam memiliki bottleneck di stasiun 3 (12 unit/jam) [S2]. Latihan: bila stasiun 1 dinaikkan dari 20 menjadi 30 unit/jam, berapa throughput maksimum lini (jawaban: tetap 12 unit/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Bottleneck bisa berpindah (shifting bottleneck) bila variasi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Fokus utama kasus pabrik mainan Bab 10–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli mesin baru tercepat di stasiun yang sudah punya banyak waktu menganggur.</p>
  </details>
  <details>
  <summary><h3>B. Efek Blocking dan Starving Antar-Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana ruang buffer kecil menyebarkan gangguan ke stasiun tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan waktu berhenti internal dari berhenti akibat ketergantungan tetangga.</p>
  <h4>Poin bahasan</h4>
  <p>Buffer terlalu kecil membuat gangguan 1 mesin langsung menghentikan seluruh lini; buffer terlalu besar menaikkan WIP dan cycle time [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Decoupling buffer: ruang tunggu sementara antar-stasiun untuk meredam gangguan pendek [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pantau persentase waktu Blocked &amp; Starved tiap stasiun di output simulasi. 2) Uji 2–3 kapasitas buffer [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaikkan buffer dari 2 ke 6 unit di depan mesin pengecatan mengurangi starving stasiun rakit dari 18% menjadi 4% [S2]. Latihan: jika buffer penuh, stasiun sebelumnya berada pada kondisi apa (jawaban: Blocked).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis ruang lantai Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Alasan mengapa simulasi lebih unggul dari hitungan statis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk buffer raksasa di semua stasiun tanpa menghitung lonjakan cycle time.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Kerusakan Mesin (MTBF dan MTTR) pada Lini</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan berhenti tak terencana di dalam simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ketersediaan mesin (availability) dari MTBF dan MTTR.</p>
  <h4>Poin bahasan</h4>
  <p>Dua mesin ber-availability sama (90%) memberi efek berbeda: sering mati sebentar vs jarang mati lama [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$A = \frac{MTBF}{MTBF + MTTR}$ dengan MTBF rata-rata antar-rusak dan MTTR rata-rata lama perbaikan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kumpulkan data riwayat kerusakan nyata. 2) Masukkan MTBF dan MTTR sebagai kejadian acak, bukan sekadar memotong kecepatan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $MTBF = 90$ mnt dan $MTTR = 10$ mnt → $A = 90/100 = 90\%$ [S2]. Latihan: hitung $A$ bila $MTBF = 180$ mnt dan $MTTR = 20$ mnt (jawaban: 90%, namun jeda macet lebih panjang sehingga butuh buffer lebih besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi perawatan RCM dibahas di cabang Keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan realisme model Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan downtime 10% hanya dengan memperlambat mesin 10% secara rata.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Setel (Setup/Changeover) dan Ukuran Batch</h3></summary>
  <p><strong>Catatan:</strong> Menguji dampak memproduksi batch besar vs kecil di simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan trade-off antara waktu hilang setup dan panjang antrean batch.</p>
  <h4>Poin bahasan</h4>
  <p>Batch terlalu besar menurunkan frekuensi setup tetapi membuat pesanan lain menunggu lama dan WIP meledak [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Effective process time: waktu proses bersih ditambah bagian waktu setup per unit [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung setup per batch dibagi ukuran batch. 2) Simulasikan 3 ukuran batch (mis. 10, 25, 50) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setup 30 mnt untuk batch 10 unit menambah 3 mnt/unit; untuk batch 50 unit hanya menambah 0,6 mnt/unit [S2]. Latihan: hitung tambahan waktu setup per unit jika setup 20 mnt pada batch 20 unit (jawaban: 1,0 mnt/unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik SMED rinci dibahas di cabang Lean/Produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan fluktuasi WIP.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan waktu setup saat mengganti warna cat atau cetakan.</p>
  </details>
  <details>
  <summary><h3>E. Sumber Daya Bersama (Shared Operator / Forklift)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa satu operator yang mengurus dua mesin memicu antrean tak terduga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan pekerja atau forklift yang berpindah-pindah antar-stasiun.</p>
  <h4>Poin bahasan</h4>
  <p>Konflik perebutan operator sering menjadi bottleneck tersembunyi yang tak terlihat dari jam mesin saja [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resource contention: dua proses atau lebih sama-sama menunggu satu pekerja/alat yang sama [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi siapa saja yang melayani lebih dari 1 mesin. 2) Masukkan waktu jalan kaki antar-mesin [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 operator memantau 2 mesin cetak yang selesai berbarengan → mesin kedua menganggur menunggu operator selesai bongkar mesin pertama [S3]. Latihan: sebutkan satu solusi cepat untuk menguji masalah ini di simulasi (jawaban: uji skenario menambah operator kedua atau mengubah jadwal bongkar).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan analisis ergonomi detail.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke transportasi internal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan waktu jalan operator antar-mesin di model.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Pengumpulan Data Input dan Pemilihan Distribusi</h2></summary>
<p><strong>Catatan:</strong> Prinsip 'garbage in, garbage out': mutu hasil simulasi sepenuhnya bergantung pada mutu data masukan.</p>
  <details>
  <summary><h3>A. Jenis Data yang Dibutuhkan dari Lantai Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan data primer (pengukuran langsung) dari data sekunder (log mesin).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rencana pengumpulan data 1 minggu yang cukup untuk model awal.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu antar-kedatangan, waktu layanan bersih (tanpa antre), waktu setup, MTBF/MTTR, tingkat rework, dan kapasitas buffer [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Time study: pengukuran waktu berulang dengan stopwatch untuk memetakan sebaran durasi kerja [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan data saat jam sibuk dan normal. 2) Catat minimal 30–50 sampel per stasiun penting. 3) Bersihkan data outlier jelas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengambil 40 sampel waktu rakit mainan menghasilkan rata-rata 4,2 mnt, min 3,1 mnt, maks 6,5 mnt [S1]. Latihan: sebutkan mengapa 3 sampel saja terlalu sedikit untuk input simulasi (jawaban: tidak mampu menangkap rentang variasi dan kejadian jarang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas statistik inferensi tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat distribusi Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya bertanya 'biasanya berapa lama?' tanpa mengukur langsung.</p>
  </details>
  <details>
  <summary><h3>B. Mengenal Empat Distribusi Input Paling Umum</h3></summary>
  <p><strong>Catatan:</strong> Memilih distribusi sederhana yang masuk akal untuk kejadian produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan Triangular, Uniform, Normal (terpotong), dan Eksponensial.</p>
  <h4>Poin bahasan</h4>
  <p>Triangular (min, modus, maks) saat data terbatas; Uniform (min, maks); Normal untuk proses manusia stabil (jangan negatif!); Eksponensial untuk kedatangan acak [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode: nilai paling sering muncul pada distribusi Triangular [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika belum ada data banyak, mulai dari Triangular berdasarkan pengalaman. 2) Bila ada log lengkap, sesuaikan dengan data empiris [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu cat manual berkisar 3 mnt (paling cepat), seringnya 4 mnt, paling lambat 7 mnt → `Triangular(3, 4, 7)` [S1]. Latihan: sebutkan bahaya memakai distribusi Normal tanpa batas bawah nol untuk waktu proses (jawaban: bisa menghasilkan angka waktu negatif yang mustahil secara fisik).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji kecocokan Chi-Square/KS rinci dirujuk ke Bidang 01.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci input stokastik Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan distribusi Uniform lebar untuk kejadian yang punya nilai tengah tegas.</p>
  </details>
  <details>
  <summary><h3>C. Bilangan Acak (Random Number) dan Seed Reproduksibilitas</h3></summary>
  <p><strong>Catatan:</strong> Mengapa dua kali jalan simulasi bisa memberi angka berbeda namun tetap dapat diulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan random seed tetap saat memverifikasi bug dan membandingkan skenario.</p>
  <h4>Poin bahasan</h4>
  <p>Generator acak semu (PRNG) menghasilkan angka $U(0,1)$ terulang jika memakai seed yang sama [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Random number seed: angka awal pembangkit deret acak agar eksperimen dapat direproduksi persis [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kunci seed saat mencari bug logika. 2) Ganti seed/replikasi bebas saat menilai variasi statistik akhir [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji perbaikan layout memakai deret kedatangan acak yang sama (Common Random Numbers) membuat perbandingan jauh lebih adil [S1]. Latihan: sebutkan satu manfaat Common Random Numbers saat membandingkan Skenario A dan B (jawaban: mengurangi noise acak sehingga selisih performa murni akibat perubahan sistem).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma LCG pemrograman.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang Bab 8 (replikasi) dan Bab 9 (desain eksperimen).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil kesimpulan pemenang dari 1 kali jalan acak yang kebetulan sepi.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Keterbatasan Data (Pendekatan Pakar)</h3></summary>
  <p><strong>Catatan:</strong> Apa yang harus dilakukan saat pabrik belum dibangun dan belum punya log.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan spesifikasi mesin, data lini serupa, dan wawancara operator.</p>
  <h4>Poin bahasan</h4>
  <p>Catat asumsi sumber data secara transparan dan lakukan analisis sensitivitas pada parameter paling ragu [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Assumption log: daftar seluruh perkiraan waktu beserta rentang ketidakpastiannya [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil nilai katalog mesin (dan tambah margin realistis). 2) Uji nilai optimis, dasar, dan pesimis [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu proses mesin baru diduga 5 ± 1 mnt → jalankan simulasi pada 4 mnt, 5 mnt, dan 6 mnt untuk melihat apakah bottleneck bergeser [S1]. Latihan: sebutkan langkah terbaik bila dua operator memberi estimasi waktu sangat berbeda (jawaban: ukur sampel nyata singkat atau uji rentang keduanya di analisis sensitivitas).</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menyamarkan tebakan sebagai data terukur.</p>
  <h4>Keterkaitan</h4>
  <p>Pendukung proyek greenfield.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap data katalog mesin selalu tercapai 100% di lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Membersihkan Data Anomali (Outlier)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kejadian nyata yang penting dari salah catat stopwatch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memutuskan apakah angka ekstrem harus dihapus atau justru dimodelkan sebagai downtime.</p>
  <h4>Poin bahasan</h4>
  <p>Jeda 45 menit di log waktu rakit bukan 'waktu rakit lambat', melainkan kejadian terpisah (mati listrik/istirahat/rusak) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Outlier: pengamatan ekstrem yang menyimpang jauh dari pola normal kumpulan data [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Telusuri penyebab tiap outlier. 2) Hapus bila salah catat. 3) Modelkan terpisah bila merupakan kerusakan nyata [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 39 sampel waktu rakit 3–6 mnt dan 1 sampel 35 mnt (ternyata menunggu bahan habis) → pisahkan sebagai starvation, bukan dirata-rata [S1]. Latihan: mengapa merata-ratakan jeda habis bahan ke dalam waktu rakit merusak model (jawaban: membuat stasiun tampak lambat padahal masalahnya di pasokan).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Kualitas data menuju Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus semua angka lambat agar grafik terlihat cantik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Pengantar Perangkat Lunak Simulasi (Tanpa Tutorial Vendor)</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan kategori alat simulasi agar pembaca bisa memilih yang sesuai kebutuhan dan anggaran.</p>
  <details>
  <summary><h3>A. Kelompok Alat: Spreadsheet, DES Visual, dan Open-Source</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga kelas alat dari sederhana hingga skala pabrik penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kelas alat berdasarkan kerumitan sistem, kebutuhan animasi 3D, dan anggaran.</p>
  <h4>Poin bahasan</h4>
  <p>Spreadsheet (sederhana, cepat, terbatas untuk interaksi rumit); DES Visual Komersial (drag-and-drop, animasi 2D/3D, mahal); Open-Source (fleksibel, gratis, butuh coding) [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Visual interactive simulation: alat DES yang menampilkan gerak entitas secara visual selama jalan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek kerumitan rute dan anggaran. 2) Cek apakah manajemen membutuhkan animasi untuk percaya hasil [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: startup pabrik mainan bisa memulai dari model spreadsheet/alat edukasi gratis; pabrik otomotif multi-lini memakai DES visual penuh [S1]. Latihan: sebutkan satu keunggulan utama animasi 2D/3D dibanding tabel angka saja (jawaban: mempermudah komunikasi dengan manajemen dan cepat menangkap bug logika saat barang 'menumpuk aneh').</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mempromosikan atau memberi tutorial satu merek vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Sesuai batas cakupan Buku 71.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli lisensi termahal padahal tim hanya memakainya setahun sekali.</p>
  </details>
  <details>
  <summary><h3>B. Memahami Animasi vs Statistik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa melihat gambar bergerak saja tidak cukup untuk mengambil keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan fungsi animasi (komunikasi &amp; cek visual) dari statistik (pembuktian angka).</p>
  <h4>Poin bahasan</h4>
  <p>Animasi menunjukkan sekilas saat tertentu; statistik merangkum ribuan jam kerja dari banyak replikasi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Animation trap: mengambil kesimpulan hanya dari 10 detik melihat tampilan bergerak [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan animasi untuk verifikasi alur. 2) Matikan animasi (run fast) saat menjalankan puluhan replikasi statistik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada layar 2D terlihat lancar saat awal pagi, namun laporan statistik 30 hari menunjukkan antrean menumpuk setiap sore hari [S1]. Latihan: mengapa animasi sering dimatikan saat menjalankan 20 replikasi penuh (jawaban: mempercepat waktu hitung komputer secara drastis).</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip lintas semua software.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah bias visual.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempresentasikan video simulasi indah tanpa melampirkan rata-rata dan rentang hasil.</p>
  </details>
  <details>
  <summary><h3>C. Input Data dan Ekspor Hasil ke Tabel Analisis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan model mudah diperbarui tanpa harus menggambar ulang blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan parameter angka (tabel input) dari diagram logika model.</p>
  <h4>Poin bahasan</h4>
  <p>Menaruh angka waktu proses dan jumlah mesin di satu tabel/file luar mempermudah uji skenario [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameterization: menyimpan seluruh nilai variabel di satu tempat terpusat [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hindari menanam angka langsung (hardcoding) di banyak kotak. 2) Ekspor hasil KPI ke format CSV/Excel [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengubah kapasitas 1 mesin di 1 sel tabel langsung memperbarui 10 skenario sekaligus tanpa risiko lupa mengubah 1 kotak [S1]. Latihan: sebutkan satu risiko hardcoding angka waktu di 20 tempat berbeda (jawaban: mudah terjadi salah satu kotak tertinggal saat revisi).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku di alat apa pun.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang efisiensi desain eksperimen di Bab 9 dan studi kasus Bab 10–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar ulang seluruh model hanya untuk mengganti 1 angka waktu layanan.</p>
  </details>
  <details>
  <summary><h3>D. Fitur Wajib yang Perlu Diperiksa Saat Memilih Alat</h3></summary>
  <p><strong>Catatan:</strong> Lima kriteria praktis bagi tim teknik industri/manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kecocokan perangkat lunak sebelum berlangganan.</p>
  <h4>Poin bahasan</h4>
  <p>Dukungan distribusi acak, pencatatan utilisasi &amp; status mesin (blocked/starved), fitur replikasi &amp; warm-up, ekspor data, serta kemudahan kolaborasi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Warm-up control: kemampuan software membuang statistik fase awal kosong otomatis [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar kebutuhan utama proyek. 2) Uji dengan contoh mini pabrik mainan pada versi trial [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: software tanpa fitur multi-replikasi memaksa analis menjalankan ulang manual 20 kali dan rawan salah salin angka [S1]. Latihan: sebutkan alasan fitur pencatatan status Blocked/Starved sangat penting (jawaban: membantu melihat apakah stasiun lambat karena dirinya sendiri atau akibat stasiun tetangga).</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari ketergantungan vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih alat hanya karena tampilan grafis 3D paling mencolok.</p>
  </details>
  <details>
  <summary><h3>E. Menjaga Dokumentasi Model agar Mudah Dipelihara</h3></summary>
  <p><strong>Catatan:</strong> Mencegah model berubah menjadi 'kotak hitam' yang hanya dipahami pembuatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpan catatan asumsi, sumber data, dan versi model.</p>
  <h4>Poin bahasan</h4>
  <p>Beri nomor versi (v1.0, v1.1), catatan perubahan, dan keterangan singkat di tiap blok alur [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model documentation: arsip penjelasan asumsi dan perubahan agar tim lain dapat mengaudit ulang [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis asumsi penting di dokumen terpisah. 2) Catat tanggal revisi dan nama pembuat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 bulan kemudian saat permintaan naik, tim baru langsung bisa membuka `v1.2` dan tahu persis data waktu mana yang dipakai [S1]. Latihan: sebutkan akibat jika dokumen asumsi hilang (jawaban: model tidak dipercaya lagi dan sering harus dibangun ulang dari nol).</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik rekayasa baik.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan ke Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan file bernama `model_final_beneran_revisi3` tanpa catatan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Verifikasi dan Validasi Model Sederhana</h2></summary>
<p><strong>Catatan:</strong> Memastikan model bebas bug logika (verifikasi) dan cukup akurat mewakili dunia nyata (validasi).</p>
  <details>
  <summary><h3>A. Perbedaan Verifikasi vs Validasi</h3></summary>
  <p><strong>Catatan:</strong> Dua pertanyaan berbeda yang tidak boleh tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan 'apakah model dibangun dengan benar' dari 'apakah yang dibangun adalah model yang benar'.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi = cek bug/kesalahan kode &amp; satuan terhadap diagram konsep; Validasi = cek kesesuaian output model terhadap kinerja pabrik nyata [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Verification vs Validation (V&amp;V): tahap pengecekan internal logika vs kecocokan eksternal realitas [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selesaikan verifikasi penuh dulu. 2) Baru lakukan validasi membandingkan terhadap data aktual [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: salah menulis 60 menit menjadi 60 jam adalah kegagalan verifikasi; model bebas bug tetapi lupa memasukkan kerusakan mesin nyata adalah kegagalan validasi [S1]. Latihan: cek kecocokan throughput simulasi (118 unit/jam) vs catatan pabrik (120 unit/jam) termasuk tahap apa (jawaban: validasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar keilmuan simulasi [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Gerbang mutu sebelum eksperimen Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai hasil eksperimen tanpa melakukan V&amp;V.</p>
  </details>
  <details>
  <summary><h3>B. Empat Teknik Verifikasi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menemukan bug tersembunyi tanpa perangkat rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan trace 1 entitas, cek Hukum Little, uji kasus ekstrem, dan cek neraca jumlah.</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah masuk = jumlah keluar + WIP akhir; uji saat laju datang 0 (output harus 0); uji saat waktu layanan 0 (antrean harus 0) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stress/degenerate test: menguji model pada angka ekstrem (nol atau sangat besar) untuk memicu bug [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek neraca massa entitas. 2) Cek $WIP = TH \times CT$. 3) Amati jalannya 1 entitas langkah demi langkah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 500 barang masuk, 480 keluar, sisa WIP 12 → selisih 8 barang hilang (bug logika cabang rework ditemukan!) [S1]. Latihan: jika input 200, output 175, WIP akhir seharusnya berapa (jawaban: 25 unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Sederhana dan efektif.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Hukum Little Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan 5 entitas yang 'hilang' di percabangan.</p>
  </details>
  <details>
  <summary><h3>C. Validasi terhadap Pabrik Eksisting (Historical Check)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan output model baseline dengan catatan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung persen deviasi antara hasil model dan data lapangan.</p>
  <h4>Poin bahasan</h4>
  <p>Umumnya selisih 5–10% dianggap cukup memadai untuk keputusan kapasitas strategis awal (tergantung kepekaan proyek) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validation error = $|\text{Sim} - \text{Actual}| / \text{Actual} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan minimal 2 metrik (mis. TH dan WIP). 2) Jika deviasi besar, periksa asumsi setup/downtime yang terlewat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: TH aktual 100 unit/jam, simulasi 96 unit/jam → deviasi 4,0% (sangat baik untuk model awal) [S1]. Latihan: hitung deviasi bila WIP aktual 20 unit dan simulasi 26 unit (jawaban: 30% — perlu ditelusuri kembali!).</p>
  <h4>Batas Cakupan</h4>
  <p>Validasi sempurna 0% tidak realistis karena fluktuasi nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci kredibilitas Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memvalidasi hanya 1 metrik (mis. TH) sambil mengabaikan antrean yang meleset jauh.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Pabrik yang Belum Dibangun (Face Validity)</h3></summary>
  <p><strong>Catatan:</strong> Menguji keabsahan model greenfield ketika belum ada data aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melibatkan insinyur senior/mandor untuk menilai kewajaran perilaku model.</p>
  <h4>Poin bahasan</h4>
  <p>Tunjukkan animasi dan angka kunci kepada ahli proses (walkthrough); cek konsistensi terhadap perhitungan analitik kasar [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Face validity: penilaian kelayakan awal oleh orang yang benar-benar memahami operasi lapangan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gelar sesi tinjauan 30 menit bersama mandor/teknisi. 2) Catat dan koreksi perilaku yang dinilai aneh [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mandor langsung menegur animasi karena di dunia nyata operator cat tidak pernah bekerja selama jam istirahat [S1]. Latihan: sebutkan satu manfaat besar melibatkan mandor produksi saat validasi model (jawaban: menangkap aturan praktis lantai pabrik yang tidak tertulis di SOP).</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib digabung dengan uji sensitivitas.</p>
  <h4>Keterkaitan</h4>
  <p>Untuk pabrik baru.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup diri dari tim lapangan sampai presentasi akhir direksi.</p>
  </details>
  <details>
  <summary><h3>E. Kredibilitas Model di Mata Pengambil Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa model yang benar secara teknis tetap bisa ditolak jika tak dipercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun keterbukaan asumsi, batasan, dan rentang keyakinan.</p>
  <h4>Poin bahasan</h4>
  <p>Model bukan bola kristal; sebutkan dengan jujur apa yang tidak dimodelkan (mis. absensi mendadak atau pemadaman PLN besar) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model credibility: tingkat kepercayaan manajemen bahwa model layak dijadikan dasar investasi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lampirkan daftar asumsi utama. 2) Sajikan hasil dalam rentang (min–rata-rata–maks), bukan satu angka sakti [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyajikan 'kapasitas 115–125 unit/jam' jauh lebih dipercaya dan aman daripada mengklaim 'pasti 121,3 unit/jam' [S1]. Latihan: sebutkan satu akibat jika analis menyembunyikan keterbatasan model dari manajemen (jawaban: kehilangan kepercayaan saat kinerja aktual menyimpang sedikit di lapangan).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 8 (analisis output) dan Bab 9 (eksperimen).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim simulasi 100% bebas ketidakpastian.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Periode Warm-Up, Replikasi, dan Analisis Output</h2></summary>
<p><strong>Catatan:</strong> Memastikan hasil angka simulasi tidak bias oleh kondisi awal kosong atau kebetulan satu kali jalan.</p>
  <details>
  <summary><h3>A. Bias Kondisi Awal Kosong (Warm-Up Period)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa menit pertama pabrik kosong membuat rata-rata terlihat terlalu bagus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan data awal wajib dibuang sebelum statistik direkam.</p>
  <h4>Poin bahasan</h4>
  <p>Pada pabrik yang berjalan terus (steady-state), awal simulasi kosong tanpa WIP sehingga cycle time awal tampak sangat cepat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Warm-up period: durasi awal simulasi yang dilewati agar sistem mencapai kondisi operasional normal [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Plot grafik WIP terhadap waktu. 2) Tandai saat kurva mulai mendatar stabil. 3) Mulai hitung statistik setelah titik itu [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini mencapai WIP stabil setelah 2 jam; pada simulasi 10 jam, buang 2 jam pertama dan ukur 8 jam sisanya [S1]. Latihan: pada sistem yang memang mulai dan tutup kosong tiap hari (mis. bank/toko), apakah butuh warm-up panjang (jawaban: tidak, itu adalah terminating simulation yang memang mulai kosong).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji statistik Welch rinci berada di referensi lanjut [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah bias output.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur data kosong jam ke-1 pada simulasi pabrik 24 jam.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Satu Replikasi Tidak Pernah Cukup</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kebetulan angka acak melalui pengulangan independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rata-rata dan rentang sebaran dari beberapa replikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap replikasi memakai aliran bilangan acak berbeda sehingga memberi estimasi rata-rata dan deviasi yang jujur [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Replication: satu kali jalan simulasi independen dengan seed acak berbeda [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan minimal 5–10 replikasi untuk tinjauan awal (lebih banyak untuk keputusan ketat). 2) Hitung rata-rata dan selisih min–maks [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 replikasi TH memberi 112, 118, 121, 115, 119 → rata-rata $117$ unit/jam (rentang 112–121) [S1]. Latihan: hitung rata-rata dari 4 replikasi waktu tunggu: 8, 10, 12, 10 menit (jawaban: 10 menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Semakin lebar variabilitas sistem, semakin banyak replikasi diperlukan.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci kejujuran statistik Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih replikasi terbaik saja untuk dipamerkan ke bos.</p>
  </details>
  <details>
  <summary><h3>C. Rentang Keyakinan (Confidence Interval) Secara Intuitif</h3></summary>
  <p><strong>Catatan:</strong> Memahami seberapa yakin kita pada angka rata-rata hasil simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan makna setengah-lebar (half-width) dalam bahasa bisnis sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Jika dua skenario memiliki rentang keyakinan yang jauh terpisah, pemenangnya tegas; jika bertumpuk lebar, tambah replikasi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CI 95%: rentang $\bar{x} \pm h$ tempat rata-rata sebenarnya diperkirakan berada dengan tingkat keyakinan 95% [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan $\bar{x} \pm h$ Skenario A dan B. 2) Tambah replikasi bila $h$ terlalu lebar dibanding selisih yang dicari [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skenario A = $100 \pm 3$ (97–103); Skenario B = $112 \pm 4$ (108–116) → B jelas lebih unggul karena tidak bertumpuk [S1]. Latihan: bagaimana jika A = 100–110 dan B = 104–114 (jawaban: belum bisa diputuskan tegas, perlu tambah replikasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus distribusi-t formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang keputusan skenario di Bab 9 dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan B menang tipis saat selisih hanya 1% dengan lebar ketidakpastian 5%.</p>
  </details>
  <details>
  <summary><h3>D. Memilih Panjang Jalan Simulasi (Run Length)</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan ketelitian hasil terhadap waktu komputasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan durasi simulasi agar kejadian jarang (seperti kerusakan besar) sempat terjadi.</p>
  <h4>Poin bahasan</h4>
  <p>Jika mesin rusak rata-rata 1 kali tiap 20 jam, jalan simulasi hanya 8 jam berisiko tidak pernah melihat kerusakan sama sekali [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Run length: total durasi jam/hari simulasi dalam satu replikasi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan run length jauh melampaui MTBF terbesar (mis. ≥ 10–20× MTBF). 2) Pastikan warm-up hanya sebagian kecil (≤ 10–20%) dari total durasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk MTBF 20 jam, jalankan simulasi minimal 200–400 jam (10–20 hari kerja) per replikasi [S1]. Latihan: jika warm-up butuh 10 jam dan ingin porsi warm-up ≤ 10%, berapa panjang total minimal (jawaban: 100 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi lebih panjang lebih stabil daripada satu kali jalan terlalu pendek.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap Bab 8.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan simulasi 4 jam untuk menilai risiko kerusakan mesin bulanan.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Kesalahan Membaca Angka Output</h3></summary>
  <p><strong>Catatan:</strong> Tiga jebakan tafsir yang paling sering menipu analis pemula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan rata-rata vs puncak (maximum) antrean.</p>
  <h4>Poin bahasan</h4>
  <p>Rata-rata antrean 5 unit bisa berarti puncak sesaat mencapai 18 unit → jika ruang lantai hanya muat 10 unit, tetap terjadi macet! [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Time-weighted vs observation-based stats: rata-rata antrean dihitung berdasarkan lamanya waktu, bukan jumlah barang semata [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selalu laporkan nilai rata-rata DAN persentil/puncak (max). 2) Cek kecukupan luas buffer fisik dari nilai puncak [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rata-rata WIP buffer 6 unit tetapi maksimum 14 unit → rancang rak buffer minimal 14–15 unit agar tidak meluber ke lorong [S1]. Latihan: mengapa merancang ukuran buffer hanya dari angka rata-rata berisiko (jawaban: setengah dari waktu berjalan buffer akan meluap ke jalur kerja).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan eksperimen Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang ukuran rak buffer tepat sama dengan rata-rata antrean.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Desain Eksperimen dan Analisis Skenario 'Bagaimana-Jika'</h2></summary>
<p><strong>Catatan:</strong> Menguji beberapa alternatif perbaikan secara adil dan terstruktur sebelum mengeluarkan uang.</p>
  <details>
  <summary><h3>A. Menetapkan Baseline yang Terkunci</h3></summary>
  <p><strong>Catatan:</strong> Mengapa semua alternatif harus dibandingkan terhadap satu titik awal sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendokumentasikan konfigurasi awal sebelum memodifikasi apa pun.</p>
  <h4>Poin bahasan</h4>
  <p>Baseline adalah model kondisi saat ini (atau desain awal pabrik baru) yang sudah lolos V&amp;V [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline scenario: skenario kontrol sebagai tolok ukur semua usulan perbaikan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Simpan file baseline read-only. 2) Duplikasi untuk setiap skenario alternatif baru [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baseline pabrik mainan menghasilkan 100 unit/jam dengan WIP 28 unit; setiap perubahan dihitung selisihnya terhadap 100 dan 28 [S1]. Latihan: mengapa tidak boleh menimpa file baseline saat mencoba ide baru (jawaban: kehilangan acuan perbandingan dan sulit melacak mana perubahan terbaik).</p>
  <h4>Batas Cakupan</h4>
  <p>Disiplin kerja standar.</p>
  <h4>Keterkaitan</h4>
  <p>Awal Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan skenario B dengan angka ingatan tanpa baseline tetap.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan Alternatif Tunggal vs Kombinasi (2×2)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui apakah dua perubahan saling menguatkan atau mubazir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel skenario faktorial sederhana untuk 2 faktor.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh 2 faktor: Tambah Mesin Cat (Tidak/Ya) × Perbesar Buffer (Kecil/Besar) → 4 skenario lengkap [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Interaction effect: dampak gabungan dua perubahan yang tidak sama dengan jumlah dampak masing-masing [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji perubahan satu per satu dulu. 2) Uji kombinasi dua perubahan terbaik. 3) Cek biaya tiap skenario [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tambah mesin cat saja (+20 unit/jam), perbesar buffer saja (+5 unit/jam), gabungan (+32 unit/jam karena menghilangkan starving!) [S1]. Latihan: berapa skenario total pada uji 3 faktor masing-masing 2 level (jawaban: $2^3 = 8$ skenario).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain faktorial statistik penuh dibahas di cabang Manajemen Mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Efisiensi eksperimen.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji ide termahal tanpa membandingkannya dengan opsi murah.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Sensitivitas Permintaan (Uji Ketahanan)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan desain pabrik tetap aman saat pesanan naik 20% atau turun 20%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji skenario beban rendah, normal, dan puncak (peak season).</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik mainan memiliki lonjakan musiman sebelum liburan sehingga kapasitas puncak wajib diuji [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stress test: simulasi pada kondisi ekstrem untuk mencari titik runtuh sistem [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan pada $\lambda$ normal, $+20\%$, dan $+40\%$. 2) Catat di titik mana antrean mulai meledak [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada beban normal utilisasi 72% (lancar), namun saat lonjakan +30% utilisasi menyentuh 94% dan antrean melonjak 4× lipat [S2]. Latihan: jika kapasitas 100 unit/jam dan permintaan normal 80 unit/jam, berapa utilisasi saat permintaan naik 25% (jawaban: $100/100 = 100\%$ — mulai tidak stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan proyeksi ekonomi makro.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah ukuran pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain kapasitas pabrik hanya untuk rata-rata bulan tersepi.</p>
  </details>
  <details>
  <summary><h3>D. Menambahkan Biaya ke Hasil Simulasi (ROI Cepat)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah metrik teknik (unit/jam) menjadi bahasa direksi (rupiah &amp; balik modal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung payback period sederhana untuk tiap skenario perbaikan.</p>
  <h4>Poin bahasan</h4>
  <p>Skenario terbaik secara teknik (throughput tertinggi) belum tentu terbaik secara finansial jika biayanya terlalu besar [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simple payback = biaya investasi / tambahan laba per tahun [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung kenaikan output bersih tahunan. 2) Kalikan margin per unit. 3) Bagi investasi dengan tambahan margin [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tambah operator (biaya Rp 60 jt/thn) menaikkan output bernilai margin Rp 180 jt/thn (net +Rp 120 jt); beli mesin Rp 600 jt menaikkan net Rp 200 jt (payback 3 thn) [S1]. Latihan: hitung payback bila investasi Rp 300 jt menghasilkan tambahan laba bersih Rp 150 jt/thn (jawaban: 2 tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memakai NPV/IRR terdiskonto.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teknik ke bisnis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyodorkan tabel utilisasi ke direksi tanpa angka biaya.</p>
  </details>
  <details>
  <summary><h3>E. Menyajikan Rekomendasi dengan Tabel Perbandingan Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Membantu manajemen memilih dalam 2 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun 1 tabel berisi Baseline vs 3 Skenario lengkap dengan KPI, biaya, dan risiko.</p>
  <h4>Poin bahasan</h4>
  <p>Satu rekomendasi utama + satu alternatif cadangan berbiaya lebih rendah [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Decision summary table: ringkasan eksekutif hasil seluruh replikasi eksperimen [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan: Nama Skenario, TH (rata-rata ± CI), WIP maks, Utilisasi bottleneck, Biaya, dan Payback [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rekomendasi jatuh pada Skenario 2 (perluas buffer + 1 operator part-time) karena meraih 90% manfaat mesin baru dengan biaya hanya 15% [S1]. Latihan: sebutkan satu alasan kuat tetap menampilkan kolom 'risiko/asumsi' pada tabel keputusan (jawaban: agar direksi melihat trade-off lengkap, bukan hanya angka terbaik).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan studi kasus utama Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim lampiran 40 halaman grafik tanpa ringkasan 1 halaman.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Studi Kasus Utama — Simulasi Pabrik Mainan (Bagian 1: Baseline)</h2></summary>
<p><strong>Catatan:</strong> Membangun model awal lini perakitan mainan truk plastik dari cetak hingga kemas.</p>
  <details>
  <summary><h3>A. Profil Proses Pabrik Mainan (4 Stasiun)</h3></summary>
  <p><strong>Catatan:</strong> Urutan sederhana agar pembaca mudah mengikuti setiap angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan alur Cetak Bodi → Pengecatan → Perakitan → Pengemasan.</p>
  <h4>Poin bahasan</h4>
  <p>Stasiun 1: Cetak (3 mnt/unit, 1 mesin); Stasiun 2: Cat (5 mnt/unit, 1 bilik); Stasiun 3: Rakit (4 mnt/unit, 1 meja); Stasiun 4: Kemas (2 mnt/unit, 1 meja); target pesanan 15 unit/jam [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arrival rate $\lambda = 15$ unit/jam (rata-rata antar-kedatangan 4,0 menit) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung kapasitas tiap stasiun ($\mu = 60 / t_s$). 2) Tandai stasiun dengan kapasitas di bawah $\lambda$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kapasitas = Cetak 20, Cat 12, Rakit 15, Kemas 30 unit/jam → **Cat (12 unit/jam)** jelas bottleneck karena $&lt; 15$! [S2]. Latihan: hitung laju utilisasi stasiun Kemas jika throughput riil dibatasi Cat di 12 unit/jam (jawaban: $12/30 = 40\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Model edukatif pabrik mainan.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli mesin Cetak baru padahal antrean menumpuk di depan Cat.</p>
  </details>
  <details>
  <summary><h3>B. Memodelkan Variasi Waktu dan Rework Pengecatan</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan elemen dunia nyata agar model tidak terlalu ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan distribusi waktu dan cabang cat ulang 10%.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu proses bervariasi (Triangular); 10% mainan hasil cat kurang rata dan kembali masuk antrean Cat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rework loop: beban tambahan tersembunyi yang meningkatkan utilisasi efektif bottleneck [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung beban efektif di Cat: $\lambda_{\text{eff}} = \lambda / (1 - p)$ dengan $p$ peluang rework [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $p = 10\%$ rework pada target 12 unit keluar/jam, bilik Cat sebenarnya harus memproses $12 / 0{,}9 = 13{,}33$ unit/jam [S1]. Latihan: berapa unit/jam yang diproses bilik Cat bila target keluar 15 unit/jam dan rework 10% (jawaban: $15 / 0{,}9 \approx 16{,}67$ unit/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Cabang rework adalah penyebab bottleneck tak terlihat.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan 10% cacat cat saat menghitung jumlah bilik baru.</p>
  </details>
  <details>
  <summary><h3>C. Menyiapkan Data Waktu dan Flowchart Model Baseline</h3></summary>
  <p><strong>Catatan:</strong> Merangkai logika utuh sebelum dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar alur Create → Cetak → Cat → Decide(90/10) → Rakit → Kemas → Dispose.</p>
  <h4>Poin bahasan</h4>
  <p>Buffer antar-stasiun awal dibatasi 5 unit; jam kerja 8 jam/shift (480 menit) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model parameterization: seluruh nilai diletakkan di 1 tabel input [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi neraca masuk-keluar pada 10 entitas. 2) Cek apakah ada jalur buntu (deadlock) pada rework [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila buffer depan Cat penuh sementara jalur rework penuh, terjadi deadlock → solusinya beri prioritas/slot cadangan bagi unit rework [S1]. Latihan: sebutkan alasan memberi prioritas lebih tinggi kepada unit rework masuk kembali ke bilik Cat (jawaban: mencegah unit macet berputar dan mengurangi WIP total).</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep deadlock sangat penting dalam simulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 2.D dan 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memodelkan putaran rework tanpa mengecek apakah buffer bisa terkunci.</p>
  </details>
  <details>
  <summary><h3>D. Hasil Simulasi Baseline dan Analisis Bottleneck</h3></summary>
  <p><strong>Catatan:</strong> Membaca angka keluaran baseline secara jujur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan throughput, utilisasi, WIP, dan panjang antrean dari 10 replikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan 1 bilik Cat (kapasitas 12/jam) dan rework 10%, TH aktual turun ke ~10,8 unit/jam (jauh di bawah target 15/jam!) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deficit = 15 - 10,8 = 4,2 unit/jam (33,6 unit/shift tertinggal!) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan utilisasi Cat mendekati 98–100%. 2) Cek starving di Rakit dan Kemas [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rakit hanya berutilisasi $10{,}8/15 = 72\%$ dan Kemas $10{,}8/30 = 36\%$ karena kelaparan pasokan dari bilik Cat [S2]. Latihan: hitung total unit selesai dalam 1 shift 8 jam pada TH 10,8 unit/jam (jawaban: ~86 unit/shift vs target 120 unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka ilustrasi kasus konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar eksperimen Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan pekerja Kemas yang terlihat santai padahal sedang kelaparan input.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Validasi Sederhana dengan Hukum Little</h3></summary>
  <p><strong>Catatan:</strong> Memastikan angka simulasi baseline konsisten secara matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengecek kesesuaian $WIP = TH \times CT$ dari keluaran model.</p>
  <h4>Poin bahasan</h4>
  <p>Jika rata-rata $TH = 10{,}8$ unit/jam dan rata-rata waktu tinggal sistem $CT = 1{,}5$ jam [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$WIP_{\text{cek}} = 10{,}8 \times 1{,}5 = 16{,}2$ unit [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai hitung Hukum Little terhadap rata-rata WIP yang dilaporkan software [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila software melaporkan WIP rata-rata 16,1 unit (selisih &lt; 1%), model konsisten! Latihan: berapa $CT$ perkiraan bila $WIP = 21{,}6$ unit pada $TH = 10{,}8$ unit/jam (jawaban: 2,0 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Siap masuk eksperimen Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengusulkan solusi sebelum memvalidasi angka baseline.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Studi Kasus Utama — Simulasi Pabrik Mainan (Bagian 2: Eksperimen)</h2></summary>
<p><strong>Catatan:</strong> Menguji tiga skenario perbaikan realistis dan memilih opsi terbaik untuk mencapai target 15 unit/jam.</p>
  <details>
  <summary><h3>A. Skenario 1: Menambah 1 Bilik Pengecatan (Total 2 Bilik)</h3></summary>
  <p><strong>Catatan:</strong> Menguji penghapusan bottleneck utama secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kapasitas baru dan mengecek apakah bottleneck berpindah.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas Cat naik dari 12 menjadi 24 unit/jam; dengan rework 10%, kapasitas bersih $\approx 21{,}6$ unit/jam [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Shifting bottleneck: setelah Cat diperlebar, Rakit (15 unit/jam) menjadi bottleneck baru! [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan 10 replikasi baru. 2) Cek utilisasi Rakit dan antrean baru [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: TH melonjak dari 10,8 ke ~14,2 unit/jam (utilisasi Rakit naik ke ~95%, antrean pindah ke depan Rakit) [S2]. Latihan: sebutkan alasan TH belum menyentuh 15,0 penuh walau kapasitas rata-rata Rakit 15 unit/jam (jawaban: variabilitas waktu proses dan buffer terbatas memicu antrean &amp; sedikit blocking/starving).</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan fenomena nyata perpindahan bottleneck.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 4.A dan 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah 1 bilik Cat otomatis menghilangkan seluruh masalah.</p>
  </details>
  <details>
  <summary><h3>B. Skenario 2: Menurunkan Rework Cat dari 10% ke 2%</h3></summary>
  <p><strong>Catatan:</strong> Opsi berbiaya rendah melalui perbaikan mutu semprot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dampak kualitas terhadap kapasitas tanpa membeli bilik baru.</p>
  <h4>Poin bahasan</h4>
  <p>Jika 1 bilik Cat tetap (12/jam), rework 2% memberi output bersih $12 \times 0{,}98 = 11{,}76$ unit/jam (belum capai 15!) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Quality-capacity link: perbaikan mutu menaikkan kapasitas efektif tetapi dibatasi laju maksimum mesin [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji perbaikan kualitas saja. 2) Catat apakah target 15 unit/jam sudah tercapai [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: TH naik dari 10,8 ke ~11,5 unit/jam (naik +0,7 unit/jam dengan biaya kecil, namun masih kurang 3,5 unit/jam dari target) [S2]. Latihan: berapa unit tambahan per shift 8 jam jika TH naik 0,7 unit/jam (jawaban: ~5,6 unit/shift).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbaikan mutu tetap sangat bernilai meski tak cukup sendirian.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan perbaikan kualitas saja bila kapasitas mesin fisik memang kurang.</p>
  </details>
  <details>
  <summary><h3>C. Skenario 3: 2 Bilik Cat + Tambah Kapasitas Rakit &amp; Buffer 10</h3></summary>
  <p><strong>Catatan:</strong> Menguji kombinasi terpadu untuk melampaui target 15 unit/jam dengan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan sistem stabil di bawah utilisasi 85–90% pada saat permintaan normal.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan 2 bilik Cat, pengurangan waktu Rakit ke 3,2 mnt (kapasitas 18,75/jam via perbaikan jig), dan buffer 10 unit [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Balanced line: seluruh stasiun memiliki margin aman terhadap lonjakan variasi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan 10 replikasi pada $\lambda = 15$/jam. 2) Cek pula ketahanan pada lonjakan $+20\%$ (18 unit/jam) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: TH mencapai target penuh **15,0 unit/jam** (120 unit/shift) dengan utilisasi Rakit ~80% dan Cat ~69% (masih aman saat musim ramai!) [S2]. Latihan: hitung utilisasi Rakit saat permintaan melonjak +20% menjadi 18 unit/jam (jawaban: $18/18{,}75 = 96\%$ — mulai rawan antre).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengilustrasikan keseimbangan kapasitas dan margin.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 9.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji lonjakan musiman saat mendesain pabrik mainan.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Biaya dan Rekomendasi Akhir Pabrik Mainan</h3></summary>
  <p><strong>Catatan:</strong> Memilih skenario pemenang berdasarkan angka teknik dan rupiah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung selisih biaya investasi dan payback period ketiga skenario.</p>
  <h4>Poin bahasan</h4>
  <p>Skenario 1 (bilik cat Rp 120 jt): +3,4 unit/jam; Skenario 2 (pelatihan semprot Rp 10 jt): +0,7 unit/jam; Skenario 3 (gabungan + jig rakit Rp 150 jt): +4,2 unit/jam [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Incremental gain: tambahan keluaran per rupiah yang diinvestasikan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun tabel perbandingan 4 kolom (Baseline, S1, S2, S3). 2) Pilih yang memenuhi target dengan payback terbaik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada margin Rp 20.000/mainan, tambahan 4,2 unit/jam × 2.000 jam/thn = 8.400 unit = Rp 168 jt/thn → payback Skenario 3 = $150/168 \approx 0{,}89$ tahun (~11 bulan!) [S1]. Latihan: hitung tambahan laba tahunan untuk Skenario 1 (+3,4 unit/jam, 2.000 jam, Rp 20.000/unit) (jawaban: Rp 136 jt/thn).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka biaya ilustratif kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 9.D–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memilih Skenario 2 karena paling murah tanpa menyadari target pengiriman gagal tercapai.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Penting dari Kasus Pabrik Mainan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum empat wawasan kunci yang berlaku di pabrik mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pelajaran kasus mainan ke industri makanan, elektronik, atau bengkel.</p>
  <h4>Poin bahasan</h4>
  <p>1) Bottleneck bisa berpindah; 2) Rework diam-diam memakan kapasitas bottleneck; 3) Perbaikan kualitas dan jig murah saling melengkapi mesin baru; 4) Gunakan buffer secukupnya [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transferable insight: pola analisis sama berlaku untuk lini perakitan apa pun [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa ke mana bottleneck berpindah setiap kali selesai memperbaiki satu titik [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di dunia nyata, banyak pabrik membeli mesin baru mahal tetapi hanya naik output sedikit karena lupa memperbaiki stasiun kedua [S2]. Latihan: sebutkan satu metrik sederhana untuk mendeteksi perpindahan bottleneck pasca-investasi (jawaban: lonjakan panjang antrean atau utilisasi mendekati 95–100% di stasiun berikutnya).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup studi kasus utama.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 1–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti memantau lini begitu mesin baru selesai dipasang.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Aplikasi Simulasi pada Sistem Penanganan Material</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan simulasi kejadian diskrit dengan forklift, konveyor, AGV, dan area dermaga.</p>
  <details>
  <summary><h3>A. Menentukan Jumlah Forklift yang Dibutuhkan</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah 2 atau 3 forklift cukup melayani seluruh jalur gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan waktu muat, jalan pergi-pulang, dan antrean panggilan (transport contention).</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan rata-rata jam forklift sering meleset saat 4 dermaga memanggil bersamaan [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empty travel time: waktu tempuh forklift tanpa membawa muatan menuju titik jemput [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat distribusi waktu tempuh antar-zona. 2) Modelkan panggilan acak. 3) Cek waktu tunggu rata-rata dan puncak [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2 forklift berutilisasi rata-rata 75% masih membuat truk menunggu 22 menit di jam sibuk; menambah forklift ke-3 memangkas tunggu menjadi 5 menit [S3]. Latihan: berapa % penurunan waktu tunggu tersebut (jawaban: $(22-5)/22 \approx 77{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tata letak jalur forklift dibahas di Buku 68.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke Buku 68 &amp; 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membagi total palet harian dengan kapasitas per jam tanpa memasukkan panggilan bersamaan.</p>
  </details>
  <details>
  <summary><h3>B. Menguji Kapasitas Konveyor dan Akumulasi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penyumbatan balik (gridlock) pada percabangan konveyor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan non-accumulating vs accumulating conveyor di dalam simulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran buffer akumulasi menentukan apakah gangguan 2 menit di pengepakan mematikan seluruh hulu lini [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Accumulation length: jumlah unit yang dapat mengantre di atas konveyor tanpa merusak produk [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Masukkan kecepatan sabuk dan jarak antar-unit. 2) Uji gangguan singkat di stasiun akhir [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konveyor sepanjang 10 m untuk dus 0,5 m menampung maksimal 20 dus; pada laju 4 dus/mnt, memberi waktu tahan gangguan 5 menit [S3]. Latihan: berapa lama tahan gangguan bila laju naik ke 5 dus/mnt (jawaban: 4 menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain mekanis motor/roller konveyor.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan pada pabrik modern [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan konveyor sepanjang apa pun cukup tanpa memeriksa titik percabangan.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Awal AGV / AMR (Kendaraan Tanpa Pengemudi)</h3></summary>
  <p><strong>Catatan:</strong> Menguji dampak aturan rute, pengisian baterai, dan kemacetan persimpangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan armada AGV sebelum membeli unit mahal.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu charging baterai menurunkan kapasitas efektif armada sebesar 10–20% [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fleet sizing: penentuan jumlah minimum kendaraan agar target pengiriman internal terpenuhi [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sertakan jadwal isi ulang baterai. 2) Modelkan persimpangan satu jalur. 3) Bandingkan terhadap forklift manual [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 AGV @ 85% waktu aktif efektif (15% charge) hanya setara 3,4 AGV kerja kontinu [S3]. Latihan: berapa AGV efektif dari armada 6 unit jika waktu aktif 80% (jawaban: 4,8 AGV).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail sensor navigasi LiDAR berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi DES modern [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah AGV dengan asumsi 100% jalan 24 jam tanpa jeda baterai.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Antrean Truk di Dermaga Muat (Loading Dock)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa pintu dock yang diperlukan agar antrean truk tak meluber ke jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan jadwal datang truk yang menumpuk di pagi dan sore hari.</p>
  <h4>Poin bahasan</h4>
  <p>Puncak kedatangan (wave arrival) jauh lebih menentukan jumlah pintu dock daripada rata-rata harian [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dock utilization: proporsi waktu pintu dermaga sibuk memuat/membongkar [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat jam kedatangan aktual truk per jam. 2) Uji penjadwalan slot (appointment scheduling) vs datang bebas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa slot jadwal, 8 truk tiba pukul 09.00–10.00 di 3 dock memicu antrean 2 jam; penjadwalan slot memotong tunggu jadi 20 menit tanpa membangun dock baru [S1]. Latihan: sebutkan penghematan utama penjadwalan slot truk (jawaban: terhindar dari biaya bangun pintu dock tambahan dan denda tunggu truk).</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan langsung ke Buku 69 Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Nilai besar simulasi murah.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun 2 pintu dock mahal sebelum mencoba merapikan jadwal kedatangan truk.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Sistem Penyimpanan dan Pengambilan (AS/RS)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kecepatan crane otomatis melayani permintaan masuk-keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan single-command vs dual-command cycle.</p>
  <h4>Poin bahasan</h4>
  <p>Dual-command (simpan sekaligus ambil dalam 1 perjalanan) meningkatkan kapasitas throughput gudang otomatis secara signifikan [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dual-command cycle: satu perjalanan crane menyelesaikan 1 simpan + 1 ambil sekaligus [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji perbandingan single vs dual command. 2) Evaluasi dampak letak barang cepat laku dekat pintu [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: single command 30 tugas/jam naik menjadi 42 tugas/jam dengan dual command (+40% kapasitas) [S3]. Latihan: hitung kenaikan kapasitas dalam tugas/jam dan persen (jawaban: +12 tugas/jam atau +40%).</p>
  <h4>Batas Cakupan</h4>
  <p>Desain rak tinggi AS/RS ada di Buku 68.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memakai angka kecepatan puncak katalog crane.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Memodelkan Faktor Manusia, Shift, dan Istirahat</h2></summary>
<p><strong>Catatan:</strong> Menjaga model tetap realistis karena sebagian besar pabrik sangat dipengaruhi perilaku jadwal kerja.</p>
  <details>
  <summary><h3>A. Jadwal Shift dan Penurunan Kapasitas Selama Istirahat</h3></summary>
  <p><strong>Catatan:</strong> Mengapa output shift 8 jam bukan sekadar 8 × kapasitas per jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan jam istirahat, briefing awal, dan pembersihan akhir shift.</p>
  <h4>Poin bahasan</h4>
  <p>Jam kerja efektif biasanya 6,5–7,5 jam per shift 8 jam (81–94%); transisi pergantian shift memicu jeda singkat [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Scheduled downtime: waktu berhenti terencana yang harus dipisahkan dari kerusakan acak [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Masukkan kalender shift riil ke dalam model. 2) Cek apakah barang tetap menumpuk di akhir istirahat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 480 menit shift, dikurangi briefing 10 mnt, istirahat 30 mnt, dan 5S 15 mnt → waktu efektif 425 mnt (88,5%) [S3]. Latihan: hitung waktu efektif bila istirahat 45 mnt dan briefing 15 mnt (jawaban: 420 mnt = 7 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan jadwal lembur regulasi ketenagakerjaan.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan validasi Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 480 menit penuh tanpa mengurangi istirahat makan.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Keterampilan Operator (Senior vs Baru)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa variasi antar-shift sering terjadi di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan dua kelas operator atau kurva belajar sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Operator baru biasanya 20–40% lebih lambat dan sedikit lebih tinggi tingkat rework-nya pada beberapa minggu pertama [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skill heterogeneity: perbedaan kecepatan dan mutu antar-pekerja di stasiun sama [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji skenario shift malam berisi operator baru. 2) Cek kebutuhan buffer atau pendampingan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: stasiun cat berwaktu 4,0 mnt (senior) vs 5,2 mnt (baru, +30%) langsung menurunkan kapasitas dari 15 ke 11,5 unit/jam [S1]. Latihan: berapa % penurunan kapasitas tersebut (jawaban: $\approx 23{,}1\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga ketahanan jadwal shift.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan pada pabrik padat karya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh pekerja di semua shift berkecepatan identik.</p>
  </details>
  <details>
  <summary><h3>C. Pekerja Fleksibel (Cross-Trained / Floating Operator)</h3></summary>
  <p><strong>Catatan:</strong> Menguji keuntungan 1 pekerja serba bisa yang pindah membantu bottleneck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan aturan pindah (mis. pindah ke Cat bila antrean &gt; 8 unit).</p>
  <h4>Poin bahasan</h4>
  <p>Cross-training sering menaikkan throughput jauh lebih murah daripada menambah pekerja tetap di tiap stasiun [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dynamic labor allocation: pengalihan tenaga kerja sesuai panjang antrean aktual [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan pemicu pindah (threshold). 2) Tambahkan waktu transisi jalan kaki (1–2 mnt). 3) Bandingkan terhadap pekerja tetap [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 floating operator yang membantu Cat saat antrean &gt; 6 unit memangkas waktu tunggu rata-rata 35% [S2]. Latihan: mengapa terlalu rendah menetapkan ambang pindah (mis. antrean &gt; 1) merugikan (jawaban: pekerja terlalu sering bolak-balik dan membuang waktu transisi).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan pelatihan keterampilan SDM.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif murah eksperimen Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan waktu jalan dan ganti alat saat pekerja berpindah.</p>
  </details>
  <details>
  <summary><h3>D. Absensi Mendadak dan Margin Tenaga Cadangan</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketahanan lini jika 1 orang tidak masuk kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan skenario 'minus 1 operator' pada stasiun kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik tanpa cadangan keterampilan langsung kolaps begitu 1 operator kunci sakit [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Robustness test: uji kemampuan lini tetap memenuhi target minimum saat kehilangan 1 sumber daya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Turunkan kapasitas operator dari $N$ menjadi $N-1$. 2) Evaluasi seberapa tajam throughput jatuh [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di pabrik 4 stasiun tanpa cross-training, absennya 1 operator Cat memotong output 100%; dengan cadangan terlatih, output tetap 85% [S2]. Latihan: sebutkan satu cara murah membangun ketahanan lini terhadap absen mendadak (jawaban: melatih minimal 2 orang cadangan untuk tiap stasiun bottleneck).</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi analisis risiko Bab 9.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan simulasi ke perencanaan SDM.</p>
  <h4>Kesalahan umum</h4>
  <p>Merencanakan jadwal dengan asumsi 0% absensi sepanjang tahun.</p>
  </details>
  <details>
  <summary><h3>E. Penutup Faktor Manusia: Jangan Perlakukan Pekerja Seperti Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kewajaran angka model terhadap kelelahan dan motivasi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengingatkan batas validitas model manusia di pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Simulasi menyederhanakan manusia menjadi waktu layanan dan aturan pindah; faktor semangat kerja, komunikasi, dan kepemimpinan tetap wajib dikelola langsung [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model boundary: kesadaran atas hal-hal kualitatif yang berada di luar layar simulasi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hasil simulasi sebagai pendukung diskusi bersama tim lantai kerja, bukan perintah kaku [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target simulasi 90% utilisasi manusia sepanjang 8 jam memicu kelelahan; desain sehat umumnya di kisaran 75–85% termasuk waktu jeda alami [S1]. Latihan: sebutkan satu risiko menetapkan target kerja operator 98% konstan berdasar model (jawaban: kelelahan cepat, lonjakan kesalahan kualitas, dan turnover pekerja).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan etis dan praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut operator bekerja tanpa jeda sesuai kecepatan puncak simulasi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Kesalahan Umum dalam Proyek Simulasi dan Cara Menghindarinya</h2></summary>
<p><strong>Catatan:</strong> Merangkum sepuluh jebakan terbesar agar proyek simulasi tidak berakhir sia-sia.</p>
  <details>
  <summary><h3>A. Jebakan 'Model Terlalu Detail Sejak Awal'</h3></summary>
  <p><strong>Catatan:</strong> Menghabiskan berminggu-minggu menggambar hal kecil yang tak memengaruhi KPI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip mulai sederhana lalu tambah detail hanya bila perlu (iterative modeling).</p>
  <h4>Poin bahasan</h4>
  <p>80% keakuratan keputusan sering didapat dari 20% fitur sistem yang paling berpengaruh [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parsimony principle: membuat model sesederhana mungkin namun tetap cukup menjawab pertanyaan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari 4–6 blok utama. 2) Tambah detail hanya jika analisis sensitivitas membuktikan dampaknya besar [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak perlu memodelkan arah buka pintu toilet atau gerak jari tangan untuk menilai kapasitas 2 mesin CNC [S1]. Latihan: sebutkan satu dampak buruk membuat model terlalu rinci di awal (jawaban: waktu pengerjaan membengkak dan risiko bug meningkat tajam).</p>
  <h4>Batas Cakupan</h4>
  <p>Acuan utama Averill Law [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Pencegahan sejak Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan 50 aturan khusus sebelum model dasar saja bisa berjalan.</p>
  </details>
  <details>
  <summary><h3>B. Jebakan 'Hanya Melihat Rata-Rata dan Melupakan Variasi'</h3></summary>
  <p><strong>Catatan:</strong> Mengabaikan sebaran, puncak antrean, dan persentil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Selalu melaporkan minimal 3 angka: rata-rata, rentang keyakinan, dan maksimum.</p>
  <h4>Poin bahasan</h4>
  <p>Keputusan ukuran buffer dan jadwal sangat ditentukan ekor distribusi (ekstrem), bukan titik tengah [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tail risk: kejadian jarang berdurasi lama yang melumpuhkan sistem sementara [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu nilai P90/P95 atau maksimum di setiap laporan simulasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rata-rata tunggu truk 15 mnt terdengar aman, namun P95 mencapai 75 mnt (5% truk menunggu lebih dari sejam!) [S1]. Latihan: jika ada 100 truk/minggu dan P95 = 75 mnt, kira-kira berapa truk menunggu ≥ 75 mnt (jawaban: ~5 truk/minggu).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan Bab 8.E.</p>
  <h4>Keterkaitan</h4>
  <p>Kualitas laporan akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan puncak antrean karena tampak mengkhawatirkan.</p>
  </details>
  <details>
  <summary><h3>C. Jebakan 'Salah Menetapkan Titik Bottleneck atau Batas Sistem'</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan terlalu sempit sehingga penyebab luar tidak masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah pasokan bahan baku atau pengiriman keluar justru menahan sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Jika bahan baku sering telat datang, mempercepat mesin di dalam tidak mengubah output akhir [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>System boundary check: memastikan hambatan utama berada di dalam ruang lingkup model [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tinjau 1 tahap sebelum pintu masuk dan 1 tahap sesudah pintu keluar. 2) Pastikan tidak ada kekurangan eksternal tersembunyi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simulasi internal menyebut pabrik mampu 150 unit/jam, namun pemasok bahan hanya sanggup kirim 100 unit/jam [S2]. Latihan: apa akibat langsung jika simulasi melupakan batas kapasitas truk pengirim keluar (jawaban: barang menumpuk di gudang jadi dan memicu blocking ke lini produksi).</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan ke Buku 70.</p>
  <h4>Keterkaitan</h4>
  <p>Validasi menyeluruh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci batas model hanya pada satu ruangan mesin favorit.</p>
  </details>
  <details>
  <summary><h3>D. Jebakan 'Tidak Melibatkan Pengguna Akhir dan Terlambat Berbagi'</h3></summary>
  <p><strong>Catatan:</strong> Membangun model di ruang tertutup hingga hasil ditolak saat presentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengadakan cek kemajuan singkat tiap minggu bersama pemilik proses.</p>
  <h4>Poin bahasan</h4>
  <p>Keterlibatan sejak awal memastikan asumsi tepat dan membangun rasa memiliki terhadap rekomendasi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stakeholder alignment: kesepahaman asumsi dan tujuan sejak awal studi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Presentasikan flowchart di minggu ke-1. 2) Validasi animasi baseline bersama mandor di minggu ke-2 [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menunjukkan model awal pada minggu ke-2 menemukan bahwa jam istirahat pabrik ternyata bergilir (bukan berhenti serentak) [S1]. Latihan: sebutkan manfaat terbesar mengundang mandor di tahap validasi awal (jawaban: mengoreksi salah asumsi jauh sebelum ratusan eksperimen dijalankan).</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen proyek simulasi [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru memperlihatkan model pada hari rapat keputusan investasi.</p>
  </details>
  <details>
  <summary><h3>E. Jebakan 'Menerima Animasi Bagus sebagai Bukti Kebenaran'</h3></summary>
  <p><strong>Catatan:</strong> Tertipu tampilan 3D mengilap padahal rumus di dalamnya keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa logika, satuan, Hukum Little, dan replikasi statistik sebelum terkesima visual.</p>
  <h4>Poin bahasan</h4>
  <p>Model teks sederhana yang tervalidasi jauh lebih bernilai daripada animasi 3D penuh bug [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Credibility over cosmetics: kebenaran angka selalu lebih utama daripada keindahan visual [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Matikan animasi dan cek tabel angka dulu. 2) Lakukan uji ekstrem (nol/maks). 3) Baru poles animasi untuk presentasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik 3D truk bergerak lancar ternyata di belakang layar menggunakan satuan detik bukan menit sehingga kapasitas tampak 60× lebih besar! [S1]. Latihan: cek cepat mana yang dalam 10 detik langsung menangkap salah satuan 60× tersebut (jawaban: memeriksa throughput jam vs hitungan kasar manual/Hukum Little).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Kewaspadaan utama analis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tampilan 3D mahal otomatis menjamin akurasi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Templat Dokumen Studi Simulasi</h2></summary>
<p><strong>Catatan:</strong> Menyediakan kerangka praktis 1 halaman untuk merencanakan, mendokumentasikan, dan melaporkan studi.</p>
  <details>
  <summary><h3>A. Piagam Studi Simulasi (Project Charter) Satu Halaman</h3></summary>
  <p><strong>Catatan:</strong> Menyetujui tujuan, ruang lingkup, KPI, dan jadwal sebelum mulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis 6 butir kontrak kerja mini antara analis dan manajemen.</p>
  <h4>Poin bahasan</h4>
  <p>Pertanyaan keputusan, batas sistem, daftar KPI, skenario awal, sumber data, dan tanggal serah hasil [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simulation charter: dokumen kesepakatan lingkup studi agar tidak melebar (scope creep) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanda tangani persetujuan charter sebelum menghabiskan waktu mengumpulkan data [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: charter membatasi studi hanya pada 'lini cat &amp; rakit pabrik mainan' (bukan seluruh gudang luar) agar selesai dalam 2 minggu [S1]. Latihan: sebutkan satu kerugian bila studi dimulai tanpa charter tertulis (jawaban: permintaan tambahan terus masuk tanpa batas waktu selesai).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat kerja Bab 1.E.</p>
  <h4>Keterkaitan</h4>
  <p>Manajemen proyek praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima proyek bertajuk 'tolong simulasikan seluruh pabrik' tanpa pertanyaan spesifik.</p>
  </details>
  <details>
  <summary><h3>B. Lembar Pencatatan Data Input dan Asumsi</h3></summary>
  <p><strong>Catatan:</strong> Merekam asal setiap angka waktu, distribusi, dan keterbatasannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat tabel terstruktur untuk diaudit tim lain.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: Parameter, Nilai/Distribusi, Satuan, Sumber Data (stopwatch/log/estimasi), Tingkat Keyakinan, Catatan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Input assumption sheet: bukti keterlacakan semua parameter model [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri label warna kuning untuk parameter hasil estimasi agar wajib diuji sensitivitas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: `Waktu Cat | Triangular(4,5,7) | menit | 40 sampel stopwatch | Tinggi` [S1]. Latihan: mengapa kolom 'Sumber Data' penting dicatat (jawaban: membedakan fakta terukur dari tebakan saat hasil dipertanyakan manajemen).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat kerja Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka distribusi tanpa pernah mencatat satuan menit vs detik.</p>
  </details>
  <details>
  <summary><h3>C. Checklist Verifikasi dan Validasi (V&amp;V)</h3></summary>
  <p><strong>Catatan:</strong> Delapan titik cek wajib sebelum menekan tombol 'jalankan eksperimen'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin tidak ada bug satuan, deadlock, atau bias awal yang lolos.</p>
  <h4>Poin bahasan</h4>
  <p>Satuan seragam, neraca masuk=keluar+WIP, Hukum Little cocok, uji ekstrem nol lolos, animasi wajar, baseline cocok data nyata, warm-up dipilih, replikasi cukup [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V&amp;V gate: persetujuan kualitas internal sebelum menarik kesimpulan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang seluruh 8 butir dan arsipkan bersama file model [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cek 'neraca masuk=keluar+WIP' langsung menangkap entitas tertahan di cabang rework yang lupa dihubungkan [S1]. Latihan: sebutkan satu butir V&amp;V khusus untuk pabrik beroperasi 24 jam kontinu (jawaban: memastikan periode warm-up sudah ditentukan dan dibuang dari statistik).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat kerja Bab 7–8.</p>
  <h4>Keterkaitan</h4>
  <p>Gerbang mutu model.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati V&amp;V karena terburu-buru mengejar jadwal rapat.</p>
  </details>
  <details>
  <summary><h3>D. Templat Ringkasan Eksekutif (Satu Slide / Satu Halaman)</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan hasil studi dalam bahasa yang langsung dipahami pimpinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun struktur Masalah → Opsi → Angka KPI → Biaya/Payback → Rekomendasi.</p>
  <h4>Poin bahasan</h4>
  <p>Hindari istilah teknis rumit seperti seed/distribusi di slide utama; pindahkan detail teknis ke lampiran [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Executive brief: laporan ringkas berfokus pada keputusan dan dampak rupiah [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan 1 tabel pembanding 3–4 baris + 1 kalimat rekomendasi tegas di bagian atas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tambah 1 bilik cat dan jig rakit (Rp 150 jt) untuk mencapai target 120 mainan/shift dengan balik modal ~11 bulan' [S1]. Latihan: di mana sebaiknya grafik distribusi input dan log V&amp;V diletakkan (jawaban: di lampiran teknis, bukan halaman utama eksekutif).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat komunikasi manajemen.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan 10 halaman tangkapan layar kode alih-alih rekomendasi bisnis.</p>
  </details>
  <details>
  <summary><h3>E. Arsip Pasca-Implementasi (Perbandingan Prediksi vs Aktual)</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus belajar dengan membandingkan kenyataan pasca-investasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi akurasi simulasi 3 bulan setelah pabrik baru/mesin baru berjalan.</p>
  <h4>Poin bahasan</h4>
  <p>Jika realitas berbeda dari prediksi, catat sebabnya agar model proyek berikutnya makin tajam [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Post-implementation review: audit akurasi prediksi simulasi terhadap hasil nyata [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat TH, WIP, dan utilisasi aktual setelah 90 hari stabil. 2) Bandingkan terhadap rentang CI prediksi awal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simulasi memprediksi 115–125 unit/shift; realisasi 90 hari mencapai 118 unit/shift → model terbukti akurat dan meningkatkan kepercayaan proyek berikutnya [S1]. Latihan: sebutkan satu penyebab umum realisasi aktual di bawah prediksi (jawaban: waktu rusak/setup nyata lebih tinggi dari asumsi awal).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Penguatan berkelanjutan tim.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak pernah mengecek ulang apakah pabrik yang dibangun sesuai hasil simulasi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Glosarium Ringkas dan Rumus Kerja Buku 71</h2></summary>
<p><strong>Catatan:</strong> Menghimpun istilah baku DES dan rumus cepat pemeriksaan kewajaran.</p>
  <details>
  <summary><h3>A. Ringkasan Rumus Hitung Cepat</h3></summary>
  <p><strong>Catatan:</strong> Satu panduan untuk $\lambda$, $\mu$, $\rho$, Hukum Little, availability, dan payback.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan satuan konsisten dalam setiap pemeriksaan model.</p>
  <h4>Poin bahasan</h4>
  <p>Interarrival $1/\lambda$, kapasitas $c\mu$, utilisasi $\rho = \lambda/(c\mu)$, Hukum Little $WIP = TH\times CT$, availability $MTBF/(MTBF+MTTR)$, rework $\lambda/(1-p)$, dan deviasi validasi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sanity formula sheet: rumus pendek untuk memverifikasi software simulasi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek satuan waktu. 2) Hitung estimasi kasar manual. 3) Bandingkan terhadap output software [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cek cepat $MTBF=45$ mnt, $MTTR=5$ mnt → $A = 45/50 = 90\%$ [S2]. Latihan: hitung beban efektif jika target 18 unit/jam dengan rework 10% (jawaban: $18/0{,}9 = 20$ unit/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus eksak antrean lanjutan ada di Bidang 01.</p>
  <h4>Keterkaitan</h4>
  <p>Referensi cepat seluruh buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memercayai angka komputer tanpa cek cepat manual.</p>
  </details>
  <details>
  <summary><h3>B. Padanan Istilah DES dan Sistem Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan istilah Inggris baku pada hampir semua aplikasi simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kata kunci menu software tanpa bingung.</p>
  <h4>Poin bahasan</h4>
  <p>Entity, Attribute, Resource, Queue, Future Event List (FEL), Replication, Warm-up, Steady-state, Terminating, Blocked, Starved, Throughput (TH), Cycle Time (CT), WIP [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standard DES glossary: mempermudah berpindah antar-perangkat lunak simulasi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan istilah baku saat membaca dokumentasi maupun menulis laporan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membedakan terminating system (toko/shift buka–tutup harian mulai kosong) dari steady-state (pabrik 24 jam kontinu) [S1]. Latihan: apa istilah Inggris untuk mesin menganggur karena belum ada kiriman bahan dari stasiun sebelumnya (jawaban: Starved).</p>
  <h4>Batas Cakupan</h4>
  <p>Glosarium ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Referensi Bab 2–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menyebut Blocked sebagai Starved.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Cepat: Buku 71 vs Bidang 01 (Riset Operasi)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas antara pemodelan DES terapan dan matematika teori antrean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan memakai rumus analitik cepat vs simulasi komputer.</p>
  <h4>Poin bahasan</h4>
  <p>Bidang 01 membahas model analitik eksak (Markov, $M/M/1$, optimasi linier); Buku 71 membahas eksperimen dinamis sistem pabrik kompleks dengan interaksi acak dan jadwal nyata [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Analytical vs Simulation: solusi rumus tertutup vs eksperimen numerik berbasis kejadian [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan rumus sederhana untuk cek cepat 1 stasiun. 2) Gunakan DES untuk lini seri, rework, dan jadwal shift rumit [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 mesin tunggal sederhana cukup memakai rumus Bidang 01; pabrik mainan 4 stasiun + rework + shift + forklift jauh lebih mudah memakai Buku 71 [S1]. Latihan: di bidang mana derivasi rumus eksak $M/M/c$ dipelajari penuh (jawaban: Bidang 01 Matematika).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas seri terjaga rapi.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan ke Bidang 01.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus $M/M/1$ sederhana untuk seluruh pabrik multi-lini.</p>
  </details>
  <details>
  <summary><h3>D. Kaitan ke Buku 06 (Layout) dan Buku 70 (Material Proyek)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan simulasi di tengah rangkaian perencanaan fasilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan data Buku 70 dan menguji rancangan Buku 06.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 06 menyusun tata letak fisik; Buku 70 menyuplai data variabilitas material/waktu potong; Buku 71 menguji kelayakan dinamis keduanya sebelum dibangun [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrated facility study: layout + material + simulasi berjalan berurutan [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji 2–3 alternatif layout dari Buku 06 di simulasi Buku 71 sebelum mengunci posisi mesin [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan jarak tempuh forklift pada Layout A vs Layout B (Buku 06) lewat angka antrean dan utilisasi di Buku 71 [S1]. Latihan: di buku mana detail gambar penempatan rak gudang dirancang (jawaban: Buku 06 / 68).</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi lintas cabang.</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung seri.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli dan mengecor pondasi mesin sebelum menguji aliran barangnya.</p>
  </details>
  <details>
  <summary><h3>E. Tujuh Pertanyaan Audit Cepat Sebelum Mempresentasikan Hasil</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan akhir agar rekomendasi simulasi kokoh saat diuji manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kelengkapan bukti teknis dan bisnis.</p>
  <h4>Poin bahasan</h4>
  <p>1) Pertanyaan keputusan jelas? 2) Sumber data tercatat? 3) V&amp;V lolos? 4) Warm-up &amp; replikasi cukup? 5) Rentang/puncak dilaporkan? 6) Ada biaya/payback? 7) Asumsi keterbatasan terbuka? [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pre-presentation gate: daftar periksa 1 menit sebelum rapat direksi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika satu poin belum siap, lengkapi dulu sebelum menyarankan investasi besar [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menjawab pertanyaan 'bagaimana kalau pesanan turun 20%?' menjadi mudah berkat uji sensitivitas Bab 9.C [S1]. Latihan: poin mana yang memastikan angka rata-rata tidak bias oleh satu kali jalan acak (jawaban: poin 4, warm-up dan replikasi cukup).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan latihan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa grafik tunggal tanpa daftar asumsi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Latihan Integratif Pemodelan dan Analisis Simulasi</h2></summary>
<p><strong>Catatan:</strong> Memberikan lima soal pendek untuk mengasah ketajaman membaca parameter, validasi, dan hasil eksperimen.</p>
  <details>
  <summary><h3>A. Latihan 1: Konversi Laju, Kapasitas, dan Utilisasi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemeriksaan cepat stabilitas satu stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\lambda$, $\mu$, $\rho$, dan memutuskan kebutuhan mesin tambahan.</p>
  <h4>Poin bahasan</h4>
  <p>Barang tiba tiap 3 menit; 1 mesin memproses 1 unit tiap 5 menit [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda = 60/3$, $\mu = 60/5$, $\rho = \lambda / (c\mu)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah $c=1$ cukup atau butuh $c=2$ agar $\rho &lt; 1$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\lambda = 20$ unit/jam, $\mu = 12$ unit/jam → pada $c=1$, $\rho = 167\%$ (antrean meledak!). Latihan: hitung $\rho$ pada $c=2$ dan $c=3$ mesin (jawaban: $c=2 \to 83{,}3\%$; $c=3 \to 55{,}6\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar penentuan jumlah mesin awal.</p>
  <h4>Keterkaitan</h4>
  <p>Uji Bab 3.A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 1 mesin cukup tanpa membandingkan laju datang dan proses.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Verifikasi dengan Hukum Little dan Neraca Entitas</h3></summary>
  <p><strong>Catatan:</strong> Menangkap bug tersembunyi dari data keluaran simulasi fiktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi $WIP = TH \times CT$ dan jumlah masuk–keluar.</p>
  <h4>Poin bahasan</h4>
  <p>Laporan: masuk 400, keluar 370, WIP akhir 22; TH = 15 unit/jam, CT = 2,0 jam, WIP rata-rata = 30 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Neraca: Masuk = Keluar + WIP akhir [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kedua persamaan secara terpisah lalu laporkan temuan bug [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hukum Little cocok ($15 \times 2{,}0 = 30$ unit). Latihan: apakah neraca entitas cocok, dan berapa unit yang 'hilang' (jawaban: tidak cocok — $400 - 370 = 30$, seharusnya WIP akhir 30 bukan 22; ada 8 unit hilang di cabang/bug!).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasah ketelitian verifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Uji Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek Hukum Little tanpa mengecek neraca masuk–keluar.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Menghitung Beban Rework dan Availability</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua pengurang kapasitas efektif sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kapasitas bersih sebuah mesin cetak.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas teoretis 20 unit/jam, $MTBF = 85$ mnt, $MTTR = 15$ mnt, rework 5% [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$A = MTBF/(MTBF+MTTR)$; kapasitas bersih $= C \cdot A \cdot (1 - p)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $A$ dulu lalu kalikan dengan kapasitas dan $(1-p)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A = 85/100 = 0{,}85$; sebelum rework = $20 \times 0{,}85 = 17$ unit/jam. Latihan: hitung kapasitas bersih akhir setelah rework 5% (jawaban: $17 \times 0{,}95 = 16{,}15$ unit/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan orde pertama sebelum simulasi stokastik.</p>
  <h4>Keterkaitan</h4>
  <p>Uji Bab 4.C dan 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kapasitas katalog 20 unit/jam dalam rencana penjualan.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Membandingkan Dua Skenario dari Confidence Interval</h3></summary>
  <p><strong>Catatan:</strong> Menghindari keputusan terburu-buru pada hasil yang bertumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan pemenang tegas atau perlunya replikasi tambahan.</p>
  <h4>Poin bahasan</h4>
  <p>Skenario X: $TH = 48 \pm 4$ (44–52); Skenario Y: $TH = 56 \pm 3$ (53–59); Skenario Z: $TH = 51 \pm 3$ (48–54) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Non-overlapping CI menunjukkan keunggulan meyakinkan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pasangan X–Y dan X–Z [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Y (53–59) unggul tegas di atas X (44–52) karena rentang tidak bertumpuk. Latihan: bagaimana status perbandingan X (44–52) vs Z (48–54) (jawaban: bertumpuk di 48–52 sehingga belum meyakinkan; tambah replikasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji intuisi statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Uji Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memilih Z di atas X hanya dari rata-rata 51 vs 48.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Menghitung Payback Period Rekomendasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil simulasi dalam angka bisnis yang siap diputuskan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara dua skenario investasi berdasarkan balik modal.</p>
  <h4>Poin bahasan</h4>
  <p>Opsi A: investasi Rp 200 jt, +100 jt/thn laba; Opsi B: investasi Rp 450 jt, +180 jt/thn laba [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Payback = investasi / tambahan laba tahunan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung payback kedua opsi lalu diskusikan trade-off volume [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Payback A = $200/100 = 2{,}0$ tahun. Latihan: hitung Payback B dan tentukan opsi lebih cepat balik modal (jawaban: $450/180 = 2{,}5$ tahun → Opsi A lebih cepat balik modal, walau B memberi laba absolut lebih besar setelah lunas).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Uji Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat payback saja tanpa mengecek batas kapasitas tahunan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Digital Twin dan Masa Depan Simulasi Produksi</h2></summary>
<p><strong>Catatan:</strong> Menutup buku dengan wawasan ringkas tentang perkembangan simulasi terhubung data langsung.</p>
  <details>
  <summary><h3>A. Dari Simulasi Offline Menuju Digital Twin</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan model studi sekali pakai dengan model hidup terhubung sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan pabrik cukup memakai simulasi biasa vs digital twin.</p>
  <h4>Poin bahasan</h4>
  <p>Simulasi offline memakai data historis sekali kumpul; digital twin terhubung terus-menerus ke sensor mesin/ERP untuk memantau dan memprediksi real-time [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Digital twin: replika virtual hidup yang selalu diperbarui data aktual lantai produksi [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kuasai simulasi offline (Buku 71) dulu. 2) Rapikan kualitas sensor dan data sebelum melangkah ke digital twin [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik skala kecil cukup memakai simulasi 2 minggu per proyek baru tanpa biaya besar integrasi sensor real-time [S1]. Latihan: sebutkan syarat utama agar digital twin tidak menjadi 'sampah cepat' (jawaban: data sensor lapangan yang akurat dan terkalibrasi secara kontinu).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur IIoT/cloud rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Wawasan modern Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar label digital twin padahal belum mampu mencatat waktu siklus dasar.</p>
  </details>
  <details>
  <summary><h3>B. Peran Simulasi dalam Perencanaan Pabrik Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dampak layout dan jadwal terhadap konsumsi energi menganggur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penghematan listrik dengan mengurangi waktu mesin menyala menunggu.</p>
  <h4>Poin bahasan</h4>
  <p>Mesin yang berstatus Idle/Starved tetap menyedot daya dasar (base load); menurunkan waktu tunggu memangkas kWh per produk [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energy per unit = total kWh / total output baik [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambahkan laju daya (kW) per status mesin (Busy vs Idle). 2) Bandingkan energi per unit antar-skenario [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menurunkan starving mesin pemanas 10 kW dari 20% menjadi 5% menghemat $1{,}5$ kWh per jam kerja [S3]. Latihan: hitung penghematan listrik dalam 2.000 jam kerja setahun (jawaban: 3.000 kWh/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan ringan ke efisiensi energi.</p>
  <h4>Keterkaitan</h4>
  <p>Nilai tambah modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira simulasi hanya untuk menaikkan kecepatan output.</p>
  </details>
  <details>
  <summary><h3>C. Menumbuhkan Budaya 'Uji Dulu di Model'</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana tim produksi dapat memanfaatkan simulasi ringan secara rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memulai dari 1 masalah bottleneck kecil untuk membuktikan nilai simulasi ke pimpinan.</p>
  <h4>Poin bahasan</h4>
  <p>Keberhasilan 1 studi cepat (2 minggu) jauh lebih efektif meyakinkan direksi dibanding presentasi teori panjang [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilot study: proyek percontohan kecil berisiko rendah untuk membangun dukungan internal [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih 1 area yang antreannya paling sering dikeluhkan. 2) Jalankan studi 2 minggu. 3) Ukur hasil nyata pasca-perbaikan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek percontohan 1 lini pengepakan menghemat Rp 100 jt/thn sehingga tim diberi mandat mengevaluasi seluruh pabrik [S1]. Latihan: sebutkan kriteria area terbaik untuk proyek simulasi percontohan (jawaban: masalah jelas, data mudah diukur, dan berdampak biaya nyata).</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi adopsi tim.</p>
  <h4>Keterkaitan</h4>
  <p>Pesan penutup praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjanjikan optimasi seluruh pabrik dalam 1 bulan.</p>
  </details>
  <details>
  <summary><h3>D. Jalur Belajar Lanjutan Setelah Buku 71</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca sesuai peran berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih pendalaman antara teori antrean, software DES spesifik, atau manajemen operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Ingin rumus matematis dalam → Bidang 01 (Riset Operasi); ingin merancang tata letak fisik → Buku 06/68; ingin menjalankan perbaikan lantai harian → Buku 09/10 [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skill pathway: pemetaan langkah lanjutan pasca-penguasaan konsep DES [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih 1 software simulasi (edukasi/open-source) lalu bangun ulang studi kasus pabrik mainan Bab 10–11 [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membangun ulang kasus 4 stasiun pabrik mainan memberi kepercayaan diri penuh sebelum menghadapi proyek nyata [S1]. Latihan: buku mana yang tepat jika Anda ingin belajar kaizen harian tanpa komputer (jawaban: Buku 10 Kaizen dan Gemba).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup jalur belajar.</p>
  <h4>Keterkaitan</h4>
  <p>Sinergi seri cabang 06.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada teori tanpa pernah membangun 1 model mini sendiri.</p>
  </details>
  <details>
  <summary><h3>E. Penutup: Membuat Keputusan Pabrik yang Lebih Berani dan Terukur</h3></summary>
  <p><strong>Catatan:</strong> Mengunci nilai utama simulasi sebagai alat uji risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan seluruh disiplin dari perumusan masalah hingga tinjauan pasca-implementasi.</p>
  <h4>Poin bahasan</h4>
  <p>Kesalahan desain di atas meja model hanya berbiaya jam kerja; kesalahan yang sama di lantai beton berbiaya ratusan juta hingga miliaran rupiah [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fail fast in virtual, succeed once in physical [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan charter Bab 15, V&amp;V Bab 7, dan Hukum Little Bab 3 sebagai pegangan di setiap studi [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 studi simulasi pabrik mainan mencegah salah beli mesin seharga Rp 120 jt dan mengungkap solusi gabungan ber-payback 11 bulan [S1]. Latihan: hitung perbandingan biaya studi Rp 15 jt terhadap investasi yang diselamatkan Rp 150 jt (jawaban: 10% dari nilai investasi / rasio penyelamatan 10:1).</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup seluruh Buku 71.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 71 secara tuntas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghindari simulasi karena menganggap 'nanti diperbaiki saja setelah mesin terpasang'.</p>
  </details>
</details>
