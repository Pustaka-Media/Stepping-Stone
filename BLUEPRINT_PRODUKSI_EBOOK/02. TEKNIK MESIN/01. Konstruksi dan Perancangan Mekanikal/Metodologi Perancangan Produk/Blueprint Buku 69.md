<h1>Gerbang Design Review dan Manajemen Perubahan</h1>

<h2>Identitas &amp; Ruang Lingkup Buku</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN | <strong>Cabang:</strong> 01. Konstruksi dan Perancangan Mekanikal | <strong>Rumpun:</strong> Metodologi Perancangan Produk | <strong>Nomor Buku:</strong> 69</p>

<p><strong>Batas Cakupan:</strong> Design review pada tahap konsep, detail, dan rilis: komposisi tim, agenda, dan kriteria keluar; kapan perubahan diputuskan dan siapa yang menyetujui; proses request for change dan persetujuan (RFC); dokumentasi desain dan ketertelusuran (traceability) kebutuhan → desain → verifikasi → validasi; gambar rilis dan register revisi tingkat konsep; pembekuan desain (design freeze), dampak terhadap antarmuka/BOM/stok, audit jejak keputusan, perubahan regulasi terjadwal (sekilas), penghentian produk dan suku cadang (EOL), serta batas sistem manual untuk organisasi multi-pabrik (sekilas). TIDAK membahas perangkat lunak PDM/PLM, kontrol versi CAD otomatis, serta format dan administrasi ECN rinci (milik <strong>Buku 24</strong>, Konstruksi dan Perancangan Mekanikal), tidak membahas metode pengujian dipercepat dan statistik keandalan (milik <strong>Buku 67</strong>, Validasi, Verifikasi, dan Pengujian Produk), serta tidak membahas manajemen konfigurasi tingkat enterprise penuh.</p>

<p><strong>Pembaca Sasaran &amp; Prasyarat:</strong> Insinyur perancang mekanikal, koordinator proyek produk, insinyur manufaktur dan mutu, serta pemilik usaha teknik skala kecil–menengah yang ingin membangun kendali mutu desain dan perubahan secara disiplin. Pembaca diasumsikan sudah memahami dasar gambar teknik dan siklus perancangan produk umum.</p>

<p><strong>Catatan Metodologis:</strong> Formulasi kuantitatif terapan dalam buku ini (seperti $GRI$, $CIS$, biaya <em>rework vs scrap</em>, jadwal mundur regulasi, dan $LTB$) merupakan model heuristik dan ekonomi teknik terapan untuk mendukung pengambilan keputusan, bukan rumus normatif yang tercantum harfiah di dalam standar ISO 9001:2015, ISO 10007:2017, maupun NASA/SP-2016-6105 Rev 2. Rujukan standar dipakai sebagai landasan prinsip tata kelola dan manajemen konfigurasi.</p>

<h2>Daftar Bab Buku 69</h2>


<details>
<summary><h2>Bab 1: Peran Gerbang Design Review dalam Tata Kelola Pengembangan Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan dasar tata kelola tinjauan desain berjenjang (konsep, awal, kritis, dan kesiapan rilis) sesuai kerangka kendali desain ISO 9001:2015 klausa 8.3.4 dan panduan fase NASA/SP-2016-6105 Rev 2.</p>
  <details>
  <summary><h3>A. Fungsi Pengendalian Risiko pada Setiap Gerbang Tinjauan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tinjauan desain berperan sebagai filter keputusan teknis, bukan sekadar rapat status proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merumuskan fungsi pengendalian risiko teknis pada empat gerbang utama pengembangan produk mekanikal.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan tinjauan progres manajerial dan tinjauan desain teknis; tiga jenis keputusan gerbang (lanjut, lanjut bersyarat, tahan); keterkaitan biaya koreksi dengan tahap siklus hidup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang tinjauan (<em>design gate</em>); <em>Gate Readiness Index</em> ($GRI$); <em>hold point</em> teknis; <em>design maturity</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan model aturan kelipatan biaya koreksi antar-tahap: $C(k) = C_0 \cdot 10^{k}$ dengan $k=0$ (konsep), $1$ (detail), $2$ (perkakas), dan $3$ (produksi massal) sebagai heuristik prioritas tinjauan. Tetapkan minimal satu kriteria gugur mutlak (<em>stop-gate</em>) terkait keselamatan dan kepatuhan regulasi sebelum evaluasi skor berbobot [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika koreksi geometri poros di tahap konsep memakan Rp250,000, maka keterlambatan deteksi hingga tahap detail, perkakas, dan produksi massal diestimasikan mencapai Rp2,500,000, Rp25,000,000, dan Rp250,000,000 (ilustrasi heuristik). Latihan: Susun daftar tiga risiko terbesar pada proyek pompa sentrifugal kecil dan tentukan gerbang paling lambat untuk mendeteksi masing-masing risiko.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan jadwal proyek CPM/PERT ataupun penentuan anggaran proyek tahunan. Aturan kelipatan $10^k$ dipakai sebagai heuristik edukatif, bukan tarif akuntansi pasti.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual untuk Subbab 1.B mengenai pemetaan siklus tinjauan dan Bab 2 mengenai komposisi tim penilai.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rapat mingguan status tugas sudah menggantikan gerbang tinjauan teknis formal.</p>
  </details>
  <details>
  <summary><h3>B. Peta Gerbang: Konsep, PDR, CDR, dan Kesiapan Rilis</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi dan perbedaan keluaran antara tinjauan konsep, PDR, CDR, serta TRR/PRR pada produk mekanikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan tujuan keputusan, kematangan bukti, dan keluaran wajib setiap gerbang tinjauan desain.</p>
  <h4>Poin bahasan</h4>
  <p>Tinjauan konsep (pemilihan arsitektur); <em>Preliminary Design Review</em> (PDR); <em>Critical Design Review</em> (CDR); <em>Test Readiness Review</em> (TRR) dan gerbang rilis produksi awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PDR, CDR, TRR, dan PRR menurut terminologi NASA/SP-2016-6105 Rev 2; <em>baseline</em> fungsional, teralokasi, dan produk [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks gerbang berisi lima kolom: nama gerbang, pertanyaan kunci keputusan, <em>baseline</em> yang dibekukan, bukti minimum, dan luaran status. Pastikan tidak ada pergeseran ke tahap pembelian perkakas keras sebelum gerbang CDR dinyatakan lulus atau lulus bersyarat terkendali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rangka konveyor sabuk, PDR menilai pemilihan profil baja kanal versus profil aluminium ekstrusi beserta beban puncak; CDR menilai gambar detail sambungan las, toleransi lubang bantalan, dan hasil analisis kelelahan. Latihan: Petakan enam bukti desain rakitan katup pengaman ke gerbang yang tepat (Konsep, PDR, CDR, atau Rilis).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada produk mekanikal industri dan konsumen skala kecil–menengah. Tidak mencakup tinjauan keselamatan misi antariksa penuh atau sertifikasi penerbangan sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi Bab 2 (tinjauan konsep), Bab 3 (tinjauan detail dan rilis), dan Bab 15 (PRR).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati gerbang PDR dan langsung membawa model CAD detail pertama ke rapat rilis pabrik.</p>
  </details>
  <details>
  <summary><h3>C. Tiga Putusan Gerbang: Lulus, Lulus Bersyarat, dan Tahan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria objektif untuk memutuskan hasil sebuah tinjauan desain dan konsekuensi operasionalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan putusan gerbang secara konsisten berdasarkan tingkat keparahan temuan terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi lulus penuh (<em>Go</em>), lulus bersyarat (<em>Conditional Go</em>), dan tahan (<em>Hold/No-Go</em>); kategori temuan kritis, mayor, dan minor; batas tenggat penutupan syarat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Action item</em> kritis ($A_k$); kondisi pelepasan syarat (<em>exit condition</em>); kewenangan pemegang gerbang (<em>gate owner</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan keputusan logis: putusan = <em>Hold</em> jika $A_k > 0$ atau skor kriteria keselamatan di bawah batas; putusan = <em>Conditional Go</em> jika $A_k = 0$ dan masih terdapat temuan mayor dengan rencana mitigasi serta tenggat terverifikasi; putusan = <em>Go</em> jika seluruh kriteria wajib terpenuhi dan temuan minor terjadwal [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kotak roda gigi memperoleh $GRI = 82{,}5$ tanpa temuan kritis, tetapi satu uji kebisingan belum selesai dan tidak menghambat pelepasan cetakan rumah awal; putusannya adalah <em>Conditional Go</em> dengan syarat hasil uji masuk sebelum rilis produksi. Latihan: Klasifikasikan empat skenario temuan (baut kendor, gambar tanpa toleransi ulir, label peringatan salah cetak, warna cat belum disepakati) ke dalam putusan gerbang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengatur mekanisme banding komersial antar-perusahaan atau arbitrase kontrak pemasok.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan Bab 7 tentang notulen dan pelacakan tindakan terbuka serta Bab 12 tentang latihan penilaian gerbang rilis.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan status 'lulus bersyarat' untuk cacat keselamatan kritis hanya karena tekanan jadwal peluncuran.</p>
  </details>
  <details>
  <summary><h3>D. Keterkaitan Gerbang dengan Sistem Manajemen Mutu ISO 9001:2015</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan praktik tinjauan desain harian dengan kewajiban dokumentasi sistem manajemen mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menunjukkan bukti objektif tinjauan desain yang memenuhi ekspektasi audit mutu ISO 9001:2015 klausa 8.3.4.</p>
  <h4>Poin bahasan</h4>
  <p>Empat elemen kendali desain 8.3.4 (hasil yang ditentukan, tinjauan, verifikasi, validasi); penyimpanan informasi terdokumentasi; perbedaan tinjauan desain dari verifikasi dan validasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Informasi terdokumentasi (<em>documented information</em>); ketidaksesuaian (<em>nonconformity</em>); audit mutu internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan silang tiga langkah: (1) pastikan daftar peserta, tanggal, dan keputusan tinjauan tersimpan permanen; (2) cocokkan setiap masukan kebutuhan klausa 8.3.3 dengan keluaran 8.3.5; (3) pastikan perubahan pasca-tinjauan dialirkan ke prosedur klausa 8.3.6 [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Auditor mutu menanyakan bukti tinjauan desain tangki tekan kecil; tim menunjukkan notulen bertanda tangan, daftar periksa kriteria keluar, dan catatan penutupan dua temuan mayor. Latihan: Periksa satu contoh notulen rapat lama dan tandai tiga bukti yang masih kurang menurut klausa 8.3.4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas persyaratan kendali desain umum ISO 9001:2015. Persyaratan khusus industri medis (ISO 13485) atau otomotif (IATF 16949) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke Bab 5 (ketertelusuran kebutuhan–verifikasi–validasi) dan Bab 14 (audit jejak keputusan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan kesepakatan perubahan hanya di pesan singkat tanpa merekam hasil tinjauan dalam dokumen terkendali.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Tata Kelola yang Membuat Gerbang Menjadi Formalitas</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kegagalan struktural yang membuat tinjauan desain gagal menangkap cacat sebelum rilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali dan mencegah empat pola kegagalan utama pada pelaksanaan gerbang tinjauan desain.</p>
  <h4>Poin bahasan</h4>
  <p>Materi presentasi dikirim mendadak; ketiadaan peninjau independen; keputusan tidak diikat tindakan berpemilik; pengaburan wewenang antara manajer jadwal dan penilai teknis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Rubber-stamp review</em>; bias konfirmasi perancang; independensi peninjau teknis (<em>peer reviewer</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan pra-gerbang tiga butir: paket baca dikirim minimal $H-3$ hari kerja; minimal satu peninjau teknis berasal dari luar tim penyusun; rapat ditunda bila kelengkapan paket di bawah 80% daftar periksa awal [S4][S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim mengirim berkas PDF 40 halaman dua jam sebelum rapat sehingga peninjau hanya mengomentari tata letak font, melewatkan celah interferensi tutup pelindung sebesar 1,5 mm. Latihan: Susun tiga aturan rapat singkat (<em>charter</em>) agar tim desain kecil tetap objektif saat saling meninjau.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas tata kelola teknis tim pengembangan produk, bukan psikologi organisasi atau manajemen konflik personal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca memasuki Bab 2 yang merinci komposisi tim, agenda, dan kriteria keluar tinjauan konsep.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pembuat gambar memimpin sendiri keputusan kelulusan atas karyanya tanpa peninjau independen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Design Review Tahap Konsep: Komposisi Tim, Agenda, dan Kriteria Keluar</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci pelaksanaan praktis tinjauan desain tahap konsep, mulai dari pemilihan peserta lintas fungsi, agenda rapat terstruktur, hingga ambang kriteria keluar menuju perancangan detail.</p>
  <details>
  <summary><h3>A. Komposisi Tim Peninjau Lintas Fungsi pada Tahap Konsep</h3></summary>
  <p><strong>Catatan:</strong> Menentukan peran inti yang wajib hadir agar risiko manufaktur, keselamatan, dan biaya terlihat sejak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun daftar peserta tinjauan konsep yang seimbang beserta tanggung jawab teknis masing-masing.</p>
  <h4>Poin bahasan</h4>
  <p>Peran perancang utama, insinyur manufaktur, penjaminan mutu, keselamatan/regulasi, pengadaan, dan purnajual; pembedaan pengambil keputusan, peninjau aktif, dan pengamat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design Review Board</em> (DRB); matriks peran RACI sederhana; kuorum keputusan teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip kuorum minimum: minimal 1 perancang, 1 manufaktur/proses, 1 mutu/keselamatan, dan 1 pemilik produk harus hadir agar tinjauan konsep sah mengambil keputusan [S5]. Batasi peserta inti 5–8 orang agar diskusi teknis tetap tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk proyek alat pemotong sayuran meja, tim inti mencakup desainer mekanikal, teknisi cetak injeksi, penilai risiko pisau, pembeli material baja tahan karat, dan koordinator perakitan. Latihan: Susun komposisi tim 6 orang untuk tinjauan konsep dongkrak ulir portabel beserta fokus pertanyaan tiap peran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rekrutmen insinyur atau struktur organisasi departemen korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep tata kelola Bab 1 dan diperluas pada Bab 13 mengenai peran penandatangan di gerbang rilis.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengundang sesama desainer CAD sehingga kendala perakitan dan pasokan baru terungkap di tahap produksi.</p>
  </details>
  <details>
  <summary><h3>B. Agenda Tinjauan Konsep Berdurasi 90 Menit</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur waktu rapat tinjauan konsep agar fokus pada keputusan teknis dan analisis risiko arsitektur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memfasilitasi rapat tinjauan konsep secara disiplin dengan alokasi waktu yang terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Pembagian blok waktu: konteks & kebutuhan (10 menit), paparan konsep & alternatif (25 menit), uji risiko & antarmuka (30 menit), cek biaya & manufaktur (15 menit), putusan & daftar tindakan (10 menit).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Time-boxing</em> teknis; papan parkir isu (<em>parking lot</em>); paket pra-baca (<em>read-ahead package</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan rasio diskusi minimal 50% dari total durasi (45 menit dari 90 menit untuk tanya-jawab kritis dan identifikasi risiko). Isu detail estetika yang dapat diselesaikan di luar rapat dipindahkan ke daftar <em>parking lot</em> dengan pemilik yang jelas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tinjauan konsep kipas pembuang udara dapur, paparan dibatasi 20 menit karena paket pra-baca sudah memuat sketsa tiga konsep dan perbandingan aliran udara, sehingga tim punya 35 menit membedah risiko panas motor. Latihan: Rancang agenda 90 menit untuk tinjauan konsep pengaduk adonan skala rumah tangga.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi durasi 90 menit berlaku untuk produk tunggal atau modul menengah; sistem kompleks multi-subsistem dapat dibagi ke beberapa sesi terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi pembuatan notulen di Bab 7 dan perbandingan dengan tinjauan tahap detail di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan 75 menit untuk presentasi slide latar belakang lalu memotong sesi putusan menjadi lima menit.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Keluar Gerbang Konsep Menuju Perancangan Detail</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan standar kelengkapan bukti sebelum arsitektur produk diizinkan masuk ke pemodelan CAD detail.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang daftar periksa kriteria keluar tahap konsep yang terukur dan bebas tafsir ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Kejelasan kebutuhan pelanggan & teknis; pemilihan satu arsitektur utama dengan alasan tertulis; perkiraan biaya dan massa awal; identifikasi risiko keselamatan utama; rencana uji verifikasi konsep.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Concept freeze</em>; ambang kriteria keluar (<em>exit criteria</em>); bukti pendukung gerbang (<em>gate artifact</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap butir kriteria diberi status biner (Terpenuhi / Belum Terpenuhi) atau skor 0–100. Arsitektur hanya boleh melaju ke tahap detail bila 100% kriteria wajib keselamatan berstatus Terpenuhi dan skor rata-rata berbobot kriteria teknis mencapai minimal 75 [S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Konsep rangka sepeda lipat lolos ke perancangan detail karena mekanisme engsel ganda sudah diuji dengan maket kayu, estimasi massa berada di kisaran target 12–13 kg, dan analisis titik jepit jari telah memiliki rencana penutup. Latihan: Buat 8 butir kriteria keluar gerbang konsep untuk rak gantung beban berat di dinding bata.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang metode pembobotan matriks Pugh yang dibahas dalam buku metodologi pemilihan konsep sebelumnya; fokus hanya pada ambang kelulusan gerbang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan gerbang konsep ke pembekuan desain di Bab 11 dan tinjauan detail di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan dua konsep yang bertentangan sekaligus ke tahap detail sehingga tim menggambar ganda tanpa arah.</p>
  </details>
  <details>
  <summary><h3>D. Bukti Minimum pada Tahap Konsep (Bukan Gambar Detail)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan proporsi dokumentasi yang tepat agar tinjauan konsep tidak membebani tim dengan gambar kerja prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyiapkan paket bukti tahap konsep yang ringkas namun cukup kuat untuk menilai kelayakan arsitektur.</p>
  <h4>Poin bahasan</h4>
  <p>Sketsa tata letak dimensi utama; diagram blok fungsi dan alur gaya; tabel perbandingan spesifikasi kunci; analisis bahaya awal (tingkat konsep); hasil uji maket sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Concept layout</em>; <em>packaging envelope</em> (selubung ruang); <em>rough order of magnitude</em> (ROM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio kecukupan bukti: pastikan setiap klaim utama (gaya, ruang gerak, panas, massa, atau biaya) didukung minimal satu perhitungan tangan orde besar pertama atau uji maket fisik sederhana [S5][S6]. Hindari menuntut toleransi mikro atau daftar baut lengkap pada tahap ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk penutup mesin pemotong rumput, tim cukup membawa sketsa penampang ruang bilah, perkiraan energi impak batu, dan massa total sementara, belum memerlukan gambar ulir baut pelindung. Latihan: Saring daftar 10 dokumen dan tandai mana yang wajib di tahap konsep dan mana yang ditunda ke tahap detail.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik menggambar CAD 3D atau penyusunan gambar teknik lengkap sesuai ISO/ASME.</p>
  <h4>Keterkaitan</h4>
  <p>Berperan sebagai prasyarat langsung untuk paket bukti yang lebih ketat pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa tim menyelesaikan gambar manufaktur detail sebelum arsitektur utamanya terbukti layak secara fungsi.</p>
  </details>
  <details>
  <summary><h3>E. Menangani Konflik Teknis dan Opsi yang Ditangguhkan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tata cara mencatat alternatif desain yang kalah serta menyelesaikan perbedaan pendapat teknis secara objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendokumentasikan keputusan arsitektur beserta alternatif yang ditolak untuk mencegah pengulangan debat di kemudian hari.</p>
  <h4>Poin bahasan</h4>
  <p>Rekaman alasan penolakan alternatif; protokol eskalasi ketika tim terbelah; pencatatan asumsi kunci yang harus divalidasi segera.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Decision log</em> (catatan keputusan); <em>tie-breaker authority</em>; <em>open technical risk</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan format rekaman keputusan 4 kolom: Opsi yang Dipilih, Alternatif yang Ditolak, Alasan Teknis/Bukti, dan Pemicu Peninjauan Ulang (kondisi terukur yang membuat opsi lama layak dibuka kembali) [S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemanas air listrik, opsi tangki baja lapis enamel dipilih dibanding baja tahan karat 316 karena selisih biaya material 2,1 kali lipat dengan target umur garansi 5 tahun; pemicu tinjauan ulang ialah kenaikan laju korosi pada uji air sadah. Latihan: Tulis satu entri <em>decision log</em> untuk pemilihan penggerak sabuk versus roda gigi pada pengering biji kopi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pencatatan keputusan teknis, bukan teknik negosiasi komersial atau mediasi hubungan kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan Bab 14 mengenai audit jejak keputusan tiga tahun kemudian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus alasan penolakan alternatif lama sehingga anggota tim baru terus mengusulkan ulang ide yang sudah terbukti gagal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Design Review Tahap Detail dan Rilis: Bukti Wajib Perancang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tinjauan desain tahap detail (CDR) dan kesiapan rilis gambar, termasuk perhitungan skor kesiapan gerbang berbobot dan bukti teknis yang wajib dibawa perancang.</p>
  <details>
  <summary><h3>A. Daftar Bukti Wajib pada Tinjauan Desain Detail (CDR)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun paket dokumen teknis lengkap yang harus lolos pemeriksaan sebelum produk siap diproduksi atau dibuatkan perkakas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memverifikasi kelengkapan paket tinjauan desain detail untuk komponen mekanikal.</p>
  <h4>Poin bahasan</h4>
  <p>Gambar kerja dan rakitan bertoleransi; tumpukan toleransi (<em>tolerance stack-up</em>); kalkulasi kekuatan/kelelahan; BOM lengkap tingkat rekayasa (EBOM); analisis kegagalan (DFMEA) dan status mitigasinya; rencana uji verifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Critical Design Review</em> (CDR); EBOM; DFMEA; bukti verifikasi desain [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ambang kelengkapan 100% untuk item wajib (gambar rakitan, BOM, analisis tegangan kritis, status keselamatan) sebelum jadwal rapat CDR dikonfirmasi. Setiap asumsi beban wajib mencantumkan sumber standar atau hasil pengukuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paket CDR kotak roda gigi satu tingkat mencakup 14 gambar komponen, tabel suaian bantalan, kalkulasi tegangan lentur gigi AGMA/ISO, EBOM 28 baris, dan daftar 5 risiko utama pada DFMEA. Latihan: Periksa satu paket gambar detail braket penyangga dan identifikasi minimal tiga bukti wajib yang belum terlampir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan cara menghitung tegangan lentur gigi atau analisis stack-up dari nol (merujuk pada rumpun elemen mesin dan toleransi).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan standar paket bukti konsep dari Bab 2 menuju gerbang pembekuan desain di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa model CAD 3D yang tampak rapi ke rapat CDR tanpa dilengkapi gambar toleransi maupun kalkulasi kekuatan.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Indeks Kesiapan Gerbang (GRI) Berbobot</h3></summary>
  <p><strong>Catatan:</strong> Memberikan metode kuantitatif sederhana untuk memantau tingkat kesiapan paket desain secara transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung dan menafsirkan skor <em>Gate Readiness Index</em> ($GRI$) pada tinjauan desain detail.</p>
  <h4>Poin bahasan</h4>
  <p>Pembobotan enam dimensi bukti (gambar & toleransi, perhitungan teknis, keselamatan/DFMEA, manufakturabilitas, pasokan/BOM, rencana uji); aturan skor batas bawah per dimensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$GRI = \sum_{i=1}^{n} w_i \cdot s_i$, dengan $w_i$ bobot dimensi ($\sum w_i = 1$) dan $s_i \in [0, 100]$ skor kesiapan dimensi ke-$i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan bobot dimensi sebelum tinjauan dimulai; (2) beri skor objektif tiap dimensi berdasarkan bukti terverifikasi; (3) hitung $GRI$; (4) terapkan syarat ganda: $GRI \ge 80$ dan tidak ada dimensi keselamatan yang bernilai di bawah $80$ [S4][S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paket CDR kotak roda gigi memiliki bobot $[0{,}25;\ 0{,}20;\ 0{,}20;\ 0{,}15;\ 0{,}10;\ 0{,}10]$ dan skor $[90;\ 80;\ 75;\ 85;\ 70;\ 60]$, sehingga $GRI = 79{,}25$ (eksak; terverifikasi Python). Baik skor rata-rata berbobot ($79{,}25$) maupun skor keselamatan/DFMEA ($75$) masih berada di bawah batas $80$, sehingga status ditahan bersyarat sampai mitigasi dan uji dilengkapi. Latihan: Hitung ulang $GRI$ bila skor dimensi keselamatan dinaikkan ke $90$ dan dimensi rencana uji ke $75$.</p>
  <h4>Batas Cakupan</h4>
  <p>Skor $GRI$ adalah alat bantu keputusan internal, bukan sertifikasi standar eksternal atau jaminan bebas cacat.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam latihan penilaian kesiapan gerbang rilis pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan skor rata-rata tinggi untuk menutupi satu dimensi kritis keselamatan yang masih jauh di bawah standar.</p>
  </details>
  <details>
  <summary><h3>C. Tinjauan Gambar Rilis dan Pemeriksaan Silang Antar-Komponen</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kejelasan gambar detail, tanda pengerjaan permukaan, dan kompatibilitas antarmuka sebelum dikirim ke pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjalankan pemeriksaan silang (<em>redline check</em>) pada gambar rilis untuk menangkap konflik dimensi dan antarmuka.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan blok judul dan status revisi; kesesuaian kode material & perlakuan panas; kejelasan datum dan simbol GD&T; keselarasan lubang baut antar-komponen pasangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Redline markup</em>; blok revisi; datum fungsional; standar revisi gambar ASME Y14.35 [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan protokol pemeriksaan tiga lintasan: Lintasan 1 (administrasi: nomor part, revisi, skala, proyeksi, blok tanda tangan); Lintasan 2 (fungsional: datum, toleransi pasangan, celah gerak); Lintasan 3 (produksi: keterbacaan dimensi, catatan deburring, kemasan khusus).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemeriksaan silang pada rumah pompa menemukan lubang baut flensa $\varnothing 10\text{ mm}$ pada gambar penutup tetapi $\varnothing 8\text{ mm}$ pada gambar badan, sehingga tertangkap sebelum pemesinan prototipe. Latihan: Buat daftar periksa 6 butir lintasan administrasi untuk gambar pelat tekuk sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang aturan lengkap pembuatan simbol GD&T ASME Y14.5 atau proyeksi ortogonal dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 6 (register revisi gambar rilis) dan Bab 9 (risiko gambar lama di bengkel).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa satu gambar komponen secara terisolasi tanpa mencocokkannya dengan gambar komponen pasangannya.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Kesiapan Pemasok dan Perkakas di Tinjauan Detail</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keputusan desain detail dengan kesiapan proses manufaktur sebelum pemesanan cetakan atau jig.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi prasyarat manufaktur yang harus dikonfirmasi pemasok saat tinjauan desain detail.</p>
  <h4>Poin bahasan</h4>
  <p>Konfirmasi kelayakan sudut tarik/ketebalan dinding oleh pembuat cetakan; kapasitas mesin pemasok untuk toleransi ketat; waktu tunggu (<em>lead time</em>) material khusus; syarat pemeriksaan barang datang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Tooling release</em>; <em>Supplier Feasibility Sign-off</em>; komponen berwaktu tunggu panjang (<em>long-lead item</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan status kelayakan manufaktur untuk setiap komponen kelas A (biaya tinggi atau perkakas khusus): Hijau (siap produksi), Kuning (perlu penyesuaian kecil disepakati), atau Merah (risiko gagal proses). Jangan merilis pesanan perkakas selama masih ada komponen berstatus Merah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemasok pengecoran gravitasi menandai ketebalan sirip pendingin 2,0 mm sebagai Kuning karena risiko pengisian tidak penuh, dan mengusulkan revisi ke 3,0 mm sebelum pembuatan cetakan baja. Latihan: Identifikasi tiga pertanyaan kelayakan pemasok untuk komponen poros baja paduan yang dikeraskan induksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi biaya perkakas atau negosiasi harga satuan pemasok secara mendalam (dibahas pada buku estimasi biaya).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan Bab 13 (peran penandatangan manufaktur) dan Bab 16 (pembekuan antarmuka pemasok).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci gambar detail lalu langsung memesan cetakan tanpa konfirmasi kelayakan proses dari bengkel atau pemasok.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kelulusan Gerbang Rilis Gambar Produksi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat akhir sebelum status gambar dinaikkan dari 'Untuk Tinjauan' menjadi 'Rilis Produksi'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memvalidasi syarat pelepasan resmi gambar produksi pada tingkat dokumen.</p>
  <h4>Poin bahasan</h4>
  <p>Penutupan seluruh temuan kritis CDR; tanda tangan lengkap fungsi berwenang; pengarsipan salinan induk terkendali; penarikan seluruh draf berlabel 'Preliminary' dari peredaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status siklus dokumen (<em>WIP</em>, <em>In Review</em>, <em>Released</em>, <em>Obsolete</em>); <em>effectivity date</em> (tanggal berlaku).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan verifikasi lima titik sebelum status diubah ke <em>Released</em>: (1) nol temuan kritis terbuka; (2) tanda tangan lengkap di blok otorisasi; (3) nomor revisi pertama (Rev A atau 0) tercatat di register; (4) BOM cocok 1-ke-1 dengan daftar part gambar; (5) paket draf lama diberi tanda air <em>Obsolete</em> [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paket gambar engsel pintu industri dinaikkan ke Rev A setelah uji kelelahan 20.000 siklus lulus dan tanda tangan R&D, Manufaktur, serta Mutu lengkap pada lembar pengantar. Latihan: Identifikasi dua konsekuensi operasional jika status gambar dinaikkan ke <em>Released</em> sebelum BOM diperbarui.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak PDM/PLM otomatis dan alur kerja elektronik tingkat enterprise (merujuk Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian tinjauan awal dan menjadi gerbang masuk menuju pengendalian perubahan di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan gambar tanpa tanda tangan lengkap atau bertanda 'DRAFT' beredar di lantai produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kapan Perubahan Diputuskan dan Siapa yang Berwenang Menyetujui</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan batas kewenangan pengambilan keputusan perubahan desain, pembentukan dewan pengendali perubahan (CCB), serta mekanisme pemisahan kelas kewenangan.</p>
  <details>
  <summary><h3>A. Pemicu Sah Perubahan Desain Setelah Baseline Dibekukan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan antara perubahan yang sah karena cacat/kebutuhan nyata dan perubahan liar akibat preferensi pribadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai apakah suatu usulan perubahan layak masuk proses evaluasi formal atau ditolak di tahap awal.</p>
  <h4>Poin bahasan</h4>
  <p>Lima pemicu sah: keselamatan/kegagalan lapangan, kepatuhan regulasi, perbaikan manufakturabilitas/kualitas, penghematan biaya terverifikasi, dan perubahan pasokan material; pemicu tidak sah (<em>scope creep</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Baseline</em> desain; <em>scope creep</em>; <em>Engineering Change Justification</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan penyaringan tiga pertanyaan (<em>gate screening</em>): (1) apakah perubahan memperbaiki cacat fungsi, keselamatan, kepatuhan, atau biaya bersih yang jelas? (2) apa risikonya jika perubahan ditolak? (3) apakah bukti pendukung tersedia? Jika ketiga jawaban lemah, tahan usulan sebelum masuk antrean CCB [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perubahan diameter baut pengikat dari M6 ke M8 karena uji getaran menunjukkan kelonggaran dini adalah pemicu sah; usulan mengganti bentuk tombol dari bulat ke heksagonal semata karena selera pribadi tanpa riset pasar ditolak setelah pembekuan. Latihan: Klasifikasikan lima usulan perubahan sebagai sah atau <em>scope creep</em> beserta alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen perubahan organisasi SDM atau perubahan strategi pemasaran merek.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang masuk ke prosedur RFC di Bab 5 dan pembekuan desain di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima semua permintaan perubahan lisan dari lapangan tanpa menyaring dampak dan alasannya terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Dewan Pengendali Perubahan (Change Control Board / CCB)</h3></summary>
  <p><strong>Catatan:</strong> Merancang komposisi dan mandat CCB skala kecil–menengah yang lincah namun tetap ketat dalam pengendalian risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membentuk struktur CCB yang jelas kewenangannya untuk produk mekanikal.</p>
  <h4>Poin bahasan</h4>
  <p>Anggota inti CCB (Ketua/Manajer Rekayasa, R&D, Manufaktur, Mutu, Rantai Pasok); peran sekretaris perubahan; mekanisme pemungutan suara dan hak veto keselamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CCB (<em>Change Control Board</em>); hak veto teknis keselamatan; jadwal rapat rutin dan darurat [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan struktur CCB berbasis kelas produk: tim kecil dapat menjalankan rapat CCB 30 menit mingguan. Tetapkan aturan tegas bahwa fungsi Mutu dan Keselamatan memiliki hak veto untuk menahan perubahan yang belum terbukti aman, sementara keputusan biaya komersial diambil secara kolektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: CCB pabrik pompa air rumah tangga terdiri atas 5 peran: Kepala Rekayasa (ketua), Desainer Produk, Supervisor Perakitan, Insinyur Mutu, dan Manajer Pembelian. Latihan: Tetapkan siapa yang memiliki hak veto dan siapa yang memberi masukan teknis saat ada usulan penggantian segel karet NBR ke EPDM.</p>
  <h4>Batas Cakupan</h4>
  <p>Skala pembahasan ditujukan untuk organisasi teknik kecil–menengah (1–3 lini produk); tata kelola multi-pabrik enterprise diringkas singkat di Bab 21.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep penandatangan gerbang rilis pada Bab 13 dan jalur persetujuan darurat pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi kewenangan tunggal kepada manajer penjualan untuk menyetujui perubahan komponen teknis tanpa persetujuan rekayasa dan mutu.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Perubahan: Kecil, Sedang, dan Besar</h3></summary>
  <p><strong>Catatan:</strong> Membagi perubahan berdasarkan dampak teknis, keselamatan, antarmuka, biaya, dan regulasi menggunakan skor dampak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengklasifikasikan setiap usulan perubahan ke tingkat kewenangan yang tepat secara objektif.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi perubahan Kelas I (Besar/Kritis — memengaruhi FFF: <em>Form, Fit, Function</em>, keselamatan, atau regulasi), Kelas II (Sedang — biaya/proses/stok signifikan tanpa ubah FFF), dan Kelas III (Kecil — redaksi gambar/koreksi ketik) (ISO 10007:2017 [S2]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip FFF (<em>Form, Fit, Function</em>); <em>Change Impact Score</em> ($CIS = \sum w_j x_j$, skala 1–5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $CIS = 0{,}35 x_s + 0{,}20 x_a + 0{,}20 x_p + 0{,}15 x_r + 0{,}10 x_k$ (keselamatan, antarmuka, perkakas, regulasi, stok). Aturan klasifikasi: jika $x_s \ge 4$ atau $x_r \ge 4$ otomatis Kelas I (Besar); selain itu $CIS \ge 3{,}5$ = Besar, $2{,}0 \le CIS &lt; 3{,}5$ = Sedang, dan $CIS &lt; 2{,}0$ = Kecil [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Revisi posisi jalur kabel dan klem rumah motor tanpa mengubah fungsi listrik memperoleh $[x_s,x_a,x_p,x_r,x_k]=[2,3,3,1,2]$ sehingga $CIS = 2{,}25$ (Kelas II/Sedang). Pengubahan penutup pengaman bilah memperoleh $[5,3,3,4,2]$ sehingga $CIS = 3,75$ dan $x_s=5$ (Kelas I/Besar). Latihan: Hitung $CIS$ untuk koreksi ejaan catatan perlakuan permukaan pada gambar poros.</p>
  <h4>Batas Cakupan</h4>
  <p>Bobot $CIS$ bersifat contoh dasar yang dapat disesuaikan perusahaan asalkan didokumentasikan dan konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menentukan jalur persetujuan RFC di Bab 5 dan studi kasus perubahan pelat di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan koreksi salah ketik judul gambar dengan perubahan ketebalan dinding rangka utama dalam satu jalur birokrasi panjang.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Otoritas Persetujuan per Kelas Perubahan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kelas perubahan dengan pejabat yang wajib menandatangani persetujuan dan target waktu keputusan (SLA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun matriks kewenangan tanda tangan dan batas waktu persetujuan perubahan yang transparan.</p>
  <h4>Poin bahasan</h4>
  <p>Otoritas tanda tangan untuk perubahan Kecil (Insinyur Senior + Mutu), Sedang (Ketua CCB + Manufaktur + Rantai Pasok), dan Besar (Seluruh CCB + Manajemen/Pimpinan Teknis); target SLA persetujuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SLA (<em>Service Level Agreement</em>) persetujuan; delegasi wewenang (<em>alternate approver</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap tingkat kewenangan memiliki pejabat pengganti tertulis saat pejabat utama cuti agar perubahan tidak macet. Target SLA umum: Kelas III (Kecil) 1–2 hari kerja, Kelas II (Sedang) 5–7 hari kerja, dan Kelas I (Besar) 10–15 hari kerja tergantung kebutuhan uji [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perubahan kecil koreksi satuan mm pada catatan umum cukup disetujui desainer senior dan pemeriksa gambar dalam 1 hari kerja; perubahan besar material bilah pemotong wajib disetujui penuh CCB dan direktur teknik setelah uji ketahanan. Latihan: Susun matriks otoritas 3 baris untuk bengkel fabrikasi baja yang memiliki 12 staf.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengatur batas otoritas tanda tangan keuangan untuk pembelian aset pabrik baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aturan pelaksanaan bagi alur RFC Bab 5 dan pengecualian darurat lapangan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memiliki pengganti wewenang tertulis sehingga seluruh perubahan berhenti saat satu manajer sedang bertugas di luar kota.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan Wewenang Usulan, Evaluasi, dan Persetujuan Akhir</h3></summary>
  <p><strong>Catatan:</strong> Mencegah benturan kepentingan teknis dengan memisahkan pihak yang mengusulkan perubahan dari pihak yang menyetujuinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerapkan prinsip pemisahan tugas dalam alur pengendalian perubahan teknik.</p>
  <h4>Poin bahasan</h4>
  <p>Peran pengusul (<em>initiator</em>), analis dampak (<em>impact analyst</em>), peninjau independen, dan penyetuju akhir (<em>approver</em>); pencegahan persetujuan sepihak (<em>self-approval</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Segregation of duties</em>; jejak otorisasi; audit kepatuhan tanda tangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan dasar: Pengusul $\ne$ Penyetuju Akhir untuk seluruh perubahan Kelas I dan Kelas II. Untuk perubahan Kelas III yang berdampak redaksi, minimal wajib ada pemeriksaan silang oleh rekan seprofesi (<em>peer check</em>) [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang insinyur produksi mengusulkan penggantian baut baja 8.8 ke 4.6 demi mempercepat pasokan; ia dilarang menyetujui usulannya sendiri dan wajib mengirimnya ke perancang struktur untuk perhitungan beban. Latihan: Identifikasi celah benturan kepentingan pada alur perubahan di mana kepala bengkel sekaligus menjadi pengusul dan penyetuju.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk tim mikro (kurang dari 3 orang), pemeriksaan silang dapat melibatkan konsultan eksternal atau dokumentasi uji mandiri yang disaksikan pemilik usaha.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang keandalan bukti audit mutu ISO 9001:2015 klausa 8.3.6 pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan pengusul menandatangani kolom 'Disetujui Oleh' atas usulan perubahannya sendiri demi mempercepat rilis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Proses Request for Change (RFC) dari Usulan sampai Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan alur kerja operasional permintaan perubahan (Request for Change / RFC) dari pencatatan masalah, analisis dampak, evaluasi CCB, hingga keputusan resmi dan pemicu implementasi.</p>
  <details>
  <summary><h3>A. Formulir dan Data Minimum pada Pengajuan RFC</h3></summary>
  <p><strong>Catatan:</strong> Menentukan informasi wajib yang harus diisi pengusul agar analisis dampak dapat segera berjalan tanpa bolak-balik klarifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang formulir RFC ringkas namun lengkap untuk kebutuhan rekayasa mekanikal.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas RFC (nomor unik, tanggal, pengusul); deskripsi kondisi saat ini vs usulan baru; nomor part & revisi terdampak; alasan/bukti pemicu; urgensi dan tenggat harapan; lampiran foto/sketsa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RFC (<em>Request for Change</em>); nomor register unik; bukti pemicu (foto cacat, laporan uji, atau notifikasi regulasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan aturan kelengkapan formulir: RFC tidak diberi status 'Dalam Evaluasi' sebelum minimal memuat nomor part/revisi yang benar, uraian perbedaan sebelum–sesudah, dan bukti pendukung pemicu. Gunakan penomoran urut seperti <code>RFC-YYYY-NNN</code> [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>RFC-2026-014</code> diajukan teknisi perakitan disertai foto goresan pada poros akibat celah alur sepi terlalu sempit, lengkap dengan nomor part <code>SHAFT-102 Rev B</code>. Latihan: Tulis isi 6 bidang wajib sebuah RFC untuk kasus getaran berlebih pada kipas pendingin motor.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas isi dan alur logika RFC, bukan tampilan antarmuka perangkat lunak tiket atau formulir digital PLM (milik Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input utama bagi tahap analisis dampak (5.B) dan hubungan dengan administrasi ECN pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajukan RFC dengan kalimat kabur seperti 'tolong perbaiki braket karena kurang pas' tanpa foto, ukuran, atau nomor gambar.</p>
  </details>
  <details>
  <summary><h3>B. Langkah Analisis Dampak Teknis, Biaya, dan Jadwal</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan metode terstruktur untuk mengevaluasi efek domino perubahan sebelum keputusan diketok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun lembar analisis dampak perubahan yang mencakup aspek teknis, manufaktur, stok, biaya, dan mutu.</p>
  <h4>Poin bahasan</h4>
  <p>Dampak FFF dan keselamatan; dampak antarmuka mekanik & komponen pasangan; kebutuhan uji ulang verifikasi/validasi; perubahan perkakas & waktu henti; dampak stok lama dan barang dalam perjalanan; biaya neto dan risiko jadwal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Impact Assessment Matrix</em>; biaya satu kali (<em>non-recurring cost</em>, NRE) vs biaya per unit (<em>recurring cost</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total dampak finansial tahun pertama: $\Delta C_{total} = NRE + (Q_{tahunan} \cdot \Delta c_{unit}) + C_{stok} + C_{uji}$. Evaluasi juga apakah perubahan memerlukan uji ulang parsial atau penuh sesuai matriks ketertelusuran [S2][S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah bahan dudukan dari baja las ke baja tekuk memerlukan biaya NRE Rp18.000.000 (jig baru), uji beban Rp4.000.000, tetapi menghemat biaya per unit Rp12.000 untuk volume 3.000 unit/tahun (penghematan kotor Rp36.000.000, sehingga selisih bersih tahun pertama positif Rp14.000.000 sebelum biaya stok). Latihan: Buat tabel analisis dampak 6 baris untuk penggantian baut biasa menjadi baut pengunci nilon.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi biaya dalam analisis dampak RFC bersifat evaluasi keputusan perubahan, bukan laporan akuntansi keuangan audit.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan Bab 12 (dampak antarmuka/BOM) dan Bab 17 (dampak stok komponen lama).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui perubahan karena harga bahan turun Rp2.000 per unit tanpa menghitung biaya cetakan baru dan uji ulang sebesar puluhan juta rupiah.</p>
  </details>
  <details>
  <summary><h3>C. Siklus Hidup Status dan SLA Pemrosesan RFC</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perpindahan status RFC agar setiap usulan terpantau posisinya dan tidak mengendap tanpa kepastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melacak waktu siklus RFC dari pengajuan hingga keputusan resmi dan mengidentifikasi titik kemacetan.</p>
  <h4>Poin bahasan</h4>
  <p>Enam status baku RFC: <em>Draft</em>, <em>Submitted</em>, <em>Screening</em>, <em>Impact Analysis</em>, <em>CCB Review</em>, dan <em>Decided</em> (<em>Approved/Rejected/Deferred</em>); pengukuran waktu tunggu per tahap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>RFC Cycle Time</em> ($T_{RFC} = \sum t_i$); <em>backlog</em> RFC; status <em>Deferred</em> (ditangguhkan terjadwal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat cap tanggal di setiap transisi status. Hitung $T_{RFC}$ secara berkala dan sorot tahap yang menyumbang porsi waktu terbesar (>40% dari total waktu tunggu) untuk perbaikan alur [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rincian waktu RFC sedang ialah pengajuan–skrining $2$ hari, analisis dampak $3$ hari, peninjauan CCB $5$ hari, persetujuan akhir $2$ hari, dan penerusan ke rilis $1$ hari, sehingga $T_{RFC} = 13$ hari kerja (terverifikasi Python). Tahap review CCB ($38{,}5\%$) menjadi kandidat percepatan utama. Latihan: Tentukan tiga tindakan untuk memangkas waktu tunggu tahap analisis dampak dari 6 hari menjadi 3 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi otomatisasi alur kerja di sistem ERP/PLM.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi matriks SLA pada Bab 4 dan menjadi data kinerja untuk audit berkala pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan RFC berstatus 'Ditinjau' selama berbulan-bulan tanpa batas waktu keputusan sehingga tim produksi membuat solusi darurat sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Keputusan CCB: Disetujui, Ditolak, atau Ditangguhkan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dokumentasi resmi setelah evaluasi RFC selesai, termasuk syarat pelaksanaan dan alasan penolakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun pernyataan keputusan RFC yang tegas, dapat ditindaklanjuti, dan dapat diaudit.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga opsi keputusan (<em>Approve</em>, <em>Reject</em>, <em>Defer</em>); penentuan tanggal berlaku (<em>effectivity</em>); instruksi disposisi stok; penerusan RFC disetujui menjadi perintah perubahan (ECN/ECO).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Disposition</em>; <em>effectivity</em> (berdasarkan nomor seri, lot, atau tanggal); <em>cut-in point</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap keputusan <em>Approved</em> wajib mencantumkan tiga butir operasional: (1) titik mulai berlaku (nomor seri/tanggal/lot); (2) disposisi stok lama (pakai habis, kerjakan ulang, atau buang); (3) daftar dokumen yang wajib direvisi sebelum tanggal berlaku [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>RFC-2026-014</code> disetujui dengan titik berlaku mulai lot produksi <code>LOT-2026-09</code>, stok lama 50 unit dikerjakan ulang dengan alat perbesar alur, dan gambar <code>SHAFT-102</code> wajib naik ke Rev C. Latihan: Tulis teks keputusan <em>Deferred</em> untuk usulan optimasi estetika pegangan yang akan dibuka kembali pada pembaruan generasi kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Format dan administrasi dokumen ECN final berada di ranah Buku 24 (Konstruksi dan Perancangan Mekanikal).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan RFC dengan Bab 10 (jembatan ke administrasi ECN) dan Bab 17 (rencana habiskan stok).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis keputusan 'Disetujui' saja tanpa menyatakan kapan berlaku dan apa nasib komponen versi lama di gudang.</p>
  </details>
  <details>
  <summary><h3>E. Penutupan RFC dan Umpan Balik Verifikasi Efektivitas</h3></summary>
  <p><strong>Catatan:</strong> Memastikan bahwa perubahan yang telah disetujui benar-benar diterapkan di lapangan dan memecahkan masalah awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang langkah verifikasi penutupan agar RFC tidak dianggap selesai sebelum bukti pelaksanaan masuk.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti implementasi (gambar baru rilis, uji lot pertama lulus, instruksi kerja terbarui); pemeriksaan efektivitas setelah periode produksi awal; pengarsipan penutupan RFC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Closed-loop change control</em>; <em>effectiveness check</em>; penutupan administratif versus penutupan teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan dua tahap: (1) penutupan implementasi saat dokumen rilis dan lot pertama sesuai revisi baru; (2) tinjauan efektivitas pada $30\text{–}90$ hari kemudian (apakah cacat awal turun sesuai target dan tidak muncul cacat baru?) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah revisi celah alur sepi poros diterapkan, tim memeriksa 20 unit lot pertama (nol goresan) dan mengevaluasi klaim garansi selama 60 hari sebelum menutup penuh efektivitas RFC. Latihan: Susun dua indikator efektivitas terukur untuk menutup RFC terkait kebocoran paking tutup katup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan investigasi akar masalah kegagalan lapangan penuh (CAPA) atau sistem keluhan pelanggan eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus pengendalian perubahan yang akan diperiksa kembali dalam Bab 14 (audit jejak keputusan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup RFC tepat di hari rapat persetujuan sebelum gambar baru sempat direvisi apalagi diuji pada produk nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ketertelusuran Kebutuhan, Desain, Verifikasi, dan Validasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan konsep dan praktik matriks ketertelusuran satu register yang menghubungkan kebutuhan pelanggan, spesifikasi desain, bukti verifikasi, dan validasi pengguna.</p>
  <details>
  <summary><h3>A. Arsitektur Register Ketertelusuran Dua Arah</h3></summary>
  <p><strong>Catatan:</strong> Membangun struktur rantai hubungan maju (kebutuhan ke uji) dan mundur (uji kembali ke kebutuhan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang struktur tabel ketertelusuran terpadu untuk proyek produk mekanikal.</p>
  <h4>Poin bahasan</h4>
  <p>Rantai tautan: ID Kebutuhan (REQ) $\rightarrow$ ID Desain/Komponen (DES) $\rightarrow$ ID Verifikasi (VER) $\rightarrow$ ID Validasi (VAL); arti penelusuran maju (<em>forward</em>) dan mundur (<em>backward</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RTM (<em>Requirement Traceability Matrix</em>); <em>orphan requirement</em> (kebutuhan tak bertaut); <em>gold plating</em> (fitur tanpa kebutuhan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pengenal stabil yang tidak berubah saat redaksi diperhalus (mis. <code>REQ-012</code>, <code>DES-044</code>, <code>VER-021</code>). Pastikan setiap kebutuhan memiliki minimal satu elemen desain dan satu bukti verifikasi, serta tidak ada elemen desain kritis yang tidak bertumpu pada kebutuhan sah [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>REQ-007</code> (tahan beban statis 150 kg dengan faktor keamanan $\ge 2$) ditautkan ke <code>DES-018</code> (profil rangka baja hollow $40\times40\times2\text{ mm}$), <code>VER-009</code> (uji beban 300 kg selama 10 menit), dan <code>VAL-003</code> (uji pakai beban penuh di ruang kerja). Latihan: Buat satu baris RTM lengkap untuk kebutuhan ketahanan korosi pegangan pintu luar ruang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan metode perumusan kebutuhan pelanggan (QFD) atau pelaksanaan teknis pengujian (milik Buku 67).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan gerbang desain (Bab 1–3) dengan dampak perubahan satu komponen pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun daftar kebutuhan di dokumen Word terpisah dan daftar uji di lembar kerja lain tanpa ID penghubung bersama.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Cakupan Ketertelusuran (Traceability Coverage)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kelengkapan rantai bukti secara kuantitatif sebelum produk masuk gerbang tinjauan kritis atau rilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung rasio cakupan ketertelusuran dan memprioritaskan celah yang belum tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Persentase kebutuhan yang tertaut ke desain, verifikasi, dan validasi; identifikasi kebutuhan yatim (<em>unverified</em>) dan fitur berlebih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$TC_d = \frac{N_d}{N_{req}}\times 100\%$, $TC_{ver} = \frac{N_{ver}}{N_{req}}\times 100\%$, $TC_{val} = \frac{N_{val}}{N_{req}}\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ketiga rasio sebelum setiap gerbang PDR/CDR/Rilis. Target praktis: di PDR $TC_d \ge 90\%$; di CDR $TC_d = 100\%$ dan rencana uji mencakup $TC_{ver} \ge 95\%$; di gerbang Rilis $TC_{ver} = 100\%$ untuk kebutuhan keselamatan dan fungsional utama [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari $N_{req} = 42$ kebutuhan mesin pengemas sederhana, 40 tertaut desain, 38 tertaut verifikasi, dan 36 tertaut validasi, sehingga $TC_d = 95.2\%$, $TC_{ver} = 90.5\%$, dan $TC_{val} = 85.7\%$ (terverifikasi Python). Empat kebutuhan belum memiliki bukti verifikasi dan harus ditutup sebelum rilis. Latihan: Tentukan prioritas penutupan bila 2 dari 4 kebutuhan tersebut berkaitan dengan pelindung panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Persentase cakupan tinggi tidak otomatis menjamin mutu uji verifikasinya bagus; kebenaran metode uji tetap merujuk Buku 67.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data wajib pada paket bukti CDR di Bab 3 dan latihan audit gerbang rilis di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kebutuhan yang baru direncanakan akan diuji di masa depan sudah termasuk kebutuhan yang terverifikasi.</p>
  </details>
  <details>
  <summary><h3>C. Memetakan Dampak Revisi ke Baris Register Ketertelusuran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memakai RTM saat terjadi RFC agar uji ulang tidak ada yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menelusuri kebutuhan dan uji mana saja yang terdampak ketika satu dimensi atau material berubah.</p>
  <h4>Poin bahasan</h4>
  <p>Penelusuran mundur dari ID komponen berubah ke ID kebutuhan terkait; penelusuran maju ke ID verifikasi/validasi yang harus ditandai 'Perlu Uji Ulang' (<em>Suspect Link</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Suspect link</em>; status bukti kedaluwarsa (<em>invalidated test</em>); matriks regresi uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali revisi memengaruhi komponen <code>DES-X</code>, beri bendera <em>Suspect</em> pada semua tautan <code>VER</code> dan <code>VAL</code> yang terhubung. Status tidak boleh kembali menjadi <em>Pass</em> sampai ada keputusan teknis tertulis bahwa perubahan tidak memengaruhi kriteria uji atau uji ulang selesai [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah ketebalan dinding rumah kipas dari 2,5 mm ke 2,0 mm menandai tautan uji getaran dan uji impak jatuh sebagai <em>Suspect</em>, meskipun uji arus motor tetap sah. Latihan: Daftarkan tiga uji yang berubah status menjadi <em>Suspect</em> ketika material poros engkol diubah dari baja karbon menengah ke besi cor nodular.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian regresi perangkat lunak tertanam (embedded firmware).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan analisis dampak RFC (Bab 5) dan Bab 12 (dampak perubahan pada uji yang sudah lulus).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah dimensi komponen setelah uji selesai namun tetap mencantumkan laporan uji versi lama sebagai bukti lulus di paket rilis.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Kesederhanaan Register pada Proyek Skala Kecil–Menengah</h3></summary>
  <p><strong>Catatan:</strong> Mencegah birokrasi berlebih dengan menentukan tingkat granularitas yang realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih tingkat rincian ID kebutuhan dan tautan yang sesuai kompleksitas produk.</p>
  <h4>Poin bahasan</h4>
  <p>Tingkat granularitas sistem vs komponen; kapan cukup satu lembar kerja terstruktur (spreadsheet) dan kapan perlu alat khusus; prinsip satu sumber kebenaran (<em>single source of truth</em>) (NASA SP-2016-6105 Rev 2 [S4]; ISO 10007:2017 [S2]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Granularity level</em>; <em>single source of truth</em> (SSOT); disiplin pembaruan pasca-gerbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan batasan praktis: untuk produk mekanikal tunggal (&lt;50 komponen kustom), batasi RTM pada 25–60 kebutuhan terukur agar mudah dirawat oleh 1–3 insinyur. Perbarui RTM tepat saat keputusan gerbang atau RFC disetujui, bukan menunggu akhir tahun [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Produk timbangan pegas dapur cukup memakai satu tabel Excel terkunci dengan 22 baris kebutuhan utama, bukan 200 baris mikro yang memetakan setiap sekrup standar. Latihan: Pangkas daftar 10 kebutuhan tumpang tindih menjadi 5 kebutuhan induk yang dapat diuji.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merekomendasikan atau membandingkan merek perangkat lunak manajemen kebutuhan komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung tata kelola dokumen manual/konsep yang dibahas kembali pada batas skala di Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat matriks terlalu rinci hingga tidak ada yang sanggup memperbaruinya begitu revisi pertama terjadi.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Tautan Semu dan Bukti Verifikasi Tidak Relevan</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kualitas isi di dalam register ketertelusuran agar tautan benar-benar membuktikan pemenuhan syarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendeteksi dan memperbaiki tautan semu pada register ketertelusuran.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan mencantumkan nama uji vs nilai batas lulus; pemetaan yang terlalu umum ('diuji semua di Uji A'); tautan ke laporan revisi komponen yang salah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Weak traceability link</em>; bukti kuantitatif terikat revisi (<em>revision-pinned evidence</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit cepat dengan tiga pertanyaan per baris: (1) apakah kriteria lulus terukur dengan angka dan satuan? (2) apakah nomor revisi objek uji cocok dengan revisi terbaru? (3) apakah hasil aktual tertulis, bukan hanya kata 'OK'? [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris RTM yang menulis '<code>REQ-04</code> tahan panas — <code>VER-02</code> uji oven (OK)' adalah tautan semu; perbaikan yang benar ialah '<code>REQ-04</code> tahan 80 °C tanpa deformasi &gt;0,5 mm — <code>VER-02</code> uji oven 80 °C selama 2 jam pada Rev B, deformasi aktual 0,18 mm (Lulus)'. Latihan: Perbaiki dua baris RTM yang terlalu kabur menjadi tautan yang dapat diaudit.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kualitas metadata ketertelusuran, bukan kalibrasi instrumen oven atau sensor.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan fondasi audit jejak keputusan pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kolom 'Bukti Uji' hanya berisi tanda centang tanpa nomor dokumen laporan ataupun nilai hasil pengukuran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Gambar Rilis dan Register Revisi Tingkat Konsep</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas disiplin pengendalian gambar rilis dan register revisi tingkat konsep sesuai praktik dasar ASME Y14.35-2019 dan ISO 10007:2017 tanpa masuk ke perangkat lunak PDM/PLM otomatis.</p>
  <details>
  <summary><h3>A. Skema Penomoran Revisi dan Status Siklus Hidup Gambar</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan penanda draf kerja dari penanda gambar produksi resmi agar tidak memicu salah baca di bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan skema penomoran revisi konsisten antara tahap konsep, prototipe, dan produksi resmi.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi huruf vs angka (mis. angka <code>0.1, 0.2</code> atau <code>P1, P2</code> untuk draf/prototipe, huruf <code>A, B, C</code> untuk rilis produksi sesuai praktik ASME Y14.35); penghindaran huruf ambigu (I, O, Q, S, X, Z).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pre-release revision</em>; <em>Production release revision</em>; karakter ambigu menurut ASME Y14.35 [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan tegas: draf kerja selalu memakai penanda sementara (mis. <code>Rev 0.1</code> + tanda air <em>PRELIMINARY</em>); rilis produksi pertama dimulai dari <code>Rev A</code> tanpa tanda air dan naik berurutan <code>B, C, D...</code> dengan melewati huruf terlarang (I, O, Q, S, X, Z) agar tidak keliru dengan angka 1, 0, atau 5 [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gambar pelat dudukan melewati <code>Rev 0.1</code> (konsep), <code>Rev 0.2</code> (setelah PDR), lalu saat rilis produksi pertama ditetapkan <code>Rev A</code>; revisi pertama akibat RFC menjadi <code>Rev B</code>. Latihan: Koreksi daftar urutan revisi berikut yang melanggar prinsip non-ambigu: <code>Rev 1, Rev A, Rev I, Rev O, Rev B</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan pedoman tingkat konsep; tata cara pencatatan kolom revisi CAD otomatis dan aturan PDM/PLM mengikuti Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan Bab 3 (kelulusan gerbang rilis) dan Bab 9 (mencegah gambar lama tertinggal di bengkel).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan penomoran tanggal tak baku seperti <code>FINAL_revisi_fix_banget.pdf</code> sehingga tidak jelas versi mana yang sah.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Blok Revisi pada Gambar Rilis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan elemen wajib pada tabel riwayat revisi agar pembaca gambar langsung memahami apa yang berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengisi blok riwayat revisi gambar dengan informasi ringkas, akurat, dan tertelusur ke RFC.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom standar blok revisi: Zona (lokasi perubahan di lembar), Kode Revisi, Deskripsi Singkat Perubahan (merujuk ID RFC/ECN), Tanggal, dan Paraf Penyetuju.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Revision history block</em>; <em>revision cloud/triangle</em> (penanda lokasi perubahan di area gambar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi deskripsi satu baris per perubahan dengan menyebutkan kata kerja, fitur, serta nilai lama $\rightarrow$ baru (mis. 'Ubah tebal pelat $3{,}0 \rightarrow 4{,}0\text{ mm}$ sesuai <code>RFC-2026-014</code>'). Tambahkan segitiga penanda revisi di dekat fitur yang berubah agar operator bengkel langsung melihat lokasi perubahan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di zona C4 lembar gambar <code>BRK-012 Rev B</code>, terdapat segitiga kecil bertuliskan <code>B</code> di samping dimensi lubang baut, dan blok revisi menulis: '<code>B | C4 | Diameter lubang 8.5→9.0 mm (RFC-2026-022) | 2026-12-10 | RH</code>'. Latihan: Susun satu baris blok revisi lengkap untuk perubahan jari-jari tekuk pelat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format administrasi formulir ECN terpisah yang dikelola di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data inti yang dirangkum ke dalam register revisi pada Subbab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'Revisi sesuai hasil rapat' pada blok revisi tanpa menyebut fitur mana yang berubah dan dokumen pemicunya.</p>
  </details>
  <details>
  <summary><h3>C. Struktur Register Revisi Induk (Master Revision Register)</h3></summary>
  <p><strong>Catatan:</strong> Membangun daftar induk tunggal yang menunjukkan versi terbaru yang sah dari seluruh gambar dan dokumen terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun dan memelihara register revisi induk tingkat konsep untuk satu produk.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom register induk: Nomor Dokumen/Part, Nama, Jenis (Gambar/BOM/Spec), Revisi Aktif, Tanggal Rilis, Dokumen Pemicu (RFC/ECN), dan Status (Aktif/Kedaluwarsa).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Master Document Register</em> (MDR); <em>current effective revision</em>; sinkronisasi daftar gambar dan BOM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan 'Satu Versi Aktif': setiap nomor part hanya boleh memiliki satu baris berstatus <em>Aktif</em> pada tanggal berjalan. Setiap pembaruan wajib memindahkan baris revisi lama ke tab/bagian arsip <em>Obsolete</em> agar indeks utama tetap bersih [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada register produk pompa, <code>IMP-004</code> hanya tampil sekali di daftar aktif sebagai <code>Rev C</code> (rilis 2026-11-18, pemicu <code>RFC-2026-019</code>), sedangkan <code>Rev A</code> dan <code>Rev B</code> berada di riwayat arsip. Latihan: Perbaiki contoh register yang menampilkan dua baris <code>Aktif</code> untuk nomor part yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk pengelolaan daftar induk tingkat konsep dan tim kecil–menengah sebelum adopsi sistem PDM/PLM otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan Bab 9 (penarikan gambar lama) dan Bab 14 (audit jejak keputusan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap folder bersama dengan banyak sub-folder 'Lama', 'Baru', dan 'Backup' sudah berfungsi sebagai register revisi.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol Paket Rilis (Release Package) sebagai Satu Kesatuan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep pembekuan sekumpulan dokumen terkait (gambar, BOM, instruksi rakit) dalam satu indeks rilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun indeks paket rilis terpadu sehingga manufaktur tidak menerima kombinasi versi yang saling bertentangan.</p>
  <h4>Poin bahasan</h4>
  <p>Isi paket rilis (indeks revisi, gambar rakitan, gambar detail, BOM, spesifikasi material/uji, instruksi kerja); prinsip rilis terkoordinasi (<em>coordinated release</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Release baseline</em> (<em>Product Baseline</em> ISO 10007); nomor versi paket (mis. <code>REL-1.2</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar pengantar rilis (<em>release cover sheet</em>) yang mendaftar seluruh nomor dokumen dan revisi aktif pada saat peluncuran paket. Jika satu dokumen di dalam paket berubah dan memengaruhi dokumen lain, naikkan nomor versi paket rilis [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paket <code>REL-1.1</code> untuk gearbox kecil memaketkan gambar rakitan <code>GBX-000 Rev B</code>, rumah <code>HSG-001 Rev B</code>, tutup <code>COV-002 Rev A</code>, dan <code>BOM-GBX Rev B</code>. Latihan: Sebutkan dua risiko perakitan bila bengkel menerima gambar <code>HSG-001 Rev B</code> tetapi masih memakai <code>BOM-GBX Rev A</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas otomatisasi pengemasan berkas CAD dan aturan hak akses repositori digital (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam latihan penilaian paket rilis kotak roda gigi di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Merilis satu per satu gambar yang berubah melalui email terpisah tanpa memperbarui daftar indeks paket rilis.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Distribusi Terkendali dan Tanda Air Status</h3></summary>
  <p><strong>Catatan:</strong> Memastikan bahwa salinan cetak maupun digital yang dibaca oleh bengkel dan pemasok selalu menunjukkan status keabsahannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan aturan pelabelan salinan terkendali dan salinan referensi untuk mencegah salah produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pembedaan <em>Controlled Copy</em> (salinan produksi resmi yang ditarik saat revisi) dan <em>Uncontrolled Copy</em> (salinan informasi/referensi); penggunaan stempel/tanda air status.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Controlled Distribution List</em>; tanda air (<em>PRELIMINARY</em>, <em>RELEASED</em>, <em>OBSOLETE</em>, <em>REFERENCE ONLY</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat penerima setiap salinan fisik/digital terkendali dalam daftar distribusi sederhana (nama area/pemasok, nomor part, revisi yang dikirim, tanggal kirim). Ketika revisi baru rilis, kirim paket baru sekaligus konfirmasi penarikan atau penghancuran salinan lama pada setiap penerima di daftar [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Daftar distribusi mencatat tiga lokasi penerima gambar <code>BRK-012 Rev A</code> (Meja Las, Inspeksi Akhir, dan Pemasok Potong Laser). Saat <code>Rev B</code> terbit, ketiga penerima harus mengirim konfirmasi terima dan penarikan <code>Rev A</code>. Latihan: Tentukan tanda air yang tepat untuk gambar yang dikirim ke klien hanya sebagai gambaran awal penawaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip distribusi dokumen; bukan pengamanan hak cipta digital (DRM) atau enkripsi jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi studi kesalahan Bab 9 tentang gambar lama yang masih dipakai di bengkel.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak dan memfotokopi gambar produksi secara bebas lalu menempelkannya di dinding bengkel tanpa daftar distribusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Notulen Tinjauan Desain dan Daftar Tindakan Terkendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tata cara penulisan notulen tinjauan desain yang dapat diaudit serta pengelolaan daftar tindakan (action items) dengan pemilik tunggal dan tenggat tegas.</p>
  <details>
  <summary><h3>A. Format Notulen Tinjauan Desain yang Berbasis Bukti</h3></summary>
  <p><strong>Catatan:</strong> Membedakan notulen tinjauan desain rekayasa dari catatan rapat umum yang hanya berisi ringkasan obrolan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun notulen tinjauan desain ringkas yang merekam fakta, risiko, keputusan, dan syarat keluar.</p>
  <h4>Poin bahasan</h4>
  <p>Tujuh blok notulen baku: identitas rapat & gerbang, daftar hadir & peran, versi dokumen yang ditinjau, ringkasan temuan, keputusan gerbang, daftar tindakan, dan tanda tangan pengesahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design Review Minutes</em>; <em>revision-stamped record</em>; keterlacakan peserta ke peran teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib cantumkan tanggal, nama proyek, jenis gerbang, dan nomor revisi tepat setiap gambar/BOM yang dibahas di atas meja. Notulen harus diedarkan untuk konfirmasi fakta dalam $1\text{–}2$ hari kerja setelah rapat selesai [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Notulen CDR memuat baris 'Objek tinjauan: Paket <code>PMP-100 Rev 0.3</code>; Putusan: <em>Conditional Go</em>; 2 temuan mayor, 4 minor'. Latihan: Audit satu catatan rapat singkat dan lengkapi tiga informasi identitas wajib yang sering terlupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format notulen rapat pemegang saham atau korespondensi hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti audit utama pada ISO 9001:2015 klausa 8.3.4 (Bab 1) dan penelusuran riwayat pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis notulen seperti 'tim sepakat desain sudah bagus dan bisa lanjut' tanpa mencantumkan revisi dokumen maupun daftar peserta.</p>
  </details>
  <details>
  <summary><h3>B. Menulis Daftar Tindakan (Action Items) yang Terukur</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan tindakan kabur yang mustahil diverifikasi saat rapat tindak lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merumuskan setiap temuan tinjauan menjadi tindakan spesifik dengan pemilik tunggal dan kriteria penutupan.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip satu pemilik tunggal (bukan nama tim/departemen); kata kerja hasil kerja yang dapat diverifikasi; tingkat keparahan (kritis/mayor/minor); tenggat kalender pasti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Single-point accountability</em>; kriteria penutupan (<em>closure criteria</em>); status tindakan (<em>Open</em>, <em>Pending Verification</em>, <em>Closed</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus kalimat tindakan: <code>[Pemilik tunggal] + [kata kerja hasil] + [objek spesifik] + [bukti penutupan] + [tanggal pasti]</code>. Hindari tenggat relatif seperti 'secepatnya' atau 'minggu depan' [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tindakan yang lemah ialah 'Tim desain cek ulang baut'; versi benar ialah 'Rini (R&D) menghitung ulang faktor keamanan baut flensa M8 terhadap beban kejut 1,5 kN dan melampirkan lembar kalkulasi ke folder CDR paling lambat 2026-12-29'. Latihan: Ubah dua tindakan kabur tentang kebocoran paking dan label keselamatan menjadi format terukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi papan tugas perangkat lunak manajemen proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan rasio penutupan tindakan pada Subbab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi kolom penanggung jawab dengan nama 'Departemen Produksi' sehingga tidak ada satu individu pun yang merasa bertanggung jawab.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Verifikasi Penutupan Tindakan (Bukan Sekadar 'Selesai')</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa tindakan perbaikan benar-benar menyelesaikan risiko teknis sebelum status ditutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan klaim selesai dari pemilik tugas dengan penutupan terverifikasi oleh peninjau independen.</p>
  <h4>Poin bahasan</h4>
  <p>Transisi status <em>Open</em> $\rightarrow$ <em>Pending Verification</em> $\rightarrow$ <em>Closed</em>; siapa yang berhak menutup tindakan kritis vs minor; pencatatan bukti penutupan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Verification owner</em>; bukti objektif (tautan revisi gambar, foto uji, atau hasil hitung ulang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tegas: pemilik tindakan hanya boleh mengubah status menjadi <em>Pending Verification</em> sambil melampirkan bukti; peninjau independen (atau Ketua Gerbang) yang berhak mengubah status menjadi <em>Closed</em> setelah memeriksa bukti [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Budi memperbarui radius fillet sudut poros dari R0,5 ke R1,5 dan mengunggah <code>SHAFT-102 Rev 0.4</code>, lalu mengubah status ke <em>Pending Verification</em>; Sinta (Analis Tegangan) memverifikasi penurunan konsentrasi tegangan lalu menutup tindakan tersebut. Latihan: Tentukan bukti penutupan minimum untuk tindakan 'memastikan jarak aman kabel dari permukaan panas motor'.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada disiplin penutupan tindakan tinjauan desain, bukan audit kepatuhan pabrik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang keputusan akhir pelepasan syarat <em>Conditional Go</em> pada Bab 1 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan pemilik tugas langsung menandai tindakannya sendiri sebagai 'Closed' tanpa pemeriksaan ulang bukti.</p>
  </details>
  <details>
  <summary><h3>D. Indikator Kesehatan Tindakan: AICR dan Pelacakan Tenggat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan angka sederhana untuk memantau disiplin tindak lanjut tim antar-gerbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung rasio penutupan tindakan dan mengidentifikasi hambatan sebelum gerbang berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio penutupan tindakan (<em>Action Item Closure Rate</em>, AICR); jumlah tindakan kritis terbuka; usia keterlambatan tindakan mayor (<em>aging</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$AICR = \frac{N_{closed}}{N_{total}} \times 100\%$; $A_{k,open}$ = jumlah tindakan kritis yang belum tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau dua angka bersamaan setiap minggu: $AICR$ dan $A_{k,open}$. Syarat sehat menuju gerbang berikutnya: $A_{k,open} = 0$ dan $AICR \ge 85\%$ dengan seluruh sisa tindakan berupa minor terjadwal [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 18 tindakan hasil PDR, 15 sudah tertutup terverifikasi sehingga $AICR = 83.3\%$ (terverifikasi Python). Namun karena masih terdapat $A_{k,open} = 1$ tindakan kritis terbuka (interferensi engsel), gerbang CDR tetap belum boleh disetujui penuh. Latihan: Susun rencana eskalasi untuk tiga tindakan mayor yang sudah melewati tenggat lebih dari 7 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka $AICR$ tidak mengukur mutu penyelesaian teknis; tetap wajib disertai verifikasi bukti pada Subbab 8.C.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi skor $GRI$ (Bab 3) dalam menilai kesiapan gerbang rilis pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Merayakan persentase penutupan 90% sambil mengabaikan 10% sisanya padahal justru berisi cacat keselamatan kritis.</p>
  </details>
  <details>
  <summary><h3>E. Pengarsipan Notulen dan Integrasi ke Riwayat Produk</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keteraturan penyimpanan notulen agar mudah ditemukan saat audit atau saat produk mengalami masalah lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang struktur penamaan dan penyimpanan notulen tinjauan desain yang tahan terhadap pergantian personel.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi nama berkas baku; lokasi penyimpanan terpusat tunggal; kebijakan retensi dokumen selama masa produksi dan dukungan purnajual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Retention period</em>; indeks notulen gerbang; keterkaitan ke nomor rilis produk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pola nama berkas: <code>[KodeProduk]_[Gerbang]_[YYYY-MM-DD]_[Rev].pdf</code> (format baca-saja setelah disahkan). Simpan di satu folder induk arsip proyek yang ditautkan dari register revisi utama [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>PMP100_CDR_2026-12-18_RevA.pdf</code> dapat langsung dikenali jenis gerbang, tanggal, dan revisinya tanpa membuka isi berkas. Latihan: Rapikan tiga nama berkas acak menjadi format arsip standar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pencadangan server TI (backup cloud) atau keamanan siber dokumen.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data riwayat yang akan diuji pada Bab 14 (audit jejak keputusan tiga tahun lalu).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan notulen yang sudah ditandatangani hanya di komputer pribadi satu insinyur sehingga hilang saat ia pindah kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perubahan Darurat Lapangan dan Jalur Persetujuan Pendek</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan prosedur pengecualian yang terkendali ketika muncul masalah keselamatan mendesak atau penghentian lini produksi yang tidak dapat menunggu siklus CCB mingguan.</p>
  <details>
  <summary><h3>A. Kriteria Sah untuk Membuka Jalur Perubahan Darurat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar jalur darurat hanya digunakan untuk situasi nyata yang mendesak, bukan kebiasaan memintas prosedur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan kondisi darurat sah dari sekadar keterlambatan perencanaan tim.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pemicu darurat sah: risiko cedera/bahaya keselamatan segera, penghentian total lini produksi dengan kerugian besar harian, dan kegagalan massal di lapangan yang membutuhkan isolasi cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Emergency Engineering Change</em> (EEC); <em>deviation/waiver</em> sementara; kondisi <em>line-down</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan darurat dengan pertanyaan ganda: (1) apakah menunggu rapat CCB berikutnya (maksimal 5 hari kerja) menimbulkan risiko cedera, pelanggaran hukum, atau berhentinya pengiriman kritis? (2) apakah tindakan ini hanya berlaku sementara atau permanen? Jika jawabannya tidak pada butir (1), kembalikan ke jalur RFC normal [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keretakan las pada rangka pengangkat yang mengancam keselamatan operator lapangan memicu jalur darurat; permintaan mengganti pemasok baut karena staf lupa memesan lebih awal bukan alasan darurat keselamatan dan diproses sebagai deviasi terbatas dengan persetujuan khusus. Latihan: Nilai empat skenario gangguan pabrik dan tentukan mana yang sah masuk jalur EEC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tanggap darurat medis atau prosedur pemadaman kebakaran gedung pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Berperan sebagai pengecualian terukur bagi matriks kewenangan normal di Bab 4 dan pembekuan desain di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melabeli hampir setiap keterlambatan jadwal sebagai 'DARURAT' sehingga jalur CCB normal kehilangan fungsi penyaringannya.</p>
  </details>
  <details>
  <summary><h3>B. Jalur Persetujuan Pendek (Fast-Track) dan Batas Otoritas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan siapa yang boleh menyetujui tindakan pengamanan cepat dalam hitungan jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang mekanisme persetujuan cepat yang tetap mempertahankan kendali teknis keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Komposisi minimal persetujuan darurat (Ketua Rekayasa + Mutu/Keselamatan); komunikasi ringkas tertulis (bukan lisan semata); pembatasan volume atau durasi keberlakuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Interim approval</em>; batas jumlah unit (<em>lot cap</em>); masa berlaku sementara (<em>sunset clause</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pembatasan risiko: persetujuan jalur pendek wajib mencantumkan batas kuantitatif yang jelas (mis. maksimal berlaku untuk 1 batch sebanyak 50 unit atau paling lama 14 hari kalender) sampai CCB penuh bersidang [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mengatasi penghentian perakitan akibat pasokan selubung karet habis, Kepala Rekayasa dan Mutu menyetujui penggunaan karet setara bersertifikat dengan batas maksimal 100 unit pertama dan inspeksi kebocoran 100% selama masa sementara. Latihan: Tetapkan pejabat penyetuju minimum dan batas waktu untuk perbaikan darurat pelindung panas mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Persetujuan darurat tidak pernah mengizinkan pelepasan produk yang melanggar standar keselamatan hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip pemisahan wewenang (Bab 4) dengan kewajiban formalisasi susulan (Subbab 9.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan operator mengubah ukuran komponen di mesin CNC atas instruksi telepon singkat tanpa batas unit dan tanpa catatan tertulis.</p>
  </details>
  <details>
  <summary><h3>C. Kewajiban Formalisasi Retroaktif RFC/ECN Setelah Krisis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perubahan darurat tidak menjadi 'perubahan siluman' yang tak tercatat di gambar induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjalankan penutupan administratif dan teknis pasca-perubahan darurat secara disiplin.</p>
  <h4>Poin bahasan</h4>
  <p>Batas waktu pengajuan RFC formal susulan; pembaruan gambar dan BOM induk; uji konfirmasi penuh; tinjauan pasca-insiden (<em>lessons learned</em>) pada rapat CCB berikutnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Retroactive formalization</em>; <em>temporary deviation expiration</em>; status 'Open Emergency Debt'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan SLA wajib: dokumen RFC formal dan usulan pembaruan gambar harus masuk antrean CCB paling lambat $T+3$ hari kerja setelah persetujuan darurat diberikan, dan penyelesaian permanen (permanenkan revisi atau kembalikan ke desain awal) tuntas dalam $T+14$ hari kerja [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah penahan getaran karet sementara dipasang untuk menyelamatkan pengiriman, tim menyerahkan RFC formal pada hari ke-2, menguji ketahanan panas 7 hari, dan merilis gambar revisi resmi pada hari ke-12. Latihan: Susun daftar periksa 4 langkah untuk menutup satu kasus perubahan darurat yang terlanjur berjalan di lantai produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tuntutan klaim asuransi atau investigasi hukum akibat kecelakaan kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari cacat jejak keputusan pada audit tiga tahun kemudian (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Begitu lini produksi kembali berjalan normal, semua pihak lupa memperbarui gambar sehingga batch bulan berikutnya kembali dibuat dengan cacat lama.</p>
  </details>
  <details>
  <summary><h3>D. Isolasi Produk dan Penelusuran Nomor Seri pada Masa Transisi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah tercampurnya unit dengan perbaikan darurat dan unit lama di gudang atau di tangan pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan aturan penandaan lot atau nomor seri selama perubahan darurat berlangsung.</p>
  <h4>Poin bahasan</h4>
  <p>Pencatatan rentang nomor seri/lot terdampak; penandaan fisik (label warna/karantina) di area perakitan; pemisahan catatan inspeksi untuk unit jalur darurat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Lot traceability</em>; <em>containment</em>; karantina komponen (<em>MRB hold</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat log transisi darurat sederhana dengan 4 kolom wajib: Nomor Lot/Seri, Status (Lama / Sementara / Revisi Permanen), Hasil Uji Ekstra, dan Lokasi Terkini. Pastikan selisih jumlah fisik cocok dengan catatan produksi sebelum pengiriman [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 40 unit bor tangan yang telah memakai pengunci kabel darurat diberi stiker titik hijau di kotak unit dan dicatat rentang serinya <code>DR-2026-0410</code> s.d. <code>0449</code> untuk memudahkan pemantauan garansi. Latihan: Rancang langkah isolasi cepat jika ditemukan 15 dari 80 unit dalam gudang ternyata memakai komponen versi lama yang rapuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem barcode/RFID tingkat gudang otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perencanaan disposisi stok komponen lama pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan unit lama dan unit hasil perbaikan darurat dalam satu palet tanpa penandaan pembeda.</p>
  </details>
  <details>
  <summary><h3>E. Memantau Frekuensi Jalur Darurat sebagai Indikator Mutu Sistem</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jumlah perubahan darurat sebagai cermin kesehatan proses tinjauan desain awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengevaluasi tren pemakaian jalur darurat untuk memperbaiki kualitas gerbang PDR/CDR.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio perubahan darurat terhadap total RFC; analisis akar penyebab berulang; ambang peringatan untuk perbaikan proses tinjauan awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Emergency Change Ratio</em> ($ECR = \frac{N_{EEC}}{N_{total}} \times 100\%$); tren triwulanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $ECR$ tiap triwulan. Bila $ECR > 15\%$ dari total RFC pada produk yang sudah stabil, lakukan tinjauan proses untuk mencari apakah kriteria keluar CDR atau uji verifikasi awal terlalu longgar [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam satu triwulan tercatat 20 RFC dan 5 di antaranya melalui jalur darurat ($ECR = 25\%$), dengan 4 kasus berasal dari kegagalan pengunci baut; tim memperketat daftar periksa torsi dan penguncian ulir pada gerbang CDR proyek berikutnya. Latihan: Kategorikan akar masalah dari 3 kejadian darurat di lingkungan bengkel/laboratorium.</p>
  <h4>Batas Cakupan</h4>
  <p>Ambang $15\%$ adalah panduan diagnostik internal, bukan baku mutu eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus evaluasi perbaikan tata kelola bersama indikator $T_{RFC}$ pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memuji kecepatan tim menyelesaikan banyak perubahan darurat setiap minggu tanpa pernah mencari tahu mengapa krisis itu terus berulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kesalahan Merilis Gambar Baru tanpa Menarik Gambar Lama dari Bengkel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara khusus kegagalan klasik dalam pengendalian dokumen—gambar revisi baru sudah terbit, namun salinan lama masih beredar di meja kerja sehingga memicu produksi salah spesifikasi.</p>
  <details>
  <summary><h3>A. Anatomi Kecelakaan Produksi Akibat Dua Versi Gambar Beredar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan rantai penyebab sederhana bagaimana satu lembar cetak lama dapat merusak seluruh batch produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan titik-titik rawan tertinggalnya gambar lama di sepanjang alur dari rekayasa ke lantai produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Lima lokasi persembunyian gambar lama: meja operator, binder panduan inspeksi, folder komputer lokal bengkel, email lama pemasok, dan arsip mesin CNC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Dual-revision hazard</em>; <em>stale drawing</em>; titik konsumsi gambar (<em>point of use</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan penelusuran titik konsumsi (<em>walk-the-floor</em>) dari server rekayasa sampai mesin akhir: setiap lokasi yang memakai ukuran, toleransi, atau daftar bahan wajib tercatat dalam daftar lokasi verifikasi penarikan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator bubut mengandalkan fotokopi <code>SHAFT-102 Rev A</code> yang ia simpan di laci pribadi untuk mempermudah kerja, sementara departemen teknik sudah merilis <code>Rev B</code> ke rak utama. Hasilnya 60 poros terbuang karena diameter bahu berbeda 1,2 mm. Latihan: Identifikasi empat lokasi penyimpanan tidak resmi yang paling sering menyimpan salinan gambar lama di bengkel Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan kesalahan penggunaan versi gambar, bukan pelatihan keselamatan pengoperasian mesin bubut.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti aturan distribusi terkendali dari Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mengunggah file baru ke folder bersama sudah otomatis menghapus seluruh salinan cetak dan unduhan lokal.</p>
  </details>
  <details>
  <summary><h3>B. Protokol Tarik dan Musnahkan (Retrieve-and-Destroy) Saat Rilis</h3></summary>
  <p><strong>Catatan:</strong> Membangun urutan serah terima fisik dan digital yang memastikan versi lama benar-benar keluar dari peredaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjalankan protokol penarikan gambar lama yang terukur dan dapat diverifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan kerja: (1) identifikasi semua pemegang salinan dari daftar distribusi; (2) serahkan revisi baru bersamaan penarikan fisik revisi lama; (3) musnahkan/stempel <em>OBSOLETE</em>; (4) catat tanda terima konfirmasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Supersede notice</em>; stempel/tanda air <em>OBSOLETE</em>; konfirmasi penarikan (<em>acknowledgment receipt</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan 'Tukar Fisik 1-ke-1': salinan terkendali baru tidak cukup sekadar dikirim lewat pesan—petugas distribusi atau koordinator pemasok wajib mengonfirmasi bahwa jumlah salinan lama yang ditarik/dihancurkan sama dengan jumlah yang tercatat saat rilis sebelumnya [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat <code>BRK-012 Rev B</code> terbit, staf pengendali dokumen mendatangi pos potong, pos las, dan meja inspeksi untuk menukar langsung 3 lembar cetak <code>Rev A</code> yang langsung distempel merah <em>OBSOLETE</em> dan disimpan satu di arsip induk. Latihan: Tulis teks pemberitahuan email 5 baris kepada pemasok eksternal yang meminta konfirmasi penghapusan gambar <code>Rev A</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemusnahan limbah kertas rahasia industri besar.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan verifikasi status rilis di Bab 7 dan audit paket rilis di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan gambar revisi baru tanpa menyebutkan secara eksplisit revisi mana yang kini dinyatakan tidak berlaku.</p>
  </details>
  <details>
  <summary><h3>C. Mengendalikan Program CNC, Jig, dan Cetakan yang Mengacu Revisi Lama</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa gambar kertas bukan satu-satunya artefak yang menyimpan informasi geometri lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi dan memperbarui artefak produksi pendamping yang harus sinkron dengan gambar revisi baru.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar artefak turunan: program G-code CNC, file DXF potong laser, jig/fixture penanda lubang, cetakan/die, alat ukur Go/No-Go, dan instruksi kerja bergambar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Derived manufacturing artifact</em>; sinkronisasi revisi gambar ke mesin (<em>drawing-to-tooling sync</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali revisi gambar memengaruhi geometri atau toleransi, perbarui daftar periksa sinkronisasi 5 artefak turunan: (1) file CAM/DXF, (2) jig/fixture, (3) cetakan, (4) gauge inspeksi, dan (5) lembar instruksi kerja. Tidak satu pun boleh tetap merujuk revisi lama tanpa peninjauan tertulis [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gambar rumah aluminium telah naik ke <code>Rev C</code> dengan perpindahan lubang baut 2 mm, namun mesin potong laser masih mengeksekusi berkas lama <code>housing_v1.dxf</code> di komputer operator. Latihan: Sebutkan tiga artefak turunan yang wajib dicek ulang saat jari-jari tekuk pelat berubah dari R2 ke R4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan pemrograman CAM/G-code atau perancangan jig dari dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat analisis dampak perubahan komponen pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik gambar kertas lama dari bengkel tetapi lupa menonaktifkan berkas DXF lama di komputer mesin potong.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Arsip Historis Tanpa Mengacaukan Area Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan di mana salinan lama seharusnya disimpan agar tetap bisa diaudit tetapi mustahil terambil oleh operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memisahkan secara tegas antara repositori kerja aktif dan arsip historis.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan fisik/digital direktori <code>ACTIVE</code> dan <code>OBSOLETE_ARCHIVE</code>; penamaan eksplisit dengan akhiran <code>_OBSOLETE</code>; pembatasan hak akses baca untuk arsip lama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Active baseline area</em>; <em>read-only historical archive</em>; prinsip tidak menghapus jejak sejarah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menghapus permanen file revisi lama yang sudah pernah diproduksi (diperlukan untuk dukungan suku cadang dan audit); pindahkan ke direktori arsip khusus dengan tanda air <em>OBSOLETE — HISTORICAL ONLY</em> pada setiap lembarnya [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bengkel hanya memiliki satu binder merah untuk gambar aktif di meja kerja, sementara semua salinan lama disimpan di lemari arsip terkunci ruang rekayasa untuk referensi klaim garansi. Latihan: Rancang struktur folder sederhana 3 tingkat yang memisahkan draf, rilis aktif, dan arsip kedaluwarsa.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada logika pemisahan folder/binder; fitur kontrol hak akses otomatis per pengguna dibahas dalam konteks PDM/PLM di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani kebutuhan pemisahan versi aktif dengan audit jejak keputusan pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus permanen berkas gambar <code>Rev A</code> sehingga perusahaan kehilangan bukti ukuran saat pelanggan lama memesan suku cadang.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Acak (Spot Check) Lantai Produksi untuk Kepatuhan Revisi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan inspeksi ringan berkala agar disiplin penggunaan revisi terbaru tetap terjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang audit singkat 15 menit untuk memverifikasi kesesuaian revisi gambar di area kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Sampel 5 stasiun kerja atau dokumen; pencocokan nomor revisi di lantai produksi vs register induk; tindak lanjut segera saat ditemukan ketidaksesuaian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Floor revision audit</em>; tingkat kepatuhan revisi titik guna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan acak sebulan sekali (atau saat peluncuran produk baru): pilih 5 gambar secara acak dari meja operator/inspeksi, lalu cocokkan nomor revisinya dengan Register Revisi Induk. Target wajib adalah 100% cocok (5/5); satu temuan gambar kedaluwarsa memicu penelusuran penuh paket produk tersebut [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada audit acak 15 menit, 4 dari 5 gambar di pos perakitan sesuai register induk, namun 1 instruksi torsi baut masih merujuk revisi lama; lembar langsung ditarik dan seluruh unit pada shift berjalan diperiksa ulang torsinya. Latihan: Susun kartu periksa 4 baris untuk audit acak revisi di bengkel fabrikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit acak ini melengkapi, bukan menggantikan, audit sistem mutu internal ISO 9001 tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan disiplin penarikan gambar dengan audit kesiapan paket rilis di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa daftar dokumen di komputer kantor tanpa pernah turun melihat kertas apa yang sebenarnya dipakai operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Studi Terpadu: Membekukan Desain dan Menangani Perubahan Ketebalan Pelat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan dua topik kunci: kebijakan pembekuan desain (design freeze) dengan pengecualian keselamatan, serta studi kasus menyeluruh perubahan ketebalan pelat dari RFC hingga gambar rilis ulang.</p>
  <details>
  <summary><h3>A. Konsep Design Freeze dan Tingkat Kekakuan Pembekuan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan desain dianggap beku dan bagaimana tingkat ketatnya meningkat dari tahap konsep hingga rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan aturan pembekuan desain bertahap yang realistis untuk proyek pengembangan produk.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga lapis pembekuan: <em>Soft Freeze</em> (arsitektur konsep pasca-PDR), <em>Hard Freeze</em> (geometri detail & antarmuka pasca-CDR), dan <em>Production Freeze</em> (seluruh dokumen & perkakas siap rilis).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design Freeze</em>; <em>change gate barrier</em>; pengecualian darurat keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan secara tertulis di rencana gerbang apa yang masih bebas dioptimalkan dan apa yang terkunci pada tiap lapis. Setelah <em>Hard Freeze</em>, setiap perubahan geometri wajib melalui jalur RFC/CCB dan tidak boleh diubah sepihak di file CAD [S2][S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah <em>Hard Freeze</em> casing bor listrik, warna stiker merek masih boleh disesuaikan hingga rilis kemasan, tetapi posisi bos sekrup dan tebal dinding sudah dikunci untuk persiapan cetakan. Latihan: Kelompokkan enam elemen desain kipas angin meja ke dalam tiga lapis pembekuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembekuan desain bukan berarti menolak perbaikan keselamatan seumur hidup; pengecualian selalu terbuka untuk cacat keamanan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan kriteria keluar gerbang pada Bab 2–3 ke praktik pengelolaan perubahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumumkan 'desain sudah beku' namun tetap membiarkan perubahan ukuran kecil terjadi diam-diam setiap hari.</p>
  </details>
  <details>
  <summary><h3>B. Pengecualian Pembekuan untuk Cacat Keamanan dan Regulasi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa pertimbangan jadwal atau biaya perkakas tidak boleh mengalahkan keselamatan pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjalankan prosedur pencabutan pembekuan sementara (<em>freeze override</em>) untuk risiko keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria pemicu pembukaan beku (bahaya sengatan, jepit, patah struktural, panas berlebih, non-kepatuhan regulasi wajib); evaluasi risiko cepat; dokumentasi persetujuan manajemen puncak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Safety override</em>; <em>stop-ship</em> sementara; penilaian risiko sisa (<em>residual risk</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila cacat keamanan terkonfirmasi pasca-pembekuan: (1) terbitkan instruksi tahan pengiriman/rilis (<em>stop-release</em>); (2) buka <em>freeze override</em> khusus untuk area cacat tersebut saja; (3) verifikasi bahwa perbaikan tidak memicu bahaya baru; (4) bekukan ulang setelah lolos uji keselamatan [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua minggu setelah <em>Production Freeze</em> pemanggang roti, uji ketahanan menunjukkan gagang bisa melonggar saat panas dan berisiko luka bakar. Manajemen membuka <em>freeze override</em> terbatas hanya pada mekanisme pengunci gagang tanpa merombak bagian pemanas. Latihan: Susun kriteria 3 poin yang membedakan perbaikan kosmetik dari alasan sah membuka pembekuan desain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kewajiban pelaporan hukum penarikan produk ke otoritas pemerintah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi jalur persetujuan darurat lapangan yang dijelaskan di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda perbaikan cacat keselamatan hingga 'model generasi tahun depan' hanya demi menghindari penundaan rilis 2 minggu.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus (Bagian 1): Pengajuan RFC dan Analisis Dampak Pelat</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri langkah nyata pengusulan perubahan ketebalan pelat dudukan motor dari 3,0 mm menjadi 4,0 mm akibat lendutan saat uji beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun paket RFC lengkap dan analisis dampak multi-aspek untuk perubahan dimensi pelat.</p>
  <h4>Poin bahasan</h4>
  <p>Data awal komponen <code>PLT-204 Rev A</code> (baja SPCC 3,0 mm); bukti pemicu (lendutan aktual 2,4 mm vs batas 1,5 mm); evaluasi kekakuan lentur ($I \propto t^3$); cek antarmuka panjang ulir baut dan massa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen inersia penampang pelat persegi panjang $I = \frac{b t^3}{12}$; rasio kekakuan $\frac{I_2}{I_1} = \left(\frac{t_2}{t_1}\right)^3$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung peningkatan kekakuan lentur teoretis akibat kenaikan tebal dari $t_1 = 3{,}0\text{ mm}$ ke $t_2 = 4{,}0\text{ mm}$: $\frac{I_2}{I_1} = (4/3)^3 = 2{,}37\times$, sehingga lendutan elastis turun ke kisaran $2{,}4/2{,}37 \approx 1{,}01\text{ mm}$ (di bawah batas $1{,}5\text{ mm}$). Periksa juga panjang baut yang berkurang 1 mm efektif penguliran dan kenaikan massa sebesar $+33{,}3\%$ [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari skor dampak $[x_s,x_a,x_p,x_r,x_k] = [2,3,2,1,3]$, diperoleh $CIS = 2{,}15$ (Kelas II/Sedang), sehingga harus melalui rapat CCB minggu berjalan dengan analisis biaya material dan pengecekan stok 120 pelat 3,0 mm di gudang. Latihan: Periksa apakah baut M8×20 masih memiliki panjang ulir pengikatan aman jika pelat menebal 1 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus rasio kekakuan $t^3$ mengasumsikan pelat tipis elastis linier homogen dengan kondisi tumpuan tetap sama; validasi akhir tetap memerlukan uji beban fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan rumus $CIS$ (Bab 4), formulir RFC (Bab 5), dan pelacakan RTM (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah ketebalan pelat 1 mm tanpa mengecek apakah panjang baut lama masih mencukupi ketebalan gabungan yang baru.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus (Bagian 2): Persetujuan CCB, Revisi Gambar, dan Jembatan ECN</h3></summary>
  <p><strong>Catatan:</strong> Mengikuti jalannya perubahan setelah analisis dampak diterima: putusan CCB, penetapan tanggal berlaku, dan penerbitan perintah revisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghubungkan keputusan CCB atas kasus pelat dengan pembaruan gambar, BOM, dan penarikan versi lama.</p>
  <h4>Poin bahasan</h4>
  <p>Keputusan CCB (<em>Approved</em>, berlaku mulai <code>LOT-2026-12</code>); disposisi stok 120 pelat 3,0 mm (diberi pengaku las lokal atau dialihkan ke varian beban ringan); penerbitan dokumen ECN (merujuk Buku 24); pembaruan <code>PLT-204</code> ke <code>Rev B</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jembatan RFC $\rightarrow$ ECN; <em>cut-in lot</em>; penutupan tautan <em>Suspect</em> di RTM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan keempat pembaruan berjalan serentak sebelum <code>LOT-2026-12</code> dimulai: (1) gambar <code>PLT-204</code> naik ke <code>Rev B</code> dengan segitiga revisi di dimensi tebal; (2) BOM diperbarui ke ketebalan 4,0 mm dan kode material baru; (3) program potong laser diperbarui; (4) hasil uji lendutan ulang masuk dan menghapus bendera <em>Suspect</em> pada <code>REQ-011</code> [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok revisi gambar mencatat '<code>B | B3 | Tebal pelat 3,0→4,0 mm; massa 0,92→1,23 kg (RFC-2026-031) | 2026-12-14</code>'. Latihan: Susun daftar 4 penerima yang wajib mengonfirmasi penarikan gambar <code>PLT-204 Rev A</code> sebelum produksi lot baru dimulai.</p>
  <h4>Batas Cakupan</h4>
  <p>Format dan alur kerja perangkat lunak ECN serta penandaan versi digital otomatis tidak diulang di sini karena berada di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi ilustrasi nyata sebelum pembaca mengerjakan latihan mandiri di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah dimensi di gambar <code>PLT-204</code> menjadi 4,0 mm tetapi lupa memperbarui daftar bahan (BOM) sehingga bagian pembelian tetap memesan lembaran baja 3,0 mm.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pelajaran Studi Kasus dan Verifikasi Penutupan</h3></summary>
  <p><strong>Catatan:</strong> Menutup studi kasus dengan mengecek efektivitas perubahan setelah lot pertama diproduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memverifikasi bahwa perubahan desain benar-benar memecahkan masalah awal tanpa menimbulkan efek samping.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran lendutan aktual pada 5 unit lot pertama; pemeriksaan torsi baut dan celah perakitan; penutupan penuh RFC dan pembaruan arsip keputusan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>First Article Verification</em> (pasca-revisi); <em>closed-loop sign-off</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil aktual lot baru terhadap prediksi teoretis dan kriteria batas kebutuhan. Simpan laporan singkat perbandingan sebelum–sesudah bersama arsip <code>RFC-2026-031</code> sebagai bahan pembelajaran proyek berikutnya [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji lendutan 5 unit lot <code>LOT-2026-12</code> menghasilkan rentang 0,95–1,08 mm (lulus batas $\le 1{,}5\text{ mm}$), perakitan baut berjalan mulus, dan tidak ada interferensi penutup; status RFC resmi ditutup penuh. Latihan: Tentukan satu risiko sampingan akibat kenaikan massa $+33\%$ pada pengiriman kemasan produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan menggantikan prosedur kualifikasi PPAP industri otomotif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar verifikasi untuk studi perubahan pada komponen saling bertaut di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji konfirmasi lot pertama hanya karena perhitungan tangan sudah menunjukkan lendutan di bawah batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Dampak Perubahan Satu Komponen terhadap Antarmuka, BOM, dan Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas analisis efek domino (ripple effect) ketika satu komponen diubah sehingga memengaruhi komponen pasangan, struktur BOM, serta validitas uji yang sudah pernah lulus.</p>
  <details>
  <summary><h3>A. Pemetaan Antarmuka Mekanikal (Fit, Clearance, Load Path)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan cara cepat menemukan komponen tetangga yang ikut terdampak setiap kali satu ukuran berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membuat peta antarmuka sederhana untuk mendeteksi konflik ruang, sambungan, dan alur gaya.</p>
  <h4>Poin bahasan</h4>
  <p>Empat jenis antarmuka: geometris (celah/tumpuan), pengikat (ulir/pin/las), beban/gaya (tumpuan/bantalan), dan termal/lingkungan (aliran udara/segel) (Ulrich, Eppinger, &amp; Yang, 2020 [S5]; Pahl et al., 2007 [S6]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Interface Control Matrix</em> (ICM); komponen berpasangan (<em>mating part</em>); alur beban (<em>load path</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap perubahan fitur komponen A, periksa 3 lingkaran dampak: (1) komponen yang bersentuhan fisik langsung; (2) komponen yang satu garis alur beban/gerak; (3) komponen yang berjarak dekat ($&lt; 5\text{ mm}$ celah perakitan atau gerak) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memperbesar diameter luar bantalan bola demi umur lelah yang lebih panjang menuntut pengecekan rumah bantalan, cincin penahan (circlip), serta celah tutup pelumas. Latihan: Daftarkan tiga antarmuka yang terdampak jika ukuran selubung kabel motor digeser 4 mm ke samping.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik analisis tumpukan toleransi statistik (RSS) secara mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam tahap analisis dampak RFC pada Bab 5 dan ketertelusuran Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa komponen yang diubah secara tunggal dalam CAD tanpa membuka model rakitan penuh.</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian Struktur BOM (EBOM vs MBOM) dan Interchangeability</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan perubahan mengharuskan nomor part baru dibanding cukup menaikkan huruf revisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerapkan aturan 'tukar-ganti' (<em>interchangeability</em>) untuk memutuskan ganti nomor part atau naik revisi.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip FFF (<em>Form, Fit, Function</em>): jika dapat saling menggantikan dua arah secara penuh, cukup naik revisi; jika tidak dapat saling tukar, wajib terbitkan nomor part baru untuk menghindari salah pasang di layanan purnajual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Two-way interchangeable</em>; <em>part number rollover</em>; EBOM (rekayasa) vs MBOM (manufaktur) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keputusan nomor part dengan aturan sederhana: Dapatkah komponen baru dipasang di unit lama TANPA modifikasi, DAN komponen lama dipasang di unit baru TANPA menurunkan fungsi/keselamatan? Jika Ya keduanya $\rightarrow$ naik revisi (Rev B). Jika Tidak salah satu $\rightarrow$ terbitkan nomor part baru [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perubahan lapisan cat dari biru muda ke biru tua tidak memengaruhi pasangan dan fungsi sehingga cukup naik revisi (atau suffix warna); perubahan jarak lubang baut flensa dari 60 mm ke 65 mm membuat komponen tidak bisa saling tukar sehingga wajib mendapat nomor part baru. Latihan: Tentukan 'naik revisi' atau 'nomor part baru' untuk perubahan diameter poros dari 16 mm menjadi 18 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode akun akuntansi inventaris ERP atau struktur SKU ritel.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan FFF dengan manajemen varian produk pada Bab 16 dan suku cadang Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memakai nomor part yang sama untuk dua bentuk komponen yang tidak bisa saling pasang sehingga teknisi lapangan bingung saat memesan suku cadang.</p>
  </details>
  <details>
  <summary><h3>C. Menilai Ulang Uji Verifikasi dan Validasi yang Sudah Lulus</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pengulangan uji yang boros namun menjamin uji kritis yang terpengaruh tetap dijalankan ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun matriks delta pengujian (<em>delta test matrix</em>) setelah perubahan desain.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan uji ke tiga kategori: Tidak Terpengaruh (pakai hasil lama dengan alasan teknis tertulis), Terpengaruh Parsial (uji ulang subsistem terkait), dan Terpengaruh Penuh (uji ulang sistem lengkap).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Delta qualification</em>; <em>similarity rationale</em>; invalidasi bukti uji lama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat keputusan uji ulang berbasis mekanisme fisika kegagalan: jika perubahan memengaruhi massa, kekakuan, material kontak, atau segel, uji terkait wajib ditandai ulang. Alasan 'tidak perlu uji ulang' wajib mencantumkan argumen rekayasa terukur (mis. faktor keamanan bahkan naik dan antarmuka tidak berubah) [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat warna penutup plastik diubah (pigmen berbeda dengan resin dasar sama), uji jatuh mungkin cukup dicek ulang jika pigmen memengaruhi kegetasan, tetapi uji aliran udara motor dapat dijustifikasi tidak terpengaruh. Latihan: Klasifikasikan 4 jenis uji (uji kebocoran air, uji kebisingan, uji tahan karat, uji getaran) ketika material baut penutup diubah dari baja galvanis ke baja tahan karat 304.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur pelaksanaan pengujian dan perhitungan ukuran sampel keandalan merujuk ke Buku 67.</p>
  <h4>Keterkaitan</h4>
  <p>Menghapus risiko tautan semu pada register ketertelusuran Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghindari uji ulang penuh hanya karena biaya tinggi padahal perubahan justru melemahkan penampang komponen utama.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Konflik Perakitan dan Kemasan Setelah Perubahan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa dampak hilir perubahan dimensi/massa pada proses kerja operator dan pengiriman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi efek perubahan mekanikal terhadap urutan perakitan, alat bantu, dan kotak kemasan.</p>
  <h4>Poin bahasan</h4>
  <p>Cek ruang gerak kunci pas saat perakitan; perubahan pusat gravitasi saat diangkat; kesesuaian busa pelindung/karton dalam kemasan; batas berat angkut manual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Assembly access clearance</em>; dampak pada <em>packaging insert</em>; pembaruan instruksi kerja (<em>SOP</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan tiga pertanyaan hilir wajib pada lembar dampak perubahan: (1) apakah panjang/ukuran alat perakitan masih muat? (2) apakah posisi komponen di dalam kemasan berubah? (3) apakah instruksi kerja bergambar perlu diperbarui? [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penambahan sirip pendingin 15 mm di bagian belakang motor membuat unit tidak muat masuk ke cetakan busa pelindung karton pengiriman yang sudah dipesan. Latihan: Sebutkan dua cek hilir perakitan saat jenis baut kepala heksagonal diganti menjadi baut kepala soket L.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi biaya logistik pengiriman laut/udara.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan produksi pada Bab 15 (PRR).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan ukuran kecil di bagian luar produk tidak akan memengaruhi cetakan kardus atau langkah kerja operator perakitan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Kasus: Menilai Kesiapan Gerbang Rilis Kotak Roda Gigi</h3></summary>
  <p><strong>Catatan:</strong> Latihan integratif yang menuntut pembaca menggabungkan bukti CDR, $GRI$, matriks RTM, dan pengecekan antarmuka dalam satu simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melakukan evaluasi gerbang rilis secara mandiri terhadap sebuah paket gambar kotak roda gigi.</p>
  <h4>Poin bahasan</h4>
  <p>Profil paket kotak roda gigi (14 gambar komponen, 1 EBOM, 1 laporan uji bocor revisi lama, 1 perubahan tebal tutup); penilaian status setiap syarat gerbang; penulisan keputusan dan daftar syarat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Paket simulasi <code>GBX-200</code>; tabel keputusan gerbang rilis; daftar tindakan prioritas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan dalam 4 langkah: (1) periksa konsistensi revisi antara gambar, BOM, dan laporan uji; (2) hitung $GRI$ dan $AICR$; (3) identifikasi tautan <em>Suspect</em> akibat perubahan tebal tutup; (4) putuskan <em>Go</em>, <em>Conditional Go</em>, atau <em>Hold</em> disertai maksimal 3 tindakan wajib berpemilik [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh panduan evaluasi: Karena laporan uji kebocoran masih mengacu <code>COV-002 Rev 0.2</code> padahal gambar naik ke <code>Rev A</code> tanpa justifikasi kesamaan, paket tidak bisa lulus penuh (<em>Go</em>) dan minimal berada di status <em>Hold</em> atau <em>Conditional Go</em> bersyarat uji kebocoran ulang. Latihan: Tulis ringkasan putusan 10 baris lengkap dengan pemilik dan tenggat hipotetis untuk simulasi <code>GBX-200</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus simulasi edukatif; angka dan kode part bersifat ilustratif untuk latihan keterampilan evaluasi.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh alur Bab 1–12 sebelum masuk ke topik spesifik penandatangan, audit, dan manajemen varian.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi status lulus penuh pada paket kotak roda gigi karena jumlah halamannya lengkap tanpa memeriksa kecocokan nomor revisi di dalam laporan uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Peran Penandatangan Manufaktur, Kualitas, dan Purnajual di Gerbang Rilis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan apa yang sebenarnya diperiksa oleh masing-masing fungsi penandatangan sebelum membubuhkan tanda tangan pada lembar rilis produk.</p>
  <details>
  <summary><h3>A. Fokus Pemeriksaan Fungsi Manufaktur dan Proses</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tanggung jawab insinyur manufaktur saat meninjau kelayakan pembuatan dan perakitan paket gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyiapkan bukti yang menjawab pertanyaan kritis fungsi manufaktur di gerbang rilis.</p>
  <h4>Poin bahasan</h4>
  <p>Kesesuaian toleransi dengan kapabilitas mesin nyata; keterjangkauan sudut alat dan ruang perakitan; kelengkapan jig/fixture; kejelasan instruksi proses khusus (las, perlakuan panas, pelapisan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Manufacturability Sign-off</em>; kapabilitas proses; datum pemesinan vs datum fungsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanda tangan manufaktur berarti: 'Proses, alat, dan waktu siklus yang direncanakan mampu menghasilkan komponen ini secara berulang sesuai gambar.' Gunakan daftar periksa 4 butir: toleransi realistis, datum pemesinan jelas, perakitan bebas jebakan urutan, dan perkakas/program siap [S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perwakilan manufaktur menahan tanda tangan rilis karena terdapat toleransi lubang $\pm 0{,}01\text{ mm}$ pada pelat tekuk yang hanya mampu mencapai $\pm 0{,}25\text{ mm}$ di mesin pabrik. Latihan: Susun 3 pertanyaan wajib seorang insinyur manufaktur sebelum menandatangani gambar rangka baja las.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi waktu standar perakitan (MTM) atau metode DFM mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kesiapan pemasok (Bab 3) dengan tinjauan kesiapan produksi (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan tanda tangan manufaktur sebagai formalitas mengetahui semata tanpa menguji kemampuan mesin produksi.</p>
  </details>
  <details>
  <summary><h3>B. Fokus Pemeriksaan Fungsi Penjaminan Kualitas (Mutu)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kriteria verifikasi yang harus dipenuhi agar penjaminan mutu menyetujui rilis produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan kriteria inspeksi, bukti keselamatan, dan kelengkapan dokumen mutu pada gerbang rilis.</p>
  <h4>Poin bahasan</h4>
  <p>Kejelasan karakteristik kritis (CTQ/SC); ketersediaan alat ukur dan metode inspeksi; penutupan temuan DFMEA prioritas tinggi; kesesuaian bukti uji terhadap standar keselamatan dan klausa ISO 9001:2015.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CTQ (<em>Critical to Quality</em>); <em>Control Plan</em> tingkat konsep; tanda tangan independen mutu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanda tangan mutu berarti: 'Persyaratan kualitas dan keselamatan terukur, metode inspeksinya tersedia, dan bukti verifikasi/validasi revisi terbaru sudah lengkap.' Tolak penandatanganan bila dimensi kritis tidak memiliki cara ukur yang sah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi mutu meminta penandaan simbol karakteristik kritis pada diameter dudukan bantalan agar inspeksi barang datang melakukan pemeriksaan 100% atau sampling ketat. Latihan: Tentukan dua informasi inspeksi yang wajib diminta fungsi mutu sebelum merilis komponen paking karet.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode grafik kendali statistik (SPC) atau rumus sampling penerimaan ANSI/ASQ Z1.4.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang kepatuhan ketertelusuran (Bab 6) dan verifikasi penutupan tindakan (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menandatangani rilis mutu padahal laporan uji terakhir belum ditandatangani atau alat ukur untuk toleransi mikro belum dimiliki pabrik.</p>
  </details>
  <details>
  <summary><h3>C. Fokus Pemeriksaan Fungsi Purnajual dan Layanan Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menghadirkan sudut pandang perawatan, perbaikan, dan suku cadang sebelum produk dikunci untuk produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi risiko kemudahan servis yang harus diperbaiki sebelum gerbang rilis.</p>
  <h4>Poin bahasan</h4>
  <p>Akses bongkar-pasang komponen aus (sikat karbon, bantalan, segel, filter); identifikasi suku cadang yang dijual terpisah; ketersediaan panduan servis & diagram komponen meledak (<em>exploded view</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Serviceability Sign-off</em>; <em>Spare Parts List</em>; <em>Mean Time To Repair</em> (MTTR) kualitatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kemudahan servis dengan skenario nyata: bisakah komponen paling cepat aus diganti dalam waktu wajar tanpa merusak komponen mahal lain? Pastikan seluruh komponen aus memiliki kode suku cadang terpisah pada BOM [S5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim purnajual menahan rilis desain alat pemanas karena sekring termal terpasang di balik pelat las mati sehingga tidak dapat diganti tanpa membuang seluruh unit. Latihan: Sebutkan 3 pertanyaan fungsi purnajual saat meninjau rilis desain mesin cuci mini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penetapan harga jual suku cadang atau kontrak SLA teknisi lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan awal bagi kebijakan penghentian produk dan dukungan suku cadang pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru mengundang tim purnajual setelah produk mulai rusak di tangan pelanggan dan keluhan sulitnya membongkar bermunculan.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Independensi dan Makna Tanda Tangan Teknis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tanggung jawab etis dan profesional dari sebuah tanda tangan persetujuan rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mencegah tekanan hierarki yang melemahkan fungsi penandatangan teknis independen.</p>
  <h4>Poin bahasan</h4>
  <p>Makna hukum/mutu tanda tangan (verifikasi sesuai lingkup keahlian); pencatatan persetujuan bersyarat secara tertulis; larangan 'titip tanda tangan'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Accountable sign-off</em>; <em>dissenting opinion record</em> (catatan keberatan teknis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila seorang penandatangan ditekan untuk meloloskan desain yang belum memenuhi standar di bidangnya, sediakan mekanisme resmi: (1) tolak menandatangani dengan alasan tertulis berbasis bukti; atau (2) catat keberatan teknis untuk eskalasi ke pemegang keputusan risiko tertinggi tanpa menyembunyikan temuan [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Insinyur mutu menolak menandatangani rilis ketika uji tahan air IPX4 gagal pada 2 dari 5 sampel; ia mencatat hasil uji objektif dan meneruskannya ke Ketua CCB sehingga cacat paking diperbaiki sebelum pengiriman. Latihan: Tulis satu paragraf sopan namun tegas untuk menyampaikan penolakan tanda tangan berbasis data uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan nasihat hukum ketenagakerjaan atau regulasi perlindungan <em>whistleblower</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi prinsip pemisahan wewenang yang sudah dibahas di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membubuhkan tanda tangan 'asal proyek jalan' sambil mengeluh di belakang bahwa desainnya belum aman.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Hadir dan Urutan Tanda Tangan Efisien untuk Tim Kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengadaptasi proses persetujuan lintas fungsi agar tidak memakan waktu berminggu-minggu pada perusahaan kecil–menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjalankan urutan persetujuan paralel sehingga rilis dokumen tetap cepat namun teliti.</p>
  <h4>Poin bahasan</h4>
  <p>Persetujuan paralel vs serial; penggunaan lembar pengantar satu halaman; batas waktu tinjauan per fungsi (2–3 hari kerja).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Parallel review routing</em>; lembar ringkasan rilis (<em>cover sheet</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tinjauan paralel: kirim paket gambar yang sama secara bersamaan kepada Manufaktur, Mutu, dan Purnajual dengan batas waktu umpan balik seragam (mis. 3 hari kerja). Setelah semua masukan terjawab, lakukan satu putaran tanda tangan akhir [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan tinjauan serial (bergantian 3 hari tiap fungsi), rilis 4 fungsi memakan 12 hari; dengan tinjauan paralel + rapat sinkronisasi 30 menit, waktu turun menjadi 4–5 hari tanpa mengurangi kedalaman pemeriksaan. Latihan: Rancang urutan tinjauan paralel sederhana untuk bengkel mesin beranggotakan 15 orang.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme tanda tangan elektronik resmi terenkripsi (e-signature PLM) berada di luar cakupan buku konsep ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peran penandatangan dengan audit jejak keputusan pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menahan seluruh dokumen di satu meja berhari-hari hanya karena menunggu tanda tangan berurutan yang sebenarnya bisa ditinjau bersamaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Audit Jejak Keputusan: Menemukan Alasan Satu Ukuran dari Tiga Tahun Lalu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji ketangguhan dokumentasi desain melalui skenario klasik: saat masalah muncul bertahun-tahun kemudian, apakah tim mampu melacak mengapa suatu dimensi atau material dahulu dipilih?</p>
  <details>
  <summary><h3>A. Uji Ketelusuran Tiga Tahun (Three-Year Traceability Test)</h3></summary>
  <p><strong>Catatan:</strong> Merancang simulasi sederhana untuk mengukur apakah arsip desain benar-benar dapat menjawab pertanyaan 'mengapa'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan perbedaan arsip yang hanya menyimpan 'apa' (ukuran akhir) dari arsip yang menyimpan 'mengapa' (alasan teknis).</p>
  <h4>Poin bahasan</h4>
  <p>Lima pertanyaan uji tiga tahun: siapa yang memutuskan, kapan, atas dasar data/uji apa, alternatif apa yang ditolak, dan apa batas asumsinya (ISO 9001:2015 [S1]; ISO 10007:2017 [S2]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design Rationale</em>; <em>audit trail</em>; <em>knowledge retention</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil secara acak satu dimensi atau pemilihan material kritis dari produk lama, lalu ukur waktu yang dibutuhkan untuk menjawab kelima pertanyaan di atas hanya dari dokumen resmi (tanpa bertanya kepada pembuat aslinya). Target sehat: seluruh bukti ditemukan dalam $&lt; 15$ menit [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada skenario pencarian 4 dokumen terkait (gambar revisi, RFC, notulen CCB, laporan uji) yang tersebar tanpa indeks, waktu pencarian rata-rata mencapai $4 \times 12 = 48$ menit; dengan register terindeks tunggal, waktu turun menjadi $6$ menit (percepatan $8{,}0\times$, terverifikasi Python). Latihan: Lakukan uji coba 10 menit pada satu berkas desain lama Anda sendiri untuk mencari alasan tertulis sebuah pilihan material.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak pencarian teks otomatis berbasis AI atau indeks korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan manfaat catatan keputusan (Bab 2), notulen (Bab 8), dan register revisi (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyimpan file CAD final tanpa satu baris pun catatan perhitungan atau alasan perubahan sehingga tim baru takut menyentuh desain lama.</p>
  </details>
  <details>
  <summary><h3>B. Menghubungkan Nomor Revisi, RFC, Laporan Uji, dan Notulen</h3></summary>
  <p><strong>Catatan:</strong> Membangun rantai rujukan silang (<em>cross-reference</em>) dua arah agar tidak ada dokumen yatim di arsip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menautkan seluruh dokumen pembentuk jejak keputusan menggunakan ID penghubung baku.</p>
  <h4>Poin bahasan</h4>
  <p>Rantai tautan: <code>Blok Revisi Gambar</code> $\leftrightarrow$ <code>ID RFC/ECN</code> $\leftrightarrow$ <code>ID Notulen CCB</code> $\leftrightarrow$ <code>ID Laporan Uji</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Bi-directional citation</em>; indeks silang (<em>cross-index</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan aturan tautan wajib: blok revisi menyebut ID RFC; formulir RFC menyebut nomor laporan uji dan tanggal rapat CCB; notulen CCB menyebut nomor gambar/revisi yang dibahas. Tanpa ID silang ini, rantai audit terputus di tengah jalan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari gambar <code>PLT-204 Rev B</code>, auditor membaca kode <code>RFC-2026-031</code>; dari RFC ia melompat ke notulen <code>CCB-2026-12-08</code> dan laporan <code>TST-LENDUT-014</code>. Latihan: Gambarkan diagram panah tautan silang 4 kotak untuk sebuah perubahan penggantian jenis bantalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsistensi ID dokumen, bukan implementasi hiperlink otomatis basis data.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat struktur matriks ketertelusuran kebutuhan–desain–uji pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan setiap jenis dokumen dengan kode unik sendiri-sendiri tanpa pernah saling menuliskan ID pasangannya di dalam isi dokumen.</p>
  </details>
  <details>
  <summary><h3>C. Mencatat Alasan Teknis dan Asumsi Beban yang Dipakai</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar angka batas keamanan yang diambil dari asumsi historis tetap transparan saat produk digunakan di kondisi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendokumentasikan lembar asumsi desain dasar sehingga perubahan kondisi pakai mudah terdeteksi.</p>
  <h4>Poin bahasan</h4>
  <p>Isi lembar asumsi (beban maksimum, suhu lingkungan, siklus pakai tahunan, faktor keamanan, kondisi korosi, standar acuan beserta tahun terbitnya).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design Basis Document</em> (DBD) ringkas; tahun/edisi standar acuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan satu halaman ringkasan basis desain pada setiap produk utama. Setiap kali standar acuan atau kondisi pemakaian pelanggan berubah, periksa baris asumsi mana yang terlanggar untuk menentukan perlu tidaknya RFC baru [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga tahun setelah rilis, pelanggan mengeluhkan poros patah; dari catatan basis desain terungkap desain awal mengasumsikan pemakaian 2 jam/hari, sementara pelanggan memakainya 16 jam/hari. Latihan: Tulis lima baris asumsi basis desain untuk rangka kursi kantor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang metode perhitungan umur kelelahan poros.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan konsep Bab 2 dengan pemicu perubahan lapangan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan angka 'Beban aman 100 kg' di brosur tanpa pernah merekam apakah angka itu mencakup faktor kejut atau tidak.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Paket Audit Internal Manajemen Perubahan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bukti apa yang paling sering diminta auditor mutu saat memeriksa kepatuhan ISO 9001:2015 klausa 8.3.6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih sampel jejak perubahan yang utuh untuk keperluan audit internal maupun eksternal.</p>
  <h4>Poin bahasan</h4>
  <p>Empat bukti wajib klausa 8.3.6: (1) deskripsi perubahan desain, (2) hasil tinjauan perubahan, (3) otorisasi perubahan, dan (4) tindakan mencegah dampak merugikan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Audit sample</em>; temuan mayor vs minor dalam audit mutu; kesiapan wawancara teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum audit mutu, uji kesiapan dengan mengambil secara acak 3 perubahan Kelas I/II dari setahun terakhir. Pastikan masing-masing memiliki keempat bukti klausa 8.3.6 yang saling cocok tanggalnya (tinjauan dan otorisasi terjadi SEBELUM tanggal produksi lot baru).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Auditor menemukan satu perubahan yang tanggal tanda tangan persetujuannya justru 5 hari SETELAH tanggal surat jalan lot produksi baru—ini langsung tercatat sebagai temuan ketidaksesuaian proses. Latihan: Periksa urutan tanggal logis 5 langkah mulai dari pengajuan RFC hingga pengiriman lot pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan lengkap menjadi auditor sertifikasi ISO 9001 berlisensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan seluruh praktik buku ini dengan kerangka ISO 9001:2015 yang dibuka pada Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun tanggal mundur (<em>backdating</em>) dokumen persetujuan saat menghadapi audit—praktik ini melanggar integritas mutu dan etika rekayasa.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Paket Rilis Lama untuk Penilai Baru</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan riwayat paket rilis lama sebagai sarana pelatihan praktis bagi insinyur penilai gerbang yang baru bergabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melatih penilai gerbang baru secara efektif dengan meninjau ulang satu paket rilis nyata dari masa lalu.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan satu paket rilis yang dulu memiliki temuan/revisi pasca-rilis; simulasi pemeriksaan buta (tanpa melihat catatan hasil akhir dulu); perbandingan temuan penilai baru vs cacat nyata yang sempat terjadi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Blind audit training</em>; kalibrasi ketajaman penilai; pembelajaran lintas generasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hasil audit jejak keputusan pada Bab 14 ini untuk memilih 3–5 butir kalibrasi wajib dalam daftar periksa penilai baru (konsistensi revisi, ketersediaan dasar beban, serta kelengkapan otorisasi). Serahkan pelaksanaan lokakarya simulasi buta dan rubrik penilaiannya kepada Bab 19 [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penilai baru berhasil menemukan 2 dari 3 sumber masalah masa lalu (kekurangan uji getaran dan konflik revisi BOM), dan tim mendiskusikan mengapa masalah ketiga (kerapuhan akibat suhu rendah) terlewat di daftar periksa lama. Latihan: Rancang lembar penilaian latihan 5 baris untuk membekali penilai gerbang baru di tim Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kriteria kalibrasi dan struktur daftar periksa ringkas tindak lanjut audit jejak; panduan lokakarya audit buta 60–90 menit beserta rubriknya diserahkan sepenuhnya ke Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan audit jejak masa lalu (Bab 14) dengan latihan evaluasi pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memberi wewenang menandatangani gerbang rilis kepada insinyur baru tanpa pernah mengkalibrasi ketajamannya lewat studi kasus paket lama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Review Kesiapan Produksi (PRR) sebagai Gerbang Terakhir</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan secara terarah gerbang terakhir sebelum produksi massal—Production Readiness Review (PRR)—sebagai jembatan antara pelepasan desain dan kestabilan operasi pabrik.</p>
  <details>
  <summary><h3>A. Posisi PRR Setelah Desain Lulus CDR dan Rilis Gambar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pertanyaan kunci CDR (apakah desain benar?) dari PRR (apakah pabrik siap memproduksinya berulang kali?).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan fokus tinjauan PRR agar tidak mengulang kembali perdebatan desain yang sudah selesai di CDR.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus PRR: kesiapan lini produksi, perkakas, alat ukur, operator terlatih, pemasok siap memasok stabil, dan rencana penjaminan mutu produksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PRR (<em>Production Readiness Review</em>); transisi dari <em>prototype</em> ke <em>mass production</em>; <em>pilot run</em> [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan aturan pra-PRR: desain produk harus sudah <em>Released</em> atau minimal berstatus final terkunci. Bila masih muncul usulan ubah bentuk dasar produk di rapat PRR, catat sebagai temuan eskalasi untuk menunda jadwal produksi massal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: CDR kotak roda gigi memastikan gigi tidak patah pada beban nominal; PRR memastikan mesin hobbing sudah terkalibrasi, jig perakitan tersedia, dan 2 operator sudah lulus uji perakitan 10 unit percontohan (<em>pilot run</em>). Latihan: Kelompokkan 6 pertanyaan berikut ke dalam ranah CDR atau PRR.</p>
  <h4>Batas Cakupan</h4>
  <p>Disajikan pada tingkat pengantar untuk melengkapi siklus gerbang; detail rekayasa manufaktur massal berada di rumpun teknik industri/manufaktur.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan gerbang rilis gambar (Bab 3) dan pemeriksaan fungsi manufaktur/mutu (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap begitu gambar disetujui di CDR maka produksi massal dapat langsung dimulai keesokan harinya tanpa uji coba batch awal.</p>
  </details>
  <details>
  <summary><h3>B. Hasil Uji Coba Batch Awal (Pilot Run) sebagai Bukti Kunci PRR</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sampel 10–30 unit pertama yang dibuat di lini nyata jauh lebih bernilai daripada prototipe laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merumuskan data minimum hasil <em>pilot run</em> yang harus dibawa ke gerbang PRR.</p>
  <h4>Poin bahasan</h4>
  <p>Yield perakitan lulus pertama (<em>first-pass yield</em>); waktu siklus aktual vs target; masalah yang muncul saat perakitan berulang; kelengkapan hasil inspeksi dimensi kritis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pilot run</em>; <em>First-Pass Yield</em> (FPY); daftar isu transisi produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat setiap gangguan kecil selama <em>pilot run</em> (baut macet, pelabelan sulit, alat bantu selip) ke dalam log isu. PRR hanya meluluskan produksi massal bila tidak ada isu keselamatan/fungsi kritis terbuka dan seluruh isu mayor memiliki rencana perbaikan cepat yang teruji [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 20 unit <em>pilot run</em> kipas pendingin, 17 unit langsung lulus inspeksi akhir (FPY = 85%), sementara 3 unit mengalami kabel terjepit penutup; jalur klip kabel diperbaiki sebelum izin produksi massal diberikan. Latihan: Tentukan tiga metrik sederhana yang wajib direkam dari uji coba batch awal 15 unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kapabilitas statistik $C_p/C_{pk}$ lanjutan untuk produksi skala ratusan ribu unit.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan evaluasi perakitan hilir di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kesiapan produksi hanya berdasarkan satu unit prototipe buatan tangan yang dikerjakan langsung oleh perancang utamanya.</p>
  </details>
  <details>
  <summary><h3>C. Kesiapan Dokumen Kerja, Pelatihan Operator, dan Rencana Inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan paket dokumen yang berada di lantai produksi bukan hanya gambar rekayasa, melainkan panduan kerja praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memverifikasi kelengkapan paket pendukung operasi pada gerbang PRR.</p>
  <h4>Poin bahasan</h4>
  <p>Instruksi kerja bergambar (SOP) sesuai revisi terbaru; batas penerimaan visual/dimensi (<em>boundary sample</em>); catatan pelatihan operator; kesiapan stasiun uji akhir fungsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Standard Operating Procedure</em> (SOP); <em>limit/boundary sample</em>; bukti kualifikasi operator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kesesuaian 1-ke-1: setiap langkah kritis yang ditandai CTQ pada gambar rilis wajib memiliki instruksi kerja, alat ukur terkalibrasi, dan minimal 1 operator tersertifikasi (serta 1 cadangan) di area kerja [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum peluncuran penyeduh kopi listrik, PRR memeriksa ketersediaan tester arus bocor di akhir lini serta contoh sampel warna cacat vs diterima untuk operator inspeksi visual. Latihan: Buat daftar periksa 5 dokumen kerja yang harus tersedia di meja perakitan saat PRR.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan silabus pelatihan teknis karyawan tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pengendalian dokumen titik konsumsi yang dibahas di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan gambar teknik penuh garis toleransi ke meja perakitan tanpa instruksi langkah kerja maupun urutan pengencangan baut.</p>
  </details>
  <details>
  <summary><h3>D. Kesiapan Pemasok dan Rencana Cadangan Awal Produksi</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi risiko terhentinya produksi akibat komponen terlambat atau kualitas batch pemasok pertama tidak konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi cek kesiapan pemasok utama sebelum persetujuan ramp-up produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti lolos sampel pertama pemasok (FAI); konfirmasi kapasitas pasokan bulanan; waktu tunggu pemesanan ulang; rencana kontingensi komponen kritis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FAI (<em>First Article Inspection</em>); <em>capacity confirmation</em>; komponen tunggal sumber (<em>single-source</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan verifikasi FAI untuk seluruh komponen kustom kelas A dan komponen berwaktu tunggu panjang. Pastikan stok pengaman awal tersedia untuk menampung ketidakstabilan minggu-minggu pertama produksi [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemasok rumah plastik lolos FAI untuk 5 dimensi kritis, namun belum dapat menjamin kapasitas 1.000 unit/minggu karena cetakan masih berongga tunggal; PRR membatasi laju peluncuran awal sambil menjadwalkan perbaikan kapasitas. Latihan: Tentukan dua pertanyaan kesiapan kapasitas yang perlu diajukan ke pemasok poros bubut CNC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen kontrak pembelian atau penalti keterlambatan hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi kelayakan pemasok awal pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui produksi massal tanpa pernah memeriksa apakah sampel pertama dari pemasok sesuai gambar rilis terakhir.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Putusan PRR dan Batas Cakupan Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keputusan gerbang PRR (<em>Go to Ramp</em>, <em>Limited Ramp</em>, <em>Hold</em>) dan menjaga proporsi bahasan di buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merumuskan keputusan kesiapan produksi yang seimbang antara risiko mutu dan jadwal peluncuran.</p>
  <h4>Poin bahasan</h4>
  <p>Putusan rilis bertahap (<em>Limited Ramp</em>) untuk mengendalikan risiko; daftar syarat sebelum peningkatan volume penuh; penegasan batas pembahasan PRR tingkat pengantar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ramp-up gate</em>; <em>limited production release</em>; tinjauan pasca-peluncuran 30 hari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan mekanisme peluncuran bertahap bila risiko tersisa bersifat minor: izinkan produksi awal volume terkendali (mis. 25% kapasitas) selama 2 minggu sambil memantau FPY dan keluhan pelanggan awal, lalu lepaskan ke kapasitas penuh setelah stabil [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Produk pompa air diberi izin <em>Limited Ramp</em> 200 unit pertama untuk memastikan pasokan segel karet konsisten sebelum menaikkan jadwal ke 1.000 unit/bulan. Latihan: Susun 3 kriteria pelepasan dari status <em>Limited Ramp</em> ke produksi penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberikan gambaran pengantar gerbang PRR; detail rekayasa lini produksi, keseimbangan lintasan, dan otomasi pabrik berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup antara pengendalian desain (Bab 1–14) dan tantangan variasi produk (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke produksi kapasitas penuh 100% di hari pertama tanpa periode pemantauan batch awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pembekuan Antarmuka Pemasok dan Perubahan Multi-Varian Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kompleksitas ketika sebuah produk hadir dalam beberapa varian (ukuran, daya, atau fitur) yang berbagi komponen bersama atau bergantung pada antarmuka pemasok eksternal.</p>
  <details>
  <summary><h3>A. Pembekuan Antarmuka Pemasok (Interface Control)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi desain internal dari perubahan sepihak pemasok dengan mengunci spesifikasi antarmuka mekanik, listrik, dan pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun ringkasan kesepakatan antarmuka pemasok dan klausul pemberitahuan perubahan (PCN).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>Interface Control Document</em> (ICD) sederhana; dimensi pemasangan, bobot, daya, dan lingkungan; kewajiban pemasok mengirim <em>Product Change Notification</em> (PCN) sebelum mengubah material atau proses.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ICD; PCN (<em>Product Change Notification</em>); batas waktu pemberitahuan perubahan pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan klausul minimum pada spesifikasi pembelian komponen kunci: pemasok wajib memberitahu secara tertulis minimal 60–90 hari sebelum melakukan perubahan material, lokasi pabrik, atau proses utama yang dapat memengaruhi FFF atau keselamatan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Motor listrik rakitan dibeli dari pemasok eksternal; tanpa klausul PCN, pemasok mengganti pelumas bantalan ke tipe suhu lebih rendah sehingga motor macet di lingkungan panas pelanggan. Latihan: Tulis 4 parameter antarmuka wajib yang harus dikunci dalam ICD untuk pembelian adaptor daya eksternal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan kontrak hukum pengadaan internasional secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kesiapan pemasok (Bab 3 & 15) dan pengendalian pemicu perubahan eksternal (Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengunci nomor katalog pemasok pada BOM tanpa pernah mencatat dimensi antarmuka kritis dan kewajiban pemberitahuan perubahan.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Dampak Perubahan pada Produk Multi-Varian</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa satu perubahan kecil pada komponen bersama (<em>common part</em>) dapat berdampak luas pada seluruh keluarga produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan penyebaran dampak perubahan di seluruh varian produk yang berbagi komponen sama.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi komponen bersama (<em>shared/platform part</em>) vs komponen khusus varian; tabel penggunaan (<em>where-used list</em>); perhitungan pasangan dampak varian–antarmuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Where-used analysis</em>; jumlah pasangan dampak $P = n_v \cdot n_a$ (jumlah varian $\times$ jumlah antarmuka bersama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menyetujui perubahan pada komponen bersama, tarik daftar <em>where-used</em> untuk memastikan seluruh varian telah diuji kompatibilitasnya—termasuk varian bervolume kecil yang sering terlupa [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah dudukan bantalan dipakai oleh $n_v = 4$ varian pompa dengan $n_a = 3$ antarmuka bersama, sehingga tim wajib memverifikasi $P = 12$ pasangan varian–antarmuka sebelum menyetujui revisi (terverifikasi Python). Latihan: Buat tabel matriks 3 varian $\times$ 3 antarmuka untuk memeriksa dampak perubahan posisi lubang kabel pada kipas angin.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan varian tingkat enterprise dengan ratusan konfigurasi dinamis (CTO/PLM) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas analisis dampak satu komponen (Bab 12) ke tingkat keluarga produk.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji perubahan komponen bersama hanya pada varian terlaris lalu berasumsi tiga varian lain pasti aman.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Memisahkan Komponen Bersama Menjadi Khusus Varian</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pilihan strategis antara mempertahankan satu komponen bersama yang makin rumit atau memecahnya menjadi dua nomor part.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengevaluasi kompromi biaya perkakas, kompleksitas persediaan, dan keandalan saat varian mulai berbeda kebutuhan.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi manfaat standardisasi (volume tinggi, satu cetakan, stok ringkas) vs biaya kompromi performa; risiko kesalahan rakit akibat komponen hampir sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Part proliferation</em>; <em>commonality trade-off</em>; risiko kemiripan visual (<em>look-alike risk</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah komponen bersama hanya jika biaya kompromi performa atau risiko gagal di satu varian melampaui tambahan biaya perkakas, manajemen stok, dan risiko salah pasang. Jika dipecah, beri pembeda visual/geometris jelas (<em>poka-yoke</em>) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Awalnya semua varian bor memakai pegas tombol yang sama; ketika varian torsi tinggi membutuhkan gaya tekan jauh lebih besar, pegas dipecah menjadi dua nomor part dengan warna pelapis berbeda (hitam vs perak) agar tidak tertukar saat perakitan. Latihan: Sebutkan dua alasan teknis untuk memisahkan vs mempertahankan satu ukuran baut pada seluruh lini produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model matematika optimasi persediaan multi-ekelon.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan aturan nomor part baru vs revisi pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dua varian komponen yang sangat mirip secara visual tanpa warna atau tanda pembeda sehingga sering tertukar di lini perakitan.</p>
  </details>
  <details>
  <summary><h3>D. Menyelaraskan Tanggal Berlaku Perubahan Lintas Varian</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kekacauan suku cadang saat perubahan komponen bersama diterapkan di tanggal berbeda-beda pada tiap varian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merencanakan jadwal transisi (<em>cut-in schedule</em>) yang selaras untuk keluarga produk multi-varian.</p>
  <h4>Poin bahasan</h4>
  <p>Strategi transisi serentak (<em>hard cut-in</em>) vs bertahap (<em>rolling cut-in</em>) sesuai laju habis stok tiap varian; komunikasi ke gudang dan purnajual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cut-in alignment</em>; <em>running change</em>; pelacakan batas nomor seri per varian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>hard cut-in</em> serentak untuk perubahan keselamatan atau regulasi wajib. Untuk optimasi biaya/manufaktur yang bersifat <em>interchangeable</em>, <em>rolling cut-in</em> dapat digunakan asalkan rentang nomor seri transisi setiap varian dicatat terpisah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Revisi pengaman panas diterapkan serentak di ketiga varian pemanas mulai 1 Januari 2027 meskipun menyisakan stok lama kecil di gudang; sedangkan optimasi ketebalan boks kemasan diterapkan bertahap mengikuti habisnya stok tiap varian. Latihan: Tentukan strategi transisi paling tepat untuk penggantian kabel daya ke standar colokan baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan rantai pasok global lintas negara berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani koordinasi varian dengan rencana habiskan stok pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan revisi serentak di dokumen induk namun membiarkan jadwal pembelian tiap varian berjalan sendiri tanpa batas tanggal yang jelas.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Tinjauan RFC untuk Komponen Bersama</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan saringan ringkas agar tidak ada varian produk yang tertinggal saat rapat CCB membahas komponen platform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memakai daftar periksa 5 poin saat menilai usulan perubahan pada komponen bersama.</p>
  <h4>Poin bahasan</h4>
  <p>Cek <em>where-used</em> lengkap; konfirmasi dampak uji pada varian terberat/ekstrem; kesesuaian kemasan dan buku manual seluruh varian; persetujuan pemilik tiap varian; rencana komunikasi ke pemasok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Worst-case variant testing</em>; daftar persetujuan lintas pemilik produk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pengujian pada varian kasus terburuk (<em>worst-case</em>): jika perubahan lolos beban termal/mekanik pada varian paling berat dan paling panas, varian lebih ringan dapat dievaluasi kesesuaiannya dengan analisis kesamaan tertulis [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rangkaian 4 ukuran pengaduk, uji ketahanan poros pasca-revisi dilakukan pada varian daya tertinggi dan kecepatan puncak sebagai kasus terburuk. Latihan: Identifikasi varian kasus terburuk untuk uji kebisingan dan uji getaran pada keluarga kipas meja.</p>
  <h4>Batas Cakupan</h4>
  <p>Justifikasi kesamaan tetap harus berbasis fisika nyata, bukan sekadar asumsi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi lembar analisis dampak RFC standar di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui RFC komponen bersama hanya karena pemilik varian utama setuju tanpa memeriksa keberatan dari pemilik varian lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Dampak Perubahan terhadap Stok Komponen Lama dan Rencana Habiskannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sisi operasional yang sering dilupakan: begitu revisi baru disetujui, apa yang harus dilakukan terhadap stok komponen lama di gudang, barang setengah jadi (WIP), dan pesanan pembelian terbuka?</p>
  <details>
  <summary><h3>A. Menginventarisasi Seluruh Titik Stok Terdampak</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada stok tersembunyi yang tertinggal di pemasok, jalur pengiriman, atau lini perakitan saat tanggal berlaku ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun peta lokasi stok terdampak sebelum menetapkan keputusan disposisi.</p>
  <h4>Poin bahasan</h4>
  <p>Lima titik inventaris: gudang bahan baku, barang dalam proses perakitan (WIP), barang jadi belum terkirim, pesanan pembelian terbuka (open PO) di pemasok, dan stok suku cadang layanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Total Exposed Inventory</em> ($Q_{exp} = Q_{gudang} + Q_{WIP} + Q_{FG} + Q_{PO} + Q_{service}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perintahkan penghitungan cepat seluruh lima titik inventaris dalam $1\text{–}2$ hari kerja sejak RFC masuk tahap analisis dampak agar nilai risiko finansial yang dilihat CCB bersifat nyata, bukan sekadar perkiraan gudang pusat [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gudang hanya mencatat 120 unit pelat lama, padahal masih ada 40 unit di lini rakit (WIP) dan 160 unit dalam pesanan terbuka (open PO) yang siap dikirim pemasok—total terekspos $Q_{exp} = 320$ unit. Latihan: Sebutkan dua titik stok yang paling sering terlupa dihitung ketika sebuah perubahan diputuskan tergesa-gesa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit stok fisik akuntansi tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan biaya stok pada analisis dampak RFC di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa sisa stok di rak gudang bahan baku lalu terkejut ketika truk pemasok datang mengirim ratusan unit versi lama minggu berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Empat Opsi Disposisi: Pakai Habis, Kerjakan Ulang, Buang, atau Alihkan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kerangka pilihan standar untuk mengelola nasib komponen lama secara ekonomis dan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih opsi disposisi paling tepat untuk setiap kategori perubahan dan kondisi stok.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>Use-As-Is</em> (pakai habis untuk perubahan non-kritis), <em>Rework</em> (modifikasi agar sesuai revisi baru), <em>Scrap</em> (buang/daur ulang), dan <em>Return/Repurpose</em> (kembalikan ke pemasok atau alihkan ke layanan suku cadang/varian lain).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Disposition code</em>; <em>use-as-is</em>; <em>rework specification</em>; nilai sisa daur ulang (<em>salvage value</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hierarki keputusan berbasis keselamatan dulu, lalu ekonomi: jika perubahan menyangkut keselamatan/hukum, <em>Use-As-Is</em> DILARANG. Selain itu, bandingkan biaya <em>Rework</em> terhadap kerugian bersih <em>Scrap</em> [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 320 pelat penutup lama karena perubahan kosmetik lubang ventilasi dapat dipilih <em>Use-As-Is</em> (pakai habis); jika perubahan diperlukan karena ukuran lubang salah dan tidak pas, tim harus membandingkan biaya pengerjaan ulang versus pembuangan. Latihan: Tentukan opsi disposisi yang paling masuk akal dan aman untuk komponen penutup plastik yang retak saat uji jatuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan limbah berbahaya akibat pemusnahan komponen elektronik/kimia berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi isi wajib dari kolom 'Disposisi Stok' pada keputusan RFC di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memutuskan membuang seluruh stok lama ke tempat sampah sebelum memeriksa apakah dapat dikerjakan ulang atau dialihkan ke suku cadang produk lama.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Titik Impas Ekonomi: Rework vs Scrap</h3></summary>
  <p><strong>Catatan:</strong> Memberikan perhitungan kuantitatif sederhana untuk mendukung keputusan disposisi di rapat CCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung total biaya <em>Rework</em>, biaya bersih <em>Scrap</em>, dan batas impas biaya pengerjaan ulang per unit.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya <em>Scrap</em> bersih: $C_{scrap} = Q (c_{unit} - c_{salvage})$; biaya <em>Rework</em>: $C_{rework} = Q \cdot c_{rw}$; batas impas biaya rework per unit: $c_{rw,BE} = c_{unit} - c_{salvage}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q$ jumlah unit terdampak; $c_{unit}$ harga beli/biaya pokok per unit; $c_{salvage}$ nilai sisa jual besi/material bekas; $c_{rw}$ biaya pengerjaan ulang + inspeksi ulang per unit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $C_{scrap}$ dan $C_{rework}$; (2) pastikan secara teknis hasil <em>Rework</em> memenuhi standar mutu dan keselamatan setara barang baru; (3) pilih opsi berbiaya lebih rendah jika mutu keduanya setara [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $Q = 320$ unit komponen berharga Rp45,000/unit dengan nilai jual sisa besi Rp6,000/unit dan biaya rework Rp14,000/unit: $C_{scrap} = \text{Rp}12,480,000$, $C_{rework} = \text{Rp}4,480,000$, sehingga <em>Rework</em> menghemat Rp8,000,000 (terverifikasi Python). Batas impas rework ialah Rp39,000/unit. Latihan: Tentukan keputusan bila biaya rework ternyata naik menjadi Rp42.000/unit karena perlu pengiriman ulang ke pemasok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan biaya tak berwujud seperti risiko keterlambatan pengiriman pelanggan bila <em>Rework</em> memakan waktu terlalu lama.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kalkulasi ekonomi dampak RFC pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan biaya rework hanya dengan harga beli baru sambil lupa memperhitungkan nilai jual sisa material bekas (<em>salvage</em>) dan biaya inspeksi ulang.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun Rencana Habiskan Stok (Run-Out Plan)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur ritme konsumsi komponen lama hingga tepat habis saat tanggal berlaku komponen baru siap masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung perkiraan tanggal habis stok (<em>cut-over date</em>) dan menyusun instruksi gudang.</p>
  <h4>Poin bahasan</h4>
  <p>Perkiraan laju pakai harian/mingguan; penghentian sementara PO komponen lama; pemesanan awal komponen baru; verifikasi kesesuaian tanggal terima pemasok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Run-out date</em> ($T_{habis} = \frac{Q_{lama}}{r_{pakai}}$); <em>buffer</em> peralihan; status stok <em>Phase-Out</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $T_{habis}$ menggunakan laju pemakaian rata-rata terkonfirmasi (termasuk toleransi fluktuasi pesanan). Jadwalkan kedatangan komponen revisi baru sedikit sebelum $T_{habis}$ namun pisahkan lokasi raknya (tanda kuning: 'JANGAN DIPAKAI SEBELUM STOK LAMA HABIS') [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Stok lama 180 unit dengan laju pakai 30 unit/minggu akan habis dalam 6 minggu; pesanan komponen revisi baru dijadwalkan tiba di minggu ke-5 di area karantina terpisah agar tidak terjadi henti produksi maupun salah campur. Latihan: Hitung minggu habis stok jika permintaan mendadak turun menjadi 20 unit/minggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan algoritma perencanaan kebutuhan material MRP otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan penyelarasan tanggal berlaku lintas varian pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sistem pembelian otomatis terus memesan ulang komponen lama selama masa <em>run-out</em>.</p>
  </details>
  <details>
  <summary><h3>E. Kontrol Fisik dan Instruksi Rework Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa komponen yang sedang dikerjakan ulang tidak tercampur dengan barang bagus maupun rusak total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun aturan pelabelan dan inspeksi untuk eksekusi disposisi stok di lantai produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Instruksi kerja <em>Rework</em> tertulis (alat, dimensi target, batas toleransi); pemisahan area fisik (<em>hold tag</em>); inspeksi 100% pasca-rework sebelum kembali ke gudang aktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Rework Traveler</em>; label status warna (kuning = tahan/rework, merah = scrap, hijau = lulus).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap batch <em>Rework</em> wajib disertai lembar kerja singkat berisi: nomor RFC, jumlah masuk, jumlah lulus inspeksi akhir, jumlah gagal/dibuang, serta tanda tangan petugas inspeksi mutu [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 320 pelat yang diperbesar lubang bautnya wajib ditempeli kartu kuning <em>REWORK — RFC-2026-031</em>, diperiksa diameter lubangnya dengan pin gauge, lalu baru dipindahkan ke rak hijau setelah lolos 100%. Latihan: Identifikasi risiko terbesar jika barang hasil rework langsung dikembalikan ke rak stok umum tanpa inspeksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengelasan atau pemesinan perbaikan fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi protokol penelusuran lot pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan pengerjaan ulang komponen tanpa mencatat berapa unit yang gagal selama proses dan terpaksa dibuang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Perubahan Regulasi sebagai Pemicu Terjadwal (Sekilas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan secara ringkas bagaimana perubahan regulasi keselamatan, lingkungan, atau standar nasional menjadi pemicu perubahan produk yang harus dijadwalkan sejak jauh hari.</p>
  <details>
  <summary><h3>A. Membedakan Perubahan Regulasi Wajib dari Rekomendasi Sukarela</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak kepatuhan hukum ketika standar wajib diperbarui dengan masa transisi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali perbedaan status regulasi wajib dan standar sukarela sebagai pemicu RFC.</p>
  <h4>Poin bahasan</h4>
  <p>Regulasi wajib pemerintah (mis. SNI wajib, batas emisi, keselamatan listrik, pembatasan bahan berbahaya) vs standar industri sukarela; arti <em>effective date</em> dan <em>grace period</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Mandatory regulation</em>; <em>grace period</em> (masa transisi); <em>compliance deadline</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat setiap regulasi relevan beserta tanggal berlaku dan masa transisinya di dalam basis desain produk. Perlakukan tenggat regulasi wajib sebagai tanggal mati tetap (<em>hard deadline</em>) yang memicu proyek RFC mundur ke belakang (<em>backward scheduling</em>) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perubahan aturan pelabelan efisiensi energi atau pembatasan jenis cat bertimbal dengan masa transisi 18 bulan memicu RFC terjadwal pada bulan ke-1 agar stok lama sempat dihabiskan sebelum batas akhir. Latihan: Tentukan perbedaan prioritas antara pembaruan standar keselamatan listrik wajib dan perubahan panduan estetika industri.</p>
  <h4>Batas Cakupan</h4>
  <p>Disajikan pada tingkat pengantar manajemen perubahan; tafsir hukum detail setiap regulasi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemicu sah perubahan pada Bab 4 dan basis desain pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aturan baru hanya berlaku untuk produk yang dirancang baru sambil lupa bahwa produk lama yang masih diproduksi juga wajib patuh saat masa transisi habis.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Mundur Jadwal RFC dari Tenggat Berlaku Regulasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun linimasa mundur agar desain, uji laboratorium eksternal, perubahan perkakas, dan habisnya stok selesai tepat waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun jadwal mundur sederhana untuk perubahan produk yang dipicu regulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Titik mundur dari tenggat berlaku: distribusi/habis stok (2–3 bulan), produksi & inspeksi awal (1–2 bulan), uji sertifikasi laboratorium pihak ketiga (1–3 bulan), revisi desain & RFC (1–2 bulan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Backward compliance schedule</em>; waktu tunggu laboratorium uji; batas produksi terakhir desain lama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus sederhana: $T_{mulai\ RFC} = T_{wajib} - (T_{uji} + T_{perkakas} + T_{produksi} + T_{buffer})$. Sisihkan penyangga (<em>buffer</em>) minimal 15–20% dari total waktu tunggu untuk mengantisipasi kegagalan uji pertama di laboratorium eksternal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika regulasi wajib berlaku bulan ke-12, uji laboratorium memakan 3 bulan, ubah perkakas 2 bulan, peralihan produksi 2 bulan, dan penyangga 1 bulan, maka desain ulang dan RFC wajib dimulai paling lambat bulan ke-4. Latihan: Hitung bulan paling lambat pengajuan RFC bila masa tunggu laboratorium uji ternyata memanjang menjadi 4 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Durasi uji sangat bervariasi tergantung jenis produk dan lembaga penguji.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengelolaan perubahan regulasi dengan rencana habiskan stok Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru mengajukan perubahan desain 30 hari sebelum tenggat regulasi berlaku padahal antrean uji laboratorium saja memakan 2 bulan.</p>
  </details>
  <details>
  <summary><h3>C. Dampak pada Stok Lama dan Pelabelan Produk di Gudang</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nasib unit yang sudah terlanjur diproduksi sebelum tanggal wajib berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memeriksa ketentuan transisi apakah stok lama masih boleh dijual (<em>sell-through</em>) atau wajib ditarik/diperbarui.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan tanggal produksi vs tanggal penjualan/distribusi; kewajiban pembaruan label, buku panduan, atau sertifikat kesesuaian; pemisahan stok pra- dan pasca-regulasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Sell-through provision</em>; <em>label compliance update</em>; pencatatan batas nomor seri patuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan dokumen produk membedakan secara tegas nomor seri unit terakhir versi pra-regulasi dan nomor seri pertama versi patuh regulasi baru. Simpan salinan sertifikat uji versi baru bersama register revisi induk [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah peralatan dapur listrik diberi penandaan kode batch baru pada pelat nama begitu memenuhi edisi terbaru regulasi insulasi ganda, sehingga gudang dapat memisahkan kiriman sesuai aturan. Latihan: Sebutkan 2 dokumen di luar gambar mekanik yang ikut berubah ketika nomor standar pada pelat nama produk diperbarui.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur hukum kepabeanan atau izin impor/ekspor lintas negara.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan disiplin pelacakan nomor seri (Bab 9) dan arsip paket rilis (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbarui komponen internal sesuai regulasi baru namun lupa memperbarui teks standar dan simbol pada label badan produk serta buku manual.</p>
  </details>
  <details>
  <summary><h3>D. Menyaring Dampak Lintas Portofolio Produk Secara Serentak</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi semua lini produk perusahaan yang terimbas oleh satu perubahan aturan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan matriks keterdampakkan regulasi untuk mencegah ada produk lama yang terlewat.</p>
  <h4>Poin bahasan</h4>
  <p>Inventarisasi produk aktif berdasarkan kategori fungsi dan bahan; pengelompokan prioritas (dampak tinggi/volume besar lebih dulu); penunjukan satu koordinator perubahan lintas lini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Regulatory impact matrix</em>; pendekatan <em>grouped RFC</em> untuk produk serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika satu perubahan regulasi menyentuh 5 produk berbeda (mis. penggantian jenis plastik pelindung), buat satu paket referensi utama berisi interpretasi aturan dan bahan pengganti terverifikasi, lalu pecah menjadi RFC spesifik per nomor produk agar status masing-masing mudah dilacak [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembatasan satu jenis bahan pengawet karet menyentuh 4 model mesin cuci perusahaan; satu kajian bahan bersama menghemat waktu uji awal sebelum masing-masing model mengeksekusi RFC sendiri. Latihan: Susun tabel sederhana 3 produk untuk menandai mana yang paling mendesak dievaluasi saat batas kebisingan diturunkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai kerangka dasar; sistem pemantauan regulasi otomatis berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan penanganan komponen bersama lintas varian di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbarui produk unggulan terbaru saja hingga produk lama yang masih aktif terjual tetap melanggar regulasi baru.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Pengantar Perubahan Regulasi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas kompetensi buku manajemen perubahan mekanikal dibanding buku regulasi/sertifikasi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali kapan tim desain harus melibatkan spesialis kepatuhan atau konsultan hukum regulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Peran insinyur desain (mengeksekusi RFC teknis dan menjaga bukti ketertelusuran) vs peran spesialis regulasi (menafsirkan pasal hukum dan mengelola pendaftaran otoritas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Compliance boundary</em>; rujukan ke sumber primer resmi pemerintah/badan standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan kehati-hatian: setiap kali ada ketidakpastian penafsiran pasal hukum atau klaim keselamatan produk, tahan persetujuan perubahan hingga ada verifikasi tertulis dari pejabat regulasi resmi atau lembaga sertifikasi berwenang [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim mekanikal mampu memperbarui penutup pelindung jari sesuai dimensi jarak aman standar, namun verifikasi akhir apakah produk wajib didaftarkan ulang ke lembaga sertifikasi nasional ditangani oleh koordinator kepatuhan. Latihan: Tentukan dua pertanyaan regulasi yang harus diteruskan ke spesialis eksternal dibanding dijawab sendiri oleh tim desain.</p>
  <h4>Batas Cakupan</h4>
  <p>Buku ini hanya membahas aspek manajemen perubahan terjadwal secara sekilas; bukan buku tafsir hukum atau panduan sertifikasi produk.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup sudut pandang pemicu eksternal sebelum masuk ke siklus akhir produk pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan aturan keselamatan hukum hanya dari ringkasan blog tidak resmi tanpa membaca dokumen standar primer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Mengaudit Satu Paket Rilis Lama untuk Melatih Penilai Gerbang Baru</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi panduan lokakarya praktis untuk mengaudit satu paket rilis historis sebagai metode efektif melatih ketajaman insinyur penilai gerbang baru.</p>
  <details>
  <summary><h3>A. Memilih Paket Rilis Historis yang Tepat untuk Pelatihan</h3></summary>
  <p><strong>Catatan:</strong> Memilih kasus belajar dari arsip internal perusahaan yang kaya pelajaran teknis tetapi tidak terlalu kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyeleksi satu paket rilis lama yang paling efektif melatih ketelitian peninjau baru.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria pemilihan: jumlah komponen sedang (10–25 part), memiliki minimal 2–4 RFC pasca-rilis yang nyata, serta dokumentasi awal masih lengkap (belum hilang).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Training baseline package</em>; kasus berisiko representatif; penyamaran data sensitif bila perlu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih paket produk berumur 1–3 tahun yang pernah lulus rilis lalu mengalami perbaikan lapangan atau perubahan produksi nyata. Hindari memilih produk yang terlalu sederhana (tanpa masalah) atau terlalu besar (membuat peserta kewalahan) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paket kotak roda gigi versi generasi pertama memiliki 16 gambar, 1 BOM, dan riwayat 3 RFC (kebocoran tutup, baut kendor, dan konflik revisi paking), sehingga ideal untuk latihan 90 menit. Latihan: Sebutkan 3 kriteria paket proyek lama yang cocok dijadikan materi latihan peninjau baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan data arsip historis untuk simulasi pelatihan tanpa mengubah dokumen rilis aktif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan kembali seluruh prinsip evaluasi dari Bab 3, Bab 6, Bab 7, dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan proyek paling kacau yang dokumennya sendiri tidak lengkap sehingga peserta hanya bingung alih-alih belajar.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Panduan Kunci Jawaban (Rubrik Audit Latihan)</h3></summary>
  <p><strong>Catatan:</strong> Membantu mentor mengevaluasi hasil temuan penilai baru secara objektif dan konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membuat rubrik pemeriksaan paket rilis lama dengan bobot keparahan temuan.</p>
  <h4>Poin bahasan</h4>
  <p>Empat kelompok temuan rubrik: administrasi & kontrol revisi, ketidaksesuaian antar-gambar/BOM, kelengkapan bukti uji/RTM, dan risiko manufaktur/keselamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Calibration rubric</em>; tingkat deteksi temuan kritis (<em>recall</em> penilai).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai hasil audit latihan berdasarkan kemampuan peserta menemukan temuan kritis/mayor yang benar-benar penting (bukan sekadar banyaknya komentar ejaan). Hitung tingkat kepatuhan paket rilis: $RPC = \frac{N_{lulus}}{N_{periksa}} \times 100\%$ sebagai latihan kuantitatif [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari $N_{periksa} = 25$ butir daftar periksa paket rilis lama, 22 butir terpenuhi sehingga $RPC = 88.0\%$ (terverifikasi Python), sedangkan 3 butir gagal mencakup kecocokan revisi uji dan tanda tangan mutu. Latihan: Beri bobot prioritas (Kritis/Mayor/Minor) untuk tiga temuan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka $RPC$ di latihan berfungsi untuk melatih kepekaan, bukan menilai prestasi individu secara kaku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar penilaian bersama sebelum penilai baru diterjunkan pada rapat CDR/PRR nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah total komentar sebagai ukuran kehebatan penilai baru padahal komentarnya didominasi koreksi tata letak.</p>
  </details>
  <details>
  <summary><h3>C. Pelaksanaan Sesi Audit Buta Berdurasi 60–90 Menit</h3></summary>
  <p><strong>Catatan:</strong> Mengatur langkah pelaksanaan simulasi agar peserta benar-benar berpikir kritis tanpa terpengaruh kunci jawaban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memfasilitasi simulasi audit paket rilis secara terstruktur bagi 1–4 penilai baru.</p>
  <h4>Poin bahasan</h4>
  <p>Pembagian sesi: pengenalan konteks tanpa riwayat RFC (10 menit), pemeriksaan paket mandiri (45 menit), diskusi temuan bersama mentor & pembukaan riwayat RFC asli (25 menit), refleksi perbaikan daftar periksa (10 menit).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Blind review exercise</em>; <em>debriefing</em> berbasis bukti; umpan balik konstruktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan peserta hanya menerima berkas kondisi awal saat rapat gerbang berlangsung dulu. Baru setelah peserta menyerahkan daftar temuan tertulisnya, mentor membuka dokumen RFC yang terjadi sesudah rilis untuk membandingkan hasil [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peserta menemukan sendiri bahwa panjang ulir baut penutup terlalu pendek hanya dengan mencocokkan dua gambar rakitan, sementara ia melewatkan risiko penyusutan segel karet—hal ini menjadi bahan diskusi yang membekas. Latihan: Susun instruksi satu halaman untuk sesi audit buta bagi seorang insinyur mekanikal junior.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode ini untuk pelatihan teknis internal; tidak menggantikan program magang K3 atau sertifikasi formal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep peninjau independen yang dibahas pada Bab 1 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menceritakan di awal sesi masalah apa saja yang dulu terjadi sehingga melatih menghafal, bukan melatih memeriksa.</p>
  </details>
  <details>
  <summary><h3>D. Menulis Umpan Balik Temuan yang Objektif dan Konstruktif</h3></summary>
  <p><strong>Catatan:</strong> Melatih penilai baru menyampaikan kritik teknis yang fokus pada bukti desain, bukan menyerang perancang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengubah kritik bernada emosional atau kabur menjadi laporan temuan yang profesional dan dapat ditindaklanjuti.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur kalimat temuan: <code>[Lokasi/ID dokumen] + [Fakta yang ditemukan] + [Risiko/standar yang dilanggar] + [Pertanyaan/aksi verifikasi]</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Evidence-based finding</em>; pemisahan fakta dari opini pribadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Larang kalimat menuduh seperti 'gambar ini ceroboh'; ganti dengan rujukan fakta: 'Pada <code>HSG-001 Rev B</code> zona D3, diameter lubang $\varnothing 8\text{ mm}$ tidak cocok dengan baut M10 pada <code>BOM-GBX Rev B</code>; mohon konfirmasi ukuran sebelum rilis.' [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan temuan yang konstruktif mempercepat respons perancang untuk langsung merevisi dalam 1 jam alih-alih memicu perdebatan defensif di rapat gerbang. Latihan: Tulis ulang dua kalimat kritik tajam tentang gambar kotor dan toleransi tak realistis menjadi temuan profesional.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada etika komunikasi teknis dalam tinjauan desain.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu penulisan daftar tindakan yang terukur pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyampaikan komentar 'desainnya aneh dan tidak enak dilihat' tanpa menunjuk dimensi, fungsi, atau bukti risiko apa pun.</p>
  </details>
  <details>
  <summary><h3>E. Memperbarui Daftar Periksa Perusahaan dari Hasil Pelatihan</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan setiap sesi pelatihan sekaligus sebagai kesempatan menambal celah daftar periksa resmi tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menangkap pelajaran baru dari hasil diskusi audit untuk memperkaya daftar periksa gerbang.</p>
  <h4>Poin bahasan</h4>
  <p>Penambahan butir cek spesifik atas cacat yang dulu lolos; penghapusan butir usang; pencatatan pemilik pemeliharaan daftar periksa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Living checklist</em>; pembaruan berkala pasca-pelatihan; kendali versi daftar periksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali simulasi mengungkap satu pola kesalahan yang belum tertangkap di daftar periksa standar, usulkan penambahan satu pertanyaan tajam baru (jangan menambah 10 halaman) agar daftar periksa tetap ringkas namun makin akurat [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari latihan paket lama, tim menambahkan satu baris permanen di daftar periksa CDR: 'Apakah nomor revisi pada laporan uji sama dengan nomor revisi gambar rilis terakhir?'. Latihan: Rumuskan satu pertanyaan daftar periksa baru berdasarkan pengalaman kesalahan desain yang pernah Anda alami.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperbolehkan daftar periksa tumbuh liar tanpa pemangkasan butir yang sudah tidak relevan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga relevansi sistem gerbang yang dibahas sejak Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah daftar periksa menjadi sangat panjang (100+ baris) hingga peserta hanya mencentang otomatis tanpa membacanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Keputusan Menghentikan Produk dan Dukungan Suku Cadang (EOL)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas keputusan penghentian produk (End-of-Life / EOL) sebagai perubahan terakhir dalam siklus hidup produk, lengkap dengan perhitungan pemesanan terakhir suku cadang (Last-Time Buy).</p>
  <details>
  <summary><h3>A. EOL sebagai Perubahan Besar Terakhir dalam Siklus Hidup</h3></summary>
  <p><strong>Catatan:</strong> Memperlakukan penghentian produksi sebuah produk dengan disiplin kontrol perubahan yang setara peluncuran atau revisi besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali pemicu penghentian produk dan mengoordinasikan keputusan EOL melalui CCB.</p>
  <h4>Poin bahasan</h4>
  <p>Pemicu EOL: penurunan permintaan, komponen utama pemasok dihentikan (obsolescence), regulasi baru tak ekonomis dipenuhi, atau penggantian generasi baru; proses pengajuan RFC penghentian produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EOL (<em>End-of-Life</em>); <em>End-of-Production</em> (EOP); <em>End-of-Support</em> (EOS) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan tiga tanggal penting: (1) tanggal pengumuman ke pelanggan & pemasok; (2) tanggal produksi terakhir (EOP); (3) tanggal berakhirnya dukungan suku cadang & garansi (EOS). Putusan EOL wajib mencantumkan ketiga tanggal ini secara jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin pengaduk generasi ke-2 diumumkan berhenti diproduksi (EOP) pada 31 Desember 2027, tetapi dukungan suku cadang aus (bantalan, segel, sakelar) tetap dijamin hingga 31 Desember 2032 (EOS, masa dukungan 5 tahun). Latihan: Tentukan tiga pihak internal yang wajib menandatangani RFC penghentian produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi pemasaran pengalihan pelanggan ke produk pesaing atau penjualan aset pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rantai siklus hidup konfigurasi dari konsep (Bab 2) hingga disposisi akhir (ISO 10007:2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan produk secara mendadak tanpa memberitahu tim purnajual sehingga perusahaan tidak memiliki cadangan suku cadang saat klaim garansi masih berjalan.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Pemesanan Terakhir Suku Cadang (Last-Time Buy / LTB)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus praktis untuk menentukan berapa banyak komponen khusus yang harus dibeli terakhir kali sebelum cetakan atau pemasok berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung jumlah pemesanan terakhir (<em>Last-Time Buy</em>) suku cadang untuk menutup masa dukungan purnajual.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan tahunan suku cadang ($d_s$), lama masa dukungan ($Y_s$), faktor pengaman cadangan ($f_{safe}$), dan stok komponen tersedia saat ini ($S_{awal}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$LTB = \lceil d_s \cdot Y_s \cdot f_{safe} - S_{awal} \rceil$, dengan $LTB \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $LTB$ secara terpisah untuk komponen kritis yang tidak tersedia bebas di pasaran (komponen kustom atau cetakan khusus). Jika $d_s \cdot Y_s \cdot f_{safe} \le S_{awal}$, maka tidak perlu pembelian tambahan ($LTB = 0$) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk roda gigi khusus dengan kebutuhan layanan $d_s = 180$ unit/tahun, masa dukungan $Y_s = 5$ tahun, faktor pengaman $f_{safe} = 1.15$, dan stok tersedia $S_{awal} = 140$ unit: $LTB = \lceil 180 \times 5 \times 1.15 - 140 \rceil = 895$ unit (terverifikasi Python). Latihan: Hitung ulang $LTB$ bila faktor pengaman dinaikkan ke 1,25 untuk menghindari risiko kehabisan stok.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ini mengasumsikan laju permintaan suku cadang rata-rata konstan; untuk produk berumur sangat panjang dengan laju rusak menurun, sesuaikan menggunakan data kegagalan lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perencanaan inventaris dan perubahan pemasok dari Bab 16–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan estimasi kebutuhan suku cadang komponen khusus dengan baut standar yang bisa dibeli kapan saja di toko teknik.</p>
  </details>
  <details>
  <summary><h3>C. Keputusan Menyimpan atau Membuang Cetakan, Jig, dan Alat Bantu</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pembuangan dini cetakan mahal sebelum masa dukungan berakhir, sekaligus tidak menimbun besi tua tak terpakai selamanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan jadwal disposisi perkakas khusus setelah tanggal EOP.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi tiga opsi perkakas: simpan aktif untuk batch suku cadang, simpan beku (dilapisi pelindung karat), atau musnahkan/jual sisa setelah EOS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Tooling preservation</em>; <em>asset disposition authorization</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan memusnahkan cetakan atau jig utama sebelum stok $LTB$ selesai diproduksi dan lulus inspeksi penerimaan penuh. Catat lokasi penyimpanan serta kondisi fisik terakhir perkakas dalam dokumen penutupan EOL [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cetakan injeksi penutup motor yang masih punya potensi permintaan servis diberi pelapis anti-karat dan disimpan 3 tahun setelah EOP; setelah masa EOS tercapai, cetakan diusulkan untuk dimusnahkan dengan berita acara. Latihan: Sebutkan dua risiko jika cetakan langsung dijual sebagai besi tua tepat di hari pengumuman penghentian produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas valuasi akuntansi penyusutan aset tetap perkakas.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan artefak produksi turunan yang dibahas pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan perkakas di gudang lembap tanpa pelapis karat sehingga saat dibutuhkan membuat suku cadang darurat 2 tahun kemudian, permukaannya sudah rusak.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Arsip Gambar Final (As-Built) untuk Kebutuhan Suku Cadang</h3></summary>
  <p><strong>Catatan:</strong> Menjamin paket gambar revisi terakhir dan data pengujian produk yang dihentikan tetap utuh hingga melewati masa EOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun paket arsip pembekuan akhir (<em>Final Release Archive</em>) untuk produk yang dihentikan.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar isi arsip final: gambar kerja revisi terakhir, BOM produksi & BOM suku cadang, daftar pemasok historis, spesifikasi material pengganti potensial, dan sertifikat uji keselamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Final Baseline Archive</em>; status dokumen <em>Inactive / Support Only</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Satukan paket arsip akhir dalam satu folder baca-saja berlabel jelas (mis. <code>PROD_EOL_2027_SUPPORT_ONLY</code>). Pastikan minimal dua orang dalam organisasi mengetahui lokasi dan kata sandi akses arsip tersebut [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika seorang pelanggan industri memesan kembali poros pengganti 4 tahun setelah produk berhenti produksi, teknisi membuka arsip final <code>REV C</code> lengkap dengan toleransi dan perlakuan panas sehingga bengkel lokal dapat memproduksinya kembali dengan aman. Latihan: Susun daftar 5 berkas wajib di dalam paket arsip EOL.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknologi penyimpanan pita magnetik atau pengarsipan awan jangka sangat panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kebutuhan pemisahan arsip aktif dan historis pada Bab 10 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap produk sudah tidak dijual lagi lalu membersihkan/menghapus seluruh folder gambar lamanya demi menghemat ruang penyimpanan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Penutupan Resmi Siklus Hidup Produk</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan penutup administratif yang rapi sehingga tidak ada sisa kewajiban menggantung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memverifikasi kelengkapan penutupan EOL sebelum proyek resmi dinyatakan berakhir.</p>
  <h4>Poin bahasan</h4>
  <p>Surat pemberitahuan resmi ke pemasok & layanan pelanggan; konfirmasi stok $LTB$ aman di gudang; perubahan status di register induk; pengarsipan laporan pasca-siklus (<em>post-mortem</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>EOL closure checklist</em>; penandaan register <em>Discontinued</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan keempat area—Pemasok, Gudang, Purnajual, dan Rekayasa—menandatangani daftar periksa penutupan EOL sebelum status di register revisi induk diubah menjadi <em>Discontinued (Support Only)</em> [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu minggu setelah pengiriman batch terakhir, proyek EOL selesai ditutup dengan arsip final lengkap, catatan stok 895 roda gigi di rak purnajual, dan ringkasan 5 pelajaran desain untuk proyek generasi berikutnya. Latihan: Tambahkan satu butir penutupan khusus bila produk memiliki sisa bahan kimia pelapis di gudang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kewajiban lingkungan daur ulang limbah elektronik akhir pakai pelanggan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus penuh pengembangan produk dari Bab 1 sampai Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup proyek tanpa menulis ringkasan pelajaran desain sehingga tim generasi berikutnya mengulangi kesalahan serupa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Batas Manajemen Perubahan Kertas untuk Organisasi Multi-Pabrik (Sekilas)</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengajak pembaca memahami secara jujur kapan pengelolaan spreadsheet, formulir PDF, dan tanda tangan manual mencapai batasnya—dan tanda apa yang menandakan perlunya beralih ke sistem PDM/PLM terotomasi (merujuk Buku 24).</p>
  <details>
  <summary><h3>A. Gejala Kelelahan Sistem Manual (Spreadsheets & Email)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tanda-tanda operasional bahwa manajemen perubahan berbasis dokumen lepas mulai menjadi beban risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi lima gejala kuantitatif maupun kualitatif saat sistem kertas/spreadsheet mulai gagal mengimbangi skala operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah produk aktif dan revisi bulanan yang membesar; kesalahan ganda akibat salin-tempel ID antar-spreadsheet; waktu tunggu tanda tangan fisik memanjang; keterlambatan sinkronisasi revisi antar-lokasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Manual CM ceiling</em>; kesalahan sinkronisasi (<em>sync drift</em>); beban administratif rekayasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau indikator peringatan dini: jika tim memiliki $> 30$ RFC/bulan, $> 2$ lokasi pabrik berbeda, atau muncul $> 2$ kasus salah produksi akibat dokumen tak sinkron dalam satu kuartal, maka sistem manual berada di batas rawan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah perusahaan yang tumbuh dari 1 bengkel menjadi 3 pabrik mengalami kesulitan karena masing-masing pabrik menyimpan salinan spreadsheet register revisi sendiri yang diperbarui seminggu sekali lewat email. Latihan: Nilai sistem manajemen dokumen Anda saat ini berdasarkan tiga gejala kelelahan manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan evaluasi batas skala secara sekilas; bukan perbandingan merek software komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan disiplin manual buku ini dengan kebutuhan otomasi yang dibahas pada Buku 24.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membeli perangkat lunak mahal saat tim baru memiliki 2 insinyur tanpa pernah merapikan disiplin proses dasarnya dulu.</p>
  </details>
  <details>
  <summary><h3>B. Tantangan Sinkronisasi Multi-Pabrik dan Zona Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pengiriman lampiran PDF manual tidak cukup untuk pabrik yang beroperasi serentak di beberapa kota atau negara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali tiga risiko utama pengendalian perubahan lintas pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan tanggal berlaku akibat stok lokal berbeda; ketidaksamaan versi instruksi kerja dan gambar lokal; kesulitan melacak konfirmasi penarikan gambar lama di lokasi jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Multi-site configuration drift</em>; <em>local effectivity</em>; <em>audit visibility gap</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam operasi multi-pabrik, pisahkan secara tegas antara 'Induk Desain Global' (dikendalikan satu pusat rekayasa) dan 'Status Efektivitas Lokal' (kapan masing-masing pabrik mulai menerapkan revisi tersebut sesuai stok lokalnya) [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pabrik A sudah menghabiskan stok lama dan beralih ke <code>Rev B</code> di bulan Maret, sementara Pabrik B baru beralih di bulan Mei; tanpa register status per pabrik, laporan klaim garansi mencampuradukkan kedua lokasi. Latihan: Rancang satu tabel ringkas 3 kolom tambahan yang dibutuhkan bila satu gambar yang sama dipakai di dua pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola manajemen konfigurasi enterprise multi-nasional secara penuh berada di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep penarikan gambar (Bab 10) dan tanggal berlaku (Bab 16) ke konteks lebih dari satu lokasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh pabrik pasti berpindah ke revisi baru di jam dan hari yang sama tanpa memverifikasi stok masing-masing lokasi.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Disiplin Proses Wajib Matang Sebelum Otomasi PDM/PLM</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan prinsip klasik rekayasa sistem: mengotomatisasi proses yang kacau hanya mempercepat lahirnya kekacauan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merumuskan empat prasyarat proses yang wajib beres sebelum organisasi beralih ke sistem PDM/PLM.</p>
  <h4>Poin bahasan</h4>
  <p>Penomoran part dan revisi sudah baku; definisi kelas perubahan dan kewenangan CCB sudah jelas; aturan FFF (revisi vs nomor part baru) sudah konsisten; kebiasaan pengisian bukti RFC sudah jalan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Process-first automation</em>; migrasi data kotor (<em>garbage in, garbage out</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji kesiapan pra-migrasi: jika 4 aturan dasar (skema nomor, matriks CCB, aturan FFF, dan register bersih tanpa duplikat) belum berjalan konsisten secara manual selama minimal 2 kuartal, rapikan prosesnya terlebih dahulu sebelum memasang perangkat lunak PDM/PLM [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tim memasang sistem PDM mahal tetapi gagal memanfaatkannya karena para insinyur masih belum sepakat kapan harus membuat nomor part baru vs naik revisi. Latihan: Periksa satu syarat proses yang paling lemah di tim Anda dan tentukan perbaikan sederhana yang bisa dimulai minggu depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan panduan implementasi teknis server, API, atau migrasi basis data PDM/PLM (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Berperan sebagai jembatan penutup ke Buku 24 (Konstruksi dan Perancangan Mekanikal).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan perangkat lunak PDM/PLM otomatis menyelesaikan konflik wewenang manusia tanpa aturan CCB yang tegas.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Transisi Bertahap dari Manual ke Terotomasi</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peta jalan realistis untuk meningkatkan sistem tanpa menghentikan operasional produksi harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang tiga tahap peningkatan kapasitas manajemen perubahan sesuai pertumbuhan organisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 1 (Dokumen rapi & register tunggal untuk 1 tim); Tahap 2 (Formulir digital & persetujuan elektronik ringan untuk 1 pabrik); Tahap 3 (Sistem PDM/PLM penuh terhubung ERP untuk multi-pabrik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Maturity ladder</em>; transisi tanpa gangguan produksi (<em>zero-disruption rollout</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai proyek percontohan otomasi hanya pada satu lini produk baru (<em>greenfield</em>) sebelum memindahkan seluruh arsip produk lama secara bertahap berdasarkan prioritas penjualan aktif [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim berukuran 10 insinyur melompat dari Tahap 1 ke Tahap 2 dengan mengadopsi formulir tiket RFC daring sederhana yang otomatis mencatat cap tanggal transisi status tanpa langsung memindahkan ribuan gambar arsip lama. Latihan: Tentukan posisi tahap kematangan organisasi Anda saat ini dan satu langkah peningkatan paling masuk akal dalam 6 bulan ke depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup estimasi harga lisensi perangkat lunak komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan alur peningkatan kematangan proses dari Bab 1 hingga Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan seluruh produk aktif sekaligus ke sistem baru dalam satu akhir pekan tanpa masa uji coba paralel.</p>
  </details>
  <details>
  <summary><h3>E. Rujukan Batas ke Buku 24 dan Seri Pengujian Buku 67</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan peta batas tanggung jawab yang tegas agar pembaca tahu ke mana melangkah untuk topik lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan kebutuhan teknis lanjutan ke buku pendamping yang tepat dalam seri ini.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan cakupan Buku 69 (tata kelola gerbang, kewenangan CCB, alur keputusan RFC, RTM konsep, penarikan gambar, dan disiplin perubahan); batas ke Buku 24 (format/administrasi ECN, PDM/PLM, kontrol versi otomatis) dan Buku 67 (metode uji verifikasi/validasi & statistik keandalan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cross-book scope boundary</em>; peta seri rumpun Metodologi Perancangan Produk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel peta rujukan cepat 3 baris: butuh mengatur keputusan gerbang/RFC/CCB $\rightarrow$ Buku 69; butuh menjalankan format ECN, kontrol versi CAD otomatis, & PDM/PLM $\rightarrow$ Buku 24; butuh merancang uji dipercepat & statistik kelulusan $\rightarrow$ Buku 67 [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menghadapi sengketa apakah perubahan memerlukan uji ulang dipercepat Arrhenius, tim memakai matriks dampak Buku 69 untuk menandai tautan <em>Suspect</em>, lalu membuka Buku 67 untuk merancang jumlah sampel dan parameter uji. Latihan: Petakan tiga persoalan nyata tim Anda ke buku yang paling tepat (69, 24, atau 67).</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar rujukan silang berlaku untuk struktur seri <em>Stepping-Stone</em> bidang 02 Teknik Mesin saat penyusunan blueprint ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup menyeluruh dan peta orientasi antar-buku di dalam rumpun.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan aturan tata kelola keputusan dengan prosedur klik tombol perangkat lunak spesifik.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Tujuh Kebiasaan Utama Pengendali Perubahan Efektif</h3></summary>
  <p><strong>Catatan:</strong> Menutup blueprint dengan tujuh prinsip praktis yang mudah diingat untuk diterapkan sehari-hari di tim rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merangkum dan mengaudit kebiasaan harian tim desain berdasarkan tujuh prinsip inti buku ini.</p>
  <h4>Poin bahasan</h4>
  <p>Tujuh kebiasaan inti: (1) kunci kriteria keluar sebelum rapat; (2) putusan gerbang berbasis bukti bukan jadwal; (3) pisahkan pengusul dan penyetuju; (4) cek dampak antarmuka, BOM, dan stok sekaligus; (5) tarik salinan lama 1-ke-1; (6) simpan alasan 'mengapa' bersama ID silang; (7) evaluasi jalur darurat agar tak jadi kebiasaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Core discipline checklist</em>; budaya rekayasa tertelusur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tujuh kebiasaan ini sebagai evaluasi singkat tiap akhir kuartal (skor 1–5 per kebiasaan). Fokus memperbaiki satu kebiasaan terendah per kuartal secara konsisten [S3][S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tim pemula memulai kuartal pertama dengan skor rata-rata 2,2/5 karena lemah di penarikan gambar lama dan catatan alasan perubahan; dalam dua kuartal fokus, kesalahan salah revisi di bengkel turun menjadi nol. Latihan: Beri skor 1–5 pada ketujuh kebiasaan di atas untuk proyek terakhir yang pernah Anda kerjakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan sintesis praktis penutup; penerapan detail tetap merujuk pada subbab teknis terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup utuh dari seluruh 21 bab dan 106 subbab Blueprint Buku 69.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan semua tujuh kebiasaan secara berat hanya pada satu bulan pertama lalu kembali ke kebiasaan lama begitu jadwal mulai padat.</p>
  </details>
</details>

<h2>Daftar Pustaka &amp; Sumber Primer</h2>
<ul>
<li><strong>[S1]</strong> ISO (2015). <em>ISO 9001:2015 — Quality management systems — Requirements</em> (terutama klausa 8.3.4 <em>Design and development controls</em> dan 8.3.6 <em>Design and development changes</em>). International Organization for Standardization.</li>
<li><strong>[S2]</strong> ISO (2017). <em>ISO 10007:2017 — Quality management — Guidelines for configuration management</em> (edisi ke-3). International Organization for Standardization.</li>
<li><strong>[S3]</strong> ASME (2019). <em>ASME Y14.35-2019 — Revision of Engineering Drawings and Associated Documents</em>. American Society of Mechanical Engineers.</li>
<li><strong>[S4]</strong> NASA (2016). <em>NASA Systems Engineering Handbook</em>, NASA/SP-2016-6105 Rev 2 (bab 5 dan lampiran G mengenai PDR, CDR, TRR, dan PRR). National Aeronautics and Space Administration.</li>
<li><strong>[S5]</strong> Ulrich, K. T., Eppinger, S. D., &amp; Yang, M. C. (2020). <em>Product Design and Development</em> (ed. 7). McGraw-Hill Education.</li>
<li><strong>[S6]</strong> Pahl, G., Beitz, W., Feldhusen, J., &amp; Grote, K.-H. (2007). <em>Engineering Design: A Systematic Approach</em> (ed. 3). Springer.</li>
</ul>
