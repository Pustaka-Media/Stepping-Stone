<h1>Studi Kasus Analisis Kegagalan: Semen, Pupuk, dan Pembangkit</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 05. Rekayasa Terapan dan Keandalan | Rumpun Analisis Kegagalan Mesin dan FMEA | Blueprint Buku 19.md</p>
<p><strong>Batas Cakupan:</strong> Studi kasus terintegrasi: kegagalan roda gigi kiln pabrik semen; kegagalan bantalan fan IDF pembangkit; kegagalan coupling kompresor pabrik pupuk; kegagalan drive conveyor di tambang; untuk setiap kasus: data &rarr; analisis &rarr; akar masalah &rarr; tindakan &rarr; verifikasi. TIDAK membahas analisis kasus kegagalan turbomachinery mendalam (milik rumpun Turbin, Pompa, dan Kompresor di Konversi Energi dan Termofluida), tidak membahas kegagalan pipa/bejana proses (milik Buku 45 (Rekayasa Terapan dan Keandalan)), dan tidak membahas audit keselamatan insiden (milik Buku 71 (Rekayasa Terapan dan Keandalan)).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Miller, B. A., Shipley, R. J., Parrington, R. J., &amp; Dennies, D. P. (Eds.). (2021). <em>ASM Handbook, Volume 11: Failure Analysis and Prevention</em>. Materials Park, OH: ASM International. ISBN <code>978-1-62708-293-8</code> (eBook <code>978-1-62708-295-2</code>), DOI <code>10.31399/asm.hb.v11.9781627082952</code>.</li>
  <li><strong>[S2]</strong> ISO. (2017). <em>ISO 15243:2017: Rolling bearings &mdash; Damage and failures &mdash; Terms, characteristics and causes</em> (2nd ed., menggantikan ISO 15243:2004). Geneva: International Organization for Standardization.</li>
  <li><strong>[S3]</strong> AGMA. (2014). <em>ANSI/AGMA 1010-F14: Appearance of Gear Teeth &mdash; Terminology of Wear and Failure</em> (revisi ANSI/AGMA 1010-E95). Alexandria, VA: American Gear Manufacturers Association. ISBN <code>978-1-61481-089-6</code>.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Studi Kasus Terintegrasi dan Alur Lima Tahap</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menetapkan empat kasus industri berat (roda gigi kiln semen, bantalan fan IDF pembangkit, kopling kompresor pupuk, dan penggerak konveyor tambang) beserta metodologi tetap: data → analisis → akar masalah → tindakan → verifikasi.</p>
  <details>
  <summary><h3>A. Empat Kasus Utama dan Karakter Beban Industri Berat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan profil beban, lingkungan kerja, dan risiko downtime dari keempat sistem mesin lintas industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan perbedaan kondisi operasi kritis antara kiln semen, fan IDF pembangkit, kompresor pupuk, dan konveyor tambang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Keempat kasus mewakili spektrum kegagalan mekanis utama pabrik proses: beban torsi kejut lambat berdebu (roda gigi kiln semen), getaran aerodinamis bersuhu gas buang panas (bantalan fan IDF), kecepatan putar tinggi presisi (kopling kompresor pupuk), serta beban impuls berat kontinu (penggerak konveyor tambang) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Downtime kritis: penghentian lini produksi tunggal yang memaksa pabrik berhenti penuh; Mode kegagalan: gejala fisik patah/aus/rusak yang terlihat pada komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks profil awal: (1) identifikasi kecepatan &amp; torsi kerja, (2) catat media kontaminan (debu klinker, abu terbang, uap amonia, lumpur batu bara), (3) ukur nilai kerugian per jam berhenti [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penghentian kiln semen berkapasitas 5.000 ton klinker/hari akibat patahnya satu gigi pinion menyebabkan kehilangan produksi besar dan waktu pemanasan ulang refraktori berhari-hari [S1]. Latihan: sebutkan perbedaan utama lingkungan kontaminan antara fan IDF pembangkit batubara dan kompresor pupuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan empat kasus mekanis utama buku ini; kegagalan fluida internal turbomachinery ada di rumpun Turbin, Pompa, dan Kompresor, dan pipa/bejana proses ada di Buku 45 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan terpadu untuk seluruh Bab 2–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan prosedur diagnosis mesin lambat torsi besar (kiln) dengan mesin putar cepat presisi (kompresor sentrifugal).</p>
  </details>
  <details>
  <summary><h3>B. Alur Lima Tahap Wajib: Data → Analisis → Akar Masalah → Tindakan → Verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kerangka disiplin yang diterapkan secara konsisten pada setiap studi kasus di buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan isi dan kriteria lulus setiap tahap pada alur investigasi lima tahap berbasis bukti [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Investigasi kegagalan terstruktur mengikuti lima langkah berurutan: (1) pengumpulan data fisik dan operasi, (2) analisis bukti (fraktografi, getaran, oli, metalografi), (3) penetapan akar masalah fisik &amp; sistemik, (4) tindakan korektif terukur, dan (5) verifikasi keefektifan jangka menengah [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RCA (Root Cause Analysis): pencarian penyebab mendasar yang bila dihilangkan akan mencegah kegagalan berulang; Verifikasi: bukti terukur pasca-perbaikan (misal getaran turun, suhu stabil, MTBF naik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja wajib: Data objektif → Hipotesis teruji → Akar masalah tunggal/bercabang → Tindakan berpenanggung jawab &amp; tenggat → Verifikasi ulang setelah 3–12 bulan operasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus bantalan fan IDF yang macet tidak selesai saat bantalan baru dipasang; investigasi baru tuntas setelah akar masalah (salah pelumas + ketidakselarasan panas) diatasi dan tren suhu bantalan stabil di bawah batas alarm selama satu siklus penuh operasi [S1, S2]. Latihan: sebutkan mengapa melompat dari gejala ke tindakan tanpa tahap analisis memicu kegagalan berulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Kerangka kerja studi kasus rekayasa; audit keselamatan insiden berat berada pada Buku 71 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi templat tetap Bab 2–14 pada empat kasus utama.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup laporan kegagalan hanya dengan catatan 'komponen diganti baru' tanpa menyertakan tahap verifikasi hasil.</p>
  </details>
  <details>
  <summary><h3>C. Pengamanan Bukti Lapangan dan Pelestarian Jejak Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Membahas aturan pengamanan komponen rusak, sampel oli, dan log sensor sebelum pembersihan lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol pengamanan bukti awal 2 jam pertama pasca-kegagalan mesin industri [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum tim perawatan memotong atau mencuci suku cadang rusak, foto seluruh posisi awal, ambil sampel oli dari titik representatif, simpan pecahan patah terbungkus kering agar tidak berkarat, dan ekspor data DCS/SCADA serta tren vibrasi 24–72 jam sebelum kejadian [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Chain of custody: pencatatan asal, waktu, dan penanggung jawab bukti fisik; Preservasi patahan: perlindungan permukaan patah dari korosi atau gesekan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist 4 bukti utama: (1) foto kondisi as-found (jauh + dekat + skala), (2) sampel pelumas &amp; serpihan magnet, (3) log proses DCS/historian, (4) suku cadang utuh sebelum dibersihkan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus patahnya baut kopling kompresor, menyemprot permukaan patahan dengan solar atau menyatukan kembali kedua ujung patahan dengan paksa langsung menghapus garis pantai (beach marks) kelelahan mikro [S1]. Latihan: sebutkan dua jenis data digital yang wajib segera dicadangkan sebelum sistem otomatis menimpanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Protokol pengumpulan bukti mekanis; bukan prosedur penyelidikan hukum kriminal.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutu data pada seluruh kasus Bab 2, 5, 8, dan 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membersihkan lokasi dengan air bertekanan tinggi dan membuang filter oli kotor sebelum tim analisis tiba.</p>
  </details>
  <details>
  <summary><h3>D. Peran Standar Rujukan: ASM Vol. 11, ISO 15243, dan AGMA 1010</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi masing-masing standar utama dalam menyeragamkan istilah diagnosis lintas disiplin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kapan harus merujuk ASM Vol. 11, ISO 15243:2017, atau ANSI/AGMA 1010-F14 [S1–S3].</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan istilah seragam mencegah salah tafsir antara operator, pemasok suku cadang, dan tim metalurgi [S1]. <em>ASM Handbook Vol. 11</em> (2021) menjadi acuan umum proses analisis kegagalan [S1]; <em>ISO 15243:2017</em> menyeragamkan klasifikasi kerusakan bantalan gelinding [S2]; dan <em>ANSI/AGMA 1010-F14</em> mengatur nomenklatur aus serta patah gigi roda gigi [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nomenklatur standar: kosakata resmi berbasis ciri visual dan mekanisme fisik kerusakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan standar: roda gigi → ANSI/AGMA 1010-F14 [S3]; bantalan gelinding → ISO 15243:2017 [S2]; metode analisis &amp; pelaporan umum → ASM Vol. 11 [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua teknisi menyebut permukaan mengilap gigi pinion sebagai 'sudah run-in mulus' sementara inspektur lain menyebut 'polishing wear parah'; rujukan AGMA 1010-F14 segera memisahkan keduanya berdasarkan hilangnya tanda permesinan dan perubahan profil [S3]. Latihan: standar mana yang tepat untuk mengklasifikasikan electrical fluting pada bantalan motor fan?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan tiga standar inti yang terverifikasi; standar khusus bejana/pipa berada di Buku 45.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan istilah bagi seluruh kasus roda gigi (Bab 2–4) dan bantalan (Bab 5–7).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai istilah subjektif seperti 'hancur aus' atau 'gompal biasa' dalam laporan RCA tanpa mengacu nomenklatur standar.</p>
  </details>
  <details>
  <summary><h3>E. Memisahkan Gejala Sekunder dari Akar Masalah Primer</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca mengenali kerusakan akibat efek domino agar tidak salah menyasar komponen korban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan komponen pemicu primer dari komponen korban sekunder pada kerusakan berantai penggerak mesin [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada sistem transmisi daya, bantalan macet sering memicu patah kopling, atau gigi aus memicu getaran tinggi yang merusak bantalan [S1]. Analisis urutan waktu (event timeline) dan jejak panas/abrasi menentukan mana kerusakan yang lebih dulu terjadi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerusakan primer: cacat awal yang memicu rangkaian gagal; Kerusakan sekunder: kerusakan tambahan akibat beban kejut/panas dari kegagalan primer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji waktu sederhana: bandingkan waktu lonjakan pertama di grafik tren vibrasi/suhu terhadap bukti metalurgi (warna temper oksidasi panas, kedalaman retak lelah vs patah getas beban berlebih) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika grafik getaran bantalan fan menunjukkan kenaikan amplitudo frekuensi BPFO tiga minggu sebelum kopling retak, maka bantalan adalah pemicu primer dan kopling adalah korban beban sekunder [S1, S2]. Latihan: sebutkan mengapa analisis satu komponen secara terisolasi sering menyesatkan tim keandalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik penalaran kasus; pohon kesalahan kuantitatif (FTA) dibahas di rumpun keandalan terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca sebelum masuk ke kasus kompleks lintas komponen di Bab 2–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen yang paling hancur secara visual pasti merupakan penyebab pertama kegagalan.</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Buku 19 terhadap Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kejelasan posisi Buku 19 sebagai buku studi kasus terpadu di dalam cabang Rekayasa Terapan dan Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas materi Buku 19 terhadap studi turbomachinery mendalam, pipa/bejana (Buku 45), dan audit K3 (Buku 71).</p>
  <h4>Poin bahasan</h4>
  <p>Buku 19 fokus pada studi kasus mekanis terintegrasi: roda gigi kiln semen, bantalan fan IDF pembangkit, kopling kompresor pupuk, dan penggerak konveyor tambang [S1]. Pembahasan mendalam kegagalan sudu/rotor turbomachinery menjadi milik rumpun Turbin, Pompa, dan Kompresor; kegagalan pipa/bejana proses milik Buku 45; serta audit keselamatan insiden milik Buku 71 [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan: pemisahan disiplin agar pembahasan empat kasus tetap tajam, mendalam, dan tidak tumpang tindih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujukan cepat: 4 kasus transmisi/rotasi pabrik berat → Buku 19; piping/pressure vessel → Buku 45; audit regulasi insiden K3 → Buku 71.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus kopling kompresor pabrik pupuk, buku ini menganalisis kegagalan elemen kopling dan penyelarasan poros — bukan merancang ulang impeler aerodinamis kompresor [S1]. Latihan: sebutkan buku yang tepat jika ditemukan retak korosi tegangan pada pipa uap utama pembangkit (Buku 45).</p>
  <h4>Batas Cakupan</h4>
  <p>Navigasi ruang lingkup seri; tidak membahas isi detail dari buku tetangga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan membuka Studi Kasus 1: Roda Gigi Kiln Pabrik Semen (Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan analisis CFD sudu turbin atau kode ASME Section VIII di dalam studi kasus transmisi mekanis ini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kasus 1 (Semen) — Data dan Gejala Roda Gigi Kiln</h2></summary>
<p><strong>Catatan:</strong> Menguraikan pengumpulan data konstruksi, riwayat operasi, pelumasan, dan gejala awal pada kegagalan girth gear–pinion rotary kiln pabrik semen.</p>
  <details>
  <summary><h3>A. Profil Sistem Girth Gear–Pinion Rotary Kiln Semen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan geometri, kecepatan putar lambat, torsi sangat besar, serta lingkungan berdebu panas di sekitar kiln.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga ciri khas operasi girth gear kiln semen yang membuatnya rentan aus abrasif dan kelelahan kontak [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Rotary kiln semen berputar sangat lambat (~1–5 rpm) digerakkan oleh pinion berdiameter jauh lebih kecil yang menyalurkan daya ribuan kW [S1]. Kontak gigi bekerja dalam kondisi suhu selubung kiln tinggi, paparan debu klinker abrasif, dan potensi perubahan kelurusan sumbu akibat pemuaian termal [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Girth gear: roda gigi ring besar yang dipasang melingkari cangkang kiln; Pinion: roda gigi penggerak kecil yang berpasangan dengan girth gear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh hitung torsi nominal: $T = 9.550 \times P / n$. Untuk daya penggerak $P = 2.000\text{ kW}$ pada kecepatan kiln $n = 3,5\text{ rpm}$, torsi keluaran girth gear sekitar $T = 9.550 \times 2.000 / 3,5 \approx 5,46 \times 10^6\text{ N}\cdot\text{m}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena rasio reduksi besar (misal 1:10), pinion berputar 35 rpm sehingga menerima 10 kali lebih banyak siklus tegangan per hari dibanding girth gear — menjadikannya titik pemicu fatigue lebih dulu [S1]. Latihan: hitung torsi bila $P = 1.500\text{ kW}$ pada $n = 3,0\text{ rpm}$ (hasil ≈ $4,78 \times 10^6\text{ N}\cdot\text{m}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Data profil mekanis pengantar; perancangan profil involute gigi baru berada di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konteks operasi wajib bagi analisis kerusakan gigi pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan jumlah siklus beban antara pinion dan girth gear saat memperkirakan umur lelah.</p>
  </details>
  <details>
  <summary><h3>B. Inventaris Data Operasi, Arus Motor, dan Suhu Kontak Gigi</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan sinyal tren DCS sebelum gigi mengalami pitting parah atau patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan korelasi kenaikan arus motor, fluktuasi torsi, dan pola suhu inframerah sepanjang lebar gigi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rekaman data operasi mencakup beban motor harian, kejadian trip/restart mendadak, serta pemetaan termografi inframerah (IR) di sepanjang lebar muka gigi (face width) pinion–girth gear [S1]. Perbedaan suhu &gt; 10–15 °C antara sisi kiri dan kanan lebar gigi adalah indikator klasik beban tak merata akibat misalignment [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Face width: lebar axial bidang kontak gigi; Termografi IR: pemetaan suhu non-kontak untuk mendeteksi pemusatan beban lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan data termografi: bandingkan suhu ujung penggerak (drive end) vs ujung bebas (non-drive end) pada tiga posisi keliling berbeda agar terpisah dari efek panas selubung kiln [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pemindaian IR menunjukkan sisi dalam gigi pinion selalu 18 °C lebih panas daripada sisi luarnya bahkan saat kiln berputar lambat, maka kontak gigi hanya menumpu pada sebagian lebar muka saja [S1]. Latihan: sebutkan mengapa lonjakan arus motor saat restart kiln dingin berbahaya bagi kaki gigi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengumpulan tren operasi; analisis spektrometri bahan bakar kiln tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan gejala operasi ke pemeriksaan visual ANSI/AGMA 1010-F14 di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecek suhu hanya di satu titik tengah gigi sehingga pemusatan beban di tepi gigi luput terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan Pelumasan Semprot Terbuka dan Kontaminasi Debu</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit sistem pelumasan terbuka (open-gear spray lubricant) serta kadar debu klinker dalam gemuk/oli bekas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi parameter audit sistem semprot pelumas gigi terbuka (interval semprot, viskositas, dan kontaminasi padat) [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Roda gigi kiln memakai sistem semprot pelumas terbuka berviskositas sangat tinggi (atau gemuk grafit/MoS2) [S1]. Bila nosel semprot tersumbat, interval terlalu jarang, atau pelindung debu bocor, partikel silika/klinker abrasif menempel menjadi pasta amplas yang cepat mengikis profil gigi [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Open-gear lubricant: pelumas kental khusus untuk roda gigi besar terbuka; Abrasion wear: pengikisan alur sejajar akibat partikel keras di antara dua permukaan gesek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan cepat: (1) uji pola semprot seluruh nosel pada pelat uji, (2) ukur ketebalan film pelumas sisa di sisi berbeban, (3) ambil sampel gemuk bekas untuk analisis kadar Fe dan Si [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kadar silikon (Si) yang melonjak tinggi beriringan dengan serpihan besi (Fe) pada sampel pelumas bekas membuktikan masuknya debu klinker abrasif melalui segel penutup gigi yang robek [S1]. Latihan: sebutkan satu dampak jika interval semprot dikurangi saat beban kiln naik di musim kemarau berdebu.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit sistem pelumasan di tingkat kasus; formulasi kimia aditif oli dijelaskan pada rumpun Tribologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi salah satu bukti penentu akar masalah pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek level tangki pelumas penuh tanpa pernah memeriksa apakah nosel semprot benar-benar mengenai muka gigi berbeban.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Visual Pola Kontak (Tooth Contact Pattern) dan Blueing Test</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara membaca jejak kontak menggunakan pasta pewarna biru (Prussian blue) saat kiln berhenti terjadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola kontak gigi normal vs beban tepi (edge loading) dan misalignment sudut [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Uji kontak pasta biru dilakukan saat shutdown dengan melapisi beberapa gigi bersih lalu memutar kiln pelan melewati zona temu [S3]. Pola kontak sehat harus merata hampir sepanjang lebar gigi; pola segitiga menyempit di satu sudut menandakan ketidaksejajaran sumbu pinion terhadap girth gear [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Edge loading: pemusatan beban ekstrem di satu sisi ujung lebar gigi; Misalignment sudut: sumbu pinion tidak sejajar sempurna dengan sumbu girth gear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan evaluasi visual: catat persentase lebar kontak aktif (target lazim &gt; 80–85% face width) dan posisi jejak terhadap garis pitch [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila kontak hanya terpusat di 40% lebar sisi dalam gigi, tegangan kontak Hertzian efektif melonjak tajam sehingga pitting muncul berbulan-bulan lebih cepat daripada umur desain [S1, S3]. Latihan: mengapa foto kontak biru harus diambil sebelum gigi dilap atau diampelas?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan geometris lapangan; perhitungan koreksi lead crowning berada di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi dugaan dari termografi IR (subbab B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ketidaksejajaran sudah hilang hanya setelah mengganti pinion baru tanpa mengukur ulang runout girth gear.</p>
  </details>
  <details>
  <summary><h3>E. Pengambilan Data Vibrasi Frekuensi Rendah dan Runout Cangkang Kiln</h3></summary>
  <p><strong>Catatan:</strong> Membahas pemeriksaan kelurusan gerak (radial dan axial runout) cangkang kiln serta analisis getaran kecepatan lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pengaruh distorsi ovalitas atau runout girth gear terhadap getaran mesh frekuensi gigi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Akibat panas tak merata di dalam kiln (misal batu tahan api rontok lokal), cangkang kiln dapat memuai tak simetris (oval/dog-leg) dan memicu runout radial atau aksial pada girth gear [S1]. Pada putaran lambat (1–5 rpm), teknisi memakai sensor akselerometer khusus frekuensi rendah beserta dial indicator atau sensor laser untuk memantau variasi jarak pusat (center distance) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Radial runout: goyangan naik-turun diameter luar roda gigi; Tooth mesh frequency (GMF): frekuensi perkalian jumlah gigi dengan kecepatan putar poros (rpm/60).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh hitung GMF: jika pinion berjumlah $z = 22$ gigi berputar pada $n = 35\text{ rpm}$, maka $GMF = 22 \times 35 / 60 \approx 12,83\text{ Hz}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lonjakan harmonik GMF disertai pita samping (sidebands) berjarak frekuensi putar kiln (~0,06 Hz) menunjukkan masalah modulasi beban sekali per putaran akibat runout girth gear [S1]. Latihan: hitung GMF jika pinion berjumlah 20 gigi berputar 30 rpm (hasil 10,0 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Interpretasi getaran tingkat kasus; teori transformasi Fourier FFT lengkap dibahas di rumpun Getaran Mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data pendukung untuk analisis mekanisme gagal pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai setting filter frekuensi tinggi biasa (&gt; 10 Hz) untuk mesin kiln sehingga komponen getaran putar sangat lambat terpotong habis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kasus 1 (Semen) — Analisis Kerusakan dan Akar Masalah</h2></summary>
<p><strong>Catatan:</strong> Menganalisis mode kerusakan gigi sesuai ANSI/AGMA 1010-F14, memverifikasi hasil uji NDT/metalurgi, lalu membangun pohon akar masalah.</p>
  <details>
  <summary><h3>A. Klasifikasi Kerusakan Gigi Berdasarkan ANSI/AGMA 1010-F14</h3></summary>
  <p><strong>Catatan:</strong> Membedakan micropitting, macropitting, scuffing, abrasion, dan bending fatigue fracture pada gigi pinion kiln.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan ciri visual kerusakan gigi pinion kiln ke kategori standar ANSI/AGMA 1010-F14 [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Menurut <em>ANSI/AGMA 1010-F14</em>, kerusakan gigi dibagi ke kelompok besar: aus (adhesion/abrasion/polishing), scuffing (luka bakar gesek akibat pecahnya film oli), kelelahan kontak (micropitting/macropitting di sekitar garis pitch), dan patah (bending fatigue di kaki gigi / root fillet) [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Macropitting: lubang kawah dangkal–sedang akibat kelelahan kontak permukaan berulang; Bending fatigue: retak menjalar di pangkal kaki gigi akibat tegangan lentur siklik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembeda cepat lokasi: cacat di sepanjang garis pitch → kelelahan kontak (pitting); alur garis vertikal di addendum/dedendum → abrasi partikel; retak melengkung mulai di fillet kaki gigi → kelelahan lentur [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Inspeksi visual pinion kiln memperlihatkan alur vertikal abrasi ringan sekaligus kawah macropitting terkonsentrasi pada 35% lebar sisi drive-end, diikuti retak melintang di kaki gigi sudut yang sama [S3]. Latihan: mengapa pitting di garis pitch sering terjadi sebelum patah kaki gigi?</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi visual standar; tidak membahas rekayasa profil gigi tahan pitting baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data pengumpulan Bab 2 dengan kesimpulan akar masalah Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan tanda gesek abrasi pasir halus dengan scuffing akibat kegagalan beban pelumas ekstrem.</p>
  </details>
  <details>
  <summary><h3>B. Fraktografi Patah Lelah Kaki Gigi dan Verifikasi Beban Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Membaca garis pantai (beach marks) dan zona patah akhir (final fracture) pada potongan gigi pinion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan proporsi zona lelah vs zona patah cepat untuk menilai besar tegangan kerja relatif [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Patah kelelahan lentur (bending fatigue) memperlihatkan permukaan halus bergelombang setengah lingkaran (beach marks) yang berawal dari titik konsentrasi tegangan (origin) di fillet kaki gigi, diakhiri area kasar getas [S1]. Area beach marks yang luas (&gt; 70% luas penampang) menandakan beban puncak tidak terlalu ekstrem tetapi ada cacat/tegangan siklik lokal berulang [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beach marks: jejak lengkung perkembangan retak lelah akibat variasi beban operasi; Ratchet marks: garis kecil penanda banyak titik awal retak bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasi proporsi luas: zona lelah besar (&gt; 60–70%) → masalah umur lelah/tegangan siklik normal-menengah atau cacat tepi; zona patah akhir sangat besar (&gt; 70%) → beban kejut/torsi berlebih tinggi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada potongan gigi pinion yang patah di ujung sisi dalam, ditemukan dua ratchet marks di sudut fillet disertai beach marks yang menutupi ~65% penampang — membuktikan retak dipicu tegangan tepi terkonsentrasi [S1]. Latihan: apa makna jika tidak ada beach marks sama sekali dan seluruh permukaan patah kasar berkilau (patah beban kejut tunggal/overload)?</p>
  <h4>Batas Cakupan</h4>
  <p>Fraktografi visual makro dan mikro pengantar; kalkulasi pertumbuhan retak Paris Law berada di rumpun Mekanika Patah.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi hipotesis edge loading dari Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan baja pinion 'terlalu rapuh' hanya melihat area kasar akhir tanpa memeriksa zona beach marks di pangkal retak.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kekerasan, Kimia, dan Metalografi Konfirmasi Mutu Material</h3></summary>
  <p><strong>Catatan:</strong> Memastikan apakah kegagalan disebabkan cacat material pabrik (heat treatment buruk) atau faktor operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil uji kekerasan casing/inti dan komposisi kimia pinion terhadap spesifikasi desain [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Untuk mematahkan atau membuktikan dugaan 'cacat material', sampel pinion diuji komposisi kimia (OES/XRF), kedalaman pengerasan permukaan (case depth via mikro-Vickers), dan struktur mikro (apakah ada dekarburisasi atau inklusi berlebih) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Case depth: kedalaman lapisan luar gigi yang diperkeras agar tahan pitting dan lentur; Dekarburisasi: kehilangan karbon di permukaan yang menurunkan kekuatan lelah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria audit material: bandingkan kekerasan permukaan HRC aktual, kedalaman case efektif (EHD), dan nilai kimia terhadap gambar kerja OEM serta standar material (misal AISI 4340 / 18CrNiMo7-6) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil lab membuktikan kekerasan permukaan pinion (58 HRC), kedalaman case (5,2 mm), dan mikrostruktur martensit temper sepenuhnya memenuhi spesifikasi — sehingga hipotesis 'cacat bahan pabrik' resmi gugur [S1]. Latihan: mengapa pengujian kekerasan permukaan selalu harus dilakukan bersama pemeriksaan struktur mikro fillet kaki gigi?</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi mutu dalam konteks kasus; detail standar ASTM E45/E112 telah dibahas pada Buku 58 (Material dan Metalurgi).</p>
  <h4>Keterkaitan</h4>
  <p>Menyingkirkan hipotesis palsu sebelum mengunci akar masalah pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan pemasok material tanpa pernah menguji komposisi kimia maupun profil kekerasan lapisan case.</p>
  </details>
  <details>
  <summary><h3>D. Penetapan Akar Masalah Fisik dan Sistemik (5-Why / Logic Tree)</h3></summary>
  <p><strong>Catatan:</strong> Merangkai seluruh bukti lapangan dan lab menjadi satu rantai sebab-akibat logis bebas dugaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pohon logika (logic tree) yang memisahkan penyebab fisik langsung dan akar masalah sistemik perawatan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Akar masalah fisik kasus pinion kiln: (1) pemusatan beban tepi akibat misalignment sudut poros pinion + runout girth gear melampaui toleransi, diperparah (2) kontaminasi debu klinker melalui segel bocor [S1]. Akar masalah sistemiknya: tidak ada jadwal inspeksi IR/pola kontak rutin dan perbaikan segel pelindung debu tertunda saat shutdown sebelumnya [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyebab fisik: mekanisme teknik nyata yang merusak logam; Penyebab sistemik: celah prosedur, jadwal perawatan, atau pengawasan manusia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur 5-Why singkat: Gigi patah → Retak lelah sudut fillet → Beban tepi tinggi (edge loading) → Sumbu pinion miring 0,8 mm &amp; pelumas tercampur debu → Prosedur penyelarasan ulang &amp; perbaikan segel tidak masuk PM wajib [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menutup kedua lapis penyebab (fisik dan sistemik), pergantian pinion baru tidak hanya memperpanjang umur komponen sekali pakai tetapi mengubah standar perawatan seluruh lini kiln [S1]. Latihan: sebutkan satu risiko bila hanya mengganti pinion baru tanpa memperbaiki segel debu yang robek.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan RCA pada kasus tunggal; integrasi ke CMMS/RCM lintas pabrik dibahas pada Buku 20 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung rencana tindakan dan verifikasi di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di jawaban dangkal seperti 'operator kurang teliti' tanpa menggali celah prosedur atau sistem inspeksi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Bukti Terverifikasi vs Hipotesis yang Ditolak</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan kebiasaan menyusun tabel pembuktian transparan di dalam laporan investigasi profesional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan secara tegas tiga status hipotesis: terbukti, berkontribusi, dan ditolak dengan bukti fisik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Laporan RCA tepercaya wajib mendokumentasikan mengapa dugaan lain ditolak (misal: cacat material ditolak oleh uji lab HRC/kimia; salah pelumas kimia ditolak oleh analisis viskositas baru) sehingga manajemen yakin kesimpulan tidak bias [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti pendukung: data terukur yang konsisten dengan mekanisme gagal; Hipotesis ditolak: dugaan awal yang gugur oleh hasil pengujian objektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format tabel 3 kolom: Hipotesis | Bukti Pemeriksaan | Status (Diterima / Kontribusi / Ditolak) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Beban berlebih motor listrik selama produksi normal ditolak karena log arus DCS tidak mencatat pelanggaran batas desain, sedangkan hipotesis misalignment didukung konsisten oleh IR (+18 °C di tepi) dan uji kontak biru (40% lebar aktif) [S1]. Latihan: sebutkan nilai strategis mencantumkan hipotesis yang ditolak dalam laporan kepada direksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Disiplin pelaporan berbasis bukti; berlaku pula pada kasus Bab 6, 9, dan 12.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci kesimpulan Bab 3 sebelum berpindah ke tindakan korektif Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menulis hipotesis yang disukai tanpa mencatat alasan mengapa dugaan alternatif lain disingkirkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kasus 1 (Semen) — Tindakan Korektif dan Verifikasi</h2></summary>
<p><strong>Catatan:</strong> Merancang perbaikan mekanis langsung, revisi prosedur PM/pelumasan, dan indikator verifikasi jangka menengah pasca-perbaikan.</p>
  <details>
  <summary><h3>A. Perbaikan Mekanis: Re-alignment Pinion dan Koreksi Kontak Gigi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah penyelarasan ulang sumbu pinion terhadap girth gear dan evaluasi opsi membalik/menggerinda gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua kriteria keberhasilan penyelarasan ulang pasangan girth gear–pinion kiln semen [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Perbaikan mekanis mencakup penggantian pinion (atau membalik girth gear jika masih simetris dan diizinkan desain), pengukuran ulang runout girth gear, lalu penyelarasan ulang bantalan pinion menggunakan laser/dial hingga kontak gigi kembali merata &gt; 85% lebar muka [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tooth profile grinding: penggerindaan perbaikan ringan untuk menghilangkan tepi pitting dangkal; Re-alignment: penyelarasan sumbu guna menghapus edge loading.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja: periksa dudukan fondasi &amp; baut jangkar → ukur runout girth gear → setel posisi bantalan pinion → verifikasi ulang dengan uji kontak biru [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah penyelarasan ulang, selisih suhu sepanjang lebar muka gigi turun dari 18 °C menjadi di bawah 4 °C dan area kontak aktif naik dari ~40% ke ~88% [S1]. Latihan: mengapa baut fondasi dudukan pinion wajib dicek kekencangan dan kondisinya sebelum melakukan penyelarasan?</p>
  <h4>Batas Cakupan</h4>
  <p>Langkah perbaikan tingkat kasus; toleransi presisi spesifik mengikuti manual OEM kiln terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti akar masalah fisik Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memasang pinion baru di atas dudukan bantalan lama tanpa menguji ulang kontak biru sepanjang keliling 360° girth gear.</p>
  </details>
  <details>
  <summary><h3>B. Perbaikan Sistem Pelumasan dan Proteksi Debu Klinker</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kontaminasi debu dengan perbaikan penutup pelindung gigi (gear guard) dan verifikasi pola semprot otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tiga peningkatan sederhana untuk menurunkan kontaminasi debu pada sistem semprot gigi terbuka [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tindakan perbaikan meliputi penggantian segel debu karet/sikat pada selubung penutup (gear guard), pemasangan sistem purge udara bertekanan positif tipis bila memungkinkan, serta kalibrasi ulang sudut dan siklus semprot nosel otomatis [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gear guard: penutup pelindung roda gigi dari debu luar dan cipratan pelumas; Purge udara: tekanan udara bersih ringan agar debu tidak masuk celah segel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target verifikasi pelumasan: pola semprot 100% mengenai zona tekan gigi, kadar Si di gemuk bekas turun drastis dibandingkan sebelum perbaikan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggantian segel penutup dan penambahan pemeriksaan nosel harian berhasil menurunkan kadar Fe serta Si pada uji sampel pelumas bekas dalam 90 hari pertama operasi [S1]. Latihan: sebutkan mengapa nosel semprot yang tersumbat sebagian wajib diberi indikator tekanan atau aliran.</p>
  <h4>Batas Cakupan</h4>
  <p>Modifikasi praktis lingkungan debu; desain ulang pompa pelumas pabrik tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab akar masalah kedua Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Meningkatkan volume semprot pelumas dua kali lipat tanpa menutup kebocoran debu (malah mempercepat terbentuknya pasta amplas!).</p>
  </details>
  <details>
  <summary><h3>C. Revisi Jadwal Perawatan Preventif (PM) dan Inspeksi Prediktif</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan pemantauan rutin agar kegagalan yang sama tidak kembali diam-diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar tugas inspeksi PM/PdM berfrekuensi jelas untuk drive rotary kiln [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tindakan sistemik dituangkan dalam daftar PM baru: cek visual nosel harian, pemindaian termografi IR mingguan sepanjang face width, pengambilan sampel pelumas kuartalan, serta uji kontak biru dan runout saat overhaul tahunan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PdM (Predictive Maintenance): pemeliharaan berbasis kondisi aktual mesin (IR, vibrasi, oli); Overhaul: penghentian besar terjadwal tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pemantauan bertingkat: Harian (visual &amp; tekanan semprot) → Mingguan (suhu IR) → Bulanan (vibrasi &amp; arus motor) → Kuartalan (uji oli/gemuk) → Tahunan (kontak biru &amp; NDT) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengenalan batas alarm termografi (beda suhu ujung kiri–kanan &gt; 10 °C langsung memicu jadwal cek misalignment) memungkinkan koreksi jauh sebelum pitting berkembang menjadi patah kaki gigi [S1]. Latihan: siapa yang sebaiknya bertanggung jawab memverifikasi laporan IR mingguan tersebut?</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar tugas kasus kiln; integrasi digital ke CMMS dibahas lebih luas di Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup akar masalah sistemik Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun checklist PM terlalu rumit sehingga diabaikan teknisi lapangan setelah beberapa bulan.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Verifikasi Keberhasilan dan Pengukuran Ulang 6–12 Bulan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan metrik angka objektif untuk membuktikan tindakan korektif benar-benar bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan minimal empat metrik verifikasi kuantitatif beserta target keberhasilannya untuk kasus kiln [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Penutupan kasus baru dianggap sah setelah empat metrik stabil melewati periode uji operasi (misal 6–12 bulan): (1) delta suhu IR lebar muka gigi &lt; 5–6 °C, (2) amplitudo getaran GMF stabil di bawah zona alarm, (3) tren partikel Fe/Si pelumas bekas menurun, dan (4) nihil tanda pertumbuhan pitting baru saat inspeksi stop berikutnya [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria penutupan: syarat terukur yang wajib terpenuhi sebelum status RCA dinyatakan tuntas (closed-effective).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan sebelum vs sesudah: buat grafik tren bulanan keempat indikator untuk melacak bukti perubahan nyata [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada audit ulang bulan ke-6, beda suhu tepi gigi bertahan di 3–4 °C, tidak ditemukan retak baru pada uji dye penetrant, dan kiln beroperasi kontinu tanpa gangguan transmisi [S1]. Latihan: sebutkan tindakan jika pada bulan ke-4 tren partikel Fe kembali melonjak.</p>
  <h4>Batas Cakupan</h4>
  <p>Indikator kinerja teknis kasus; pelaporan resmi FRACAS dikelola pada Buku 09 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan tahap kelima dari alur wajib Buku 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai kasus RCA 'selesai' tepat sehari setelah kiln berhasil dinyalakan ulang.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Kunci dari Kasus Kiln Semen</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hikmah lintas industri agar dapat ditransfer ke peralatan penggerak berat lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga pelajaran transferabel dari kegagalan pinion kiln semen ke mesin roda gigi terbuka lainnya [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pelajaran inti: (1) pemusatan beban tepi (edge loading) melipatgandakan tegangan jauh di atas perhitungan desain ideal, (2) debu proses yang bercampur pelumas terbuka bekerja seperti pasta gerinda, dan (3) pemantauan suhu IR sepanjang lebar gigi adalah indikator dini paling murah sekaligus sangat efektif [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lesson learned: inti pengalaman yang direkam menjadi pedoman pencegahan bagi aset serupa di seluruh pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Transfer ke aset lain: terapkan prinsip pemeriksaan kontak + IR + integritas segel debu yang sama pada ball mill, rotary dryer, dan sugar mill gear [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Banyak pabrik semen dan tambang menerapkan satu standar pemantauan termografi terpusat untuk seluruh open gear setelah satu kejadian patah pinion besar [S1]. Latihan: sebutkan satu aset penggerak lambat lain di pabrik Anda yang rawan edge loading.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan akhir Kasus 1 sebelum beralih ke Kasus 2 (Fan IDF Pembangkit).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan mengantar pembaca ke Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pelajaran kasus roda gigi kiln hanya berlaku untuk pabrik semen saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kasus 2 (Pembangkit) — Data dan Gejala Bantalan Fan IDF</h2></summary>
<p><strong>Catatan:</strong> Memulai studi kasus kedua: kegagalan bantalan gelinding Induced Draft Fan (IDF) di pembangkit listrik berbahan bakar batubara.</p>
  <details>
  <summary><h3>A. Fungsi dan Kondisi Operasi Fan IDF Pembangkit Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran fan IDF menarik gas buang panas berabu terbang serta beban termal/getaran pada bantalannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua tantangan utama lingkungan kerja bantalan fan IDF dibanding fan udara bersih biasa [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Induced Draft Fan (IDF) menarik gas buang panas dari boiler (lazim ~120–180 °C) menuju cerobong sehingga porosnya menanggung perpindahan panas konduksi tinggi ke rumah bantalan (plummer block) [S1]. Selain itu, erosi atau penumpukan abu terbang (fly ash) pada sudu impeler cepat memicu ketidakseimbangan dinamis (unbalance) dan getaran siklik terus-menerus [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fan IDF: kipas isap gas buang boiler; Plummer block: rumah bantalan terpisah yang menopang bantalan rol bola (spherical roller bearing).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek termal dasar: hitung selisih suhu antara sisi gas buang (inboard bearing) dan sisi motor (outboard bearing) untuk memantau beban panas konduksi dari poros [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan sisi impeler (inboard) fan IDF hampir selalu bekerja 15–25 °C lebih panas dibanding sisi motor karena menerima panas langsung dari gas buang dan beban radial berat impeler [S1]. Latihan: mengapa bantalan rol sferis (spherical roller bearing) umum dipakai pada fan IDF (mampu menoleransi sedikit lendutan poros dan misalignment)?</p>
  <h4>Batas Cakupan</h4>
  <p>Profil sistem mekanis; tidak membahas perhitungan aliran fluida atau desain aerodinamis sudu kipas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konteks operasi bagi analisis kerusakan bantalan ISO 15243 di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai spesifikasi pelumas suhu ruang biasa untuk bantalan fan IDF tanpa memperhitungkan panas rambatan poros.</p>
  </details>
  <details>
  <summary><h3>B. Tren Getaran, Spektrum FFT, dan Suhu Bantalan Sebelum Gagal</h3></summary>
  <p><strong>Catatan:</strong> Membaca pola lonjakan getaran awal serta suhu housing sebagai alarm kegagalan bantalan fan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan gejala unbalance (1× RPM) dari gejala kerusakan lintasan bantalan (BPFO/BPFI) pada spektrum getaran [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Ketidakseimbangan impeler akibat penumpukan abu memunculkan puncak dominan pada frekuensi putar poros ($1\times\text{RPM}$) [S1]. Ketika bantalan mulai lelah/rusak, muncul energi frekuensi tinggi non-sinkron (seperti BPFO untuk lintasan luar atau BPFI untuk lintasan dalam) serta pita samping (sidebands) diikuti kenaikan suhu mendadak saat gesekan membesar [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BPFO / BPFI: Ball Pass Frequency Outer / Inner race; Unbalance: ketidakseimbangan massa impeler terhadap sumbu putar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan klasik pemburukan bantalan (kurva P–F): emisi ultrasonik/energi frekuensi tinggi → puncak BPFO/BPFI → harmonik dan noise floor naik → suhu melonjak tajam → macet/rusak parah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua minggu sebelum trip, grafik suhu bantalan inboard fan IDF baru naik pelan dari 72 °C ke 78 °C, tetapi spektrum getaran akselerasi sudah menunjukkan lonjakan tajam puncak BPFO sejak enam minggu sebelumnya [S1]. Latihan: mengapa menunggu alarm suhu tinggi saja sering terlambat untuk menjadwalkan perbaikan fan IDF?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan tren praktis kasus; derivasi rumus kinematika frekuensi BPFO/BPFI berada di rumpun Vibrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu penentuan timeline kerusakan primer vs sekunder di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyeimbangkan ulang impeler (balancing) berkali-kali sementara puncak getaran sebenarnya berasal dari lintasan luar bantalan yang sudah mengelupas.</p>
  </details>
  <details>
  <summary><h3>C. Audit Sistem Pelumasan (Oli Sirkulasi / Gemuk) dan Pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan fakta terkait jenis oli, kekentalan pada suhu operasi, kondisi pendingin, dan kadar air/jelaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pentingnya memverifikasi viskositas aktual oli pada suhu kerja bantalan (bukan hanya angka ISO VG pada 40 °C) [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Bantalan fan IDF dilumasi bath oil/sirkulasi (atau gemuk suhu tinggi) dengan pendinginan sirip atau koil air [S1]. Penurunan viskositas akibat overheating membuat ketebalan film oli menipis (metal-to-metal contact), sementara masuknya air pendingin atau debu abu terbang menurunkan daya dukung pelumas drastis [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio viskositas ($\kappa$): perbandingan viskositas aktual pada suhu operasi terhadap viskositas minimum yang dibutuhkan bantalan; Water contamination: kandungan air bebas/terlarut dalam oli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan kunci sampel oli: (1) uji viskositas 40 °C dan 100 °C, (2) kadar air (ppm), (3) kode kebersihan partikel ISO 4406, (4) unsur logam aus (Fe, Cu dari sangkar kuningan) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sampel oli bantalan IDF menunjukkan kadar air 1.200 ppm (jauh di atas batas aman tipikal &lt; 200 ppm untuk bantalan gelinding) disertai warna keruh emulsi — mengindikasikan kebocoran halus koil pendingin air atau kondensasi [S1]. Latihan: sebutkan dampak utama kontaminasi air bebas pada umur kelelahan bantalan rol.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit kasus pelumasan; kimia aditif anti-aus berada di rumpun Tribologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan utama penentuan akar masalah ISO 15243 pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa kaca pengintai level oli (sight glass) tanpa menguji warna, kejernihan, dan kadar air oli.</p>
  </details>
  <details>
  <summary><h3>D. Pencatatan Prosedur Pemasangan, Clearance Radial, dan Fit Poros</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit apakah kegagalan berawal dari kesalahan saat pemasangan bantalan baru (misal clearance terlalu rapat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan risiko radial internal clearance terlalu kecil saat cincin dalam bantalan panas memuai lebih cepat dari cincin luar [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pada fan IDF bersuhu tinggi, cincin dalam bantalan lebih panas dibanding cincin luar yang terpapar udara ruang sehingga memuai lebih besar [S1]. Oleh karena itu, perancang lazim memilih clearance awal lebih longgar (misal C3 atau C4) agar saat operasi panas clearance kerja tidak menjadi negatif (preloading berlebih) [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Radial internal clearance: celah bebas radial antara rol dan lintasan sebelum operasi; C3/C4: kelas clearance lebih besar dari normal (CN) untuk aplikasi suhu tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan cek pemasangan: ukur clearance awal dan sisa (feeler gauge) setelah pemasangan di selubung tirus (adapter sleeve), lalu catat suhu pemanasan induksi saat memasang (jangan &gt; 110–120 °C) [S1, S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan teknisi memasang bantalan kelas CN (normal) alih-alih C3 pada fan IDF dapat membuat bantalan mengunci panas (thermal seizure) hanya dalam beberapa jam setelah start beban penuh [S1]. Latihan: mengapa memukul cincin dalam memakai palu baja langsung saat pemasangan dilarang?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecekan praktik pemasangan; perhitungan suaian ISO shaft/housing berada di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan faktor perakitan diperiksa adil dalam pohon logika Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti kode sufiks bantalan (misal memasang tanpa C3) karena 'ukurannya sama persis'.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Riwayat Kebersihan, Arus Bocor VFD, dan Beban Aksial</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi faktor tersembunyi seperti arus listrik poros dari inverter (VFD) dan macetnya bantalan sisi bebas (non-locating).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gejala penguncian sisi bebas (floating bearing) akibat pemuaian poros panas fan IDF [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Satu dari dua bantalan fan harus bersifat locating (mengunci posisi aksial) dan satunya lagi non-locating/floating (bebas bergeser aksial saat poros memuai akibat panas gas buang) [S1]. Bila sisi bebas tersangkut kotoran/karat atau terlalu ketat, pemuaian poros mendorong kedua bantalan secara aksial hingga rusak cepat [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Locating vs non-locating bearing: pasangan penahan aksial vs pengakomodasi muai termal poros; Shaft current: arus liar motor VFD yang melompat melewati bantalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat muai termal poros baja: $\Delta L = \alpha L \Delta T$. Untuk poros panjang $L = 3.000\text{ mm}$, $\alpha = 12 \times 10^{-6}/\text{K}$, dan beda suhu rata-rata $\Delta T = 50\text{ K}$, poros memuai $\Delta L = 12 \times 10^{-6} \times 3.000 \times 50 = 1,8\text{ mm}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika celah geser aksial sisi non-locating macet atau disetel kurang dari 1,8 mm, beban aksial masif langsung membebani sisi lintasan bantalan dan memicu pengelupasan satu sisi [S1, S2]. Latihan: sebutkan ciri visual unik jika kerusakan bantalan dipicu arus bocor listrik dari motor VFD (pola garis sejajar teratur / electrical fluting).</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar cek menyeluruh faktor pendukung kasus fan IDF.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahap pengumpulan data dan membuka Bab 6 (Analisis Kerusakan ISO 15243).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa sisi non-locating saat hanya bantalan sisi locating yang mengalami kerusakan parah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kasus 2 (Pembangkit) — Analisis ISO 15243 dan Akar Masalah</h2></summary>
<p><strong>Catatan:</strong> Mendiagnosis kerusakan aktual bantalan fan IDF menggunakan enam kelompok mode ISO 15243:2017 dan menetapkan akar masalahnya.</p>
  <details>
  <summary><h3>A. Enam Kategori Kerusakan Bantalan Menurut ISO 15243:2017</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan klasifikasi standar internasional kerusakan bantalan gelinding agar analisis terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan ciri kerusakan bantalan fan IDF ke salah satu dari enam kelompok besar ISO 15243:2017 [S2].</p>
  <h4>Poin bahasan</h4>
  <p><em>ISO 15243:2017</em> (menggantikan edisi 2004) mengklasifikasikan kerusakan bantalan gelinding menjadi enam mode utama: (1) fatigue (subsurface / surface-initiated), (2) wear (abrasive / adhesive), (3) corrosion (moisture / fretting / false brinelling), (4) electrical erosion (fluting / excessive voltage), (5) plastic deformation (overload / indentations), serta (6) fracture and cracking [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subsurface-initiated fatigue: retak lelah berawal di bawah permukaan akibat tegangan geser Hertzian; Surface-initiated fatigue: retak berawal di permukaan akibat pelumasan kurang atau kotoran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan identifikasi: bersihkan ringan → amati pola jejak kontak (load zone) pada cincin dalam dan luar → kelompokkan ke 6 mode ISO 15243:2017 [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jejak lintasan luar yang hanya membentuk bercak gelap tajam di dua sisi berseberangan (180°) membuktikan rumah bantalan terjepit oval saat dipasang — bukan kelelahan umur normal [S2]. Latihan: sebutkan mode ISO 15243 bila ditemukan lubang kecil berujung membulat akibat partikel keras terjepit di lintasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi diagnosis kasus fan IDF; tidak membahas manufaktur bantalan presisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh data pengumpulan dari Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan 'fatigue' normal akhir umur pakai dengan pengelupasan dini akibat pelumasan buruk atau kontaminasi air.</p>
  </details>
  <details>
  <summary><h3>B. Membaca Zona Beban (Load Zone) pada Cincin Dalam dan Luar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca jejak kilap di permukaan lintasan untuk mengungkap misalignment, preload, atau beban aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pola load zone normal radial terhadap pola beban aksial berat atau rumah bantalan oval [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pada bantalan stasioner berbeban radial murni, jejak beban normal muncul di bagian bawah cincin luar sekitar ~120–150° dan merata 360° di cincin dalam yang berputar [S2]. Jejak melebar 360° penuh pada cincin luar menandakan clearance negatif (preloading panas), sedangkan jejak condong ke satu sisi menandakan beban aksial berlebih atau misalignment [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Load zone: pita lintasan mengilap/kusam yang menunjukkan area aktual penyaluran gaya rol; Axial tracking: jejak beban bergeser ke satu bahu lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah cepat: cek lebar jejak kiri–kanan pada kedua baris rol sferis; beda lebar mencolok antara baris depan dan baris belakang menandakan dorongan aksial tak normal [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan fan IDF yang dibuka menunjukkan jejak sangat berat pada satu baris rol saja disertai pengelupasan (spalling) di sisi tersebut — petunjuk kuat bahwa poros memuai mendorong aksial akibat macetnya sisi non-locating [S1, S2]. Latihan: seperti apa pola load zone jika rumah bantalan dijepit baut terlalu kencang hingga oval?</p>
  <h4>Batas Cakupan</h4>
  <p>Keterampilan inspeksi visual lapangan berbasis ISO 15243:2017.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi perhitungan muai termal poros pada Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka dan membuang bantalan rusak tanpa terlebih dahulu menandai posisi jam 12 (top dead center) cincin luarnya.</p>
  </details>
  <details>
  <summary><h3>C. Bukti Kerusakan Akibat Pelumasan Buruk, Air, dan Partikel Abu</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis tanda visual surface distress (micro-spalling), karat kelembapan, dan abrasi akibat emulsi oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keterkaitan antara kadar air oli tinggi, penurunan kekuatan film oli, dan kelelahan permukaan dini [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pelumas yang tercemar air (dari bocor koil pendingin) mempercepat penggetasan hidrogen dan karat mikro pada permukaan rol/lintasan [S2]. Di bawah beban putar, titik karat dan lekukan partikel abu segera berubah menjadi micro-spalling lalu meluas menjadi spalling kasar dalam hitungan minggu [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Micro-spalling (surface distress): pengelupasan sangat kecil menyerupai kulit jeruk kusam; Moisture corrosion: bercak karat gelap berpola sesuai jarak rol saat mesin diam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek silang: jika visual menunjukkan spalling dini merata disertai bercak karat diam (static corrosion) + hasil lab oli mencatat air &gt; 500 ppm → korelasi kuat kontaminasi air [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Paduan temuan kadar air 1.200 ppm pada oli (Bab 5.C) dan noda karat berpola jarak rol di lintasan cincin luar memastikan air pendingin bocor ikut mempercepat kehancuran bantalan [S1, S2]. Latihan: sebutkan perbedaan antara karat lembap diam dan fretting corrosion merah kecokelatan di dudukan luar cincin.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagnosis kualitatif dan korelasi uji lab oli kasus fan IDF.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan temuan inspeksi fisik dengan data laboratorium Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira noda gelap berpola jarak rol pasti merupakan electrical fluting dari VFD (padahal bisa jadi karat lembap saat standby).</p>
  </details>
  <details>
  <summary><h3>D. Penetapan Akar Masalah Terpadu Kasus Fan IDF</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rantai sebab-akibat primer dan faktor pempercepat pada kegagalan bantalan fan IDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan faktor penyebab utama (macet sisi bebas + air di oli) serta akar sistemik perawatannya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada kasus integratif ini, bantalan sisi locating mengalami spalling berat karena kombinasi: (1) kegagalan fungsi geser sisi non-locating saat poros memuai ~1,8 mm (beban aksial berlebih) dan (2) penurunan kualitas pelumasan akibat bocor halus koil pendingin air [S1, S2]. Akar sistemiknya adalah ketiadaan uji tekan rutin koil pendingin dan ketiadaan verifikasi clearance aksial saat overhaul [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pemicu ganda (compounding failure): dua cacat independen yang saling mempercepat kerusakan melebihi efek tunggalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji validitas akar masalah: tanyakan apakah jika koil diperbaiki DAN sisi non-locating dibebaskan, getaran BPFO &amp; suhu akan kembali normal? Jika ya, kedua faktor kunci sudah tertangkap [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus pembangkit nyata sering menunjukkan bahwa kerusakan katastropik lahir bukan dari satu penyebab tunggal, melainkan gabungan kesalahan pelumasan dan tegangan termal mekanis [S1]. Latihan: jelaskan mengapa mengabaikan salah satu dari dua faktor tersebut berisiko membuat bantalan baru tetap gagal sebelum umur desain.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup analisis kasus Bab 6 sebelum tindakan perbaikan Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Mengalir langsung ke tindakan korektif terukur pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa mencari 'tepat satu' penyebab tunggal saat bukti fisik jelas membuktikan interaksi dua cacat nyata.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Laporan Kasus Sesuai ISO 15243</h3></summary>
  <p><strong>Catatan:</strong> Merangkum standar pencatatan posisi, foto makro, kode bantalan, dan klasifikasi kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi lembar catatan pemeriksaan bantalan standar yang dapat dipakai untuk perbandingan tren lintas tahun [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kali bantalan kritis dibongkar, catat identitas lengkap (termasuk sufiks C3/W33), posisi locating/non-locating, posisi jam 12, foto load zone cincin dalam/luar/rol/sangkar, data uji oli, serta kode mode ISO 15243:2017 [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sufiks W33: alur dan lubang pelumasan melingkar pada cincin luar bantalan rol sferis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Template ringkas: Identitas &amp; Sufiks → Riwayat Jam Jalan → Peta Load Zone → Uji Oli → Mode ISO 15243 → Akar Masalah [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Arsip foto terstruktur dari setiap pembongkaran memungkinkan engineer baru langsung melihat apakah umur bantalan fan IDF naik dari 18 bulan ke 60 bulan pasca-perbaikan [S1, S2]. Latihan: sebutkan satu data yang paling sering lupa dicatat saat membongkar bantalan dari poros (posisi jam 12 cincin luar).</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik dokumentasi keandalan lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan bagi pencatatan basis data perawatan di Buku 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil foto buram tanpa penggaris skala sehingga ukuran spalling tidak bisa dibandingkan antar-insiden.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kasus 2 (Pembangkit) — Tindakan Korektif dan Verifikasi</h2></summary>
<p><strong>Catatan:</strong> Merancang perbaikan mekanis, pelumasan, dan skema pemantauan kondisi untuk mencegah terulangnya kegagalan bantalan fan IDF.</p>
  <details>
  <summary><h3>A. Pembebasan Sisi Non-Locating dan Verifikasi Clearance C3</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan perbaikan perakitan mekanis agar pemuaian termal poros bebas bergerak tanpa mendorong aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua verifikasi wajib saat memasang ulang bantalan locating dan non-locating pada fan IDF [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Saat pemasangan ulang, pastikan bantalan sisi bebas (non-locating) ditempatkan di tengah dudukan dengan ruang geser aksial cukup (minimal &gt; 2× estimasi muai termal poros) serta bersihkan permukaan dudukan dari karat [S1]. Gunakan bantalan kode C3 sesuai kebutuhan termal dan ukur clearance sisa pasca-pengencangan adapter sleeve [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang muai aksial: celah kiri/kanan cincin luar di dalam plummer block sisi bebas; Clearance sisa: celah bebas rol setelah terpasang di poros tirus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi cepat: setelah poros berputar pada beban penuh dan mencapai kesetimbangan termal, pantau posisi aksial cincin luar sisi bebas serta beda suhu kedua baris rol [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan ulang dengan ruang geser ±5 mm dan clearance C3 terverifikasi langsung menurunkan suhu kerja bantalan inboard fan IDF dari ~78 °C menjadi ~61 °C [S1]. Latihan: mengapa kedua bantalan pada poros fan panjang dilarang keras sama-sama dikunci aksial?</p>
  <h4>Batas Cakupan</h4>
  <p>Langkah perakitan kasus; tabel batas clearance C3 standar mengikuti katalog pabrikan (misal SKF/FAG).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab akar masalah fisik pertama Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencangkan cincin pengunci penahan sisi luar di kedua ujung poros secara simetris karena mengira 'makin rapat makin kokoh'.</p>
  </details>
  <details>
  <summary><h3>B. Perbaikan Koil Pendingin, Segel Labirin, dan Program Uji Oli</h3></summary>
  <p><strong>Catatan:</strong> Menutup jalur masuk air pendingin dan debu abu terbang ke dalam sistem pelumasan bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang perbaikan sistem pendinginan serta standar uji terima kebersihan oli fan IDF [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Lakukan uji tekan hidrostatik pada koil pendingin air (ganti koil korosif atau pertimbangkan modifikasi ke pendingin udara sirip/oli eksternal agar bebas risiko air bocor ke dalam rumah bantalan) [S1]. Perbarui segel labirin (taconite/labyrinth seal) dan lakukan flushing tuntas sebelum mengisi oli baru berviskositas tepat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Taconite seal: segel labirin multi-jalur berisi gemuk penghalang debu halus berat; Flushing: pembilasan pipa/tangki oli hingga bersih dari emulsi lama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target verifikasi oli pasca-start: kadar air &lt; 200 ppm, tidak ada emulsi visual, dan nilai partikel memenuhi target ISO 4406 pabrik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peralihan dari koil pendingin dalam rumah ke penukar panas eksternal bertekanan oli lebih tinggi dari tekanan air menjamin bila terjadi kebocoran halus, air tidak akan masuk ke oli bantalan [S1]. Latihan: sebutkan mengapa menjaga tekanan oli sedikit lebih tinggi dari tekanan air pendingin menjadi trik desain aman.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi rekayasa tingkat kasus; perhitungan perpindahan kalor penukar panas berada di bidang Konversi Energi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab akar masalah kedua Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menuang oli baru ke dalam rumah bantalan yang masih berisi sisa endapan emulsi air–oli lama.</p>
  </details>
  <details>
  <summary><h3>C. Balancing Dinamis Impeler dan Penyelarasan Termal Motor–Fan</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan sumber getaran siklik tambahan yang mempercepat kelelahan bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan penyelarasan dingin (cold alignment) motor–fan IDF perlu memberi kompensasi kenaikan suhu (thermal growth) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Bersihkan kerak abu terbang dari sudu impeler, perbaiki pelat aus (wear liner), lalu lakukan dynamic balancing dua bidang sesuai kelas ISO 1940/21940 [S1]. Karena poros fan IDF dan rumah bantalannya naik suhu lebih tinggi dibanding motor listrik, perhitungkan kompensasi thermal growth saat melakukan laser alignment [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Thermal growth: pergeseran posisi vertikal poros akibat pemuaian tiang penyangga panas; Dynamic balancing: penyeimbangan massa impeler pada dua bidang aksial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh hitung pemuaian tiang penyangga: $\Delta h = \alpha \cdot h \cdot \Delta T$. Bila tinggi pedestal $h = 1.000\text{ mm}$, $\alpha = 12 \times 10^{-6}/\text{K}$, dan kenaikan suhu $\Delta T = 40\text{ K}$, sumbu fan naik $0,48\text{ mm}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengompensasi sumbu motor sedikit lebih tinggi ~0,4–0,5 mm pada kondisi dingin membuat kopling tepat sejajar saat unit mencapai suhu operasi panas penuh [S1]. Latihan: mengapa balancing impeler tidak boleh dilakukan sebelum kerak abu lama dibersihkan tuntas?</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan praktis pada kasus fan IDF; prosedur balancing lanjut dibahas di rumpun Getaran.</p>
  <h4>Keterkaitan</h4>
  <p>Menekan beban radial sekunder pada bantalan baru.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan alignment dingin hingga '0,00 mm' tepat lalu heran ketika getaran 2× RPM muncul tinggi saat fan sudah panas.</p>
  </details>
  <details>
  <summary><h3>D. Pemantauan Berkelanjutan dan Kriteria Verifikasi 6–12 Bulan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan indikator objektif yang memastikan keandalan fan IDF benar-benar pulih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan empat indikator verifikasi keberhasilan kasus fan IDF beserta frekuensi pemantauannya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi keberhasilan dipantau kontinu selama minimal 6 bulan: (1) suhu bantalan stabil (&lt; 65–70 °C sesuai desain), (2) amplitudo getaran keseluruhan dan puncak BPFO/BPFI berada di zona hijau normal ISO 20816, (3) kadar air oli tetap &lt; 200 ppm pada uji bulanan/kuartalan, dan (4) zero trip terkait bantalan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zona hijau ISO 20816: tingkat getaran aman untuk operasi kontinu jangka panjang tanpa batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi berkala: bandingkan grafik tren suhu, vibrasi, dan kadar air oli sebelum vs sesudah modifikasi pada rapat keandalan bulanan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah enam bulan operasi beban puncak, tidak ditemukan lonjakan puncak BPFO pada spektrum frekuensi tinggi dan suhu operasi stabil di 60–62 °C [S1]. Latihan: sebutkan mengapa uji air oli pertama sebaiknya dilakukan lebih awal (misal 2 minggu pasca-start) sebelum kembali ke jadwal kuartalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria penutupan teknis kasus fan IDF.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahap verifikasi Kasus 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai perbaikan sukses hanya karena fan tidak macet selama minggu pertama komisioning.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Kunci dari Kasus Fan IDF Pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Menarik prinsip umum kegagalan bantalan mesin bersuhu panas untuk ditransfer ke aset lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan tiga aturan pencegahan universal bagi bantalan mesin panas (pompa boiler, blower, kiln fan) [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pelajaran kunci: (1) selalu pisahkan peran locating dan non-locating serta ukur ruang muai termal poros, (2) awasi air bebas di oli pendingin karena merusak lebih cepat daripada sekadar kenaikan jam jalan, dan (3) gunakan getaran frekuensi tinggi (BPFO/BPFI) sebagai alarm dini — bukan menunggu suhu melonjak [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transfer prinsip: panduan desain perakitan dan pemantauan untuk seluruh peralatan rotasi panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar cek cepat semua fan panas: clearance C3/C4? ruang geser bebas? segel labirin utuh? koil pendingin bebas bocor? kompensasi thermal growth terpasang? [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan paket pemeriksaan yang sama pada seluruh primary air (PA) fan dan ID fan dalam satu pembangkit secara dramatis menurunkan angka gangguan tidak terjadwal [S1]. Latihan: pilih satu blower panas di industri Anda dan periksa kelima butir daftar cek tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 7 dan jembatan ke Kasus 3 (Kopling Kompresor Pupuk).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Kasus 2 dan membuka Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan bantalan fan gas buang panas seolah sama persis dengan bantalan kipas angin ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kasus 3 (Pupuk) — Data dan Gejala Kopling Kompresor</h2></summary>
<p><strong>Catatan:</strong> Memulai studi kasus ketiga: kegagalan kopling fleksibel (disc/diaphragm coupling) pada kompresor sentrifugal pabrik pupuk (amonia/urea).</p>
  <details>
  <summary><h3>A. Karakter Sistem Kopling Kompresor Pupuk Putaran Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lingkungan kecepatan tinggi, torsi kontinu, dan sensitivitas penyelarasan pada kopling kompresor pabrik pupuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua fungsi utama kopling fleksibel pada kompresor proses serta batas kompensasinya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kompresor gas proses pabrik pupuk (misal sintesis gas/CO2) berputar ribuan hingga &gt; 10.000 rpm dengan daya megawatt, memakai kopling fleksibel logam tanpa pelumas (disc pack atau diaphragm) [S1]. Kopling berfungsi menyalurkan torsi penuh sekaligus menyerap sedikit ketidaksejajaran sudut/aksial akibat pemuaian termal tanpa menimbulkan gaya reaksi besar ke bantalan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Flexible disc coupling: kopling logam berpaket pelat tipis lentur yang bebas pelumasan dan bebas backlash; API 671: standar kopling khusus turbomachinery kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh hitung torsi nominal putar cepat: $T = 9.550 \times P / n$. Untuk kompresor $P = 4.000\text{ kW}$ pada $n = 8.000\text{ rpm}$, $T = 9.550 \times 4.000 / 8.000 = 4.775\text{ N}\cdot\text{m}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meski torsi statisnya jauh lebih kecil daripada kiln semen, frekuensi lentur bolak-balik pada paket disc mencapai 8.000 siklus/menit (~11,5 juta siklus/hari!) — sedikit saja misalignment langsung memicu patah lelah sangat cepat [S1]. Latihan: hitung jumlah siklus beban paket disc dalam 30 hari pada 6.000 rpm (hasil ≈ $2,59 \times 10^8$ siklus).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kegagalan kopling dan antarmuka poros; desain rotor/impeler aerodinamis kompresor ada di rumpun Turbin, Pompa, dan Kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konteks operasi wajib bagi analisis retak kopling Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kopling fleksibel dapat menggantikan pekerjaan laser alignment yang buruk.</p>
  </details>
  <details>
  <summary><h3>B. Tren Getaran 2× RPM, Harmonisa, dan Fase Lintas Kopling</h3></summary>
  <p><strong>Catatan:</strong> Membaca gejala awal kelelahan kopling fleksibel dan misalignment panas pada sistem pemantauan online (proximity probe).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanda vibrasi misalignment sudut/paralel ($2\times\text{RPM}$ dan beda fase $180^\circ$) dari gejala unbalance biasa [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ketidaksejajaran poros di antara penggerak (turbin uap/motor) dan kompresor lazim memunculkan lonjakan harmonik $2\times\text{RPM}$ disertai komponen getaran aksial tinggi serta pergeseran fase sekitar $180^\circ$ di kedua sisi kopling [S1]. Pada kopling disc, bunyi dering logam atau kenaikan getaran aksial tiba-tiba menandakan pelat disc mulai retak [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Harmonik 2× RPM: getaran pada dua kali kecepatan putar poros; Proximity probe: sensor eddy current pengukur getaran poros relatif terhadap bantalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola pembeda cepat: dominan radial $1\times$ → unbalance; kuat radial &amp; aksial $2\times$ + fase berlawanan lintas kopling → misalignment / masalah kopling [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum baut kopling putus, tren online menunjukkan getaran aksial meningkat tajam pada beban penuh namun turun kembali saat beban gas diturunkan — indikasi pergeseran termal pipa atau fondasi [S1]. Latihan: mengapa sinyal getaran aksial tinggi di kedua ujung kopling wajib segera ditindaklanjuti pada mesin putar cepat?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan tren praktis kasus kopling; bukan perancangan sensor eddy current.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data pendukung untuk analisis mekanisme gagal Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira getaran $2\times$ yang tinggi pada beban penuh dapat diabaikan selama nilai keseluruhan (overall mm/s) masih sedikit di bawah trip.</p>
  </details>
  <details>
  <summary><h3>C. Audit Data Penyelarasan Panas, Pipe Strain, dan Kondisi Fondasi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah pergeseran poros dipicu tegangan pipa (pipe strain) atau baut fondasi kendur (soft foot).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara gaya pipa gas bertekanan panas menarik rumah kompresor keluar dari garis sumbu [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada pabrik pupuk, pipa gas proses berukuran besar bersuhu/bertekanan tinggi sering memberikan gaya dan momen lentur ke nosel kompresor bila gantungan pegas pipa (spring hanger) macet atau salah setel [S1]. Selain itu, soft foot pada dudukan baseplate dapat melengkungkan rangka mesin saat baut dikencangkan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pipe strain: beban mekanis berlebih dari pipa ke casing mesin akibat ekspansi termal tak terkendali; Soft foot: ketidakrataan satu atau lebih kaki mesin sebelum dibaut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan lapangan: pasang dial indicator pada kopling lalu kendurkan flensa pipa (untuk cek pipe strain) serta periksa pergerakan kaki mesin saat satu baut fondasi dikendurkan (cek soft foot) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam salah satu kasus shutdown, pergeseran casing kompresor terukur mencapai 0,35 mm begitu flensa pipa buang dilepas — langsung menjelaskan mengapa misalignment panas berulang kali muncul [S1]. Latihan: sebutkan batas umum soft foot yang disarankan sebelum laser alignment (&lt; 0,05 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan antarmuka mekanis kompresor; analisis tegangan pipa penuh (CAESAR II) berada di Buku 45.</p>
  <h4>Keterkaitan</h4>
  <p>Faktor kunci untuk memverifikasi akar masalah eksternal pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melakukan alignment poros ulang berulang-ulang tanpa pernah mengecek apakah flensa pipa menarik casing kompresor.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan Kondisi Baut, Korosi Retak Tegangan, dan Lingkungan Pupuk</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit pengaruh atmosfer pabrik pupuk (uap amonia, urea, kelembapan) pada material baut dan pelat disc kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi risiko korosi atmosferik dan penggetasan pada baut/pelat kopling baja paduan di pabrik pupuk [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Lingkungan pabrik pupuk mengandung uap amonia ($NH_3$), debu urea higroskopis, dan kelembapan tinggi yang mempercepat korosi celah (crevice corrosion) serta kelelahan berbantuan korosi (corrosion fatigue) pada pelat baja tipis disc pack [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Corrosion fatigue: penurunan tajam batas lelah logam akibat interaksi tegangan siklik dan lingkungan korosif; Crevice corrosion: korosi tersembunyi di celah antar-pelat tipis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek bukti lapangan: periksa noda karat cokelat/kemerahan (fretting corrosion atau karat kimia) di antara lembaran pelat disc serta kondisi baut penegang (torsi &amp; penguncian ulir) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun kopling dilindungi penutup (coupling guard), uap lembap amonia dapat masuk lewat ventilasi dan mengendap di sela paket disc hingga memicu retak korosi dini [S1]. Latihan: mengapa material baja tahan karat presipitasi atau paduan nikel kerap dipilih untuk paket disc di area kimia agresif?</p>
  <h4>Batas Cakupan</h4>
  <p>Identifikasi risiko lingkungan kimia; rekayasa korosi mendalam dibahas pada rumpun Korosi dan Proteksi Permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data pembanding dalam analisis fraktografi Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang baut pengganti kelas baja sembarangan dari gudang umum tanpa sertifikat kekuatan dan ketahanan korosi sesuai API 671.</p>
  </details>
  <details>
  <summary><h3>E. Riwayat Balancing Spacer, Torsi Baut, dan Perubahan Operasi</h3></summary>
  <p><strong>Catatan:</strong> Mencatat sejarah perawatan terakhir (termasuk torsi pengencangan baut dan modifikasi kapasitas kompresor).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga kesalahan perakitan umum pada kopling disc pack berkecepatan tinggi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga kesalahan klasik saat perawatan: (1) baut kopling kurang torsi sehingga pelat bergeser dan aus di lubang baut (fretting), (2) baut terlalu kencang atau dicampur mur bekas yang tidak seimbang massanya, dan (3) salah arah pasang spacer/washer tipis yang mengunci kelenturan aksial paket disc [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spacer: poros penghubung di antara dua paket disc yang memberi jarak fleksibel; Backlash: celah bebas putar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit catatan perakitan: cocokkan urutan pasang baut, nilai torsi terkalibrasi, berat pasangan baut (weight-matched), dan catatan riwayat lonjakan beban (surge) kompresor [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada putaran 8.000 rpm, selisih massa hanya beberapa gram di radius luar kopling menghasilkan gaya sentrifugal besar yang terus-menerus membebani bantalan dan paket disc [S1]. Latihan: mengapa baut dan mur kopling putar cepat wajib diganti satu set seimbang (weight-matched)?</p>
  <h4>Batas Cakupan</h4>
  <p>Audit perawatan mekanis kopling; dinamika surge aerodinamis kompresor tidak dibahas detail.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi paket data Bab 8 sebelum masuk ke analisis Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencangkan baut kopling berkecepatan tinggi hanya dengan kunci ring manual 'secukupnya' tanpa kunci torsi terkalibrasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kasus 3 (Pupuk) — Analisis Kegagalan dan Akar Masalah</h2></summary>
<p><strong>Catatan:</strong> Menganalisis patah lelah lentur/torsi pada paket disc serta baut kopling kompresor dan menetapkan akar masalah sistemik.</p>
  <details>
  <summary><h3>A. Membedakan Patah Lelah Lentur, Torsi Berlebih, dan Fretting di Baut</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis mekanisme gagal dominan dari permukaan patah baut dan lembaran disc pack.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ciri visual retak akibat misalignment tinggi vs torsi kejut vs baut kendur pada kopling disc [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Retak lelah simetris tepat di sekeliling lubang baut disc umumnya menandakan lentur siklik berlebih akibat misalignment sudut atau pergeseran aksial di luar batas desain [S1]. Sebaliknya, sobekan memanjang searah putaran disertai tekukan pelat (buckling) menandakan torsi kejut/overload, sedangkan serbuk merah kecokelatan (fretting debris) di sekitar lubang menandakan baut kurang torsi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Buckling disc: pelat tipis melengkung permanen akibat torsi puncak melebihi kapasitas; Fretting: aus getar mikroskopis akibat gesekan kecil pada sambungan baut yang kurang rapat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks diagnosis cepat: (1) patah lurus di lubang + beach marks halus → misalignment siklik; (2) pelat tertekuk/sobek miring 45° → torsi kejut; (3) serbuk cokelat + lubang lonjong → baut kurang torsi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan kopling kompresor pupuk memperlihatkan sobekan retak lelah lurus berawal di tepi lubang baut paket disc sisi kompresor tanpa tanda tekukan buckling — menyingkirkan dugaan lonjakan torsi tunggal [S1]. Latihan: sebutkan penyebab bila lubang baut disc tampak berubah lonjong kemerahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis visual mekanisme gagal kopling; tidak membahas fatigue baling-baling kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data pengumpulan Bab 8 dengan uji metalurgi subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti kopling dengan tipe berdaya torsi lebih besar padahal kegagalan dipicu misalignment sudut dan baut kendur.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Metalurgi: Inisiasi Korosi Pitting dan Retak Lelah</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah lingkungan amonia/urea berperan sebagai pemicu awal retak mikro pada permukaan pelat tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana satu lubang korosi mikro (pit) di permukaan pelat disc memangkas umur lelah hingga &gt; 50% [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada ketebalan pelat disc yang sangat tipis (&lt; 0,5–1,0 mm), satu pit korosi kecil saja di tepi lubang baut sudah melipatgandakan faktor konsentrasi tegangan ($K_t$) dan menjadi titik mula retak lelah (origin) [S1]. Analisis SEM/EDS pada origin retak dapat membuktikan keberadaan residu belerang, klorida, atau senyawa korosif pabrik pupuk [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Korosi pitting: lubang korosi sangat kecil namun dalam yang menjadi pemusat tegangan; EDS: analisis unsur kimia mikro di dalam SEM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konfirmasi: periksa origin retak di bawah SEM → cek adanya pit korosi → uji EDS untuk mendeteksi unsur kontaminan (Cl, S, N) → bandingkan terhadap dokumen material asli [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil SEM/EDS menemukan pit dangkal berisi endapan klorida di tepi lubang disc baja biasa, yang kemudian memicu retak lelah berlipat di bawah lentur misalignment [S1]. Latihan: mengapa pelat tipis jauh lebih peka terhadap pit korosi dibandingkan poros baja tebal?</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi lab dasar pada kasus kopling.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat hubungan antara audit lingkungan Bab 8.D dan akar masalah subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keberadaan karat tipis 'kosmetik' pada permukaan lembaran disc sebelum dipasang.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Tegangan Tambahan Akibat Misalignment dan Pipe Strain</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif mengapa sedikit kelebihan sudut misalignment memicu kelelahan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan non-linier antara sudut misalignment aktual terhadap batas katalog kopling disc (misal $0,25^\circ\text{–}0,5^\circ$) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap paket disc dirancang menahan misalignment sudut tertentu (umumnya $\le 0,25^\circ\text{–}0,5^\circ$ per paket) untuk umur lelah tak hingga [S1]. Begitu misalignment akibat pipe strain + pemuaian termal melampaui batas sudut tersebut, tegangan lentur bolak-balik melewati batas ketahanan lelah (endurance limit) dan umur pakai merosot tajam [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Endurance limit: batas tegangan siklik di bawahnya baja dapat bertahan sangat lama (&gt; $10^7$ siklus); Misalignment sudut: sudut perpotongan sumbu dua poros.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi praktis offset sudut: untuk jarak antar-flensa (DBSE) $L = 400\text{ mm}$, offset paralel $\Delta y = 2,0\text{ mm}$ menghasilkan sudut $\theta \approx \arctan(2,0 / 400) \approx 0,29^\circ$ per paket disc [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika katalog kopling membatasi sudut maksimum $0,25^\circ$ dan kombinasi pipe strain plus thermal growth menghasilkan offset $2,5\text{ mm}$ pada $L = 400\text{ mm}$ ($0,36^\circ$), paket disc bekerja ~44% di atas batas lentur desainnya [S1]. Latihan: hitung sudut misalignment jika offset paralel $1,0\text{ mm}$ dan jarak antar-flensa $500\text{ mm}$ (hasil ≈ $0,11^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan pendekatan geometri sederhana; analisis FEA pelat disc bertumpuk berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan dampak langsung pipe strain Bab 8.C terhadap retak lelah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai offset 'cuma 2 mm' itu kecil pada mesin putar 8.000 rpm tanpa menghitung sudut aktual terhadap jarak spacer.</p>
  </details>
  <details>
  <summary><h3>D. Penetapan Akar Masalah Fisik dan Sistemik Kasus Kopling</h3></summary>
  <p><strong>Catatan:</strong> Merangkai bukti vibrasi, pipe strain, misalignment, dan korosi mikro ke dalam kesimpulan RCA yang bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan akar masalah gabungan (fisik + sistemik) untuk kegagalan kopling kompresor pabrik pupuk [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Akar masalah fisik: kelelahan lentur siklik pada paket disc yang dipercepat oleh (1) misalignment panas akibat pipe strain dari spring hanger pipa macet dan (2) pit korosi mikro dari uap kimia lembap [S1]. Akar sistemiknya: ketiadaan target kompensasi panas berbasis pengukuran online dan tiadanya pemeriksaan rutin kondisi spring hanger pipa kritis [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar sistemik: celah tata kelola perawatan pipa dan verifikasi alignment panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon keputusan singkat: Patah disc → Retak lelah sudut di lubang baut → Tegangan siklik &gt; endurance limit + pit korosi → Pipe strain (spring hanger macet) + uap amonia → Tidak ada audit spring hanger &amp; penutup kopling belum kedap [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menuntaskan ketiga sisi (pipe strain, proteksi korosi/material, dan verifikasi alignment panas), kegagalan kopling berulang berhasil dihentikan [S1]. Latihan: sebutkan mengapa memperbaiki alignment tanpa melepaskan spring hanger yang macet akan gagal lagi di start berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesimpulan RCA terfokus pada sistem kopling dan antarmukanya.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari tindakan perbaikan terukur pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup kasus hanya dengan mengganti kopling baru memakai merek berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Risiko Keselamatan Akibat Patahnya Kopling Putar Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti bahaya lontaran serpihan energi tinggi dan kegagalan mendadak pada kompresor gas mudah terbakar/beracun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua perlindungan wajib di area kopling kompresor pupuk: coupling guard kokoh dan alarm trip vibrasi/aksial [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Bila kopling putar 8.000 rpm patah mendadak, energi rotasi tinggi dapat melontarkan pecahan baut/spacer menembus penutup tipis dan memicu kebocoran gas proses atau cedera berat [S1]. Karena itu, coupling guard wajib dirancang kokoh (bukan pelat seng tipis) dan sistem proteksi vibrasi otomatis harus dikalibrasi akurat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fail-safe containment: penutup kopling yang mampu menahan serpihan saat gagal; Automatic trip: pemutus daya otomatis bila getaran melampaui ambang bahaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan keselamatan pasca-kasus: (1) pastikan coupling guard bebas celah korosi dan baut pengikat utuh, (2) uji fungsi trip alarm getaran aksial, (3) pastikan prosedur lockout/tagout (LOTO) dipatuhi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Banyak pabrik pupuk mengadopsi coupling guard tahan percikan (non-sparking material) dan tertutup rapat dengan ventilasi terkontrol guna mengurangi risiko api sekaligus korosi [S1]. Latihan: sebutkan satu risiko utama jika teknisi menonaktifkan (bypass) trip getaran tinggi saat kompresor sedang kritis produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek keselamatan mekanis terapan; audit K3 penuh/SMK3 berada di Buku 62 dan Buku 71.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar ke tindakan korektif Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap coupling guard hanya berfungsi mencegah tangan menyentuh poros yang berputar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kasus 3 (Pupuk) — Tindakan Korektif dan Verifikasi</h2></summary>
<p><strong>Catatan:</strong> Merancang perbaikan mekanis, pembebasan pipe strain, peningkatan proteksi korosi kopling, serta metrik verifikasi pada kompresor pabrik pupuk.</p>
  <details>
  <summary><h3>A. Pembebasan Pipe Strain dan Rekalibrasi Spring Hanger</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan gaya luar pipa panas yang terus-menerus menarik rumah kompresor keluar dari garis sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan urutan kerja aman memeriksa dan menyetel ulang spring hanger pipa proses sebelum laser alignment [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Langkah pertama bukan menyetel ulang kopling, melainkan mengaudit dan memperbaiki seluruh spring hanger pipa isap/buang yang macet atau kehilangan beban [S1]. Setelah gaya pipa dikembalikan ke batas desain OEM (umumnya pergerakan poros &lt; 0,05 mm saat baut flensa dilepas), barulah laser alignment dilakukan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cold-set spring hanger: penyetelan posisi awal gantungan pegas saat pipa dingin agar beban seimbang saat pipa panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan wajib: periksa/bebaskan spring hanger → lepas sementara baut flensa pipa → ukur pergerakan dial indicator (&lt; 0,05 mm) → pasang kembali flensa → cek soft foot → laser alignment [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah dua unit spring hanger pipa buang yang macet diganti, defleksi casing kompresor saat flensa dilepas turun drastis dari 0,35 mm menjadi 0,03 mm [S1]. Latihan: mengapa pemeriksaan spring hanger wajib masuk jadwal inspeksi rutin setiap kali turnaround pabrik pupuk?</p>
  <h4>Batas Cakupan</h4>
  <p>Langkah praktis perbaikan antarmuka mekanis; desain ulang jalur pipa ada di Buku 45.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab akar masalah fisik pertama Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang baut paksa (force-fitting) menggunakan dongkrak pada flensa pipa yang tidak sejajar lalu langsung menyelaraskan kopling.</p>
  </details>
  <details>
  <summary><h3>B. Upgrade Material Paket Disc dan Proteksi Lingkungan Kimia</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan ketahanan korosi lelah paket disc sekaligus memperketat perlindungan uap amonia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat peningkatan material paket disc (misal baja tahan karat tahan korosi / paduan nikel) dibanding baja karbon biasa di atmosfer pupuk [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Untuk mencegah pit korosi mikro di lingkungan uap amonia/urea lembap, paket disc diganti ke grade baja tahan karat berkekuatan tinggi (sesuai API 671) dan baut pengganti dibeli satu set seimbang bersertifikat OEM [S1]. Coupling guard turut diperbaiki kerapatan segelnya serta dilengkapi ventilasi udara bersih kering bila perlu [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Weight-matched bolts: satu set baut–mur yang ditimbang berpasangan agar tidak menimbulkan ketidakseimbangan pada putaran tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penggantian: (1) pastikan spesifikasi API 671 tercantum di PO, (2) periksa sertifikat material/balancing vendor, (3) kencangkan baut bersilangan bertahap memakai kunci torsi terkalibrasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kombinasi paket disc tahan korosi dan baut bersertifikat menurunkan risiko timbulnya retak korosi lelah meski saat kelembapan pabrik meningkat di musim hujan [S1]. Latihan: mengapa pemakaian satu baut cadangan berbeda merek di tengah set baut kopling lama dapat memicu getaran tinggi?</p>
  <h4>Batas Cakupan</h4>
  <p>Perbaikan material tingkat kasus; pemilihan paduan tahan korosi umum berada di rumpun Korosi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab akar masalah kedua Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti paket disc dengan lembaran pelat biasa buatan bengkel lokal untuk mengejar start-up cepat.</p>
  </details>
  <details>
  <summary><h3>C. Kompensasi Alignment Panas (Hot Alignment Target) Berbasis Data</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan offset dingin yang tepat sehingga saat kompresor panas beroperasi penuh, sumbu benar-benar segaris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan pembacaan cold alignment dan hot alignment pada mesin kompresor putaran tinggi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan sensor termal atau pembacaan hot-alignment check tepat setelah kompresor dimatikan dari kondisi beban penuh (hot check) untuk merekam pergeseran vertikal dan horizontal aktual [S1]. Angka pergeseran itu lalu dijadikan target offset dingin terukur pada alignment berikutnya [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hot alignment check: pengukuran posisi sumbu poros segera setelah unit panas berhenti sebelum rangka mendingin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan hitung target dingin: jika kompresor naik +0,30 mm saat panas dibanding penggerak, posisikan poros kompresor 0,30 mm lebih rendah saat kondisi dingin [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menerapkan target offset panas hasil pengukuran langsung berhasil menekan amplitudo getaran $2\times\text{RPM}$ sebesar ~70% saat kompresor masuk beban puncak [S1]. Latihan: mengapa penyelarasan dingin tepat '0,00 mm' justru sering salah untuk turbin–kompresor?</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik alignment presisi tingkat kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemantauan getaran Bab 8.B dengan keberhasilan perbaikan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan angka perkiraan buku umum untuk ekspansi termal tanpa pernah memverifikasinya lewat hot check aktual.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Verifikasi Keberhasilan Pasca-Start 6–12 Bulan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tolok ukur kuantitatif untuk mengonfirmasi bahwa kopling kompresor aman bekerja jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan empat indikator verifikasi pasca-perbaikan kasus kopling kompresor [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi keberhasilan dipantau minimal satu siklus 6–12 bulan: (1) getaran aksial dan radial $2\times\text{RPM}$ stabil di zona hijau normal, (2) suhu rumah bantalan stabil tanpa kenaikan bertahap, (3) inspeksi boroskopi/visual saat stop singkat nihil tanda karat/fretting di lubang baut disc, dan (4) zero trip kopling [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi boroskopi: pengamatan visual lubang baut atau celah paket disc melalui celah inspeksi tanpa membongkar penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi berkala: bandingkan spektrum FFT online bulan ke-1, ke-3, ke-6, dan ke-12 terhadap baseline komisioning [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 12 bulan operasi kontinu, komponen getaran $2\times\text{RPM}$ tetap rendah stabil dan pemeriksaan baut menunjukkan kondisi bersih bebas serbuk merah fretting [S1]. Latihan: tindakan apa yang harus segera diambil jika getaran aksial mendadak naik lagi saat perubahan suhu siang–malam ekstrem?</p>
  <h4>Batas Cakupan</h4>
  <p>Penutupan teknis Kasus 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahap kelima Kasus 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa getaran keseluruhan tanpa memisahkan tren harmonik $2\times\text{RPM}$ dan aksial.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Kunci dari Kasus Kopling Kompresor Pupuk</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prinsip transferabel untuk seluruh mesin putar cepat berpenggerak turbin atau motor besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan tiga pelajaran inti kasus kopling kompresor untuk diterapkan pada pompa atau blower putar cepat lainnya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pelajaran inti: (1) kopling fleksibel tidak menyembuhkan pipe strain atau alignment buruk, (2) pada putaran tinggi, pit korosi sekecil apa pun pada pelat tipis segera menjadi pemicu patah lelah, dan (3) target alignment wajib mengikuti kondisi panas aktual (hot state), bukan sekadar angka dingin [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transfer lintas unit: berlaku bagi pompa air umpan boiler (BFP), kompresor udara sentrifugal, dan turbin uap pembangkit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas mesin putar cepat: bebaskan pipa → cek soft foot → pasang set baut seimbang dengan torsi terkalibrasi → setel target panas → pantau getaran $2\times$ dan aksial [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Banyak pabrik petrokimia memasukkan pemeriksaan wajib spring hanger dan torsi baut kopling API 671 ke daftar pra-start-up setiap turnaround besar [S1]. Latihan: sebutkan satu aset putar cepat lain di pabrik yang berisiko mengalami pipe strain serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 10 dan pengantar ke Kasus 4 (Penggerak Konveyor Tambang).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Kasus 3 dan membuka Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh masalah kopling putar tinggi dapat diselesaikan hanya dengan membeli kopling yang lebih mahal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kasus 4 (Tambang) — Data dan Gejala Penggerak Konveyor</h2></summary>
<p><strong>Catatan:</strong> Memulai studi kasus keempat: kegagalan sistem penggerak belt conveyor tambang (gearbox/pulley shaft/fluid coupling) yang bekerja di lingkungan impuls berat.</p>
  <details>
  <summary><h3>A. Profil Sistem Drive Konveyor Tambang dan Beban Impuls</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan susunan motor–fluid coupling–gearbox–head pulley serta tantangan start berbeban penuh di area terbuka tambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi fluid coupling dalam meredam beban kejut saat start-up belt conveyor tambang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Belt conveyor utama tambang menyalurkan batubara/bijih ribuan ton per jam secara kontinu dengan risiko start berbeban penuh (jammed start) dan lonjakan beban material tak merata [S1]. Sistem penggeraknya lazim terdiri atas motor listrik, fluid coupling (pembatas torsi lunak), gearbox reduksi tertutup, dan poros head pulley [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Head pulley: drum penggerak utama penarik sabuk konveyor; Fluid coupling: kopling fluida penjinak torsi awal agar motor tidak menghentak gearbox.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi gaya tarik sabuk kasar: daya $P = F \cdot v / \eta$. Untuk konveyor berdaya $P = 600\text{ kW}$, kecepatan sabuk $v = 4,0\text{ m/s}$, dan efisiensi $\eta = 0,88$, gaya tarik efektif sekitar $F = (600.000 \times 0,88) / 4,0 = 132.000\text{ N}$ ($132\text{ kN}$) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila batu berukuran besar menyangkut di chute atau tegangan sabuk dinaikkan berlebihan, torsi impuls sesaat dapat melampaui 200% torsi nominal dan menghantam poros maupun gigi gearbox [S1]. Latihan: hitung gaya tarik efektif jika daya $400\text{ kW}$, kecepatan $3,2\text{ m/s}$, efisiensi $0,85$ (hasil ≈ $106,3\text{ kN}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kegagalan mekanis unit penggerak; desain sabuk elastomer atau struktur rangka baja jembatan konveyor tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konteks operasi bagi analisis patah poros dan kerusakan gearbox di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira beban konveyor tambang bersifat stabil datar sepanjang hari tanpa memperhitungkan lonjakan start dan bongkar muat.</p>
  </details>
  <details>
  <summary><h3>B. Riwayat Start-Up Berat, Fuse Plug Fluid Coupling, dan Overheat</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan data berapa kali fluid coupling mengalami slip berlebih hingga suhu naik atau fuse plug meleleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan arti melelehnya fusible plug pada fluid coupling sebagai tanda kelebihan torsi/beban macet berulang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Fusible plug pada fluid coupling berfungsi melepas oli bila suhu fluida melampaui batas aman akibat slip lama (tanda sabuk macet atau beban berlebih) [S1]. Catatan penggantian fusible plug yang terlalu sering adalah bukti kuat adanya masalah mekanis di hulu atau salah pengisian volume oli kopling [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fusible plug: sumbat pengaman leleh termal pada fluid coupling; Slip berlebih: perbedaan putaran input–output kopling yang mengubah energi mekanis menjadi panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit log kejadian: kumpulkan daftar seluruh insiden trip arus tinggi, kebocoran oli, penggantian fusible plug, dan jam start-stop selama 6 bulan terakhir [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ditemukan catatan bahwa teknisi mengganti sumbat pengaman standar dengan baut baja solid sementara agar konveyor 'cepat jalan lagi' — tindakan berbahaya yang menghilangkan proteksi torsi berlebih gearbox [S1]. Latihan: sebutkan dampak fatal jika fusible plug fluid coupling diganti baut pejal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengumpulan bukti operasi dan keselamatan dasar kasus tambang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi petunjuk krusial pada analisis akar masalah Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menormalisasi kebiasaan mengisi ulang oli kopling fluida dengan viskositas dan volume tak terukur.</p>
  </details>
  <details>
  <summary><h3>C. Kondisi Lingkungan Tambang: Lumpur, Air Hujan, dan Debu Silika</h3></summary>
  <p><strong>Catatan:</strong> Mencatat paparan kontaminan luar ruang terhadap breather gearbox, segel poros, dan pendingin kipas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua jalur utama masuknya air hujan dan lumpur ke dalam gearbox konveyor luar ruang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Gearbox konveyor bekerja di bawah hujan, lumpur, dan panas terik matahari sehingga mengalami siklus 'bernapas' (udara masuk saat dingin malam hari membawa kelembapan/debu lewat breather cap terbuka) [S1]. Selain itu, segel poros aus oleh debu silika membuka jalan bagi air dan lumpur masuk mengotori oli [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Desiccant breather: saringan pernapasan gearbox berisi penyerap lembap dan filter debu halus; Thermal breathing: keluar–masuknya udara akibat naik–turun suhu oli gearbox.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat sampel oli gearbox: periksa viskositas, kadar air (ppm), partikel silika (Si), serta serpihan besi (Fe) dan perunggu/tembaga (Cu) dari bantalan/bushing [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Oli gearbox konveyor yang keruh cokelat seperti susu kopi dengan kadar air &gt; 1.000 ppm dan silikon tinggi menunjukkan kegagalan breather serta segel poros secara bersamaan [S1]. Latihan: sebutkan keuntungan mengganti tutup breather logam biasa dengan desiccant breather berpenghalang air.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit lingkungan kasus tambang.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung diagnosis keausan abrasif roda gigi di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penutup seng sederhana di atas gearbox sudah cukup mencegah masuknya udara lembap dan debu.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan Tegangan Sabuk, Baut Pengikat, dan Poros Head Pulley</h3></summary>
  <p><strong>Catatan:</strong> Mengecek beban radial berlebih dari tensioner sabuk dan ketidakselarasan bantalan poros output.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan antara penyetelan take-up (penegang sabuk) terlalu ketat dengan patah lelah lentur poros head pulley [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Penegang sabuk (gravity atau screw take-up) yang disetel melebihi kebutuhan gesek menarik poros head pulley dengan gaya radial konstan sangat besar [S1]. Saat poros berputar, setiap titik di permukaan poros menerima tegangan tarik–tekan bolak-balik penuh (rotating bending fatigue) tepat di bahu tangga poros (step fillet) atau alur pasak (keyway) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Take-up tension: gaya tarik awal agar sabuk tidak selip di drum penggerak; Rotating bending: lentur bolak-balik akibat rotasi poros di bawah beban radial tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek lapangan: ukur panjang lendutan sabuk, verifikasi beban pemberat take-up terhadap desain, serta periksa kelurusan kedua plummer block poros head pulley [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu insiden tambang, tim operasi menambah balok beton pemberat tambahan pada menara take-up untuk menghentikan selip saat hujan — secara tidak sengaja melipatgandakan beban lentur pada poros output [S1]. Latihan: di mana lokasi paling rawan terjadinya retak lelah pada poros head pulley (di ujung alur pasak atau sudut tajam bahu poros)?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan beban mekanis kasus konveyor.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data utama untuk analisis patah poros di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah beban pemberat sabuk sembarangan hanya untuk mengatasi permukaan lagging karet drum yang sudah licin aus.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Visual Awal Poros Patah dan Gigi Gearbox</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan potongan poros/kopling dan sampel oli sebelum dibongkar penuh di bengkel tambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci foto wajib yang harus diambil di lokasi konveyor sesaat setelah poros patah atau gearbox macet [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Foto posisi pecahan poros di dalam hub pulley, periksa apakah ada tanda goresan fretting di dalam lubang hub (fit longgar), catat arah putaran kerja, foto kondisi roda gigi gearbox yang masih terpasang, dan ambil sampel oli dari keran bawah sebelum tangki dikuras [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fretting corrosion di hub: serbuk karat merah akibat celah longgar antara poros dan hub pulley/kopling.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist lapangan: foto arah putar + lokasi tepat patahan relatif terhadap keyway/bahu poros + jarak bebas bantalan + warna/bau oli gearbox [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keberadaan alur pasak yang melebar disertai serbuk cokelat kemerahan di sekitar patahan langsung mengarahkan analisis ke kombinasi fit longgar dan kelelahan lentur [S1]. Latihan: mengapa sangat penting menandai 'sisi beban' (arah menuju sabuk) pada potongan poros yang patah?</p>
  <h4>Batas Cakupan</h4>
  <p>Protokol pengumpulan bukti Bab 11 sebelum analisis Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahap pengumpulan data Kasus 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyeret potongan poros patah di atas tanah berlumpur lalu membersihkannya dengan gerinda kawat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kasus 4 (Tambang) — Analisis Kegagalan dan Akar Masalah</h2></summary>
<p><strong>Catatan:</strong> Mendiagnosis mekanisme patah lelah lentur poros head pulley serta aus/pitting gearbox konveyor dan mengunci akar masalahnya.</p>
  <details>
  <summary><h3>A. Fraktografi Patah Lelah Lentur Poros Head Pulley</h3></summary>
  <p><strong>Catatan:</strong> Membaca asal retak (origin), sudut bahu poros (fillet), alur pasak, dan tanda rotating bending pada penampang poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pola patah lelah lentur berputar (rotating bending) dari patah lelah torsi murni pada poros penggerak [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Patah rotating bending umumnya memiliki permukaan rata tegak lurus sumbu poros dengan zona beach marks halus yang berawal di sekeliling bahu poros tajam atau sudut dalam keyway, diakhiri area patah cepat di tengah atau sedikit bergeser ke samping [S1]. Sebaliknya, patah torsi getas cenderung membentuk sudut heliks ~45° [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stress concentration factor ($K_t$): pembesaran tegangan lokal akibat perubahan diameter tajam (radius fillet kecil) atau sudut alur pasak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rasio luas patah: jika beach marks menutupi ~75–85% luas penampang poros, tegangan kerja normalnya tidak langsung mematahkan poros namun cacat konsentrasi tegangan (fillet tajam/korosi) memicu retak bertahap hingga gagal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penampang poros head pulley menunjukkan dua origin retak berseberangan tepat di sudut alur pasak yang tajam dengan beach marks meliputi ~80% penampang — bukti kuat dominasi rotating bending fatigue [S1]. Latihan: sebutkan mengapa mengubah ujung alur pasak dari bentuk persegi tajam ke bentuk membulat (sled-runner) memperpanjang umur poros.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis fraktografi makro kasus poros; detail perancangan poros lengkap ada di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi dugaan beban radial berlebih pada Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ukuran diameter poros yang besar otomatis kebal terhadap patah lelah meski radius fillet dibuat terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Kerusakan Gearbox: Abrasi Lumpur dan Macropitting</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan data oli berair/berdebu dengan tanda aus abrasif dan pitting pada gigi gearbox reduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan nomenklatur ANSI/AGMA 1010-F14 untuk membedakan abrasi partikel silika dari macropitting pada gearbox konveyor [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Pada gearbox yang tercemar air dan debu silika, permukaan gigi memperlihatkan goresan sejajar (abrasi) yang mengikis profil involute, diikuti pengelupasan lokal (macropitting) akibat runtuhnya kekuatan film oli tipis [S1, S3]. Keausan tersebut menaikkan backlash dan menghasilkan serpihan besi baru yang mempercepat kerusakan bantalan gearbox [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Involute wear: perubahan bentuk lengkung gigi akibat abrasi sehingga kontak menjadi kasar; Backlash berlebih: kelonggaran gerak putar antar-gigi akibat keausan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek silang: jika analisis oli menunjukkan Si tinggi + air &gt; 1.000 ppm + Fe melonjak, lalu gigi memperlihatkan alur abrasif bersih dan pitting → akar dominan adalah kontaminasi pelumas [S1, S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Temuan gabungan kadar air tinggi dan silikon di dalam sampel oli membuktikan kerusakan gearbox konveyor dipicu pelumas kotor, bukan kesalahan kelas beban AGMA gearbox [S1]. Latihan: mengapa serpihan logam hasil pitting gigi wajib segera disaring keluar oleh sistem filtrasi eksternal?</p>
  <h4>Batas Cakupan</h4>
  <p>Diagnosis visual dan oli tingkat kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan bukti lingkungan Bab 11.C dengan standar AGMA 1010-F14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gearbox tertutup sepenuhnya kebal terhadap debu dan air tanpa memeriksa integritas breather dan segel poros.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Dampak Pengabaian Proteksi Fluid Coupling</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran tindakan 'jalan pintas' (bypassing fusible plug) dalam mengubah gangguan minor menjadi kerusakan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan rantai konsekuensi ketika proteksi torsi berlebih (fusible plug) pada fluid coupling dimatikan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Saat sumbat leleh termal fluid coupling diganti baut solid sementara, unit kehilangan katup pengaman beban macet [S1]. Setiap kali sabuk tersendat material besar, torsi kejut penuh langsung diteruskan tanpa batas ke poros input gearbox, gigi reduksi, dan poros head pulley [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bypass pengaman: penonaktifan sengaja alat proteksi demi kelanjutan operasi sementara yang berisiko memicu kerusakan katastropik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji logika risiko: bandingkan biaya 2 jam berhenti untuk mengganti fusible plug seharga ratusan ribu rupiah terhadap biaya berhenti 7 hari + penggantian poros/gearbox ratusan juta rupiah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam investigasi kecelakaan tambang, menonaktifkan perangkat pengaman mekanis (seperti fusible plug atau limit switch misalignment sabuk) tercatat sebagai penyebab sistemik berulang kegagalan transmisi berat [S1]. Latihan: sebutkan satu cara mencegah teknisi mengganti fusible plug dengan baut biasa (penyimpanan stok kritis &amp; kunci kontrol SKU).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis interaksi faktor manusia dan proteksi mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat temuan Bab 11.B ke kesimpulan akar masalah subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup mata terhadap modifikasi darurat 'sementara' yang akhirnya menetap bertahun-tahun.</p>
  </details>
  <details>
  <summary><h3>D. Penetapan Akar Masalah Terpadu Kasus Konveyor Tambang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kesimpulan final pohon sebab-akibat yang mengaitkan beban radial, bypass pengaman, dan kontaminasi oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ringkasan akar masalah fisik dan sistemik secara lengkap untuk kasus penggerak konveyor tambang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Akar masalah fisik: (1) patah rotating bending fatigue pada poros akibat kombinasi fillet/keyway tajam dan penambahan pemberat take-up berlebih, serta (2) aus abrasif dan pitting gigi akibat kontaminasi air dan debu silika [S1, S3]. Akar sistemik: kebiasaan bypass fusible plug saat start berat, ketiadaan standar radius fillet pada pemesanan poros lokal, dan absennya desiccant breather/uji oli rutin [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta akar masalah multi-jalur: memisahkan cacat desain perbaikan, kesalahan operasi, dan kelemahan pelumasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur RCA: Gejala (poros patah &amp; gearbox berisik) → Mekanisme (fatigue &amp; abrasi) → Pemicu fisik (beban sabuk berlebih + oli kotor + keyway tajam) → Celah sistem (bypass pengaman &amp; QC suku cadang lokal) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyelesaikan ketiga akar tersebut sekaligus memastikan poros baru dan gearbox hasil overhaul tidak kembali gagal di musim hujan berikutnya [S1]. Latihan: sebutkan bukti paling meyakinkan yang menunjukkan masalah bukan hanya karena 'nasib sial cuaca hujan'.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesimpulan RCA Kasus 4 sebelum rencana perbaikan Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari tindakan korektif menyeluruh di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan usia konveyor tua tanpa memeriksa kualitas radius fillet poros pengganti lokal.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Biaya Kegagalan dan Prioritas Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan tindakan perbaikan berdasarkan rasio biaya perbaikan terhadap pengurangan risiko downtime tambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan empat tindakan korektif kasus konveyor berdasarkan kecepatan dampak dan efisiensi biaya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tidak semua perbaikan membutuhkan investasi besar: mengganti breather terbuka dengan desiccant breather dan mengembalikan fusible plug asli berbiaya sangat murah namun langsung memangkas risiko besar, sementara redesign diameter poros atau upgrade gearbox berbiaya lebih tinggi dijadwalkan pada overhaul besar [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cost-benefit prioritization: urutan tindakan berdasarkan nilai risiko yang diturunkan per biaya investasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan prioritas 3 tingkat: Cepat &amp; murah (cabut baut bypass + pasang fusible plug + ganti desiccant breather) → Menengah (setel ulang take-up + ganti lagging drum aus + flushing oli) → Besar (redesign fillet poros sesuai standar) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Banyak tambang menghemat miliaran rupiah kerugian produksi hanya dengan menerapkan standar penyaringan oli offline dan mengembalikan fungsi pengaman fluid coupling secara disiplin [S1]. Latihan: urutkan tiga perbaikan murah yang dapat selesai dalam 1 minggu pada kasus konveyor ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Prioritas manajerial sederhana berbasis teknis; pemodelan anggaran CapEx penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke rincian eksekusi perbaikan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda tindakan murah (seperti mengganti breather dan oli kotor) demi menunggu persetujuan anggaran penggantian gearbox total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kasus 4 (Tambang) — Tindakan Korektif dan Verifikasi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan langkah perbaikan poros, proteksi fluid coupling, manajemen oli gearbox, serta metrik verifikasi keberhasilan jangka panjang.</p>
  <details>
  <summary><h3>A. Perbaikan Desain Poros Baru: Radius Fillet dan Alur Pasak</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan perbaikan geometri poros pengganti untuk menekan faktor konsentrasi tegangan ($K_t$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua perubahan geometri sederhana yang menaikkan umur lelah poros head pulley secara signifikan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Saat membuat poros pengganti, perbesar radius fillet bahu poros (hindari sudut tajam), ubah ujung alur pasak ke profil membulat (sled-runner keyway), pastikan kekasaran permukaan poles halus di zona transisi, dan gunakan baja paduan bersertifikat (misal AISI 4140/4340 quench-temper) yang diperiksa NDT ultrasonik [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sled-runner keyway: ujung alur pasak berbentuk lengkung halus menanjak guna menekan konsentrasi tegangan; NDT UT: uji ultrasonik untuk mendeteksi cacat dalam poros.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist QC poros baru sebelum dipasang: (1) verifikasi sertifikat material &amp; perlakuan panas, (2) ukur radius fillet pakai radius gauge, (3) lulus uji ultrasonik &amp; dye penetrant pada area bahu poros [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambah radius fillet bahu poros dari 2 mm menjadi 8–10 mm pada poros berdiameter besar dapat menurunkan faktor konsentrasi tegangan lokal secara drastis dan memperpanjang umur lelah poros berkali-kali lipat [S1]. Latihan: mengapa alur pasak yang berakhir tepat di dekat bahu tangga poros wajib dihindari?</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan praktis perbaikan suku cadang; perhitungan faktor lelah Marin penuh berada di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab akar masalah desain perbaikan Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan bengkel bubut lokal membuat sudut bahu poros tajam 90° agar 'rapi menempel pada bantalan'.</p>
  </details>
  <details>
  <summary><h3>B. Pemulihan Proteksi Fluid Coupling dan Pengaturan Ulang Take-Up</h3></summary>
  <p><strong>Catatan:</strong> Menghapus kebiasaan bypass pengaman dan mengembalikan tegangan sabuk ke batas desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua tindakan pencegahan agar torsi kejut start-up dan beban radial take-up kembali terkendali [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Segera lepas baut solid ilegal dan pasang kembali fusible plug asli sesuai suhu kerja pabrik, dilengkapi pemeriksaan volume oli fluida terukur [S1]. Pada sisi sabuk, ganti lagging karet drum yang sudah licin aus agar gaya gesek pulih kembali sehingga balok pemberat tambahan di menara take-up dapat dilepas [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pulley lagging: lapisan karet berpola alur (diamond/ceramic lagging) di permukaan drum agar sabuk tidak selip.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur start aman: pastikan tidak ada tumpukan batu macet di chute → verifikasi volume oli fluid coupling sesuai tabel OEM → pastikan pemberat take-up sesuai berat desain [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggantian lagging karet diamond dengan lagging keramik bermutu baik meningkatkan koefisien gesek saat basah sehingga tegangan sabuk dapat diturunkan kembali tanpa menimbulkan selip saat hujan [S1]. Latihan: mengapa mengatasi selip dengan menambah pemberat take-up merusak dua komponen sekaligus (sabuk dan poros/bantalan)?</p>
  <h4>Batas Cakupan</h4>
  <p>Langkah perbaikan lapangan pada kasus konveyor tambang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab akar masalah beban radial dan bypass pengaman Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh selip sabuk harus diobati dengan memperberat tensioner.</p>
  </details>
  <details>
  <summary><h3>C. Upgrading Sistem Pernapasan, Segel Gearbox, dan Kidney-Loop Filtration</h3></summary>
  <p><strong>Catatan:</strong> Menutup jalur masuk air/lumpur dan menjaga kebersihan oli gearbox secara kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi desiccant breather dan filtrasi offline (kidney-loop) untuk gearbox luar ruang tambang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pasang desiccant breather guna menyaring debu silika dan uap air saat gearbox bernapas akibat siklus panas–dingin, ganti segel poros ganda (double-lip + V-ring barrier), dan tambahkan sambungan cepat untuk mesin penyaring oli keliling (kidney-loop filter cart) agar oli dapat dijaga bersih tanpa menghentikan produksi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kidney-loop filtration: sistem filtrasi oli eksternal berputar paralel yang menyaring air dan partikel halus saat mesin berjalan maupun diam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target kebersihan oli gearbox: kadar air &lt; 300 ppm (idealnya &lt; 200 ppm), tren partikel Si dan Fe menurun tajam dalam 90 hari pertama [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan desiccant breather dan jadwal penyaringan kidney-loop bulanan di tambang batubara bercurah hujan tinggi mampu menggandakan umur pakai oli dan mencegah pitting lanjut pada roda gigi [S1]. Latihan: mengapa warna gel silika pada desiccant breather harus dicek rutin setiap minggu?</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi pelumasan praktis kasus tambang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab akar masalah kontaminasi Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti oli gearbox baru tanpa membilas lumpur lama yang masih mengendap di dasar casing.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Verifikasi Keberhasilan 6–12 Bulan dan Monitoring Tren</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan metrik angka agar keandalan sistem penggerak konveyor terbukti pulih nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun empat indikator verifikasi pasca-perbaikan untuk penggerak konveyor tambang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi keberhasilan dipantau minimal 6–12 bulan operasi: (1) nol kejadian patah poros/bypass fusible plug, (2) kadar air oli gearbox stabil &lt; 300 ppm dan partikel Fe/Si menurun, (3) getaran poros dan bantalan stabil dalam batas hijau, dan (4) peningkatan ketersediaan mekanis (mechanical availability) jalur konveyor [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mechanical availability: persentase waktu aktual konveyor siap beroperasi dibandingkan total waktu terjadwal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit berkala: review hasil lab oli triwulanan, cek inspeksi NDT tahunan pada leher poros head pulley, dan tinjau catatan kejadian fusible plug [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Enam bulan pasca-perbaikan, tidak tercatat lagi bypass pengaman, kadar air oli turun dari &gt; 1.000 ppm menjadi &lt; 180 ppm, dan getaran gearbox stabil rendah bahkan saat hujan deras [S1]. Latihan: sebutkan tindakan jika pada inspeksi bulan ke-6 warna oli kembali keruh (segera cek segel poros dan desiccant breather).</p>
  <h4>Batas Cakupan</h4>
  <p>Penutupan teknis Kasus 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian empat studi kasus utama (Bab 2–13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perbaikan berhasil hanya karena tidak ada kejadian putus poros selama 2 minggu musim kemarau.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Kunci dari Kasus Konveyor Tambang</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan prinsip lintas unit dari kasus penggerak konveyor di lingkungan ekstrem luar ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum tiga pelajaran praktis kasus tambang untuk diterapkan pada bucket elevator, apron feeder, dan crusher drive [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pelajaran inti: (1) jangan pernah mem-bypass alat pengaman mekanis (seperti fusible plug) karena hanya memindahkan kerusakan ke komponen paling mahal, (2) perubahan kecil radius fillet poros memberi lonjakan umur lelah luar biasa, dan (3) manajemen kontaminasi air/debu adalah kunci utama umur gearbox luar ruang [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencegahan lintas aset: berlaku bagi seluruh mesin penggerak material curah (bulk material handling).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip cepat: jaga proteksi torsi → kendalikan tegangan tarik sabuk → jaga mutu radius fillet suku cadang → lindungi oli dari air &amp; debu [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Standarisasi audit radius fillet pada seluruh pesanan poros baru di bengkel tambang langsung menekan kasus patah poros berulang di beberapa lini konveyor sekaligus [S1]. Latihan: sebutkan satu aset tambang lain di luar belt conveyor yang rentan kontaminasi debu/air serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Kasus 4 dan pengantar bab sintesis lintas kasus (Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan masalah pelumasan dan masalah patah poros sebagai dua urusan departemen berbeda tanpa komunikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sintesis Lintas Kasus: Pola Umum Kegagalan Industri Berat</h2></summary>
<p><strong>Catatan:</strong> Membandingkan keempat kasus (semen, pembangkit, pupuk, tambang) untuk mengekstrak pola berulang kegagalan mekanis dan sistemik.</p>
  <details>
  <summary><h3>A. Matriks Perbandingan Empat Kasus Utama</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan mekanisme fisik, pemicu utama, standar rujukan, dan perbaikan kunci dari keempat studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan secara ringkas mekanisme gagal dominan dan akar sistemik dari keempat kasus dalam satu tabel analisis mental [S1–S3].</p>
  <h4>Poin bahasan</h4>
  <p>Meskipun sektor industrinya berbeda, keempat kasus memperlihatkan kemiripan kuat: Semen (edge loading + debu → bending fatigue/pitting pinion), Pembangkit (macet muai poros + bocor air → spalling bantalan IDF), Pupuk (pipe strain + uap amonia → corrosion fatigue disc), dan Tambang (keyway tajam + bypass proteksi + air/lumpur → rotating bending/abrasi) [S1–S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sintesis lintas kasus: ekstraksi pola bersama dari beberapa investigasi berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola 4×4: identifikasi Gejala → Mode Standar → Pemicu Fisik Utama → Celah Sistemik pada masing-masing kasus [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua kasus berbeda (kiln semen dan konveyor tambang) sama-sama melibatkan kerusakan roda gigi akibat debu silika yang menembus pelindung dan mencemari pelumas [S1, S3]. Latihan: sebutkan satu kesamaan penting antara kasus fan IDF pembangkit dan kopling kompresor pupuk (keduanya dipicu kegagalan kompensasi pemuaian termal!).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan perbandingan tanpa mengulang hitungan rinci tiap kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh Bab 2–13 dalam satu pandangan menyeluruh.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat keempat industri tersebut sebagai dunia yang sama sekali terpisah tanpa prinsip fisika yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Dominasi Kegagalan Akibat Misalignment dan Pemuaian Termal</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti fakta bahwa ketidaksejajaran sumbu dan hambatan muai panas muncul berulang di hampir semua industri berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan misalignment menjadi pemicu tersembunyi pada minimal tiga dari empat kasus utama [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Beban desain di atas kertas hampir selalu mengasumsikan sumbu sejajar ideal dan bebas hambatan termal [S1]. Dalam kenyataan pabrik, panas mengubah tinggi rangka fan IDF, menarik casing kompresor lewat pipe strain, dan membuat cangkang kiln oval — sehingga verifikasi kondisi panas (hot state) wajib dilakukan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Thermal-induced misalignment: ketidaksejajaran yang baru muncul saat mesin beroperasi panas penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah lapangan: bila gejala getaran $2\times$, suhu tepi gigi, atau beban aksial baru muncul saat beban penuh naik, segera curigai efek pemuaian termal atau pipe strain [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketiga mesin berpanas tinggi pada buku ini (kiln, fan IDF, kompresor) semuanya membuktikan bahwa angka alignment dingin saja tidak pernah cukup menjamin umur panjang [S1]. Latihan: sebutkan satu metode cepat mendeteksi perubahan alignment akibat panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis pola kegagalan lintas kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke rekomendasi standar inspeksi pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan hasil laser alignment saat mesin dalam keadaan dingin tanpa pernah memantau perubahan suhu dan getaran di beban penuh.</p>
  </details>
  <details>
  <summary><h3>C. Kontaminasi Pelumas sebagai Pembunuh Senyap Lintas Sektor</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bagaimana debu klinker, abu terbang, dan air hujan memangkas umur bantalan serta roda gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga sumber kontaminasi pelumas paling umum pada empat kasus (debu padat, air/kondensat, dan korosi kimia) serta solusinya [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Baik debu klinker pada open gear kiln, air bocor koil di bantalan IDF, maupun air lumpur di gearbox tambang menunjukkan bahwa pelumas yang tepat secara viskositas tetap gagal total jika kemurnian dan kekeringannya tidak dijaga [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cleanliness control: pencegahan masuknya air dan partikel padat ke dalam pelumas melalui segel, breather, dan penyaringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga lapis pertahanan kontaminasi: (1) cegah masuk (segel labirin/desiccant breather), (2) pantau dini (uji oli berkala), (3) saring aktif (kidney-loop/flushing) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Investasi kecil pada segel penutup dan desiccant breather secara konsisten memberikan pengembalian tertinggi di pabrik semen, pembangkit, maupun tambang [S1]. Latihan: mengapa menambahkan oli baru secara rutin (top-up) tidak bisa menggantikan fungsi filtrasi atau perbaikan segel bocor?</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis kontrol kontaminasi pelumas.</p>
  <h4>Keterkaitan</h4>
  <p>Menekankan kembali peran uji oli pada strategi PdM (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu oli berubah hitam berbau gosong sebelum mengambil tindakan pencegahan.</p>
  </details>
  <details>
  <summary><h3>D. Peran Faktor Manusia: Bypass Pengaman dan Pemasangan Tergesa-gesa</h3></summary>
  <p><strong>Catatan:</strong> Membahas secara objektif celah sistemik manusia dan tekanan produksi yang memicu kegagalan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi tiga jebakan faktor manusia yang muncul lintas kasus (bypass alat pengaman, salah sufiks/baut, dan perbaikan tanpa verifikasi) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan memulihkan produksi cepat kerap mendorong jalan pintas seperti mengganti fusible plug dengan baut pejal (kasus tambang), memasang bantalan tanpa mengecek sufiks C3 (kasus pembangkit), atau memakai baut tak seimbang (kasus pupuk) [S1]. Sistem kerja yang baik harus menutup celah tersebut dengan daftar cek wajib dan pengawasan SKU [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Human error trap: kondisi kerja yang mendorong teknisi mengambil jalan pintas demi kecepatan sesaat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pencegahan sistemik: (1) sediakan suku cadang kritis tepat spesifikasi di gudang, (2) wajibkan sign-off verifikasi sebelum start-up, (3) larang bypass pengaman tanpa kajian risiko resmi manajemen [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghapus tekanan menyalahkan individu lalu memperbaiki prosedur penyediaan suku cadang dan lembar cek pemasangan terbukti jauh lebih efektif menekan kegagalan berulang [S1]. Latihan: sebutkan satu prosedur sederhana agar bantalan normal (CN) tidak tertukar dengan C3 di gudang.</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor organisasi perawatan tingkat dasar; analisis budaya K3 penuh dibahas pada Buku 62 dan Buku 71.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami ke Buku 20 (Integrasi FMEA, RCA, dan CMMS).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup setiap investigasi dengan rekomendasi generik 'ingatkan teknisi agar lebih berhati-hati'.</p>
  </details>
  <details>
  <summary><h3>E. Menilai Kualitas Laporan RCA Berbasis Bukti</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara meninjau secara kritis apakah sebuah laporan investigasi benar-benar kuat atau sekadar tebakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa sebuah laporan analisis kegagalan memakai lima pertanyaan uji mutu berbasis ASM Vol. 11 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Laporan RCA yang bermutu tinggi selalu lolos lima uji: (1) apakah bukti fisik diawetkan dan difoto berskala? (2) apakah standar istilah (ISO/AGMA) dipakai konsisten? (3) apakah hipotesis alternatif diuji dan dicatat mengapa ditolak? (4) apakah penyebab fisik DAN sistemik terungkap? (5) apakah ada metrik verifikasi 6–12 bulan pasca-perbaikan? [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Quality gate laporan RCA: pemeriksaan sebelum manajemen menyetujui penutupan kasus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skor cek 5 butir (Ya/Tidak): jika salah satu butir kunci dijawab 'Tidak' (misal belum ada verifikasi hasil), kasus tetap berstatus terbuka untuk pemantauan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menerapkan lima pertanyaan review sederhana ini mencegah ratusan rapat RCA menghasilkan kesimpulan dangkal yang tidak menyelesaikan masalah [S1]. Latihan: periksa apakah satu kasus kerusakan terakhir di tempat kerja Anda memiliki metrik verifikasi terukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria review mutu laporan teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Bab 15 (Penerapan Data Kasus ke Strategi Pemeliharaan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima laporan panjang puluhan halaman penuh foto buram tanpa rantai logika yang jelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menerjemahkan Hasil Kasus ke Program PM dan PdM</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan cara mengubah setiap temuan akar masalah menjadi tugas inspeksi preventif dan pemantauan prediktif yang operasional.</p>
  <details>
  <summary><h3>A. Memilih Teknologi PdM yang Tepat per Mode Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan alat ukur (vibrasi, IR, analisis oli, ultrasonik) dengan gejala dini tiap komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan teknologi pemantauan kondisi paling efektif untuk roda gigi terbuka, bantalan panas, kopling putar cepat, dan gearbox tertutup [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap teknologi PdM memiliki keunggulan spesifik: termografi IR sangat cepat menangkap edge loading open gear kiln; vibrasi frekuensi tinggi menangkap BPFO bantalan IDF jauh sebelum suhu naik; vibrasi aksial &amp; $2\times$ menangkap misalignment/pipe strain kopling; serta analisis oli mendeteksi dini air dan debu silika gearbox [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P–F interval: rentang waktu sejak potensi kegagalan (P) pertama terdeteksi hingga kegagalan fungsional (F) terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks alat cepat: Open gear → IR + uji kontak; Bantalan panas → vibrasi + oli; Kopling cepat → vibrasi online $2\times$/aksial; Gearbox luar ruang → analisis oli + visual breather [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memakai kamera IR semata untuk memantau bantalan fan IDF tidak sebaik memakai sensor vibrasi frekuensi tinggi karena panas baru naik di akhir kurva P–F [S1]. Latihan: sebutkan alat PdM utama yang paling tepat untuk mendeteksi kebocoran air ke dalam oli gearbox konveyor.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan pemilihan teknologi PdM terapan; teori pemrosesan sinyal FFT berada di rumpun Vibrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung keempat kasus Bab 2–13 ke pencegahan aktif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu teknologi tunggal (misal hanya cek suhu manual) untuk seluruh jenis mesin pabrik.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Batas Alarm (Alert &amp; Action Limits) yang Praktis</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menetapkan ambang peringatan awal agar tim punya cukup waktu memesan suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fungsi batas Alert (peringatan investigasi), Alarm (jadwalkan perbaikan), dan Trip (hentikan segera) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa ambang bertingkat, data pemantauan hanya menumpuk menjadi grafik tanpa keputusan [S1]. Tetapkan tiga level berbasis baseline mesin sehat: Alert (mulai pantau lebih rapat &amp; cari tren), Alarm (rencanakan work order di jadwal stop berikutnya), dan Trip (proteksi keselamatan darurat) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline: nilai ukur normal saat mesin baru selesai diservis dan beroperasi stabil; Alert/Alarm/Trip: tiga tingkat eskalasi respons.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penentuan sederhana: jika selisih suhu tepi gigi kiln normalnya 3–4 °C, tetapkan Alert di 8 °C dan Alarm perbaikan di 12–15 °C (sesuaikan panduan OEM) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penetapan batas Alert kadar air oli di 200 ppm memberi tim perawatan waktu berminggu-minggu untuk memeriksa koil pendingin sebelum air menembus 1.000 ppm dan merusak bantalan [S1]. Latihan: mengapa ambang alarm tidak boleh disamakan mentah antara mesin baru presisi dan mesin lama yang memang agak bergetar?</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip penetapan alarm operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju alur kerja CMMS di Buku 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang batas alarm terlalu rendah sehingga memicu ratusan alarm palsu dan akhirnya diabaikan operator.</p>
  </details>
  <details>
  <summary><h3>C. Menulis Tugas Inspeksi Standar (Checklist) yang Dapat Dijalankan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rekomendasi umum menjadi instruksi lapangan ringkas, terukur, dan bebas tafsir ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kalimat kabur ('cek gearbox rutin') menjadi instruksi PM spesifik berparameter angka [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Instruksi PM yang buruk berbunyi 'periksa kondisi pelumasan dan bersihkan bila perlu'. Instruksi yang baik berbunyi 'periksa kaca pengintai level oli (harus antara min–max), cek kejernihan (tidak keruh emulsi), dan periksa warna gel silika desiccant breather (ganti bila &gt; 75% berubah warna)' [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Actionable PM task: tugas perawatan dengan objek jelas, metode ukur, batas lulus/gagal, dan tindakan bila menyimpang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Formula kalimat PM: [Kata kerja ukur/cek] + [Komponen spesifik] + [Batas standar lulus] + [Tindakan bila gagal] [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah checklist harian operator kiln dari 'cek semprotan oli' menjadi 'pastikan indikator tekanan pompa semprot di 3–5 bar dan nol nosel tersumbat' langsung mencegah terulangnya kondisi kering pada pinion [S1]. Latihan: perbaiki kalimat 'cek alignment motor fan bila sempat' menjadi instruksi PM yang terukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan standar kerja perawatan; operasi perangkat lunak CMMS dibahas di Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan akar sistemik keempat kasus ke dokumen kerja harian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis instruksi PM penuh istilah teori panjang yang sulit dipahami teknisi shift malam.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Suku Cadang Kritis dan Pengendalian Spesifikasi Gudang</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kegagalan akibat salah pasang sufiks bantalan, baut non-sertifikat, atau absennya komponen penyelamat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar cek spesifikasi gudang minimum untuk empat komponen kritis buku ini [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pastikan kode lengkap (misal bantalan rol sferis lengkap dengan sufiks `C3 W33`, paket disc sesuai API 671, fusible plug sesuai suhu, dan gambar radius fillet poros) terkunci di deskripsi katalog gudang agar bagian pengadaan tidak membeli barang 'setara murah' tanpa persetujuan teknis [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bill of Materials (BOM): daftar lengkap spesifikasi dan kode suku cadang resmi untuk satu aset kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pengadaan teknis: setiap usulan substitusi merek/kode wajib melewati persetujuan reliability engineer (Management of Change / MoC) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengunci nomor katalog baut kopling weight-matched dan melarang penggantian sebagian mencegah terulangnya ketidakseimbangan putaran tinggi pada kompresor pupuk [S1]. Latihan: mengapa keterangan 'bearing ukuran 22220' saja di sistem gudang berbahaya untuk fan IDF panas?</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol spesifikasi teknis di gudang; manajemen inventaris finansial EOQ di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah faktor manusia Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan bagian pembelian mengganti spesifikasi teknis semata-mata berdasarkan harga termurah.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Keberhasilan Program melalui KPI Keandalan Dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan metrik sederhana (MTBF, downtime tak terencana, jumlah temuan berulang) untuk menilai dampak jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Mean Time Between Failures (MTBF) sederhana dari data jam operasi dan jumlah kegagalan tahunan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Untuk membuktikan keempat perbaikan benar-benar menghemat biaya perusahaan, pantau metrik keandalan inti seperti <strong>MTBF</strong> (total jam operasi dibagi jumlah kegagalan), rasio kerja PM/PdM vs perbaikan darurat, dan angka kegagalan berulang (repeat failures) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MTBF: Mean Time Between Failures (jam atau bulan rata-rata operasi tanpa gagal); Repeat failure: kegagalan mode sama yang terulang pada aset sama dalam &lt; 12 bulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus dasar: $\text{MTBF} = \text{Total Jam Operasi} / \text{Jumlah Kegagalan}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dalam 1 tahun (8.000 jam jadwal operasi) fan IDF sebelumnya mengalami 4 kali gangguan bantalan (MTBF = 2.000 jam), lalu setelah perbaikan hanya mengalami 1 kali gangguan dalam 16.000 jam dua tahun berikutnya, MTBF melonjak 8 kali lipat menjadi 16.000 jam [S1]. Latihan: hitung MTBF bila dua unit konveyor beroperasi total 12.000 jam dengan 3 kali kerusakan penggerak (hasil 4.000 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar KPI evaluasi kasus; integrasi penuh MTBF ke CMMS &amp; FMEA dibahas tuntas di Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Buku 19 ke Buku 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Merayakan nol kerusakan selama 1 bulan saja sebagai bukti sukses permanen pada mesin yang sebelumnya gagal setahun sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pelaporan Profesional, Presentasi Manajemen, dan Komunikasi</h2></summary>
<p><strong>Catatan:</strong> Mengajarkan cara menyusun laporan investigasi yang padat, meyakinkan, dan dapat ditindaklanjuti baik oleh teknisi maupun pimpinan pabrik.</p>
  <details>
  <summary><h3>A. Struktur Laporan Analisis Kegagalan Berstandar Industri</h3></summary>
  <p><strong>Catatan:</strong> Merancang kerangka laporan baku agar seluruh bukti, analisis, dan rencana verifikasi tersaji rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar isi laporan RCA standar 7 bagian sesuai pedoman ASM Vol. 11 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Laporan yang efektif tersusun berurutan: (1) Ringkasan Eksekutif (1 halaman), (2) Data &amp; Riwayat Operasi, (3) Pemeriksaan Bukti &amp; Pengujian, (4) Analisis &amp; Hipotesis yang Ditolak, (5) Akar Masalah Fisik &amp; Sistemik, (6) Rencana Tindakan Berpenanggung Jawab, dan (7) Rencana Verifikasi serta Lampiran Foto [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan eksekutif: intisari masalah, kerugian, akar masalah, dan rekomendasi biaya dalam satu halaman untuk pengambil keputusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan piramida terbalik: letakkan kesimpulan utama dan kebutuhan anggaran di halaman pertama, lalu simpan rincian data lab/spektrum FFT di bagian inti dan lampiran [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Direktur pabrik sering hanya memiliki waktu 5 menit sebelum rapat anggaran; ringkasan 1 halaman berisi foto perbandingan dan nilai risiko downtime langsung mempercepat persetujuan pembelian desiccant breather atau perbaikan spring hanger [S1]. Latihan: sebutkan satu hal wajib di halaman pertama laporan RCA.</p>
  <h4>Batas Cakupan</h4>
  <p>Format pelaporan teknis profesional.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh keluaran Bab 2–13 ke satu dokumen resmi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis laporan bertele-tele 40 halaman dengan kesimpulan yang baru muncul di paragraf terakhir.</p>
  </details>
  <details>
  <summary><h3>B. Menyajikan Bukti Visual: Foto Berskala, Grafik Tren, dan Anotasi</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan kejelasan bukti fisik agar pembaca non-metalurgi langsung memahami akar masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga prinsip penyajian foto dan grafik bukti teknis yang persuasif dan objektif [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap foto kerusakan wajib dilengkapi: (1) penggaris skala ukuran, (2) pencahayaan rata bebas bayangan berlebih, dan (3) panah/label sederhana penunjuk lokasi origin retak atau load zone [S1]. Pada grafik tren vibrasi/suhu/oli, tandai garis batas alarm serta momen kejadian gagal secara jelas [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Anotasi visual: pemberian label, panah, dan skala langsung pada foto bukti teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan grafik bersih: satu grafik cukup menyoroti 1–2 variabel terkait dengan sumbu berlabel satuan lengkap (misal mm/s RMS, °C, ppm air) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menampilkan foto patahan poros head pulley dengan panah menunjuk 'sudut keyway tajam' tepat di samping grafik kenaikan beban take-up membuat argumen penggantian desain poros langsung dipahami oleh tim keuangan sekalipun [S1]. Latihan: mengapa foto jarak dekat makro selalu harus didampingi satu foto jarak jauh orientasi keseluruhan mesin?</p>
  <h4>Batas Cakupan</h4>
  <p>Keterampilan komunikasi visual teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kualitas dokumentasi di Buku 19 dan arsip digital Buku 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan foto ponsel buram tanpa keterangan lokasi sehingga pembaca bingung bagian mana yang difoto.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan Fakta Terukur, Inferensi Teknis, dan Opini</h3></summary>
  <p><strong>Catatan:</strong> Menjaga objektivitas laporan sehingga tahan uji saat ditinjau vendor, auditor, maupun manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kalimat fakta terukur dari opini spekulatif dalam narasi laporan kegagalan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tulis fakta dengan angka dan sumber ('kekerasan permukaan terukur 58 HRC pada 3 titik sesuai laporan lab #12'), tulis inferensi dengan tingkat keyakinan ('pola beach marks 65% mengindikasikan kelelahan lentur'), dan hindari bahasa menyalahkan atau menuduh tanpa bukti [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fakta objektif: data yang dapat diverifikasi ulang oleh pihak ketiga; Inferensi: penarikan kesimpulan logis berbasis gabungan fakta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji bahasa netral: hapus kata emosional seperti 'ceroboh', 'konyol', atau 'pasti salah vendor'; ganti dengan uraian kondisi fisik dan kesenjangan prosedur [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kalimat 'baut kopling kurang kencang karena teknisi malas' adalah opini emosional, sedangkan 'ditemukan residu fretting merah di sekeliling 6 dari 8 lubang baut dan tidak terdapat catatan nilai torsi pada work order #412' adalah fakta profesional yang dapat ditindaklanjuti [S1]. Latihan: ubah kalimat 'pabrik pipa tidak becus' menjadi kalimat berbasis fakta.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar etika dan ketepatan bahasa teknik.</p>
  <h4>Keterkaitan</h4>
  <p>Berlaku pada seluruh dokumentasi analisis kegagalan lintas bidang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan dugaan pribadi sebagai fakta pasti di dalam ringkasan eksekutif.</p>
  </details>
  <details>
  <summary><h3>D. Menerjemahkan Risiko Teknis ke Bahasa Dampak Bisnis</h3></summary>
  <p><strong>Catatan:</strong> Membantu engineer menyampaikan nilai penghematan investasi pencegahan kepada manajemen non-teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara sederhana perbandingan biaya pencegahan terhadap potensi kerugian downtime satu kejadian gagal [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Manajemen menyetujui investasi lebih cepat bila risiko teknis diterjemahkan ke jam henti produksi, biaya suku cadang darurat, dan risiko K3 [S1]. Hitungan sederhana antara biaya tindakan korektif vs potensi kerugian satu kali gagal biasanya sangat jelas dan mudah diuji [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Risk exposure sederhana: peluang gagal × estimasi biaya total satu kejadian downtime.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus estimasi kasar kerugian berhenti: $\text{Kerugian} = (\text{Jam berhenti} \times \text{Nilai margin/jam}) + \text{Biaya perbaikan darurat}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya perbaikan segel debu dan pemasangan sensor IR kiln adalah Rp100 juta sementara satu kejadian patah pinion memicu berhenti 5 hari senilai miliaran rupiah, argumen pencegahan langsung menjadi prioritas bisnis yang rasional [S1]. Latihan: sebutkan satu kerugian non-uang yang juga wajib disampaikan ke manajemen (keselamatan pekerja dan dampak lingkungan).</p>
  <h4>Batas Cakupan</h4>
  <p>Komunikasi dasar teknis–bisnis; bukan analisis keuangan NPV/IRR penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kemampuan presentasi hasil kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminta anggaran perbaikan mahal hanya dengan argumen teknis 'agar getaran turun 2 mm/s' tanpa menjelaskan dampaknya bagi keandalan produksi.</p>
  </details>
  <details>
  <summary><h3>E. Rapat Peninjauan Ulang (RCA Review) dan Penguncian Tindakan</h3></summary>
  <p><strong>Catatan:</strong> Mengatur rapat lintas fungsi (operasi, perawatan, pengadaan, K3) agar rekomendasi tidak berhenti di kertas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan tiga komponen wajib dalam setiap baris tabel tindak lanjut (PIC, tenggat waktu spesifik, dan kriteria bukti selesai) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap tindakan korektif harus memiliki tepat satu penanggung jawab (PIC — bukan nama departemen umum), tenggat waktu tanggal nyata, serta bukti penutupan konkret (misal foto instalasi baru, revisi nomor dokumen PM, atau laporan uji lab oli bersih) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PIC (Person in Charge): individu spesifik penanggung jawab penyelesaian tugas; Closure evidence: bukti terukur bahwa tugas benar-benar selesai di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format tabel 4 kolom: Tindakan Korektif | PIC (Nama) | Tenggat Waktu | Bukti Verifikasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti penulisan 'Tim Maintenance — Segera' menjadi 'Budi Santoso (Supervisor Mekanik) — 15 Januari — Lampirkan foto desiccant breather terpasang dan log flush oli' menaikkan tingkat penyelesaian tindakan secara drastis [S1]. Latihan: sebutkan mengapa status tindakan harus dipantau kembali dalam rapat keandalan bulanan hingga verifikasi 6 bulan selesai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola rapat penutupan kasus; alur kerja sistemik CMMS dibahas tuntas di Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka Bab 17 (Latihan Integratif &amp; Simulasi Kasus).</p>
  <h4>Kesalahan umum</h4>
  <p>Membubarkan rapat RCA tanpa mencatat siapa penanggung jawab dan kapan verifikasi berikutnya dilakukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Latihan Integratif dan Simulasi Investigasi Kasus</h2></summary>
<p><strong>Catatan:</strong> Memberikan serangkaian skenario mini praktis agar pembaca menguji langsung alur lima tahap dari gejala hingga kriteria verifikasi.</p>
  <details>
  <summary><h3>A. Simulasi Mini 1: Kenaikan Suhu Mendadak Pinion Ball Mill</h3></summary>
  <p><strong>Catatan:</strong> Melatih transfer pelajaran kasus kiln semen ke unit ball mill pabrik semen/tambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun 3 langkah pemeriksaan awal dan 2 hipotesis utama saat termografi pinion ball mill naik 16 °C di satu sisi [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Skenario: setelah overhaul dua bulan lalu, suhu sisi kiri lebar gigi pinion ball mill tercatat 84 °C sementara sisi kanan 68 °C. Arus motor stabil normal, tetapi gemuk bekas tampak agak gelap berpartikel halus [S1, S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skenario transfer: kasus baru di luar empat kasus inti untuk menguji penalaran mandiri pembaca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pengerjaan: (1) identifikasi data tambahan wajib (uji kontak biru, cek pola semprot nosel, sampel Si/Fe), (2) ajukan 2 hipotesis (misalignment pasca-overhaul &amp; segel debu bocor), (3) tetapkan kriteria verifikasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Temuan kunci yang harus diperiksa pertama adalah pola kontak biru dan posisi baut dudukan bantalan pinion — jangan langsung menaikkan volume pelumas tanpa mencari tahu mengapa hanya satu sisi gigi yang panas [S1, S3]. Latihan: sebutkan satu bukti uji lab yang dapat membedakan aus abrasi debu dari cacat perlakuan panas gigi.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan simulasi konseptual berbasis Kasus 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyuruh mengganti jenis merek gemuk sebelum memeriksa pola kontak mekanis sepanjang lebar gigi.</p>
  </details>
  <details>
  <summary><h3>B. Simulasi Mini 2: Getaran Tinggi &amp; Kebisingan Fan Boiler PA</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan ISO 15243 dan pemisahan unbalance vs kerusakan bantalan pada Primary Air Fan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah langkah pertama harus balancing impeler atau pemeriksaan bantalan berdasarkan data spektrum getaran [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Skenario: sebuah Primary Air (PA) fan pembangkit menunjukkan puncak getaran frekuensi tinggi non-sinkron (BPFO) yang terus naik selama 4 minggu, sementara puncak $1\times\text{RPM}$ tetap rendah. Suhu housing baru naik tipis 4 °C [S1, S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan diagnostik: memilih intervensi tepat berdasarkan ciri spektrum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis cepat: puncak $1\times$ rendah → bukan unbalance utama; puncak BPFO naik → kerusakan dini lintasan luar bantalan sudah dimulai [S1, S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tindakan paling tepat adalah merencanakan penggantian bantalan pada jadwal stop terdekat, memeriksa kondisi pelumasan/kadar air, dan menandai load zone cincin luar sesuai ISO 15243:2017 saat dibongkar [S2]. Latihan: mengapa memanggil tim balancing impeler dalam skenario ini akan membuang waktu dan biaya?</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan simulasi berbasis Kasus 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 5–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan puncak BPFO hanya karena kenaikan suhu bantalan masih 4 °C.</p>
  </details>
  <details>
  <summary><h3>C. Simulasi Mini 3: Kebisingan &amp; Getaran Aksial Kompresor Proses</h3></summary>
  <p><strong>Catatan:</strong> Melatih diagnosis dini pipe strain dan misalignment panas pada kopling fleksibel kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan cek lapangan untuk getaran $2\times\text{RPM}$ yang hanya melonjak saat beban penuh [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Skenario: setelah perbaikan pipa buang kompresor kimia, getaran saat start dingin terukur sangat rendah, tetapi begitu gas panas masuk dan tekanan mencapai 100%, getaran aksial dan harmonik $2\times\text{RPM}$ melonjak tajam [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Petunjuk kunci: ketergantungan getaran terhadap suhu/tekanan operasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan cek aman: (1) periksa pergerakan bebas seluruh spring hanger pipa baru, (2) bandingkan hasil hot check terhadap alignment dingin, (3) inspeksi baut/disc kopling terhadap tanda awal kelelahan atau fretting [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pola 'tenang saat dingin, bergetar $2\times$ saat panas' hampir selalu berakar pada perubahan posisi akibat thermal growth atau pipe strain dari pipa baru yang belum terkompensasi [S1]. Latihan: sebutkan satu risiko keselamatan jika unit terus dipaksa beroperasi tanpa memeriksa pegas pipa dan paket disc.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan simulasi berbasis Kasus 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 8–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mesin aman dioperasikan penuh hanya karena lulus uji putar dingin (no-load cold run).</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Mini 4: Poros Penggerak Apron Feeder Retak Berulang</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca mengenali bahaya sudut tajam, bypass pengaman, dan oli kotor di pabrik material curah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi minimal dua perbaikan desain/proses untuk menghentikan kasus patah poros berulang pada feeder tambang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Skenario: poros penggerak apron feeder tambang sudah patah dua kali dalam 14 bulan di lokasi yang sama — tepat di sudut tajam bahu poros pengganti lokal. Catatan operator menunjukkan konveyor sering tersendat batu besar lalu dipaksa start berulang [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola kegagalan berulang: indikasi kuat akar masalah desain/sistem belum tersentuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tindakan ganda: (1) perbesar radius fillet bahu poros + uji NDT UT poros baru + pastikan standar baja bersertifikat, (2) periksa kembali fungsi pembatas torsi/fluid coupling dan tata cara pelepasan sumbatan chute [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti poros ketiga memakai gambar bubut lokal yang sama persis hanya akan menjamin kegagalan ketiga dalam hitungan bulan [S1]. Latihan: sebutkan satu dokumen QC sederhana yang wajib diminta sebelum poros pengganti dipasang.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan simulasi berbasis Kasus 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 11–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memperbesar sedikit ukuran motor penggerak tanpa memperbaiki konsentrasi tegangan poros.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Mandiri Penyiapan Naskah Studi Kasus Baru</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan praktis bagi pembaca yang ingin mendokumentasikan kasus kegagalan nyata di pabriknya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan data dokumentasi satu studi kasus pabrik baru menggunakan lima tahapan wajib Buku 19 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap studi kasus internal pabrik yang baik mencatat: konteks beban &amp; lingkungan (Bab 1), data as-found &amp; tren (Data), analisis visual/lab berstandar (Analisis), rantai fisik &amp; sistemik plus hipotesis ditolak (Akar Masalah), tindakan ber-PIC (Tindakan), dan evaluasi 6–12 bulan (Verifikasi) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Templat dokumentasi mandiri: panduan reproduksibilitas metode Buku 19.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar cek 6 baris: Konteks → Bukti &amp; Log → Standar (ASM/ISO/AGMA) → Logic Tree → PIC &amp; Tenggat → Bukti Verifikasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menyimpan setiap kasus pabrik menggunakan format tetap ini, perusahaan membangun pustaka pengalaman berharga yang tidak hilang saat engineer senior pensiun [S1]. Latihan: susun kerangka satu halaman dari satu gangguan mesin terbaru di fasilitas Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan dokumentasi mandiri; basis pengetahuan terpusat dibahas pada Buku 18 dan integrasi CMMS di Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup latihan praktis sebelum bab penutup (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan laporan kasus dalam format bebas yang berbeda-beda di komputer pribadi masing-masing teknisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Penutup dan Jembatan ke Buku 20 (Integrasi FMEA, RCA, dan CMMS)</h2></summary>
<p><strong>Catatan:</strong> Merangkum benang merah Buku 19 serta mengarahkan langkah belajar berikutnya menuju integrasi sistem keandalan pabrik di Buku 20.</p>
  <details>
  <summary><h3>A. Rangkuman Inti Empat Studi Kasus Industri Berat</h3></summary>
  <p><strong>Catatan:</strong> Mengikat kembali seluruh pelajaran dari pabrik semen, pembangkit listrik, pupuk, dan tambang dalam satu sintesis ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan benang merah alur lima tahap (data → analisis → akar masalah → tindakan → verifikasi) pada keempat kasus utama [S1–S3].</p>
  <h4>Poin bahasan</h4>
  <p>Keempat kasus membuktikan bahwa di balik kehancuran besar logam selalu tersembunyi rantai gejala awal yang dapat diukur dan dicegah: perubahan pola kontak/suhu pada kiln, energi BPFO &amp; air oli pada fan IDF, getaran $2\times$/pipe strain pada kompresor pupuk, serta radius fillet tajam, bypass proteksi, dan lumpur oli pada konveyor tambang [S1–S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Paradigma proaktif: beralih dari sekadar memperbaiki komponen rusak menuju menghilangkan akar masalah dan memverifikasi hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta ringkas: bukti lapangan (Data) → standar diagnosis (Analisis) → sebab fisik &amp; sistemik (RCA) → perbaikan spesifik (Tindakan) → bukti angka stabil (Verifikasi) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik yang disiplin menyelesaikan hingga tahap ke-5 (verifikasi) cenderung memiliki tingkat repeat failure jauh lebih rendah dibanding pabrik yang berhenti di tahap penggantian komponen [S1]. Latihan: sebutkan tahap mana yang paling sering terlewat di organisasi perawatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis penutup tanpa membuka pembahasan detail baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan perjalanan naratif Buku 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keberhasilan investigasi diukur dari seberapa cepat suku cadang dipasang kembali tanpa melihat apakah masalahnya terulang.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Kasus Tunggal Harus Diterjemahkan ke Sistem (Jembatan ke Buku 20)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan penanganan kasus reaktif satu per satu tanpa integrasi ke FMEA, RCM, dan CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan temuan RCA di Buku 19 wajib diumpankan ke sistem FMEA, RCM, dan CMMS pada Buku 20 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Menyelesaikan satu kasus secara cemerlang masih bersifat reaktif jika hasilnya hanya tersimpan dalam file PDF laporan. Agar pabrik benar-benar belajar secara organisasi, temuan akar masalah wajib memperbarui basis data mode kegagalan (FMEA), strategi perawatan (RCM), dan jadwal work order otomatis di CMMS — topik utama <strong>Buku 20 (Rekayasa Terapan dan Keandalan)</strong> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Closed-loop learning: siklus penutupan umpan balik dari kejadian gagal ke perbaikan sistem pencegahan di seluruh aset serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur integrasi: RCA Kasus (Buku 19) → Update FMEA/RCM → Revisi Tugas PM/PdM di CMMS (Buku 20) → Pantau MTBF [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika temuan macetnya spring hanger pada satu kompresor pupuk langsung memicu pembaruan checklist PM untuk seluruh dua belas pompa/kompresor panas lain di pabrik lewat CMMS, nilai satu investigasi RCA berlipat ganda [S1]. Latihan: sebutkan satu risiko jika laporan RCA yang bagus tidak pernah masuk ke jadwal CMMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya jembatan konseptual menuju Buku 20; tidak menguraikan implementasi CMMS penuh di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 19 secara mulus ke target berikutnya di rumpun yang sama (Buku 20).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan dokumen RCA di folder arsip tanpa pernah mengaitkannya dengan pembaruan work order CMMS.</p>
  </details>
  <details>
  <summary><h3>C. Posisi Buku 19 terhadap Buku 45 (Pipa/Bejana) dan Buku 71 (Audit K3)</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan kembali batas keahlian agar praktisi merujuk panduan yang tepat saat menghadapi kasus di luar transmisi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan kasus retak pipa bertekanan atau audit kepatuhan insiden keselamatan ke buku rujukan yang sesuai [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Untuk kerusakan mekanis elemen transmisi/rotasi pabrik berat, gunakan Buku 19. Bila insiden melibatkan korosi/retak bejana tekan atau pipa uap proses, rujuk <strong>Buku 45 (Rekayasa Terapan dan Keandalan)</strong>; bila melibatkan investigasi kepatuhan regulasi kecelakaan kerja dan audit K3, rujuk <strong>Buku 71</strong> dan fondasi SMK3 di <strong>Buku 62</strong> [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Navigasi kompetensi: kesadaran batas keahlian agar masalah berisiko tinggi ditangani memakai standar yang benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta cepat: Gigi/bantalan/kopling/konveyor → Buku 19; Turbomachinery fluida dalam → rumpun Energi; Pipa/bejana tekan → Buku 45; Audit insiden K3 → Buku 71.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah insiden di pabrik pupuk yang melibatkan kebocoran pipa gas amonia sekaligus kegagalan kopling kompresor wajib menggabungkan tim pipa (Buku 45), tim mekanik rotasi (Buku 19), dan tim keselamatan proses (Buku 71) [S1]. Latihan: tentukan buku rujukan untuk retak lelah termal pipa header boiler.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta navigasi antar-buku dalam cabang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi batas cakupan yang ditetapkan sejak Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan checklist mekanis sederhana untuk mengaudit keselamatan bejana bertekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi Pengembangan Kompetensi Tim Keandalan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta belajar praktis bagi engineer muda yang ingin menguasai analisis kegagalan lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang rencana pengembangan tiga keterampilan inti tim keandalan (inspeksi visual standar, pembacaan tren PdM, dan penulisan RCA berbasis bukti) [S1–S3].</p>
  <h4>Poin bahasan</h4>
  <p>Kompetensi investigasi lapangan tumbuh paling cepat melalui latihan langsung: mulai dari pengenalan klasifikasi visual (<em>ISO 15243</em> untuk bantalan dan <em>ANSI/AGMA 1010</em> untuk roda gigi), diikuti kemampuan membaca korelasi tren vibrasi–oli–suhu, lalu diakhiri kedisiplinan menyusun pohon logika dan verifikasi berbasis bukti [S1–S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pilar kompetensi: Visual standar + Korelasi data operasi/PdM + Penulisan RCA objektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan belajar bertahap 6 bulan: Bulan 1–2 (pengenalan mode visual di bengkel overhaul) → Bulan 3–4 (pendampingan pembacaan tren vibrasi &amp; oli) → Bulan 5–6 (memimpin 1 kasus mini lengkap hingga laporan) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memberi kesempatan engineer junior ikut mendokumentasikan pembongkaran bantalan rusak dengan standar ISO 15243 langsung mempercepat ketajaman diagnosisnya jauh melampaui membaca teori semata [S2]. Latihan: pilih satu standar ([S1], [S2], atau [S3]) yang paling mendesak dikuasai di lini kerja Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Rekomendasi pelatihan internal non-formal; bukan skema sertifikasi resmi profesi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perspektif organisasi sebelum menutup buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim seluruh staf ke kursus perangkat lunak rumit sementara keterampilan dasar membaca jejak visual komponen rusak belum dikuasai.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Rujukan Kunci dan Penutup</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 19 dengan rujukan sumber primer resmi dan standar internasional yang dapat diverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri kembali setiap klasifikasi mode kerusakan roda gigi, bantalan, dan alur investigasi kegagalan ke standar aslinya [S1–S3].</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh kasus dan nomenklatur dalam cetak biru ini bersandar pada tiga rujukan utama terverifikasi: <em>ASM Handbook, Volume 11: Failure Analysis and Prevention</em> (edisi 2021) [S1], <em>ISO 15243:2017</em> untuk kerusakan bantalan gelinding [S2], serta <em>ANSI/AGMA 1010-F14</em> untuk terminologi aus dan patah gigi roda gigi [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan terverifikasi: dokumen standar teknis resmi berversi/tahun jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalur penelusuran cepat: prosedur analisis/pelaporan → [S1]; klasifikasi bantalan → [S2]; klasifikasi roda gigi → [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat menyusun laporan klaim garansi atau audit vendor atas kerusakan gigi atau bantalan, selalu lampirkan nomor klausul serta foto perbandingan resmi dari [S2] atau [S3] agar kesimpulan dapat diterima secara objektif lintas perusahaan. Latihan: pastikan setiap edisi standar yang dikutip di perusahaan Anda adalah edisi terkini (misal ISO 15243:2017, bukan 2004).</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar rujukan inti cetak biru; naskah buku lengkap dapat menambahkan studi kasus publik dan datasheet OEM terkini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 19 secara utuh dan siap masuk ke tahap produksi naskah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip nomenklatur lama atau blog tak bertanggal untuk laporan investigasi kegagalan aset kritis.</p>
  </details>
</details>

