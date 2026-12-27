<h1>File ke Benda: Manufaktur Aditif untuk Pemula</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 06. Teknik Produksi dan Manufaktur | Rumpun Manufaktur Aditif dan Pencetakan 3D | Blueprint Buku 11.md</p>
<p><strong>Batas Cakupan:</strong> Manufaktur aditif (AM) dan pencetakan 3D: definisi dan standar terminologi (ISO/ASTM 52900:2021, edisi ke-2); tujuh kelas proses pengantar; alur kerja dari CAD ke hasil cetak (pemodelan, STL/3MF, slicer, printing, post-processing, finishing); keunggulan dan batas (akurasi, kekuatan, biaya per bagian, ukuran); bidang aplikasi (prototipe, mould, spare part, produk akhir). TIDAK membahas proses per teknologi secara mendalam (milik Buku 12–16), tidak membahas desain produk untuk pasar (milik rumpun Metodologi Perancangan Produk), dan tidak membahas metalurgi serbuk penuh (milik rumpun Metalurgi Serbuk dan Material Maju).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> ISO/ASTM 52900:2021 (2nd ed., Nov 2021; menggantikan ISO/ASTM 52900:2015). <em>Additive manufacturing &mdash; General principles &mdash; Fundamentals and vocabulary</em> (terminologi, <em>single/multi-step</em>, dan 7 kelas resmi proses AM).</li>
  <li><strong>[S2]</strong> Gibson, I., Rosen, D., Stucker, B., &amp; Khorasani, M. (2021). <em>Additive Manufacturing Technologies</em> (3rd ed.). Springer International Publishing, ISBN <code>978-3-030-56129-1</code> (alur CAD&ndash;STL&ndash;slicer, parameter proses, DfAM, ekonomi, dan aplikasi).</li>
  <li><strong>[S3]</strong> ISO/ASTM 52915. <em>Specification for additive manufacturing file format (AMF)</em> (rujukan format pertukaran geometri, warna, dan metadata modern dibanding STL).</li>
</ul>

<details>
<summary><h2>Bab 1: Definisi Manufaktur Aditif dan Standar ISO/ASTM 52900:2021</h2></summary>
<p><strong>Catatan:</strong> Memahami konsep pembentukan benda lapis demi lapis serta terminologi resmi internasional.</p>
  <details>
  <summary><h3>A. Paradigma Aditif vs Subtraktif vs Formatif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan cara menambah, memotong, dan mencetak bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi penggunaan bahan (<em>buy-to-fly ratio</em>) proses aditif vs subtraktif [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sesuai <strong>ISO/ASTM 52900:2021</strong>, manufaktur aditif (AM) menyatukan material dari data model 3D, umumnya lapis demi lapis, berlawanan dengan proses subtraktif (bubut/CNC) dan formatif (cor/tempa) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Buy-to-Fly} = m_{\text{bahan\_awal}} / m_{\text{benda\_jadi}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan massa bahan baku awal terhadap massa komponen akhir. 2. Semakin mendekati $1{,}0$, semakin hemat bahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Komponen titanium bermassa jadi $1{,}0$ kg: CNC memakai balok $10$ kg (<em>buy-to-fly</em> $= 10:1$), sedangkan AM memakai $1{,}5$ kg serbuk ($1{,}5:1$; hemat $85\%$ bahan!) [S2]. Latihan: hitung rasio <em>buy-to-fly</em> bila bahan awal $4{,}0$ kg menghasilkan benda $0{,}8$ kg (jawaban: $5:1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses per teknologi secara mendalam (milik Buku 12–16).</p>
  <h4>Keterkaitan</h4>
  <p>Pondasi konsep seluruh buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pencetakan 3D selalu lebih cepat dari mesin injeksi plastik untuk 100.000 unit.</p>
  </details>
  <details>
  <summary><h3>B. Sejarah Singkat Evolusi RP ke AM Industri</h3></summary>
  <p><strong>Catatan:</strong> Melacak pergeseran dari prototipe cepat ke produksi komponen akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rentang dekade evolusi standar AM sejak paten SLA 1980-an [S2, Bab 2].</p>
  <h4>Poin bahasan</h4>
  <p>Berawal dari <em>stereolithography</em> (SLA) tahun 1984 untuk <em>rapid prototyping</em>, teknologi AM berkembang pesat menjadi <em>rapid tooling</em> hingga pembuatan komponen akhir dirgantara dan medis [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang tahun $= t_{\text{sekarang}} - t_{\text{awal}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pahami pergeseran fokus: bentuk visual $\to$ uji fungsi $\to$ produk akhir bersertifikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <em>ISO/ASTM 52900:2015</em> (ed. 1) menuju <em>ISO/ASTM 52900:2021</em> (ed. 2), standar internasional diperbarui dalam $6$ tahun untuk mencakup istilah baru [S1]. Latihan: berapa tahun jarak dari 1984 hingga terbitnya edisi ke-2 tahun 2021? (jawaban: $37$ tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas biografi penemu.</p>
  <h4>Keterkaitan</h4>
  <p>Konteks kematangan standar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip edisi lama ISO/ASTM 52900:2015 yang sudah digantikan edisi 2021.</p>
  </details>
  <details>
  <summary><h3>C. Proses Satu-Langkah vs Multi-Langkah (ISO/ASTM 52900:2021)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan teknologi yang langsung jadi dari proses yang butuh pemanasan/sinter lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan alur kerja ke <em>single-step</em> atau <em>multi-step</em> [S1, Klausul 3.2].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Single-step process</strong> menghasilkan geometri dan sifat dasar material sekaligus (misal FDM, LPBF); <strong>multi-step process</strong> membentuk geometri dulu lalu mengonsolidasi sifat di tahap kedua (misal <em>Binder Jetting</em> logam + <em>sintering</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah tahap $= 1$ (<em>single</em>) vs $\ge 2$ (<em>multi-step</em>) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah benda hasil cetak sudah punya kekuatan akhir. 2. Hitung waktu <em>furnace/sintering</em> tambahan bila <em>multi-step</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Benda <em>Binder Jetting</em> logam butuh 6 jam cetak + 18 jam <em>debinding/sintering</em> $= 24$ jam total ($75\%$ waktu di pasca-cetak!) [S1]. Latihan: jika cetak 4 jam dan konsolidasi 12 jam, berapa persen porsi waktu pasca-cetak? (jawaban: $75\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Metalurgi <em>sintering</em> penuh berada di rumpun Metalurgi Serbuk.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar perbandingan <em>lead time</em> Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap benda logam hasil <em>Binder Jetting</em> sudah siap pakai langsung dari bak serbuk.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Istilah '3D Printing' vs 'Additive Manufacturing'</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan istilah teknis tepat dalam dokumen rekayasa dan tender.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah istilah kunci dasar di dalam standar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Dalam konteks populer keduanya sering disamakan, tetapi dokumen rekayasa memakai <strong>Additive Manufacturing (AM)</strong> untuk keseluruhan rantai proses industri [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesesuaian dokumen $= N_{\text{istilah\_baku}} / N_{\text{total}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan istilah resmi `ISO/ASTM 52900:2021` untuk <em>feedstock</em>, <em>build cycle</em>, <em>layer</em>, dan <em>process chain</em> [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10 dokumen pengadaan, 9 memakai terminologi baku AM ($90\%$) [S1]. Latihan: bila 16 dari 20 spesifikasi memakai istilah baku, hitung persennya (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bahasa pemasaran konsumen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga presisi istilah seluruh bab.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis nama merek dagang printer tertentu untuk mewakili seluruh teknologi AM.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan Inti: Kebebasan Geometri dan Kompleksitas Gratis</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan biaya tidak melonjak drastis saat bentuk makin rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan jumlah bagian perakitan (<em>part consolidation</em>) [S2, Bab 1].</p>
  <h4>Poin bahasan</h4>
  <p>Saluran pendingin melengkung di dalam cetakan atau struktur kisi (<em>lattice</em>) ringan mudah dicetak tanpa perkakas potong khusus; banyak bagian dapat digabung menjadi 1 bagian utuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi bagian $= (N_{\text{lama}} - N_{\text{baru}}) / N_{\text{lama}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kelompok baut &amp; braket yang tidak perlu dibongkar. 2. Gabungkan menjadi 1 model CAD utuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggabungkan 20 komponen nosel menjadi 1 bagian AM memangkas jumlah komponen sebesar $19/20 = 95\%$ [S2]. Latihan: bila 12 komponen diringkas menjadi 3, hitung persen reduksinya (jawaban: $75\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi topologi matematis lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan nilai aplikasi Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak balok kotak sederhana memakai AM padahal jauh lebih murah dipotong gergaji.</p>
  </details>
  <details>
  <summary><h3>F. Navigasi Buku 11 terhadap Buku 12–16</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan posisi Buku 11 sebagai pengantar umum sebelum masuk ke masing-masing teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih buku lanjutan sesuai teknologi AM yang diminati.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 11 mengulas <strong>gambaran umum 7 kelas proses dan alur file ke benda</strong>; rincian mendalam tiap teknologi (FDM, SLA/DLP, SLS/MJF, LPBF/DED, dll.) berada di <strong>Buku 12–16</strong>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekosistem: 1 buku pengantar + 5 buku teknologi mendalam ($1/6 \approx 16{,}7\%$ pengantar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kuasai alur CAD–STL–slicer–cetak di Buku 11. 2. Pindah ke Buku 12–16 sesuai mesin Anda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pelatihan pemula berdurasi 12 jam, 4 jam dialokasikan ke dasar Buku 11 ($33{,}3\%$) sebelum praktik mesin [S1]. Latihan: berapa jam tersisa untuk 4 teknologi lain bila dibagi rata dari 8 jam? (jawaban: $2$ jam/teknologi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain produk untuk pasar (rumpun Perancangan Produk).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan bersih.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari tabel parameter laser daya tinggi di buku pengantar pemula.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Mengenal Tujuh Kelas Proses AM (ISO/ASTM 52900:2021)</h2></summary>
<p><strong>Catatan:</strong> Ringkasan pengantar tujuh keluarga resmi proses manufaktur aditif.</p>
  <details>
  <summary><h3>A. Material Extrusion (MEX / FDM / FFF)</h3></summary>
  <p><strong>Catatan:</strong> Mendorong filamen polimer cair melalui nosel pemanas mengikuti lintasan lapis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu ekstrusi dasar dari panjang jalur dan kecepatan [S1, S2, Bab 6].</p>
  <h4>Poin bahasan</h4>
  <p>Teknologi paling populer dan terjangkau untuk pemula: gulungan filamen (PLA, PETG, ABS) dilelehkan lalu disusun membentuk lapisan 2D bertumpuk [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{lapis}} = L_{\text{jalur}} / v_{\text{cetak}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pahami batas resolusi akibat diameter nosel (umumnya $0{,}4\text{ mm}$). 2. Perhatikan adhesi lapisan arah sumbu Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jalur sepanjang $1.200\text{ mm}$ pada kecepatan $60\text{ mm/s}$ selesai dalam $1.200/60 = 20$ detik/lapis; untuk 150 lapis $= 50$ menit [S2]. Latihan: hitung menit cetak untuk 100 lapis bila jalur $900\text{ mm}$ dan $v = 50\text{ mm/s}$ (jawaban: $30$ menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman parameter FDM ada di buku teknologi terkait (Buku 12–16).</p>
  <h4>Keterkaitan</h4>
  <p>Kelas #1 dari 7 proses.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen plastik FDM sekuat komponen injeksi di arah vertikal Z.</p>
  </details>
  <details>
  <summary><h3>B. Vat Photopolymerization (VPP / SLA / DLP)</h3></summary>
  <p><strong>Catatan:</strong> Mengeraskan resin cair fotopolimer menggunakan sinar UV secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah lapisan dan waktu <em>exposure</em> dasar [S1, S2, Bab 4].</p>
  <h4>Poin bahasan</h4>
  <p>Menghasilkan permukaan sangat halus dan detail tajam untuk prototipe presisi, perhiasan, serta kedokteran gigi — namun memerlukan pencucian pelarut dan <em>UV post-curing</em> [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{lapis}} = \lceil H / h_{\text{lapis}} \rceil$; $T_{\text{exp}} = N_{\text{lapis}} \times t_{\text{per\_lapis}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan sarung tangan nitril saat menangani resin cair. 2. Selalu lakukan <em>post-curing</em> agar sifat mekanis optimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Benda tinggi $50\text{ mm}$ dicetak pada tebal lapis $0{,}05\text{ mm}$ memiliki $1.000$ lapis; pada $3$ detik/lapis (DLP) $= 50$ menit [S2]. Latihan: hitung jumlah lapis untuk tinggi $30\text{ mm}$ pada tebal lapis $0{,}025\text{ mm}$ (jawaban: $1.200$ lapis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kimiawi oligomer resin.</p>
  <h4>Keterkaitan</h4>
  <p>Kelas #2 dari 7 proses.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencuci resin belum mengeras langsung ke wastafel air tanpa pengolahan.</p>
  </details>
  <details>
  <summary><h3>C. Powder Bed Fusion (PBF / SLS / LPBF)</h3></summary>
  <p><strong>Catatan:</strong> Melelehkan serbuk polimer atau logam secara selektif memakai energi termal laser/elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perkiraan energi volumetrik <em>beam</em> sederhana [S1, S2, Bab 5].</p>
  <h4>Poin bahasan</h4>
  <p>Serbuk di sekeliling benda sekaligus berfungsi menyangga geometri rumit (terutama pada SLS polimer). Sangat unggul untuk komponen struktural kompleks dirgantara dan otomotif [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_v = P / (v \cdot h \cdot t)$ ($\text{J/mm}^3$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelola serbuk dengan APD dan penyaringan debu ketat. 2. Siapkan pengurasan serbuk sisa (<em>depowdering</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan daya $P = 200\text{ W}$, laju $v = 1.000\text{ mm/s}$, jarak <em>hatch</em> $h = 0{,}1\text{ mm}$, lapis $t = 0{,}05\text{ mm}$: $E_v = 200/(1.000\times 0{,}1\times 0{,}05) = 40\text{ J/mm}^3$ [S2]. Latihan: hitung $E_v$ bila $P=150\text{ W}$ pada $v,h,t$ sama (jawaban: $30\text{ J/mm}^3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Metalurgi serbuk penuh dibahas di rumpun Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4>
  <p>Kelas #3 dari 7 proses.</p>
  <h4>Kesalahan umum</h4>
  <p>Menangani serbuk titanium atau aluminium reaktif tanpa pengendalian bahaya kebakaran.</p>
  </details>
  <details>
  <summary><h3>D. Material Jetting (MJT) dan Binder Jetting (BJT)</h3></summary>
  <p><strong>Catatan:</strong> Menyemprotkan tetesan material/resin atau perekat cair dari kepala cetak <em>inkjet</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan produktivitas cetak banyak benda sekaligus [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Material Jetting</strong> menyemprotkan tetesan fotopolimer multi-warna/multi-kekerasan; <strong>Binder Jetting</strong> menyemprotkan perekat ke hamparan serbuk (pasir cetakan, keramik, atau logam sebelum <em>sintering</em>) [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu rata-rata/unit $= T_{\text{layer\_total}} / N_{\text{unit\_dalam\_bed}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Maksimalkan kepadatan pengisian <em>build bed</em> karena kecepatan sapuan kepala cetak hampir tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu <em>build</em> berdurasi 10 jam memuat 1 unit ($10$ jam/unit) dibanding memuat 20 unit sekaligus ($0{,}5$ jam/unit; $20\times$ lebih efisien!) [S2]. Latihan: hitung jam/unit bila <em>build</em> 12 jam memuat 24 unit (jawaban: $0{,}5$ jam/unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan kimia perekat.</p>
  <h4>Keterkaitan</h4>
  <p>Kelas #4 &amp; #5 dari 7 proses.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak hanya 1 buah benda kecil di tengah ruang cetak besar <em>Binder Jetting</em>.</p>
  </details>
  <details>
  <summary><h3>E. Sheet Lamination (SHL) dan Directed Energy Deposition (DED)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal dua kelas proses untuk laminasi lembaran dan perbaikan/penambahan logam skala besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perkiraan laju deposisi massa logam DED [S1, S2, Bab 10].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Sheet Lamination</strong> menumpuk &amp; merekatkan lembaran tipis lalu memotong konturnya; <strong>DED</strong> menyemprotkan serbuk/kawat logam langsung ke kolam leleh laser/busur — sangat cocok untuk memperbaiki komponen besar aus [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{m} = \rho \times A \times v$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih DED saat ingin memperbaiki poros/impeler mahal daripada mencetak ulang seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Deposito baja ($\rho = 7{,}8\text{ g/cm}^3$) dengan luas leleh $0{,}04\text{ cm}^2$ pada laju $1\text{ cm/s}$ memberi $\dot{m} = 0{,}312\text{ g/s} \approx 1{,}12\text{ kg/jam}$ [S2]. Latihan: hitung laju dalam g/s bila luas $0{,}05\text{ cm}^2$ dan $v = 1\text{ cm/s}$ (jawaban: $0{,}39\text{ g/s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Teknologi las penuh dibahas di rumpun Pengelasan.</p>
  <h4>Keterkaitan</h4>
  <p>Kelas #6 &amp; #7 dari 7 proses.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai DED untuk mencetak miniatur halus berdetail $0{,}2\text{ mm}$.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Pemilihan 7 Kelas untuk Pemula</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya awal, kehalusan, dan bahan dalam satu peta cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kecocokan 7 kelas menggunakan skor 3 kriteria [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pemula umumnya memulai dari <strong>MEX/FDM</strong> (biaya rendah, mudah, tanpa cairan beracun) atau <strong>VPP/SLA</strong> (detail halus), lalu memahami 5 kelas industri lain sesuai kebutuhan proyek.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor $= (\text{Biaya} + \text{Kemudahan} + \text{Kesesuaian}) / 15 \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan dulu bahan &amp; kehalusan. 2. Baru saring ke 1–2 kelas teknologi paling relevan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk prototipe <em>braket</em> kantor sederhana, MEX mencetak skor $14/15 = 93{,}3\%$ dibanding LPBF logam $6/15 = 40\%$ [S2]. Latihan: hitung persen skor bila 12 dari 15 (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman tiap kelas di Buku 12–16.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup peta 7 kelas ISO/ASTM.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih teknologi hanya karena sedang tren tanpa menilai kebutuhan fisik benda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Alur Kerja Lengkap dari File CAD hingga Benda Jadi</h2></summary>
<p><strong>Catatan:</strong> Memetakan keenam langkah rantai proses digital–fisik yang selalu berulang.</p>
  <details>
  <summary><h3>A. Enam Langkah Rantai Proses AM (Process Chain)</h3></summary>
  <p><strong>Catatan:</strong> Melihat gambaran besar dari ide hingga produk di tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung proporsi waktu kerja digital vs fisik dalam 1 siklus AM [S1, S2, Bab 3].</p>
  <h4>Poin bahasan</h4>
  <p>Enam tahap: (1) pemodelan <strong>CAD 3D</strong>, (2) konversi <strong>STL/3MF</strong>, (3) <strong>Slicing</strong>, (4) <strong>Pencetakan</strong>, (5) <strong>Post-processing</strong>, dan (6) <strong>Finishing &amp; Inspeksi</strong> [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{total}} = T_{\text{CAD}} + T_{\text{slice}} + T_{\text{print}} + T_{\text{post}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat waktu di setiap tahap sejak proyek pertama agar estimasi <em>lead time</em> akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>CAD 2 jam + <em>slice</em> 0,5 jam + cetak 6 jam + <em>post</em> 1,5 jam $= 10$ jam ($25\%$ digital, $75\%$ fisik) [S2]. Latihan: bila cetak 8 jam dan tahap lain total 2 jam, berapa persen porsi waktu cetaknya? (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas tutorial tombol peranti lunak CAD tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Kerangka seluruh Bab 4–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pekerjaan selesai begitu persen di layar printer mencapai $100\%$.</p>
  </details>
  <details>
  <summary><h3>B. Tahap Digital: Menjaga Konsistensi Satuan (mm vs inch)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan skala $25{,}4\times$ saat mengekspor file ke slicer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi ukuran objek akibat kesalahan ekspor `inch/mm` [S2].</p>
  <h4>Poin bahasan</h4>
  <p>File STL tidak menyimpan informasi satuan unit secara bawaan — hanya angka koordinat mentah. Model $2\text{ inch}$ yang dibuka dalam mode `mm` langsung mengecil jadi $2\text{ mm}$ [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$L_{\text{mm}} = 25{,}4 \times L_{\text{inch}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Standarkan seluruh tim pada satuan `mm`. 2. Selalu cek <em>bounding box</em> (dimensi X×Y×Z) di <em>slicer</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Benda $4\text{ inch}$ seharusnya $101{,}6\text{ mm}$; bila terbuka sebagai $4\text{ mm}$, ukurannya menyusut $96{,}1\%$ [S2]. Latihan: berapa `mm` ukuran benda $2{,}5\text{ inch}$? (jawaban: $63{,}5\text{ mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Format 3MF/AMF lebih modern menyimpan satuan secara bawaan.</p>
  <h4>Keterkaitan</h4>
  <p>Pencegahan gagal cetak Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menekan tombol <em>Print</em> tanpa membaca kotak dimensi luar di <em>slicer</em>.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Waktu Persiapan dan Tingkat Keberhasilan Cetak</h3></summary>
  <p><strong>Catatan:</strong> Menilai efisiensi operasional ruang cetak pemula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>First-Time Print Success Rate</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Bagi pemula, kegagalan cetak pertama (lepas dari meja, <em>warping</em>) menghabiskan waktu dan filamen lebih banyak daripada ukuran bendanya sendiri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat sukses $= N_{\text{lulus}} / N_{\text{total\_cetak}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan log singkat tiap kegagalan dan penyebabnya untuk memperbaiki setelan <em>slicer</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 cetakan pertama, 16 berhasil utuh ($80\%$ sukses) dan 4 gagal di lapisan awal [S2]. Latihan: bila 18 dari 20 berhasil, berapa persen peningkatannya dibanding 16/20? (jawaban: $90\%$; naik $+10$ poin persen).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan armada printer besar di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Metrik evaluasi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan merk filamen setiap kali cetak gagal tanpa mengecek kerataan meja.</p>
  </details>
  <details>
  <summary><h3>D. Peran Dokumentasi Resep Cetak (Print Profile)</h3></summary>
  <p><strong>Catatan:</strong> Mencatat kombinasi suhu, kecepatan, dan tinggi lapis terbaik untuk setiap bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kelengkapan parameter profil cetak standar [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa catatan resep, hasil bagus hari ini tidak bisa diulang 2 bulan lagi saat harus mencetak ulang komponen cadangan yang sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan $= N_{\text{param\_tercatat}} / 6 \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan 6 info wajib: bahan/merek, <em>layer height</em>, suhu nosel/meja, <em>infill %</em>, kecepatan, dan status <em>support</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencatat 6/6 parameter ($100\%$) memungkinkan cetakan ulang identik kapan pun [S2]. Latihan: bila baru 3 parameter dicatat, berapa persen kelengkapannya? (jawaban: $50\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter lanjut per mesin ada di Buku 12–16.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang konsistensi hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah 5 pengaturan sekaligus setiap kali melakukan uji coba cetak.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Biaya Total Satu Rantai Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan biaya bahan, listrik, waktu mesin, dan kerja pasca-cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung harga pokok 1 benda hasil cetak sederhana [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Banyak pemula hanya menghitung harga filamen lalu terkejut karena biaya listrik, gagal cetak, dan waktu amplas ternyata melampaui harga bahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{tot}} = (m \cdot c_{\text{bahan}}) + (T \cdot c_{\text{mesin}}) + (t_{\text{post}} \cdot c_{\text{kerja}})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan faktor gagal cetak (misal $+10\%$) untuk estimasi jujur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bahan $100\text{ g}$ (Rp 30 rb) + mesin $5\text{ jam}$ (Rp 25 rb) + <em>post</em> $0{,}5\text{ jam}$ (Rp 25 rb) $= \text{Rp } 80\text{ rb/benda}$ [S2]. Latihan: hitung total bila bahan Rp 45 rb, mesin 4 jam @Rp 5 rb, dan <em>post</em> 1 jam @Rp 40 rb (jawaban: Rp 105 rb).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail <em>business case</em> AM industri dibahas terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan tarif jasa cetak hanya $2\times$ berat plastik tanpa menghitung jam kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pemodelan CAD 3D Ramah Cetak</h2></summary>
<p><strong>Catatan:</strong> Menyiapkan model solid kedap air (<em>watertight</em>) yang mudah dicetak tanpa gagal.</p>
  <details>
  <summary><h3>A. Konsep Manifold / Watertight Solid dalam CAD</h3></summary>
  <p><strong>Catatan:</strong> Memastikan model tidak berlubang atau memiliki bidang tipis tanpa ketebalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kelayakan <em>shell</em> tertutup menggunakan rumus Euler sederhana [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Printer 3D membutuhkan volume tertutup jelas (<em>dalam vs luar</em>). Bidang kertas berketebalan nol (<em>non-manifold</em>) membuat perangkat lunak <em>slicer</em> bingung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat <em>polyhedron</em> tertutup tanpa lubang (Euler): $V - E + F = 2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan seluruh bodi telah digabung (<em>boolean union</em>). 2. Jalankan <em>Mesh Check</em> sebelum ekspor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kubus memiliki $V=8$ titik, $E=12$ rusuk, $F=6$ sisi $\to 8-12+6 = 2$ (valid <em>watertight</em>) [S2]. Latihan: periksa apakah prisma segitiga ($V=6, E=9, F=5$) memenuhi syarat? (jawaban: $6-9+5 = 2$; valid).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori topologi matematika murni.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah galat impor Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekspor kumpulan permukaan lepas tanpa menutup ketebalan dindingnya.</p>
  </details>
  <details>
  <summary><h3>B. Ketebalan Dinding Minimum (Minimum Wall Thickness)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga dinding tipis tidak hilang atau patah saat dicetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kelipatan <em>perimeters</em> nosel untuk dinding kuat [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Dinding lebih tipis dari 2× diameter nosel sangat rapuh dan sering tak tercetak penuh oleh <em>slicer</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{min}} \ge 2 \times d_{\text{nozzle}}$ (rekomendasi umum $1{,}2\text{–}2{,}0\text{ mm}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa setiap rusuk tipis di model CAD sebelum ekspor. 2. Gunakan <em>chamfer/fillet</em> di sudut tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan nosel $0{,}4\text{ mm}$, dinding $1{,}6\text{ mm}$ tepat memuat $4$ garis <em>perimeter</em> padat ($1{,}6/0{,}4 = 4$) [S2]. Latihan: berapa garis <em>perimeter</em> muat pada dinding $1{,}2\text{ mm}$ dengan nosel $0{,}4\text{ mm}$? (jawaban: $3$ garis).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan spesifik logam LPBF berbeda (Buku 12–16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kekuatan dasar benda.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang dinding $0{,}2\text{ mm}$ pada nosel $0{,}4\text{ mm}$ lalu heran saat menghilang di pratinjau.</p>
  </details>
  <details>
  <summary><h3>C. Sudut Overhang dan Aturan 45 Derajat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan bagian menjorok bisa dicetak tanpa penyangga (<em>support</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kemiringan sudut <em>overhang</em> terhadap sumbu vertikal [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan klasik pemula: sudut menjorok hingga <strong>$45^\circ$</strong> dari garis vertikal umumnya masih mampu dicetak bersih tanpa <em>support</em>; di atas itu bagian bawah mudah melorot [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tan\theta = \Delta x / \Delta z$ (aman bila $\theta \le 45^\circ$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah <em>overhang</em> $90^\circ$ menjadi <em>chamfer</em> $45^\circ$ bila desain mengizinkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tinggi naik $\Delta z = 10\text{ mm}$ dan menjorok $\Delta x = 10\text{ mm}$ memberi $\theta = 45^\circ$ (aman tanpa <em>support</em>) [S2]. Latihan: bila $\Delta z = 10\text{ mm}$ dan $\Delta x = 20\text{ mm}$, apakah aman tanpa <em>support</em>? (jawaban: $\tan\theta = 2 \to \theta \approx 63{,}4^\circ &gt; 45^\circ$; butuh <em>support</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendinginan kipas kuat dapat memperlebar batas sedikit.</p>
  <h4>Keterkaitan</h4>
  <p>Menekan limbah <em>support</em> Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain atap datar melayang panjang tanpa memikirkan arah gravitasi.</p>
  </details>
  <details>
  <summary><h3>D. Toleransi dan Celah (Clearance) untuk Bagian Bergerak/Pasang</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan ruang bebas agar baut, tutup, dan engsel cetak bisa masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi lubang dengan kompensasi kelonggaran <em>clearance</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Hasil cetak polimer umumnya menyusut sedikit di lubang dalam. Memodelkan pasak $10{,}0\text{ mm}$ dan lubang tepat $10{,}0\text{ mm}$ hampir pasti macet (<em>press fit</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$d_{\text{lubang}} = d_{\text{pasak}} + c$ ($c = 0{,}2\text{–}0{,}4\text{ mm}$ untuk <em>slip fit</em> FDM) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cetak dulu <em>clearance gauge</em> kecil untuk mengenali karakter printer Anda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pasak $10{,}0\text{ mm}$ dengan <em>clearance</em> $0{,}3\text{ mm}$ membutuhkan lubang CAD $10{,}3\text{ mm}$ ($+3\%$) [S2]. Latihan: hitung diameter lubang CAD untuk pasak $20{,}0\text{ mm}$ dan celah $0{,}4\text{ mm}$ (jawaban: $20{,}4\text{ mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Toleransi logam presisi membutuhkan <em>machining</em> akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan praktis perakitan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain celah `0,00 mm` lalu memukul tutup plastik dengan palu.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah Desain untuk Mengurangi Support (DfAM Pemula)</h3></summary>
  <p><strong>Catatan:</strong> Menggeser <em>fillet</em> bawah ke <em>chamfer</em> dan memberi lubang pembuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan bahan akibat penghapusan <em>support</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Mengubah sedikit desain CAD (<em>Design for Additive Manufacturing</em>) sering kali menghemat 20–40% waktu cetak dan membuat permukaan jauh lebih rapi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hemat $= (m_{\text{dengan\_sup}} - m_{\text{tanpa\_sup}}) / m_{\text{dengan\_sup}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu periksa apakah ada sudut yang bisa dimiringkan agar mencetak <em>self-supporting</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghilangkan <em>support</em> memangkas massa dari 120 g menjadi 84 g ($30\%$ hemat bahan) [S2]. Latihan: bila waktu cetak turun dari 10 jam menjadi 7 jam, hitung persen penghematannya (jawaban: $30\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>DfAM lanjut (<em>lattice/topology</em>) di luar pengantar pemula.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua bentuk geometris dari gambar CNC lama cocok langsung dicetak 3D.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Format File: STL, AMF, 3MF, dan OBJ</h2></summary>
<p><strong>Catatan:</strong> Memilih format ekspor yang tepat serta memahami pengaruh resolusi jaring segitiga (<em>mesh</em>).</p>
  <details>
  <summary><h3>A. Struktur Dasar File STL (Segitiga Permukaan)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana permukaan lengkung didekati oleh ribuan segitiga datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah sisi poligon agar lingkaran tampak halus [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Format <strong>STL</strong> (<em>Standard Tessellation Language</em>) hanya menyimpan daftar koordinat titik sudut dan vektor normal segitiga — tanpa satuan, warna, atau material [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat tali busur (<em>chordal deviation</em>) $\delta \approx R(1 - \cos(\pi/n))$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih resolusi ekspor <em>Fine</em> agar lengkungan tidak tampak bersegi (<em>faceted</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran berjari-jari $R = 20\text{ mm}$ dengan $n = 60$ sisi memiliki $\delta \approx 20(1 - \cos 3^\circ) \approx 0{,}027\text{ mm}$ (halus) [S2]. Latihan: bila $n = 12$ sisi ($\cos 15^\circ \approx 0{,}966$), hitung galat $\delta$ pada $R = 20\text{ mm}$ (jawaban: $\approx 0{,}68\text{ mm}$; tampak bersegi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penulisan parser STL.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah hasil lingkaran kasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekspor silinder halus pada pengaturan <em>Low</em> dengan hanya 12 segitiga.</p>
  </details>
  <details>
  <summary><h3>B. Keseimbangan Ukuran File Mesh vs Kehalusan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari file terlalu besar yang membuat <em>slicer</em> lambat tanpa manfaat nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi rasio ukuran file terhadap toleransi fisik mesin [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Jika ketelitian printer hanya $0{,}1\text{ mm}$, menyimpan file STL ber-resolusi $0{,}001\text{ mm}$ sebesar $500\text{ MB}$ tidak akan meningkatkan kualitas cetak — hanya memperlambat komputer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas praktis: $\delta_{\text{ekspor}} \approx 0{,}01\text{–}0{,}05\text{ mm}$ (di bawah resolusi mesin) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan STL <em>binary</em> (jauh lebih ringkas daripada STL <em>ASCII</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah ekspor dari ASCII (40 MB) ke <em>binary</em> (8 MB) memangkas ukuran file sebesar $80\%$ tanpa kehilangan detail [S2]. Latihan: bila 25 MB turun menjadi 5 MB, hitung persen penurunannya (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada alur pemula.</p>
  <h4>Keterkaitan</h4>
  <p>Efisiensi penyimpanan CAD.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim file STL ASCII 200 MB lewat surel untuk gantungan kunci sederhana.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan AMF (ISO/ASTM 52915) dan 3MF</h3></summary>
  <p><strong>Catatan:</strong> Mengenal format modern yang membawa satuan, warna, dan metadata lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan fitur STL vs AMF/3MF pada tabel 4 parameter [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sesuai <strong>ISO/ASTM 52900:2021</strong> dan <strong>52915</strong>, format <strong>AMF</strong> mendukung segitiga lengkung, warna, dan material ganda; format <strong>3MF</strong> menambahkan kompresi ringkas dan keandalan bebas galat <em>mesh</em> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan fitur $= N_{\text{fitur}} / 4 \times 100\%$ (`Satuan, Warna, Multi-material, Metadata`) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan <strong>3MF</strong> bila perangkat lunak CAD dan <em>slicer</em> Anda sudah mendukungnya penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>STL hanya mendukung $0/4 = 0\%$ fitur metadata tambahan, sedangkan 3MF mendukung $4/4 = 100\%$ [S1]. Latihan: bila sebuah file menyimpan satuan dan warna saja, berapa persen kelengkapan 4 fiturnya? (jawaban: $50\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas skema XML internal 3MF.</p>
  <h4>Keterkaitan</h4>
  <p>Standar modern ISO/ASTM [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap STL satu-satunya format yang sah di industri AM modern.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Format OBJ untuk Keperluan Visual/Warna</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan OBJ cocok dipakai (model artistik/patung berwarna).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih format terbaik untuk kasus teknik vs artistik [S2].</p>
  <h4>Poin bahasan</h4>
  <p><strong>OBJ</strong> menyimpan tekstur warna permukaan dan sangat populer untuk patung/figur, namun tidak umum membawa informasi kepadatan rekayasa seperti 3MF.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kesesuaian: 3MF/STL untuk komponen mekanis; OBJ/3MF untuk visual berwarna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan file pendamping tekstur (`.mtl`/gambar) disertakan saat berbagi `.obj`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Komponen <em>braket</em> membutuhkan 0 tekstur warna dan 100% presisi satuan $\to$ pilih 3MF/STEP/STL <em>binary</em> [S2]. Latihan: dari 10 proyek teknik dan 10 proyek seni, berapa persen yang cocok memakai fitur tekstur `.obj`? (jawaban: $50\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>UV mapping</em> animasi 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Pembeda praktis antar-format.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim file `.obj` tanpa file `.mtl` sehingga tekstur warna hilang.</p>
  </details>
  <details>
  <summary><h3>E. Perbaikan Mesh Dasar Sebelum Masuk Slicer</h3></summary>
  <p><strong>Catatan:</strong> Menutup lubang kecil atau membalik normal segitiga yang terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung keberhasilan perbaikan otomatis <em>mesh</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Kadang model hasil unduhan memiliki celah kecil atau permukaan menghadap ke dalam (<em>inverted normals</em>). Alat perbaikan bawaan <em>slicer</em> dapat menambalnya seketika.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat pulih $= N_{\text{lulus\_repair}} / N_{\text{rusak}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa peringatan <em>Non-Manifold Edges</em> di <em>slicer</em>. 2. Jalankan <em>Auto-Repair</em> dan cek ulang pratinjau lapisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10 model unduhan bermasalah, 9 berhasil diperbaiki otomatis ($90\%$) [S2]. Latihan: bila 16 dari 20 pulih bersih, hitung persennya (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Model rusak berat sebaiknya diperbaiki di CAD asli.</p>
  <h4>Keterkaitan</h4>
  <p>Gerbang mutu menuju Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ikon tanda seru merah <em>mesh error</em> lalu tetap menekan cetak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Slicing — Mengubah Model 3D Menjadi G-code</h2></summary>
<p><strong>Catatan:</strong> Mengatur lapisan, isi (<em>infill</em>), <em>perimeter</em>, orientasi, dan penyangga sebelum mencetak.</p>
  <details>
  <summary><h3>A. Tinggi Lapisan (Layer Height) vs Waktu dan Kehalusan</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kualitas permukaan vertikal dengan kecepatan cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan jumlah lapis dan estimasi waktu cetak [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Menurunkan <em>layer height</em> separuhnya ($0{,}2 \to 0{,}1\text{ mm}$) menggandakan jumlah lapisan dan hampir menggandakan durasi cetak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{lapis}} = H / h$; batas praktis FDM: $0{,}25\text{–}0{,}75 \times d_{\text{nozzle}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pakai $0{,}2\text{ mm}$ untuk komponen fungsi cepat. 2. Turunkan ke $0{,}12\text{ mm}$ untuk permukaan halus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Benda tinggi $40\text{ mm}$: pada $h=0{,}2\text{ mm} \to 200$ lapis; pada $h=0{,}1\text{ mm} \to 400$ lapis ($2\times$ lipat!) [S2]. Latihan: hitung jumlah lapis untuk tinggi $60\text{ mm}$ pada $h=0{,}3\text{ mm}$ (jawaban: $200$ lapis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas <em>variable layer height</em> lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Keseimbangan utama <em>slicer</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak kotak besar sederhana pada $0{,}05\text{ mm}$ hingga memakan waktu 40 jam.</p>
  </details>
  <details>
  <summary><h3>B. Infill Density dan Pola Isi Internal</h3></summary>
  <p><strong>Catatan:</strong> Mengatur kepadatan dalam benda agar ringan namun tetap kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih massa antara <em>infill</em> rendah dan padat [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Benda AM jarang dicetak padat $100\%$. Pola <strong>grid/gyroid/honeycomb</strong> pada $15\text{–}25\%$ sudah sangat kuat untuk sebagian besar kebutuhan prototipe.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$m_{\text{infill}} = \rho \times V_{\text{dalam}} \times (p_{\text{infill}} / 100)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk menambah kekuatan tekuk, menambah jumlah dinding (<em>wall/perimeter</em>) sering lebih efektif daripada <em>infill</em> tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Volume dalam $100\text{ cm}^3$ (PLA $\rho = 1{,}24\text{ g/cm}^3$): $20\%$ <em>infill</em> $= 24{,}8\text{ g}$ vs $100\%$ padat $= 124\text{ g}$ (hemat $80\%$ bahan!) [S2]. Latihan: hitung massa <em>infill</em> pada $100\text{ cm}^3$ PLA bila kepadatan $40\%$ (jawaban: $49{,}6\text{ g}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji tarik standar dibahas pada rumpun Pengujian Material.</p>
  <h4>Keterkaitan</h4>
  <p>Penghematan bahan langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel <em>infill</em> $100\%$ untuk patung pajangan meja.</p>
  </details>
  <details>
  <summary><h3>C. Jumlah Dinding (Perimeters) dan Lapisan Atas/Bawah</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat kulit luar benda tempat sebagian besar beban lentur bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketebalan kulit luar horizontal dan vertikal [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Dinding luar (<em>shells/perimeters</em>) membentuk kerangka kekuatan utama. Umumnya pemula memakai <strong>3–4 dinding</strong> dan <strong>4–5 lapis atas/bawah</strong> agar permukaan rapi tidak berlubang (<em>pillowing</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{atas}} = N_{\text{top}} \times h_{\text{lapis}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan ketebalan atas/bawah minimal $0{,}8\text{–}1{,}0\text{ mm}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima lapis atas pada $h=0{,}2\text{ mm}$ memberi ketebalan kulit atas $1{,}0\text{ mm}$ [S2]. Latihan: berapa lapis bawah dibutuhkan untuk tebal $1{,}2\text{ mm}$ pada $h=0{,}2\text{ mm}$? (jawaban: $6$ lapis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas <em>vase mode</em> tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap <em>infill</em> Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hanya 1 lapis atas sehingga <em>infill</em> tembus terlihat berlubang.</p>
  </details>
  <details>
  <summary><h3>D. Orientasi Cetak dan Anisotropi Kekuatan</h3></summary>
  <p><strong>Catatan:</strong> Memutar posisi benda agar arah gaya kerja sejajar garis lapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kekuatan relatif arah datar (XY) vs vertikal (Z) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Benda hasil cetak bersifat <strong>anisotropik</strong>: ikatan sepanjang lapisan (XY) jauh lebih kuat daripada ikatan antar-lapisan (Z). Putar kait atau braket agar tarikan bekerja sepanjang bidang XY [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kekuatan tipikal $r = \sigma_Z / \sigma_{XY}$ (sering berkisar $0{,}4\text{–}0{,}7$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sebelum memilih orientasi datar, cek juga jumlah <em>support</em> dan luas tempel ke meja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\sigma_{XY} = 50\text{ MPa}$ dan rasio Z $0{,}6$, kekuatan vertikal hanya $30\text{ MPa}$ ($-40\%$) [S2]. Latihan: hitung $\sigma_Z$ bila $\sigma_{XY} = 40\text{ MPa}$ dan rasio $0{,}5$ (jawaban: $20\text{ MPa}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji kekuatan spesifik ada di Buku 12–16.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan mekanika sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak kait penggantung secara berdiri sehingga patah mudah di garis lapisan.</p>
  </details>
  <details>
  <summary><h3>E. Struktur Support dan Membaca Pratinjau Lapisan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari membuang bahan pada <em>support</em> terkurung yang mustahil dilepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase massa bahan <em>support</em> terhadap massa benda [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Selalu geser penggeser (<em>layer slider</em>) di layar pratinjau <em>slicer</em> dari lapis 1 hingga puncak untuk memeriksa benda melayang atau jalur aneh sebelum mencetak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio limbah <em>support</em> $= m_{\text{sup}} / (m_{\text{benda}} + m_{\text{sup}}) \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan <em>Tree/Organic Support</em> untuk menghemat bahan pada bentuk organik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Benda $80\text{ g}$ dengan <em>support</em> $20\text{ g}$ memiliki rasio limbah $20/100 = 20\%$ [S2]. Latihan: bila <em>support</em> dikurangi menjadi $10\text{ g}$, berapa persen rasio limbahnya? (jawaban: $10/90 \approx 11{,}1\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas <em>soluble support</em> dual-extruder lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Pemeriksaan wajib sebelum cetak.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak pernah membuka tab <em>Preview</em> sebelum mengirim file ke mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Memahami G-code dan Persiapan Pencetakan</h2></summary>
<p><strong>Catatan:</strong> Mengenal instruksi gerak mesin dan daftar periksa wajib sebelum menekan tombol <em>Start</em>.</p>
  <details>
  <summary><h3>A. Membaca Instruksi Dasar G-code (G0, G1, M104, M140)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa mesin hanya membaca ribuan baris perintah koordinat sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu gerak satu segmen dari perintah `G1` [S2].</p>
  <h4>Poin bahasan</h4>
  <p>`G0/G1` menggerakkan kepala cetak ke koordinat `(X,Y,Z)` pada kecepatan umpan `F` (`mm/menit`); `M104/M140` mengatur suhu nosel dan meja [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$v_{\text{mm/s}} = F / 60$; $t = d / v_{\text{mm/s}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pahami kode dasar agar mudah membaca jeda atau <em>pause</em> ganti warna filamen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perintah `G1 X100 F3000` bergerak $100\text{ mm}$ pada $3.000/60 = 50\text{ mm/s}$, memakan $100/50 = 2{,}0$ detik [S2]. Latihan: berapa detik waktu tempuh `G1 X120 F1800`? (jawaban: $v=30\text{ mm/s}$; $4{,}0$ detik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman <em>macro</em> firmware.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka misteri file ekspor <em>slicer</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengedit angka suhu G-code secara manual melampaui batas aman bahan.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi Kerataan Meja (Bed Leveling) dan First Layer</h3></summary>
  <p><strong>Catatan:</strong> Menjamin lapisan pertama menempel kuat agar benda tidak lepas di tengah malam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi celah <em>Z-offset</em> relatif terhadap tebal lapisan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sembilan puluh persen kegagalan cetak pemula terjadi pada <strong>lapisan pertama</strong>: nosel terlalu jauh membuat garis bulat mudah lepas; terlalu dekat membuat plastik tersumbat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target tebal awal $\approx 0{,}2\text{ mm}$ dengan penyimpangan $\le \pm 0{,}05\text{ mm}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bersihkan permukaan meja dengan alkohol isopropil dari minyak sidik jari. 2. Amati langsung seluruh lapis pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada lapis $0{,}20\text{ mm}$, galat <em>Z-offset</em> $0{,}10\text{ mm}$ sudah melenceng $50\%$ dari tinggi ideal [S2]. Latihan: berapa persen galat bila <em>Z-offset</em> melenceng $0{,}04\text{ mm}$ pada lapis $0{,}20\text{ mm}$? (jawaban: $20\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kaidah khusus <em>resin vat</em> berbeda sedikit.</p>
  <h4>Keterkaitan</h4>
  <p>Penentu utama sukses cetak.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung meninggalkan ruangan saat tombol <em>Start</em> ditekan sebelum lapis pertama menempel.</p>
  </details>
  <details>
  <summary><h3>C. Mengenal Material Pemula: PLA, PETG, dan ABS</h3></summary>
  <p><strong>Catatan:</strong> Memilih filamen berdasarkan ketahanan panas, kemudahan, dan bau asap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan suhu cetak dan ketahanan panas (<em>HDT</em>) 3 bahan [S2].</p>
  <h4>Poin bahasan</h4>
  <p><strong>PLA</strong> mudah dicetak tanpa <em>enclosure</em> namun lunak di atas $\sim 55\,^\circ\text{C}$; <strong>PETG</strong> lebih ulet dan tahan air; <strong>ABS</strong> tahan panas tinggi tetapi melengkung (<em>warping</em>) dan berbau tajam tanpa ruang tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin termal $\Delta T = T_{\text{HDT}} - T_{\text{pakai}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan PLA untuk prototipe meja kerja; pakai PETG/ABS untuk di dalam mobil panas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>PLA ($T_{\text{HDT}} \approx 55\,^\circ\text{C}$) diletakkan di dasbor mobil ($70\,^\circ\text{C}$) mengalami defisit $-15\,^\circ\text{C}$ (meleleh/melengkung!) [S2]. Latihan: hitung margin termal PETG ($70\,^\circ\text{C}$) pada ruang $45\,^\circ\text{C}$ (jawaban: $+25\,^\circ\text{C}$; aman).</p>
  <h4>Batas Cakupan</h4>
  <p>Kimia polimer lanjut dibahas di rumpun Polimer.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan praktis pemula.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak <em>holder</em> ponsel mobil memakai PLA lalu heran saat melengkung di siang hari.</p>
  </details>
  <details>
  <summary><h3>D. Memantau Pemakaian Filamen dan Menghindari Habis di Tengah</h3></summary>
  <p><strong>Catatan:</strong> Mengecek sisa gulungan sebelum memulai cetakan panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung apakah sisa filamen cukup ditambah margin aman $15\%$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sisa gulungan terlihat banyak padahal mungkin hanya tinggal 60 gram. Timbang gulungan dan kurangi berat <em>spool</em> kosong (~200 g).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$m_{\text{butuh\_aman}} = 1{,}15 \times m_{\text{slicer}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat berat kosong tiap merek <em>spool</em>. 2. Timbang dengan timbangan dapur sebelum mencetak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Estimasi <em>slicer</em> $100\text{ g}$ butuh aman $115\text{ g}$; jika sisa gulungan + <em>spool</em> ($200\text{ g}$) $= 300\text{ g}$, isi bersih $= 100\text{ g}$ (berisiko habis!) [S2]. Latihan: berapa gram minimal bersih yang aman untuk cetakan $200\text{ g}$? (jawaban: $230\text{ g}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencegah pemborosan cetak ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Disiplin operasional sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai cetakan 14 jam memakai ujung akhir gulungan tanpa menimbang.</p>
  </details>
  <details>
  <summary><h3>E. Checklist 5 Langkah Sebelum Meninggalkan Printer</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keamanan listrik dan kualitas cetak saat ditinggal berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor kepatuhan cek keselamatan pra-cetak [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Lima cek: (1) meja bersih &amp; rata, (2) filamen bebas kusut &amp; cukup, (3) suhu sesuai bahan, (4) lapis pertama menempel sempurna, (5) area sekitar bebas kertas mudah terbakar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan $= N_{\text{cek}} / 5 \times 100\%$ (wajib $100\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang alarm asap sederhana di atas rak mesin bila sering mencetak lama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Skor 5/5 ($100\%$) memberi ketenangan saat meninggalkan cetakan 6 jam [S2]. Latihan: bila 4 dari 5 dicek dan lapis pertama dilewati, berapa persen kepatuhannya? (jawaban: $80\%$; berisiko gagal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas instalasi pemadam kebakaran penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Kebiasaan aman pemula.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk kertas tisu dan botol alkohol tepat di samping <em>power supply</em> panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Post-Processing dan Finishing</h2></summary>
<p><strong>Catatan:</strong> Mengubah benda mentah berpenyangga dari mesin menjadi produk rapi siap pakai.</p>
  <details>
  <summary><h3>A. Pelepasan Support yang Aman dan Rapi</h3></summary>
  <p><strong>Catatan:</strong> Melepaskan struktur penyangga tanpa mematahkan fitur kecil atau melukai tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu rata-rata <em>support removal</em> per benda [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan tang potong rata (<em>flush cutter</em>) dan arahkan potongan menjauhi wajah; pakai kacamata pengaman karena serpihan plastik keras sering melenting.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu $= N_{\text{benda}} \times t_{\text{lepas}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan area potong agar serpihan tidak tercecer. 2. Gunakan <em>deburring tool</em> untuk merapikan tepi bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 1 benda butuh 8 menit membersihkan <em>support</em>, maka <em>batch</em> 15 benda memakan $120$ menit ($2$ jam) [S2]. Latihan: hitung jam kerja untuk 12 benda @10 menit (jawaban: $2$ jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur <em>wire-EDM</em> logam berada di buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghargai waktu kerja tersembunyi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik <em>support</em> kuat dengan tangan kosong memakai pisau <em>cutter</em> ke arah dada.</p>
  </details>
  <details>
  <summary><h3>B. Pencucian dan UV Post-Curing pada Resin (VPP)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan sisa resin beracun dan memaksimalkan kekuatan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung proporsi waktu cuci dan <em>curing</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Benda SLA/DLP wajib dicuci dengan <em>isopropyl alcohol</em> (IPA) hingga tak lengket, dikeringkan penuh, lalu disinari UV agar reaksi pengerasan tuntas [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{post\_VPP}} = t_{\text{cuci}} + t_{\text{kering}} + t_{\text{UV}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pakai sarung tangan nitril dan ventilasi baik. 2. Jemur/sinari merata dari semua sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cuci 5 menit + kering 15 menit + UV 10 menit $= 30$ menit ($50\%$ waktu pengeringan!) [S2]. Latihan: bila total 40 menit dengan UV 12 menit, berapa persen waktu UV-nya? (jawaban: $30\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Limbah IPA terkontaminasi wajib diolah aman.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah wajib kualitas VPP.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyinari UV ketika benda masih basah oleh IPA (memicu bercak putih).</p>
  </details>
  <details>
  <summary><h3>C. Pengamplasan Bertahap (Grit 120 hingga 600+)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan garis lapisan (<em>layer lines</em>) sebelum pengecatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan peningkatan kehalusan grit amplas [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Mulai dari amplas kasar (<em>grit</em> 120–180) untuk meratakan benjolan, lanjut 320, lalu <em>wet sanding</em> 600–1.000 agar permukaan mulus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio langkah <em>grit</em>: naikkan sekitar $1{,}5\text{–}2\times$ tiap tahap [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan air (<em>wet sanding</em>) agar debu plastik tidak meleleh menyumbat amplas atau terhirup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Urutan 180 $\to$ 320 $\to$ 600 menaikkan kehalusan rata-rata $\approx 1{,}8\times$ tiap tahap [S2]. Latihan: bila tahap akhir grit 800, berapa angka tahap sebelumnya dengan rasio $2\times$? (jawaban: grit 400).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas <em>vapor smoothing</em> aseton secara teknis rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan prototipe visual setara pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai amplas <em>grit</em> 1000 pada permukaan penuh garis kasar.</p>
  </details>
  <details>
  <summary><h3>D. Primer, Pengecatan, dan Pelapisan Pelindung</h3></summary>
  <p><strong>Catatan:</strong> Menyamarkan garis mikro dan melindungi benda PLA/ABS dari sinar matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu pengeringan total multi-lapis [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan <em>filler primer</em> tipis 2 lapis untuk mengisi pori mikro sebelum cat warna tipis dan <em>clear coat</em> UV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{cat}} = N_{\text{lapis}} \times t_{\text{kering/lapis}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Semprot tipis berjarak 20–25 cm. 2. Tunggu kering sentuh penuh di antara lapisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua lapis <em>primer</em> (@20 menit) + 2 lapis warna (@15 menit) + 1 <em>clear coat</em> (30 menit) $= 100$ menit [S2]. Latihan: hitung total menit untuk 3 lapis cat @15 menit plus 1 <em>clear</em> 25 menit (jawaban: $70$ menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan masker uap cat di area berventilasi.</p>
  <h4>Keterkaitan</h4>
  <p>Sentuhan akhir presentasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyemprot 1 lapis cat sangat tebal sehingga meleleh.</p>
  </details>
  <details>
  <summary><h3>E. Pemasangan Threaded Insert (Mur Kuningan Panas)</h3></summary>
  <p><strong>Catatan:</strong> Menambah ulir logam kuat agar baut dapat dibongkar-pasang puluhan kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kelebihan kekuatan bongkar-pasang dibanding ulir plastik langsung [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Ulir plastik langsung mudah aus setelah 3–5 kali putar; memasukkan <em>heat-set brass insert</em> memakai ujung solder menciptakan ulir logam permanen yang rapi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio umur pakai $= N_{\text{siklus\_insert}} / N_{\text{siklus\_plastik}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat lubang sesuai spesifikasi diameter luar <em>insert</em>. 2. Tekan tegak lurus perlahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ulir plastik tahan 4 siklus vs <em>insert</em> kuningan tahan $&gt;100$ siklus ($25\times$ lebih awet) [S2]. Latihan: hitung rasio bila <em>insert</em> 60 siklus vs plastik 3 siklus (jawaban: $20\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan kekuatan torsi sesuai ukuran baut.</p>
  <h4>Keterkaitan</h4>
  <p>Peningkatan kelas prototipe fungsional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menekan <em>insert</em> terlalu cepat hingga miring permanen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Mengenal Keunggulan dan Batas Nyata AM</h2></summary>
<p><strong>Catatan:</strong> Menilai secara jujur kapan AM adalah pahlawan dan kapan proses konvensional tetap menang.</p>
  <details>
  <summary><h3>A. Akurasi Dimensi dan Kekasaran Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas presisi khas FDM/SLA vs mesin CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung apakah toleransi AM memenuhi syarat gambar kerja [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Printer FDM desktop umumnya memiliki toleransi $\pm 0{,}2\text{ mm}$; SLA $\pm 0{,}05\text{–}0{,}1\text{ mm}$; sedangkan CNC logam mudah mencapai $\pm 0{,}01\text{ mm}$ [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio presisi $= \text{Tol}_{\text{CNC}} / \text{Tol}_{\text{FDM}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk lubang bantalan presisi, cetak sedikit kecil lalu <em>reaming</em> dengan mata bor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Toleransi FDM $\pm 0{,}20\text{ mm}$ vs CNC $\pm 0{,}02\text{ mm}$ berbeda $10\times$ lipat [S2]. Latihan: bila gambar meminta $\pm 0{,}05\text{ mm}$, apakah FDM $\pm 0{,}2\text{ mm}$ cukup tanpa <em>finishing</em>? (jawaban: tidak, $4\times$ terlalu kasar).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail <em>metrology</em> penuh berada di rumpun Metrologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari janji berlebih pada klien.</p>
  <h4>Kesalahan umum</h4>
  <p>Berharap lubang cetak FDM langsung cocok untuk bantalan presisi <em>press-fit</em>.</p>
  </details>
  <details>
  <summary><h3>B. Kekuatan Mekanis dan Kerentanan Lapisan (Anisotropi)</h3></summary>
  <p><strong>Catatan:</strong> Mengingat keterbatasan kekuatan geser &amp; tarik antar-lapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor keamanan (<em>safety factor</em>) desain AM sederhana [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Karena sifat berlapis, perancang wajib memberi faktor keamanan lebih tinggi pada arah beban tegak lurus lapisan (Z).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{SF} = \sigma_{\text{izin\_Z}} / \sigma_{\text{kerja}}$ (target $\ge 2{,}0$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu uji fisik beban penuh sebelum memakai komponen di fungsi kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila tegangan kerja $10\text{ MPa}$ dan kekuatan arah Z $25\text{ MPa}$, $\text{SF} = 2{,}5$ (aman $\ge 2{,}0$) [S2]. Latihan: hitung SF jika tegangan kerja $15\text{ MPa}$ (jawaban: $\approx 1{,}67 &lt; 2{,}0$; perlu tebalkan dinding atau ubah orientasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi FEA lanjut berada di cabang Perancangan.</p>
  <h4>Keterkaitan</h4>
  <p>Keselamatan pemakaian benda cetak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai tarik katalog arah datar untuk menghitung beban vertikal.</p>
  </details>
  <details>
  <summary><h3>C. Batas Ukuran Bangun (Build Volume) dan Strategi Split</h3></summary>
  <p><strong>Catatan:</strong> Menangani benda lebih besar dari meja cetak dengan memotong rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah potongan dan sambungan untuk benda besar [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Bila benda sepanjang $500\text{ mm}$ melampaui meja cetak $220\text{ mm}$, potong model menjadi 3 bagian dilengkapi <em>pin/dowel</em> penuntun lalu lem epoxy.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{bagian}} = \lceil L_{\text{benda}} / L_{\text{efektif\_bed}} \rceil$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hindari memotong tepat di area beban tegangan tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Benda $500\text{ mm}$ pada ruang efektif $200\text{ mm}$ butuh $\lceil 2{,}5 \rceil = 3$ potongan [S2]. Latihan: berapa potongan untuk benda $650\text{ mm}$ di ruang efektif $220\text{ mm}$? (jawaban: $\lceil 2{,}95 \rceil = 3$ potongan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas lem struktural kimiawi.</p>
  <h4>Keterkaitan</h4>
  <p>Solusi praktis meja kecil.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecilkan skala benda agar muat meja padahal ukuran aslinya wajib presisi.</p>
  </details>
  <details>
  <summary><h3>D. Biaya per Bagian: Titik Impas AM vs Injection Molding</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan AM juara untuk volume kecil dan cetak injeksi juara untuk massal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung titik impas unit (<em>break-even</em>) AM vs cetak injeksi [S2, Bab 1].</p>
  <h4>Poin bahasan</h4>
  <p>AM tidak butuh biaya <em>mold/cetakan</em> awal, sehingga biaya per unit hampir datar. Injeksi punya biaya cetakan raksasa tetapi biaya plastik per unit sangat murah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q_{\text{impas}} = C_{\text{mold}} / (c_{\text{AM}} - c_{\text{inj}})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan AM saat $Q &lt; Q_{\text{impas}}$; pindah ke injeksi begitu volume melampauinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cetakan injeksi Rp 100 jt; harga unit AM Rp 50 rb vs injeksi Rp 10 rb $\to Q_{\text{impas}} = 100.000.000 / 40.000 = 2.500$ unit [S2]. Latihan: hitung $Q_{\text{impas}}$ bila <em>mold</em> Rp 60 jt, AM Rp 40 rb, injeksi Rp 10 rb (jawaban: $2.000$ unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup perdebatan AM vs konvensional.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan keputusan bisnis Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak 50.000 casing identik memakai printer 3D desktop.</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan Produksi dan Skalabilitas Lini</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan waktu siklus menit vs jam pada volume menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah printer yang dibutuhkan untuk tenggat ketat [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Karena 1 printer mencetak relatif lambat (jam/benda), peningkatan skala AM dilakukan secara horizontal dengan menambah unit mesin (<em>print farm</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{printer}} = \lceil (Q \times t_{\text{unit}}) / T_{\text{tersedia}} \rceil$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sisihkan $15\text{–}20\%$ cadangan kapasitas untuk antisipasi gagal cetak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesanan 60 unit @4 jam ($240$ jam) dalam waktu 48 jam butuh $240/48 = 5$ printer aktif [S2]. Latihan: berapa printer dibutuhkan untuk 40 unit @6 jam dalam 60 jam? (jawaban: $4$ printer).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen <em>print farm</em> industri.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima tenggat 500 unit dalam 2 hari hanya dengan 1 printer tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Lima Bidang Aplikasi Nyata Manufaktur Aditif</h2></summary>
<p><strong>Catatan:</strong> Melihat di mana teknologi AM sudah memberi nilai paling tinggi di dunia nyata.</p>
  <details>
  <summary><h3>A. Prototyping Cepat dan Uji Bentuk/Pas (Fit-Check)</h3></summary>
  <p><strong>Catatan:</strong> Memangkas siklus desain produk dari minggu menjadi semalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan waktu iterasi desain [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Mencetak 5 iterasi pegangan botol dalam seminggu memungkinkan tim menemukan cacat ergonomi jauh sebelum mengeluarkan ratusan juta untuk cetakan baja.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hemat waktu $= (t_{\text{lama}} - t_{\text{AM}}) / t_{\text{lama}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cetak cepat versi tipis $0{,}28\text{ mm}$ untuk uji ukuran (<em>draft</em>). 2. Cetak halus hanya untuk versi final.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Siklus prototipe turun dari 14 hari (vendor luar) menjadi 1 hari ($92{,}9\%$ lebih cepat) [S2]. Latihan: bila 4 iterasi dihemat @13 hari, berapa hari kalender terpangkas? (jawaban: $52$ hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode <em>design thinking</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi terpopuler pemula.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan cetakan baja sebelum pernah memegang satu prototipe fisik.</p>
  </details>
  <details>
  <summary><h3>B. Alat Bantu Kerja (Jigs, Fixtures, dan Gauges)</h3></summary>
  <p><strong>Catatan:</strong> Mencetak penuntun bor, dudukan cek, dan <em>shadow tray</em> sesuai bentuk unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>payback</em> cetak <em>jig</em> internal dibanding beli logam CNC [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik sering menikmati pengembalian investasi tercepat bukan dari mencetak produk jual, melainkan mencetak <em>jig</em> perakitan ringan dan tahan lama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Hemat} = C_{\text{CNC}} - C_{\text{AM}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan PETG/ABS/nilon berpenguat serat bila butuh ketahanan gores tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu <em>jig</em> perakitan: CNC Rp 2,5 jt (tunggu 3 minggu) vs AM Rp 250 rb (jadi 1 hari) $\to$ hemat Rp 2,25 jt ($90\%$) [S2]. Latihan: hitung penghematan untuk 10 <em>jig</em> dengan selisih Rp 1,5 jt/buah (jawaban: Rp 15 jt).</p>
  <h4>Batas Cakupan</h4>
  <p>Kesesuaian kekuatan merujuk Bab 9.B.</p>
  <h4>Keterkaitan</h4>
  <p>Sinergi dengan <em>Kaizen</em> Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kebutuhan alat bantu bengkel saat menyusun alasan beli printer.</p>
  </details>
  <details>
  <summary><h3>C. Cetakan Cepat (Rapid Tooling / Mould &amp; Casting Pattern)</h3></summary>
  <p><strong>Catatan:</strong> Mencetak pola pengecoran pasir atau cetakan silikon kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung percepatan pembuatan cetakan jangka pendek [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pola cetak <em>VPP/MEX</em> yang halus dapat langsung dituangi silikon RTV untuk membuat 20–50 replika poliuretan tanpa memahat kayu atau membubut aluminium.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio biaya $= C_{\text{silikon\_AM}} / C_{\text{baja}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Haluskan permukaan pola (<em>Bab 8.C</em>) agar replika tidak menyalin garis lapisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cetakan silikon dari pola cetak 3D seharga Rp 4 jt dibanding cetakan baja Rp 80 jt ($5\%$ biaya baja!) [S2]. Latihan: hitung persen penghematan bila Rp 5 jt dibanding Rp 50 jt (jawaban: $90\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pengecoran logam penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi jembatan volume kecil.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai cetakan polimer untuk suhu leleh baja.</p>
  </details>
  <details>
  <summary><h3>D. Suku Cadang Sesuai Permintaan (Digital Spare Parts)</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan file digital komponen plastik langka alih-alih menumpuk stok fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan biaya tunggu dan gudang <em>obsolete part</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tuas sakelar atau tutup pelindung mesin tua yang sudah tidak dijual pabrik aslinya dapat diukur ulang, dimodelkan, dan dicetak dalam sehari.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hemat <em>downtime</em> $= (t_{\text{impor}} - t_{\text{cetak}}) \times C_{\text{dt/hari}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Patuhi hak kekayaan intelektual &amp; verifikasi keamanan fungsi sebelum mengganti suku cadang asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menunggu tutup plastik impor 14 hari vs mencetak 1 hari memangkas henti mesin 13 hari; pada Rp 2 jt/hari hemat Rp 26 jt [S2]. Latihan: hitung nilai hemat bila selisih 10 hari @Rp 1,5 jt/hari (jawaban: Rp 15 jt).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan suku cadang bertekanan/keselamatan tanpa sertifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Sinergi dengan inventaris gudang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak komponen penahan beban kritis tanpa uji kekuatan.</p>
  </details>
  <details>
  <summary><h3>E. Produk Akhir Terkustomisasi (Medis, Otomotif, Seni)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat 'tanpa cetakan' untuk benda unik tiap pembeli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase variasi unik dalam satu <em>build bed</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Alat bantu dengar, penyangga ortopedi, hingga perhiasan kustom semuanya unik per orang — mustahil ekonomis memakai cetakan injeksi massal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kustomisasi $= N_{\text{desain\_unik}} / N_{\text{total\_unit}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan 10–20 desain unik per orang dalam satu <em>build</em> sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu <em>build plate</em> memuat 15 penyangga kaki unik untuk 15 pasien ($100\%$ kustomisasi tanpa ganti cetakan) [S2]. Latihan: bila 12 dari 16 unit bersifat unik per pelanggan, hitung persennya (jawaban: $75\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sertifikasi alat kesehatan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Puncak potensi teknologi AM.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak produk seragam massal jutaan buah memakai proses kustom lambat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Ekonomi dan Kalkulator Biaya Sederhana untuk Pemula</h2></summary>
<p><strong>Catatan:</strong> Menyusun perhitungan biaya per jam dan biaya per benda secara jujur.</p>
  <details>
  <summary><h3>A. Menghitung Biaya Depresiasi dan Listrik per Jam</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui berapa ongkos tetap printer menyala selama 1 jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya mesin per jam (`Rp/jam`) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Walau tampak kecil, menghitung depresiasi mesin, listrik (~0,15 kW), dan perawatan nosel mencegah kerugian tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$c_{\text{mesin/jam}} = (C_{\text{beli}} / H_{\text{umur}}) + (P_{\text{kW}} \cdot C_{\text{kWh}}) + c_{\text{rawat}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pakai umur pakai konservatif (misal $3.000\text{ jam}$ untuk mesin desktop).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Printer Rp 6 jt / 3.000 jam (Rp 2.000) + listrik 0,2 kW @Rp 1.500 (Rp 300) + rawat Rp 700 $= \text{Rp } 3.000$/jam [S2]. Latihan: hitung biaya/jam bila harga Rp 9 jt, umur 3.000 jam, listrik Rp 500, rawat Rp 500 (jawaban: Rp 4.000/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan akuntansi pajak.</p>
  <h4>Keterkaitan</h4>
  <p>Input langsung biaya benda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap printer bekerja gratis sepanjang umur.</p>
  </details>
  <details>
  <summary><h3>B. Memasukkan Faktor Gagal Cetak (Scrap Factor)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi estimasi harga dari risiko 5–15% kegagalan cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya penyesuaian <em>effective cost</em> per unit [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Jika 10% cetakan gagal, biaya 9 benda yang lulus harus menanggung biaya bahan dan jam mesin 1 benda gagal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$c_{\text{efektif}} = c_{\text{unit}} / (1 - r_{\text{gagal}})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Turunkan <em>scrap factor</em> seiring membaiknya keterampilan <em>leveling</em> dan profil cetak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya dasar Rp 90 rb dengan laju gagal $10\%$ menjadi $90/0{,}9 = \text{Rp } 100$ rb/unit efektif [S2]. Latihan: hitung biaya efektif bila dasar Rp 80 rb dan gagal $20\%$ (jawaban: Rp 100 rb/unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga kejujuran penawaran jasa.</p>
  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan tingkat sukses $100\%$ sejak cetakan pertama.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan Biaya Internal vs Jasa Cetak Luar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan layak membeli mesin sendiri dibanding memesan ke vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung titik impas bulanan beli mesin vs <em>outsource</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Jika kebutuhan prototipe masih $&lt;3$ benda kecil/bulan, memakai jasa luar sering jauh lebih hemat daripada membiarkan mesin menganggur di pojok ruangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{impas}} = C_{\text{tetap/bln}} / (c_{\text{vendor}} - c_{\text{var\_sendiri}})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan waktu staf Anda sendiri sebagai biaya variabel internal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya tetap mesin Rp 500 rb/bln; harga vendor Rp 150 rb vs biaya variabel sendiri Rp 50 rb $\to N_{\text{impas}} = 5$ unit/bulan [S2]. Latihan: hitung titik impas bila tetap Rp 600 rb, vendor Rp 180 rb, sendiri Rp 60 rb (jawaban: $5$ unit/bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Membantu keputusan investasi awal.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan praktis pemula.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli 3 printer sebelum memiliki 1 pun rutinitas kebutuhan cetak.</p>
  </details>
  <details>
  <summary><h3>D. Mengukur Utilisasi Ruang Cetak (Printer Utilization)</h3></summary>
  <p><strong>Catatan:</strong> Memantau seberapa aktif aset mesin bekerja setiap bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase utilisasi dari jam tersedia [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Printer yang menyala $120\text{ jam/bulan}$ dari kapasitas $240\text{ jam}$ tersedia memiliki utilisasi $50\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$U = H_{\text{cetak}} / H_{\text{tersedia}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan benda kecil dalam satu meja (<em>batching</em>) untuk mengurangi jeda pemanasan ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utilisasi $180$ jam dari $240$ jam $= 75\%$ (sehat, menyisakan $25\%$ cadangan mendesak) [S2]. Latihan: hitung utilisasi bila cetak $96$ jam dari $240$ jam tersedia (jawaban: $40\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penjadwalan <em>farm</em> besar.</p>
  <h4>Keterkaitan</h4>
  <p>Penopang keputusan tambah mesin.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli printer ke-2 saat utilisasi printer ke-1 baru $25\%$.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Lembar Harga Pokok 1 Halaman</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh angka biaya dalam satu tabel sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan total biaya akhir dari 4 komponen [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Empat komponen: `Bahan`, `Jam Mesin`, `Kerja Post-Processing`, dan `Faktor Gagal`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{jual\_dasar}} = c_{\text{efektif}} \times (1 + m_{\text{margin}})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan dalam spreadsheet template agar perhitungan cepat dan konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bahan Rp 25 rb + mesin Rp 15 rb + <em>post</em> Rp 32 rb = Rp 72 rb; dibagi $0{,}9$ (gagal $10\%$) = Rp 80 rb/unit [S2]. Latihan: tambahkan margin $25\%$ ke biaya efektif Rp 80 rb (jawaban: Rp 100 rb/unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar kalkulasi sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan waktu <em>post-processing</em> saat menagih biaya ke proyek internal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Keselamatan Kerja, Ventilasi, dan Limbah AM</h2></summary>
<p><strong>Catatan:</strong> Mengelola risiko panas, partikel halus, resin cair, dan serbuk logam secara bertanggung jawab.</p>
  <details>
  <summary><h3>A. Emisi Uap (VOC) dan Partikel Halus (UFP) Saat Cetak</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kualitas udara ruangan kerja bagi printer polimer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan pergantian udara ruangan (<em>ACH</em>) dasar [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pelelehan filamen (terutama ABS/ASA) melepaskan bau styrene/VOC dan partikel ultra-halus. Gunakan <em>enclosure</em> berfilter HEPA + karbon aktif dan ventilasi udara segar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q_{\text{udara}} = V_{\text{ruang}} \times \text{ACH}$ ($\text{m}^3/\text{jam}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hindari tidur atau makan di ruangan tertutup tempat printer ABS bekerja penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruang kerja $4 \times 4 \times 3 = 48\text{ m}^3$ dengan target 6 <em>ACH</em> butuh aliran udara $288\text{ m}^3/\text{jam}$ [S2]. Latihan: hitung aliran udara untuk ruang $5 \times 4 \times 3 = 60\text{ m}^3$ pada 5 <em>ACH</em> (jawaban: $300\text{ m}^3/\text{jam}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar higiene industri penuh berada di rumpun K3.</p>
  <h4>Keterkaitan</h4>
  <p>Keselamatan ruang kerja pemula.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh 5 printer ABS di dalam kamar tidur tanpa ventilasi.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Aman Resin Fotopolimer (VPP)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah iritasi kulit dan reaksi alergi sensitivitas jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kelengkapan APD penanganan resin cair [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Resin belum mengeras bersifat iritan kuat: wajib memakai <strong>sarung tangan nitril</strong> (bukan lateks tipis), kacamata pengaman, dan masker uap organik saat menuang atau mencuci.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan APD $= N_{\text{dipakai}} / 3 \times 100\%$ (wajib $100\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan pernah membuang resin cair atau air/IPA bekas cuci ke saluran air umum. 2. Jemur hingga padat penuh sebelum dibuang sesuai aturan limbah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan ketiga APD utama ($3/3 = 100\%$) melindungi kulit dari kontak langsung [S2]. Latihan: bila hanya memakai sarung tangan tanpa kacamata dan masker, berapa persen kepatuhannya? (jawaban: $33{,}3\%$; tidak aman).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan limbah B3 mengikuti regulasi lingkungan setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Kewajiban dasar VPP.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyentuh benda resin basah langsung dengan tangan telanjang.</p>
  </details>
  <details>
  <summary><h3>C. Risiko Suhu Tinggi dan Bahaya Listrik Printer</h3></summary>
  <p><strong>Catatan:</strong> Mencegah luka bakar nosel ($200\text{–}300\,^\circ\text{C}$) dan korsleting konektor pemanas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung margin arus catu daya (<em>power supply</em>) printer [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Jauhkan jari dan rambut dari nosel/meja panas serta periksa kekencangan terminal kabel pemanas setiap beberapa bulan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin daya $= (P_{\text{PSU}} - P_{\text{beban}}) / P_{\text{PSU}} \times 100\%$ (target $\ge 20\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan sakelar <em>thermal runaway protection</em> aktif di firmware mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Catu daya $350\text{ W}$ menanggung beban puncak $260\text{ W}$ $\to$ margin $= 90/350 = 25{,}7\%$ (aman) [S2]. Latihan: hitung margin daya PSU $300\text{ W}$ pada beban $270\text{ W}$ (jawaban: $10\%$; terlalu tipis).</p>
  <h4>Batas Cakupan</h4>
  <p>Instalasi listrik gedung berada di Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Keamanan perangkat keras.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan benda plastik mudah terbakar menempel di kabel pemanas meja.</p>
  </details>
  <details>
  <summary><h3>D. Pengenalan Risiko Serbuk Logam dan PBF</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan printer logam industri tidak boleh ditaruh di ruang biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih ukuran partikel debu terhirup vs serbuk PBF [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Serbuk halus logam berukuran $15\text{–}45\,\mu\text{m}$ dapat tersuspensi di udara dan sebagian (titanium/aluminium) mudah meledak jika terkena percikan statis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan syarat ruang PBF $= N_{\text{terpenuhi}} / 4 \times 100\%$ (ventilasi, <em>grounding</em>, <em>wet vac</em>, APD) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan hanya penyedot debu khusus tahan ledak/basah (<em>explosion-proof/wet separator</em>) untuk serbuk logam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 4 pengaman wajib aktif ($100\%$) sebelum membuka ruang cetak logam [S2]. Latihan: bila 3/4 aktif, apakah aman dioperasikan? (jawaban: tidak, $75\%$; harus $100\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Metalurgi serbuk penuh berada di rumpun Material.</p>
  <h4>Keterkaitan</h4>
  <p>Kesadaran keselamatan dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyedot tumpahan serbuk aluminium memakai penyedot debu rumah tangga.</p>
  </details>
  <details>
  <summary><h3>E. Pengurangan Limbah Plastik dan Penyortiran Gagal Cetak</h3></summary>
  <p><strong>Catatan:</strong> Mencatat rasio sampah plastik agar operasi makin hemat dan ramah lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase limbah cetakan bulanan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pisahkan sisa gagal cetak dan <em>support</em> berdasarkan jenis polimer (PLA vs PETG vs ABS) agar lebih mudah didaur ulang di fasilitas pengolahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio limbah $= (m_{\text{gagal}} + m_{\text{sup}}) / m_{\text{total}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Targetkan rasio limbah total $&lt; 15\%$ setelah masa belajar bulan pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $2.000\text{ g}$ filamen bulan ini, $180\text{ g}$ gagal dan $100\text{ g}$ <em>support</em> $\to$ rasio limbah $= 280/2.000 = 14\%$ [S2]. Latihan: bila limbah total $450\text{ g}$ dari $2.500\text{ g}$, hitung persennya (jawaban: $18\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mesin <em>extruder</em> daur ulang filamen.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur seluruh potongan PLA dan ABS ke satu kotak tak berlabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Troubleshooting 10 Masalah Cetak Paling Umum</h2></summary>
<p><strong>Catatan:</strong> Mengatasi kendala pemula secara sistematis dengan mengubah satu parameter per uji.</p>
  <details>
  <summary><h3>A. Warping (Sudut Terangkat dari Meja)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi tarikan penyusutan termal pada lapisan bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persen penyusutan termal sederhana benda panjang [S2].</p>
  <h4>Poin bahasan</h4>
  <p><em>Warping</em> terjadi saat lapisan atas mendingin dan menyusut sementara sudut bawah dingin lebih cepat. Gunakan <em>brim</em>, meja bersih/hangat, dan hindari angin AC langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta L = \alpha \cdot L \cdot \Delta T$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan <em>brim</em> 5–8 mm di <em>slicer</em>. 2. Naikkan suhu meja sedikit ($+5\,^\circ\text{C}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Benda sepanjang $200\text{ mm}$ ($\alpha \approx 7\times 10^{-5}/^\circ\text{C}$) mendingin $50\,^\circ\text{C}$ menyusut $\approx 0{,}7\text{ mm}$ [S2]. Latihan: hitung susut benda $100\text{ mm}$ pada $\alpha = 7\times 10^{-5}$ dan $\Delta T = 40\,^\circ\text{C}$ (jawaban: $\approx 0{,}28\text{ mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada cetak FDM dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Penyelamat gagal cetak #1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengipas ruangan dengan kipas angin besar saat mencetak ABS.</p>
  </details>
  <details>
  <summary><h3>B. Stringing (Serabut Halus Seperti Jaring Laba-laba)</h3></summary>
  <p><strong>Catatan:</strong> Menyetel jarak dan kecepatan <em>retraction</em> serta suhu nosel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase penurunan cacat setelah uji menara suhu [S2].</p>
  <h4>Poin bahasan</h4>
  <p><em>Stringing</em> muncul saat plastik cair menetes ketika nosel melompati ruang kosong. Turunkan suhu sedikit ($-5\text{–}10\,^\circ\text{C}$) dan aktifkan <em>retraction</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan cacat $= (n_{\text{lama}} - n_{\text{baru}}) / n_{\text{lama}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Keringkan filamen lembap dulu sebelum menaikkan <em>retraction</em> berlebihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan suhu dari $215\,^\circ\text{C}$ ke $200\,^\circ\text{C}$ mengurangi serabut dari 20 helai menjadi 2 helai ($90\%$ bersih) [S2]. Latihan: hitung persen turun jika dari 16 helai menjadi 4 helai (jawaban: $75\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan tuning <em>input shaper</em> lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Keterampilan dasar wajib.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel <em>retraction</em> terlalu panjang sehingga nosel macet (<em>heat creep</em>).</p>
  </details>
  <details>
  <summary><h3>C. Under-Extrusion dan Nosel Tersumbat (Clogging)</h3></summary>
  <p><strong>Catatan:</strong> Menangani dinding berlubang atau lapisan rapuh akibat aliran kurang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat kalibrasi <em>E-steps</em> ekstruder [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tandai filamen 100 mm sebelum masuk ekstruder, perintahkan keluar 100 mm; bila hanya masuk 90 mm berarti terjadi <em>under-extrusion</em> $10\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{E-steps}_{\text{baru}} = \text{E-steps}_{\text{lama}} \times (100 / L_{\text{aktual}})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ada debu hangus di nosel (<em>cold pull</em>). 2. Kalibrasi <em>E-steps</em> sekali saja saat ganti <em>drive gear</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika `E-steps` lama $= 93$ dan yang tertarik hanya $93\text{ mm}$ dari perintah $100\text{ mm}$, maka `E-steps` baru $= 93 \times (100/93) = 100$ [S2]. Latihan: hitung `E-steps` baru bila lama $= 100$ dan panjang tertarik $80\text{ mm}$ (jawaban: $125$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk ekstruder mekanis standar.</p>
  <h4>Keterkaitan</h4>
  <p>Perbaikan kualitas dinding.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan <em>flow rate</em> ke $150\%$ untuk menutupi nosel yang kotor tersumbat.</p>
  </details>
  <details>
  <summary><h3>D. Layer Shifting dan Filamen Lembap</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sabuk kendur dari gelembung uap air di dalam plastik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ketegangan dan kelembapan penyimpanan filamen [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran mendadak sumbu X/Y (<em>layer shift</em>) biasanya disebabkan sabuk longgar atau kecepatan terlalu tinggi; bunyi 'pletok' dan permukaan kasar menandakan filamen lembap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persen kelembapan ruang simpan target $\le 20\text{–}30\%\text{ RH}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan gulungan terbuka dalam kotak kedap berisi <em>silica gel</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan <em>RH</em> kotak dari $65\%$ ke $25\%$ memangkas kelembapan udara sebesar $40$ poin persentase [S2]. Latihan: bila berat gulungan lembap turun dari $1.005\text{ g}$ ke $1.000\text{ g}$ setelah dikeringkan, berapa gram air yang keluar? (jawaban: $5\text{ g}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeliharaan sabuk merujuk manual mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Diagnosis cepat pemula.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan gulungan PETG/Nilon terbuka di ruang hujan selama 3 bulan.</p>
  </details>
  <details>
  <summary><h3>E. Metode Ilmiah: Ubah Satu Variabel per Uji</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kebingungan saat menyetel profil printer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah kombinasi uji yang efisien [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Mengubah suhu, kecepatan, dan <em>retraction</em> sekaligus membuat Anda tak tahu variabel mana yang memperbaiki atau merusak hasil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji terisolasi $= N_{\text{param}}$ uji berurutan dibanding $k^{N}$ kombinasi acak [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cetak kubus kalibrasi kecil ($20\times 20\times 20\text{ mm}$) yang hanya butuh 20 menit per uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menguji 3 parameter secara terpisah (3 tingkat tiap param) dengan kubus kecil butuh $3 \times 20 = 60$ menit dibanding $3^3 = 27$ cetak penuh [S2]. Latihan: berapa menit total untuk 4 uji kubus kalibrasi @15 menit? (jawaban: $60$ menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas <em>Design of Experiments</em> penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci belajar cepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah 6 angka pengaturan sekaligus lalu heran hasil makin buruk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Mini — Dari Ide hingga Benda Jadi</h2></summary>
<p><strong>Catatan:</strong> Menelusuri 1 proyek nyata <em>braket sensor</em> mulai dari pengukuran hingga verifikasi dimensi.</p>
  <details>
  <summary><h3>A. Kebutuhan dan Sketsa Awal Braket Sensor</h3></summary>
  <p><strong>Catatan:</strong> Mengukur lubang baut dan jarak pasang memakai jangka sorong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung margin dimensi braket dengan <em>clearance</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sebuah pabrik butuh dudukan sensor kecil untuk pompa air pendingin; jarak antar-baut $40{,}0\text{ mm}$, diameter baut M4 ($4{,}0\text{ mm}$), dipilih lubang CAD $4{,}4\text{ mm}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio celah $= (4{,}4 - 4{,}0) / 4{,}0 = +10\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur komponen fisik nyata minimal 2 kali. 2. Rancang ketebalan dinding $3{,}0\text{ mm}$ dan <em>chamfer</em> $45^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan dinding $3{,}0\text{ mm}$ dan nosel $0{,}4\text{ mm}$, desain ini memuat $7{,}5$ garis (<em>dibulatkan penuh solid</em> dengan 4 dinding luar) [S2]. Latihan: hitung diameter lubang CAD untuk baut M6 ($6{,}0\text{ mm}$) dengan celah $+0{,}4\text{ mm}$ (jawaban: $6{,}4\text{ mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh rekayasa sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak baut hanya menggunakan penggaris sekolah plastik melengkung.</p>
  </details>
  <details>
  <summary><h3>B. Slicing, Orientasi, dan Estimasi Biaya Braket</h3></summary>
  <p><strong>Catatan:</strong> Memilih bahan PETG agar tahan percikan air dan suhu area pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya akhir cetak 1 buah braket [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Orientasi diletakkan mendatar agar gaya baut bekerja pada bidang XY kuat, $h=0{,}2\text{ mm}$, 4 dinding, $25\%$ <em>infill</em>, tanpa <em>support</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi $= 40\text{ g}$ (Rp 16 rb) + 2 jam mesin (Rp 8 rb) + <em>post</em> 0,2 jam (Rp 10 rb) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi tab <em>Preview</em> sebelum menyimpan G-code.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Total biaya $= 16 + 8 + 10 = \text{Rp } 34.000$/buah dibanding pesan bubut aluminium Rp 350.000 (hemat $90{,}3\%$) [S2]. Latihan: hitung penghematan untuk 4 buah braket (jawaban: $4 \times 316.000 = \text{Rp } 1.264.000$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menerapkan Bab 6 &amp; 11.</p>
  <h4>Keterkaitan</h4>
  <p>Bukti efisiensi aplikasi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai PLA biasa di sebelah pompa panas lembap.</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan Dimensi Pasca-Cetak (QC Sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ukuran aktual cetak terhadap model CAD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat dimensi persen hasil ukur jangka sorong [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran aktual menunjukkan jarak lubang $39{,}9\text{ mm}$ (target $40{,}0\text{ mm}$) dan lubang baut $4{,}3\text{ mm}$ (target $4{,}4\text{ mm}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat $= |x_{\text{aktual}} - x_{\text{CAD}}|$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kecocokan fisik (<em>fit-check</em>) langsung pada baut M4 sebelum dikirim ke area pompa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selisih jarak lubang $-0{,}1\text{ mm}$ ($0{,}25\%$) masih jauh di dalam toleransi FDM $\pm 0{,}2\text{ mm}$ [S2]. Latihan: hitung selisih persen bila tinggi aktual $20{,}1\text{ mm}$ dari target $20{,}0\text{ mm}$ (jawaban: $+0{,}5\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan uji CMM metrologi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Disiplin verifikasi akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasang benda cetak ke lapangan tanpa mengecek kecocokan lubang baut.</p>
  </details>
  <details>
  <summary><h3>D. Pelajaran Iterasi Desain Versi 2 (v2)</h3></summary>
  <p><strong>Catatan:</strong> Menambah tulang pengaku (<em>rib</em>) ringan setelah uji getaran pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kenaikan kekakuan relatif dibanding tambahan massa [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Uji coba lapangan menunjukkan sedikit getaran pada lengan braket; versi 2 menambahkan <em>rib</em> segitiga setipis $2\text{ mm}$ yang hanya menambah massa $4\text{ g}$ ($+10\%$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persen tambah massa $= 4 / 40 \times 100\% = +10\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Arsipkan file `Braket_v2.3mf` beserta catatan alasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tambahan 4 gram hanya menambah biaya bahan $\approx \text{Rp } 1.600$/buah namun memperkokoh posisi sensor [S2]. Latihan: bila massa berubah dari 50 g menjadi 55 g, hitung persen kenaikannya (jawaban: $+10\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan keunggulan iterasi cepat AM.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori ke praktik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain terlalu tebal masif sejak awal tanpa uji lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Rekap Perbandingan AM vs CNC pada Kasus Braket</h3></summary>
  <p><strong>Catatan:</strong> Menutup studi kasus dengan ringkasan waktu dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio kecepatan waktu tunggu AM vs CNC luar [S2].</p>
  <h4>Poin bahasan</h4>
  <p>AM tuntas dari sketsa hingga terpasang dalam <strong>1 hari kerja</strong> (biaya Rp 34 rb), sedangkan pesanan CNC bengkel luar memakan <strong>7 hari</strong> (biaya Rp 350 rb).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio waktu $= 7/1 = 7\times$ lebih cepat [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan studi kasus kecil seperti ini untuk meyakinkan manajemen berinvestasi alat dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu turun $6/7 = 85{,}7\%$ dan biaya turun $90{,}3\%$ [S2]. Latihan: hitung persen hemat waktu bila turun dari 10 hari menjadi 2 hari (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berarti AM menggantikan CNC untuk beban logam berat.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis praktis Buku 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pencatatan hasil nyata pada proyek pertama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Memilih Printer 3D Pertama untuk Pemula &amp; Bengkel</h2></summary>
<p><strong>Catatan:</strong> Menilai kebutuhan, anggaran, dan dukungan suku cadang sebelum membeli mesin.</p>
  <details>
  <summary><h3>A. Lima Kriteria Utama Memilih Mesin Pertama</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah beli mesin sulit dirawat hanya karena harga termurah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor berbobot untuk membandingkan 2 kandidat mesin [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Lima kriteria: keandalan/<em>auto-leveling</em>, ukuran meja bangun, dukungan bahan, ketersediaan suku cadang lokal, dan komunitas/dokumentasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor $= \sum (w_i \times s_i)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Utamakan fitur <em>auto-bed leveling</em> dan <em>thermal runaway protection</em> bagi pemula.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin A (skor 85) lebih tinggi dari Mesin B (skor 70) berkat suku cadang lokal dan <em>auto-leveling</em> [S2]. Latihan: hitung rata-rata sederhana dari nilai 4 kriteria: 80, 90, 70, 80 (jawaban: $80$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas rekomendasi merek dagang spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan pembelian objektif.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli mesin rakitan tanpa pengaman termal demi hemat Rp 500 ribu.</p>
  </details>
  <details>
  <summary><h3>B. Anggaran Total Paket Pemula (Bukan Hanya Mesin)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan biaya filamen awal, perkakas, dan kotak simpan kedap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase biaya aksesori terhadap total anggaran [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pemula sering menghabiskan 100% anggaran pada bodi printer lalu lupa membeli jangka sorong, tang potong rata, alkohol pembersih, dan <em>dry box</em> filamen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi aksesori $= C_{\text{aks}} / C_{\text{total}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sisihkan $20\text{–}25\%$ anggaran untuk filamen awal dan perkakas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Anggaran Rp 10 jt: mesin Rp 7,5 jt ($75\%$) + filamen Rp 1 jt ($10\%$) + perkakas/<em>dry box</em> Rp 1,5 jt ($15\%$) [S2]. Latihan: berapa rupiah porsi aksesori $25\%$ dari anggaran Rp 8 jt? (jawaban: Rp 2 jt).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka ilustrasi perencanaan.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan TCO ringan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu 2 minggu lagi untuk mulai mencetak hanya karena lupa membeli filamen.</p>
  </details>
  <details>
  <summary><h3>C. Perawatan Rutin Ringan Printer Pemula</h3></summary>
  <p><strong>Catatan:</strong> Menjaga presisi mesin lewat pembersihan mingguan 10 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kepatuhan jadwal perawatan dasar mesin [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Bersihkan permukaan meja, cek ketegangan sabuk, lumasi rel/batang ulir tiap bulan, dan ganti nosel kuningan bila mulai aus (khususnya setelah mencetak bahan abrasif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan $= N_{\text{cek\_selesai}} / N_{\text{jadwal}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat tanggal ganti nosel di stiker samping rangka printer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 12 jadwal pelumasan bulanan, 11 tuntas tepat waktu ($91{,}7\%$) [S2]. Latihan: bila 10 dari 12 selesai, hitung persennya (jawaban: $83{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan perbaikan <em>mainboard</em> elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga <em>First-Time Print Success Rate</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak pernah membersihkan debu kipas pendingin hingga terjadi <em>heat creep</em>.</p>
  </details>
  <details>
  <summary><h3>D. Mengelola Koleksi Filamen &amp; Ruang Simpan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga bahan tetap kering dan rapi siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya stok minimum filamen bulanan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Simpan stok secukupnya (2–4 gulungan bahan favorit) dalam kotak kedap udara + <em>silica gel</em> agar modal tidak tertahan pada warna langka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai stok $= \sum (N_i \times c_i)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis tanggal buka kemasan plastik pada label gulungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Stok 3 PLA (@Rp 200 rb) + 2 PETG (@Rp 250 rb) $= \text{Rp } 1{,}1$ jt [S2]. Latihan: hitung nilai stok 4 gulungan @Rp 225 rb (jawaban: Rp 900 rb).</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen sederhana bengkel.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah lembap Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli 20 warna sekaligus lalu dibiarkan terbuka di ruangan lembap.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Saatnya Naik Kelas ke Mesin Industri?</h3></summary>
  <p><strong>Catatan:</strong> Mengenali 3 tanda bahwa printer desktop pemula sudah mencapai batasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kesiapan naik kelas dari 3 indikator [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga tanda: (1) utilisasi $&gt;80\%$ konsisten 3 bulan, (2) sering menolak permintaan karena ukuran meja atau suhu kurang, (3) butuh sertifikasi material logam/rekayasa tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator $= N_{\text{tanda}} / 3 \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pertimbangkan memakai jasa cetak industri dulu sebelum membeli mesin miliaran rupiah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Muncul 3/3 tanda ($100\%$) $\to$ waktunya menyusun kajian <em>business case</em> mesin kelas menengah [S2]. Latihan: bila baru 1 tanda muncul, berapa persennya? (jawaban: $33{,}3\%$; belum perlu beli baru).</p>
  <h4>Batas Cakupan</h4>
  <p>Jembatan ke Buku 12–16.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli mesin industri raksasa sebelum permintaan internal stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Metrik Kualitas dan Evaluasi Program Belajar AM</h2></summary>
<p><strong>Catatan:</strong> Menilai kemajuan keterampilan dan konsistensi hasil selama 90 hari pertama.</p>
  <details>
  <summary><h3>A. Melacak First-Time Success Rate Selama 3 Bulan</h3></summary>
  <p><strong>Catatan:</strong> Melihat peningkatan keterampilan secara nyata lewat data sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kenaikan persen keberhasilan cetak [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pada bulan pertama, tingkat sukses umumnya $60\text{–}70\%$; setelah menguasai <em>leveling</em> dan <em>slicer</em>, target sehatnya naik ke $\ge 90\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan $= S_{\text{bln3}} - S_{\text{bln1}}$ poin persen [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat tiap cetakan di log 1 baris (`Tanggal, File, Bahan, Hasil OK/Gagal, Alasan`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sukses naik dari $65\%$ (bln 1) ke $92\%$ (bln 3) $\to$ naik $+27$ poin persen [S2]. Latihan: hitung kenaikan bila dari $70\%$ naik ke $90\%$ (jawaban: $+20$ poin persen).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan SPC industri penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengukur kemajuan belajar.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti mencoba setelah 3 cetakan pertama gagal.</p>
  </details>
  <details>
  <summary><h3>B. Melacak Rata-Rata Galat Dimensi pada Kubus Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan printer tetap presisi sepanjang waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung akurasi rata-rata 3 sumbu X, Y, dan Z [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Ukur kubus $20{,}0\text{ mm}$ di sumbu X, Y, dan Z sebulan sekali untuk mendeteksi kendurnya sabuk lebih awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat rata-rata $= (|x-20| + |y-20| + |z-20|) / 3$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan rahang jangka sorong tidak menekan plastik terlalu keras saat mengukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil ukur `20,1; 19,9; 20,0 mm` memberi galat rata-rata $(0{,}1+0{,}1+0)/3 \approx 0{,}067\text{ mm}$ [S2]. Latihan: hitung galat rata-rata untuk `20,2; 19,8; 20,2 mm` (jawaban: $0{,}20\text{ mm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Metrologi dasar pemula.</p>
  <h4>Keterkaitan</h4>
  <p>Pendamping perawatan Bab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur kubus panas sebelum suhu benda turun ke ruang.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Rasio Penghematan Proyek Internal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan manfaat nyata keberadaan printer 3D kepada manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total rupiah dihemat selama 1 kuartal [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Catat setiap <em>jig</em>, <em>spacer</em>, atau <em>prototipe</em> yang berhasil dibuat sendiri dibanding estimasi beli/pesan luar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total hemat $= \sum (C_{\text{luar}} - C_{\text{AM}})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan 2 foto hasil paling berguna dalam rapat kuartalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima belas <em>jig</em>/prototipe dengan rata-rata hemat Rp 400 rb/buah menghemat Rp 6 jt/kuartal (Rp 24 jt/thn) [S2]. Latihan: berapa lama <em>payback</em> printer Rp 12 jt jika hemat Rp 2 jt/bulan? (jawaban: $6$ bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Kalkulator sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Bukti nilai bengkel.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencetak gantungan kunci hiasan di printer kantor.</p>
  </details>
  <details>
  <summary><h3>D. Scorecard Keterampilan 6 Langkah Alur AM</h3></summary>
  <p><strong>Catatan:</strong> Menguji penguasaan pribadi dari CAD hingga <em>post-processing</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor penguasaan alur kerja utuh [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Enam tahap: (1) CAD <em>watertight</em>, (2) ekspor 3MF/STL <em>binary</em>, (3) <em>slicing</em> &amp; orientasi, (4) <em>leveling</em> &amp; cetak, (5) <em>post-processing</em> aman, (6) QC dimensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor $= (\text{Tahap Mahir} / 6) \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fokus latihan 1 minggu pada tahap dengan skor terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mahir di 5 dari 6 tahap memberi skor $83{,}3\%$ [S1]. Latihan: bila 6/6 mahir, berapa persen skornya? (jawaban: $100\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan evaluasi diri.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mahir mengunduh file orang lain tanpa belajar memodelkan sendiri.</p>
  </details>
  <details>
  <summary><h3>E. Menjaga Arsip Digital Versi File (Naming Convention)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan file v1/v2 mudah ditemukan kembali 6 bulan kemudian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat keteraturan folder proyek [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Format baku: `[Proyek]_[Bagian]_[Versi]_[Bahan].3mf` mencegah salah cetak versi lama yang sudah dibatalkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan nama $= N_{\text{baku}} / N_{\text{total}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindahkan file lama ke subfolder `Archive` begitu versi baru disahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 file proyek, 19 mengikuti format baku ($95\%$) [S2]. Latihan: bila 16 dari 20 baku, hitung persennya (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kerapian arsip rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari cetak ulang sia-sia.</p>
  <h4>Kesalahan umum</h4>
  <p>Menamai semua file `final_revisi_fix_banget.stl`.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Templat Praktis Pemula (Siap Pakai)</h2></summary>
<p><strong>Catatan:</strong> Menyediakan 5 templat ringkas agar pembaca langsung menerapkan teori ke meja cetak.</p>
  <details>
  <summary><h3>A. Templat Checklist Desain Ramah Cetak (DfAM Pemula)</h3></summary>
  <p><strong>Catatan:</strong> Lima periksa cepat sebelum mengekspor model CAD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan 5 butir periksa desain [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Cek: (1) <em>watertight manifold</em>, (2) dinding $\ge 2\times d_{\text{nozzle}}$, (3) sudut <em>overhang</em> $\le 45^\circ$, (4) <em>clearance</em> lubang $\ge 0{,}2\text{ mm}$, (5) satuan `mm`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor $= N_{\text{lulus}} / 5 \times 100\%$ (target $100\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempelkan daftar ini di sisi monitor CAD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model lulus 5/5 cek ($100\%$) siap diekspor ke <em>slicer</em> [S2]. Latihan: bila baru 4/5 lulus, berapa persen kesiapannya? (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Versi pemula.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengekspor tanpa mengecek celah baut.</p>
  </details>
  <details>
  <summary><h3>B. Templat Lembar Resep Slicer (Print Profile Card)</h3></summary>
  <p><strong>Catatan:</strong> Kartu 6 parameter untuk mengulang cetakan terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kelengkapan kartu resep bahan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Isi: `Bahan/Merek`, `Layer Height`, `Suhu Nosel/Meja`, `Dinding/Infill`, `Kecepatan`, dan `Support/Brim`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan $= N_{\text{terisi}} / 6 \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan satu kartu per gulungan merek baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kartu lengkap 6/6 ($100\%$) memangkas uji coba ulang saat ganti gulungan [S2]. Latihan: bila 5/6 terisi, berapa persennya? (jawaban: $83{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun pustaka resep.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ulang <em>slicer</em> dari ingatan setiap bulan.</p>
  </details>
  <details>
  <summary><h3>C. Templat Log Pencetakan &amp; Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Buku harian sederhana untuk menaikkan tingkat sukses cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase sukses dari 10 baris log terakhir [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: `Tanggal`, `Nama File`, `Bahan (g)`, `Durasi (jam)`, `Status (OK/Gagal)`, `Catatan Penyebab`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sukses $= N_{\text{OK}} / 10 \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau ulang tiap akhir bulan untuk mencari penyebab gagal paling sering.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10 baris terakhir terdapat 9 OK dan 1 gagal ($90\%$ sukses) [S2]. Latihan: bila 8 OK dari 10, hitung persennya (jawaban: $80\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi Bab 13 &amp; 16.</p>
  <h4>Keterkaitan</h4>
  <p>Alat kendali mutu sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mencatat alasan gagal sehingga kesalahan sama terulang.</p>
  </details>
  <details>
  <summary><h3>D. Templat Kalkulator Biaya 1 Benda (Excel/Kertas)</h3></summary>
  <p><strong>Catatan:</strong> Empat baris hitung cepat sebelum mencetak pesanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total akhir termasuk <em>scrap factor</em> [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Baris: `Bahan (g × Rp/g)`, `Mesin (jam × Rp/jam)`, `Post-processing (jam × Rp/jam)`, `Total ÷ (1 - Scrap%)`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total akhir $= (C_1 + C_2 + C_3) / (1 - r)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perbarui harga per gram saat membeli gulungan baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jumlah 3 baris Rp 45 rb dengan <em>scrap</em> $10\%$ memberi Rp 50 rb/unit [S2]. Latihan: hitung total akhir bila jumlah 3 baris Rp 72 rb dan <em>scrap</em> $10\%$ (jawaban: Rp 80 rb/unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Transparansi biaya proyek.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan biaya gagal cetak.</p>
  </details>
  <details>
  <summary><h3>E. Templat Inspeksi Keamanan Ruang Cetak</h3></summary>
  <p><strong>Catatan:</strong> Enam cek keselamatan bulanan ruang <em>3D printing</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor keselamatan ruang kerja [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Enam cek: ventilasi/filter aktif, area bebas bahan mudah terbakar, APAR/detektor asap dekat, APD nitril (bila VPP), kabel daya kencang, dan wadah limbah terpilah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor $= N_{\text{aman}} / 6 \times 100\%$ (target $100\%$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau tiap tanggal 1 bersama penanggung jawab bengkel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruang kerja memenuhi 6/6 cek ($100\%$) [S2]. Latihan: bila 5/6 aman, berapa persen skornya? (jawaban: $83{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga operasi aman.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tumpukan karton di dekat unit catu daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Navigasi Seri, dan Daftar Rujukan</h2></summary>
<p><strong>Catatan:</strong> Merangkum jalur belajar lanjutan dari pemula menuju penguasaan teknologi AM spesifik.</p>
  <details>
  <summary><h3>A. Peta Belajar 30 Hari Pertama untuk Pemula</h3></summary>
  <p><strong>Catatan:</strong> Memecah penguasaan Buku 11 menjadi 4 target mingguan ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung proporsi praktik vs teori 30 hari [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Minggu 1: pahami 7 kelas &amp; pasang printer/uji kubus; Minggu 2: CAD sederhana &amp; ekspor; Minggu 3: <em>slicing</em>, orientasi, <em>support</em>; Minggu 4: cetak proyek nyata (<em>braket/jig</em>) + <em>post-processing</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi praktik $= 3/4 = 75\%$ waktu belajar [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cetak minimal 1 benda berguna tiap minggu untuk menjaga semangat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga minggu praktik penuh dari 4 minggu memberi rasio $75\%$ praktik langsung [S2]. Latihan: bila total 40 jam belajar dan $75\%$ praktik, berapa jam di depan mesin? (jawaban: $30$ jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan belajar mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup praktis Buku 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menonton video tutorial berbulan-bulan tanpa pernah mencetak satu kubus pun.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Prinsip Emas Memilih AM Secara Bijak</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kapan AM menang dan kapan harus beralih ke proses lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek 3 syarat kelayakan AM pada proyek baru [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga syarat: (1) geometri kompleks atau kustomisasi tinggi, (2) volume kecil–menengah di bawah titik impas cetakan, dan (3) sifat mekanis lapisan memenuhi fungsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor cocok $= N_{\text{syarat}} / 3 \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan paksakan AM bila CNC atau lembaran potong lebih murah dan lebih kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek <em>braket</em> prototipe memenuhi 3/3 syarat ($100\%$) [S2]. Latihan: bila hanya memenuhi 1/3 syarat, berapa persen kecocokannya? (jawaban: $33{,}3\%$; pertimbangkan proses konvensional).</p>
  <h4>Batas Cakupan</h4>
  <p>Pola pikir rekayasa matang.</p>
  <h4>Keterkaitan</h4>
  <p>Inti filosofi Buku 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua masalah bengkel harus diselesaikan dengan pencetakan 3D.</p>
  </details>
  <details>
  <summary><h3>C. Navigasi Lanjutan ke Buku 12–16 dan Rumpun Lain</h3></summary>
  <p><strong>Catatan:</strong> Memilih bacaan spesifik setelah lulus pengantar Buku 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan kebutuhan teknologi mendalam ke buku yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Lanjutkan ke <strong>Buku 12–16</strong> untuk pendalaman masing-masing teknologi AM (MEX/FDM, VPP/SLA, PBF/SLS/LPBF, BJT/DED, dan DfAM lanjut); rujuk <strong>rumpun Metalurgi Serbuk</strong> untuk fisika <em>sintering</em> penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekosistem: 1 buku pengantar + 5 buku lanjutan $= 6$ buku saling terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih buku lanjutan sesuai mesin yang Anda operasikan di kampus atau pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 6 buku AM, menyelesaikan 1 buku per bulan menuntaskan seluruh seri dalam $6$ bulan [S1, S2]. Latihan: bila waktu baca 2 jam/hari selama 30 hari, berapa jam dialokasikan untuk 1 buku? (jawaban: $60$ jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas cakupan bersih.</p>
  <h4>Keterkaitan</h4>
  <p>Peta jalan literasi AM.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari tabel parameter laser logam LPBF di buku pengantar pemula.</p>
  </details>
  <details>
  <summary><h3>D. Masa Depan Singkat AM (Multi-Material &amp; Keberlanjutan)</h3></summary>
  <p><strong>Catatan:</strong> Melihat arah berkembangnya standar format dan bahan ramah lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tren penurunan limbah berkat optimasi <em>lattice</em> [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Struktur kisi (<em>lattice</em>) dan format <strong>3MF/AMF</strong> membuka jalan bagi komponen makin ringan (hemat bahan &amp; energi) serta produksi terlokalisasi dekat pengguna akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hemat massa $= (m_{\text{solid}} - m_{\text{lattice}}) / m_{\text{solid}} \times 100\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ikuti pembaruan berkala standar ISO/ASTM setiap beberapa tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah blok padat $500\text{ g}$ menjadi struktur kisi $300\text{ g}$ menghemat $40\%$ massa bahan [S2]. Latihan: hitung persen hemat bila $800\text{ g}$ diringankan menjadi $520\text{ g}$ (jawaban: $35\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Gambaran umum, bukan riset frontier.</p>
  <h4>Keterkaitan</h4>
  <p>Wawasan penutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan potensi penghematan berat komponen dalam desain.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Rujukan Kunci dan Penutup</h3></summary>
  <p><strong>Catatan:</strong> Merangkum standar resmi dan buku teks primer Buku 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi edisi, tahun, dan peran tiap sumber utama [S1–S3].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga rujukan utama: `[S1]` <strong>ISO/ASTM 52900:2021</strong> (ed. 2, Nov 2021, menggantikan ed. 1 `2015` — terminologi &amp; 7 kelas resmi AM; status `[PERLU VERIFIKASI edisi]` telah tuntas!), `[S2]` <strong>Gibson, I., Rosen, D., Stucker, B., &amp; Khorasani, M. (2021)</strong> (<em>Additive Manufacturing Technologies</em>, ed. 3, Springer, ISBN `978-3-030-56129-1`), dan `[S3]` <strong>ISO/ASTM 52915</strong> (spesifikasi format <em>AMF</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validitas pustaka primer $= 3/3 = 100\%$ terverifikasi mutakhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan dokumen spesifikasi pabrik merujuk `ISO/ASTM 52900:2021` (bukan 2015).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua dari 3 rujukan adalah standar internasional resmi ISO/ASTM ($66{,}7\%$) dan 1 buku teks akademik utama ($33{,}3\%$) [S1–S3]. Latihan: bila ditambah 1 manual printer lokal sebagai referensi ke-4, berapa persen proporsi standar ISO/ASTM? (jawaban: $2/4 = 50\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Disesuaikan perkembangan standar terbaru.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Buku 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Merujuk standar terminologi lama `ASTM F2792` yang sudah dilebur ke ISO/ASTM 52900.</p>
  </details>
</details>
