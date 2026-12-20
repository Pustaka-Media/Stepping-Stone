<h1>Data Governance: Katalog dan Lineage</h1>
<h2>Daftar Bab Buku 28</h2>
<p><strong>Batas Cakupan:</strong> Data governance (data catalog: DataHub, Amundsen; lineage; akses kontrol; GDPR, UU PDP Indonesia; data quality); aplikasi (enterprise, regulasi); aplikasi di Indonesia (perbankan, pemerintah). TIDAK membahas keamanan data (dibahas di Buku 13-18, rumpun Kriptografi Terapan dan Keamanan Data).</p>
<details>
<summary><h2>Bab 1: Fondasi Data Governance dan Nilai Strategis bagi Organisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan dasar tata kelola data modern: mengapa organisasi gagal memanfaatkan data tanpa kejelasan pemilik, definisi seragam, katalog, lineage, dan kepatuhan regulasi.</p>
<details>
<summary><h3>A. Apa Itu Data Governance dan Masalah yang Diselesaikannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan data governance (aturan, peran, dan akuntabilitas) dari data management (eksekusi teknis harian) serta memetakan gejala organisasi tanpa tata kelola.</p>
<h4>Poin bahasan</h4><ul><li>Lima pilar tata kelola modern: katalog, lineage, kualitas, akses, dan kepatuhan</li><li>Gejala klasik: dua divisi punya angka 'pendapatan' berbeda dalam rapat direksi</li><li>Risiko kepatuhan hukum dan kebocoran akibat tidak tahu lokasi data pribadi</li><li>Menyeimbangkan kontrol kepatuhan dengan kecepatan inovasi analitik</li><li>Kapan organisasi mulai membutuhkan program governance formal</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio kepercayaan data diukur dari persentase metrik utama (KPI) perusahaan yang memiliki tepat satu definisi resmi terdokumentasi di katalog bersama: K = (KPI_Terstandarisasi / Total_KPI) * 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis awal: (1) kumpulkan 5 laporan eksekutif terbaru dan periksa apakah ada definisi metrik yang saling bertentangan; (2) tanyakan kepada analis berapa jam/minggu habis hanya untuk mencari tabel yang benar; (3) identifikasi 3 dataset berisiko tinggi (data pelanggan, keuangan, kredit); (4) susun prioritas tata kelola dari nilai bisnis tertinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam tinjauan kuartalan, Tim Penjualan melaporkan 12.400 'pelanggan aktif' (termasuk pendaftar gratis) sementara Tim Keuangan melaporkan 8.100 (hanya berbayar). Rapat direksi membuang 40 menit memperdebatkan siapa yang benar. Setelah satu definisi baku disepakati dan dicatat di glosarium bisnis, kedua laporan langsung mencantumkan label berbeda ('Pelanggan Aktif' vs 'Pelanggan Berbayar'). Latihan: identifikasi 3 gejala ketiadaan data governance di sebuah perusahaan ritel.</p>
<h4>Batas Cakupan</h4><p>Fokus pada tata kelola data (katalog, lineage, akses kontrol, kualitas, regulasi GDPR/UU PDP); tidak membahas algoritma kriptografi atau keamanan jaringan siber (dibahas di Buku 13–18 rumpun Kriptografi Terapan dan Keamanan Data).</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi sebelum membahas struktur peran dan komite pada Bab 2A–B. Sumber: DAMA-DMBOK2, Bab 3: Data Governance (DAMA International, 2017)</p>
<h4>Kesalahan umum</h4><p>Memahami data governance hanya sebagai dokumen kebijakan PDF tebal yang tidak pernah diintegrasikan ke dalam alat kerja harian tim data.</p>
</details>
<details>
<summary><h3>B. Empat Domain Utama: Katalog, Lineage, Kualitas, dan Akses</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan bagaimana katalog data, pelacakan silsilah (lineage), kualitas data, dan kontrol akses saling mengunci sebagai satu ekosistem terpadu.</p>
<h4>Poin bahasan</h4><ul><li>Katalog data menjawab: data apa saja yang ada dan apa artinya?</li><li>Lineage menjawab: dari mana data berasal dan tabel mana yang terdampak bila berubah?</li><li>Kualitas data menjawab: apakah data ini lengkap, akurat, dan segar?</li><li>Kontrol akses menjawab: siapa yang boleh melihat atau mengolah kolom tertentu?</li><li>Efek sinergi ketika keempat pilar ditampilkan di satu antarmuka metadata</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indeks cakupan metadata = rata-rata persentase aset Tier-0 yang memiliki pemilik jelas, deskripsi, aturan kualitas aktif, lineage hulu-hilir, dan klasifikasi akses.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan: (1) inventarisasi 20 tabel terpenting perusahaan; (2) nilai kelengkapan tiap pilar dari 0 sampai 4; (3) dahulukan pilar terlemah yang paling sering menyebabkan insiden produksi (umumnya lineage dan kualitas); (4) hubungkan metadata keempatnya di platform katalog pusat.</p>
<h4>Contoh &amp; latihan</h4><p>Analis ingin menghapus kolom lama <code>kode_cabang_v1</code>. Tanpa lineage, penghapusan langsung merusak 6 dashboard laporan direksi. Dengan katalog terpadu, ia langsung melihat 6 aset hilir terdampak, menghubungi pemiliknya, memeriksa bahwa data pengganti di <code>kode_cabang_v2</code> telah lulus uji kualitas 99,8%, lalu memigrasikan akses dengan aman. Latihan: pasangkan 4 pertanyaan operasional tim data dengan pilar governance yang tepat.</p>
<h4>Batas Cakupan</h4><p>Membahas kerangka konseptual empat domain inti; rincian teknis masing-masing dibahas mendalam pada Bab 4 hingga Bab 9.</p>
<h4>Keterkaitan</h4><p>Mengarahkan peta baca keseluruhan buku dari Bab 4 (Katalog), Bab 6 (Lineage), Bab 7 (Kualitas), hingga Bab 8 (Akses). Sumber: Data Governance: The Definitive Guide, Bab 1 (Eryurek et al., 2021)</p>
<h4>Kesalahan umum</h4><p>Membangun katalog data lengkap tetapi tidak pernah menghubungkannya dengan status kualitas dan aturan akses sehingga pengguna tidak tahu apakah data aman dipakai.</p>
</details>
<details>
<summary><h3>C. Data Governance Tradisional (Defensive) vs Modern (Enabling)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah citra tata kelola dari 'polisi data yang melarang semua hal' menjadi 'pemandu berpagar pengaman' (guardrails) yang mempercepat layanan mandiri.</p>
<h4>Poin bahasan</h4><ul><li>Model defensif: fokus hanya pada denda regulasi, persetujuan manual lambat berpekan-pekan</li><li>Model enabling: otomatisasi kebijakan di pipeline, katalog mandiri, akses berbasis peran cepat</li><li>Pergeseran dari 'pintu tertutup' ke 'transparansi metadata dengan proteksi data sensitif'</li><li>Prinsip federated computational governance (aturan pusat, eksekusi di domain)</li><li>Mengukur keberhasilan lewat kecepatan akses aman, bukan jumlah penolakan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu memperoleh akses data (Time to Access / TTA): model defensif manual sering memakan TTA = 10–14 hari kerja, sedangkan alur self-service berpagar kebijakan menargetkan TTA &lt;= 1 hari kerja.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur transformasi budaya: (1) buka akses baca metadata (nama tabel, deskripsi, skema) untuk seluruh karyawan agar penemuan data cepat; (2) sembunyikan hanya isi baris/kolom sensitif lewat masking otomatis; (3) ganti email persetujuan bolak-balik dengan alur tiket katalog terintegrasi; (4) jadikan tim domain sebagai mitra pemilik data.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelumnya, setiap analis baru harus mengirim formulir PDF bertanda tangan dua manajer untuk mengakses tabel penjualan agregat (rata-rata tunggu 9 hari). Dengan governance modern, tabel penjualan yang sudah bebas PII diklasifikasikan 'Internal' dan akses diberikan otomatis dalam 15 menit setelah konfirmasi peran, sementara kolom PII tetap dilindungi aturan persetujuan ketat. Latihan: ubah 1 aturan governance yang bersifat menghambat menjadi guardrail otomatis.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada filosofi tata kelola organisasi modern; tidak membahas manajemen perubahan SDM korporat secara umum.</p>
<h4>Keterkaitan</h4><p>Menghubungkan strategi organisasi dengan peran Data Steward pada Bab 2A. Sumber: DAMA-DMBOK2, Bab 1: Data Management Framework (2017)</p>
<h4>Kesalahan umum</h4><p>Mewajibkan seluruh permintaan data non-sensitif melewati komite bulanan sehingga tim bisnis akhirnya membuat salinan spreadsheet liar di luar pengawasan.</p>
</details>
<details>
<summary><h3>D. Biaya Tersembunyi Data Tidak Terkelola (Cost of Poor Governance)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengkuantifikasi kerugian finansial nyata akibat buruknya tata kelola data untuk membangun kasus bisnis (business case) di depan pimpinan.</p>
<h4>Poin bahasan</h4><ul><li>Biaya waktu terbuang analis mencari dan memverifikasi tabel yang benar</li><li>Biaya insiden produksi akibat perubahan skema tak terdeteksi (schema drift)</li><li>Biaya denda regulasi dan kerusakan reputasi akibat pelanggaran UU PDP/GDPR</li><li>Biaya penyimpanan ganda dari puluhan salinan tabel 'shadow IT'</li><li>Rumus estimasi sederhana penghematan program governance tahun pertama</li></ul>
<h4>Definisi &amp; notasi</h4><p>Biaya tahunan pencarian data = Jumlah_Analis * Jam_Cari_per_Minggu * 50_Minggu * Biaya_per_Jam. Jika 20 analis membuang 5 jam/minggu dengan biaya Rp150.000/jam, total kerugian = Rp750 juta/tahun.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan business case: (1) survei singkat tim data tentang jam mingguan yang habis mencari/memvalidasi data; (2) hitung rata-rata frekuensi insiden dashboard rusak akibat perubahan skema dalam 6 bulan terakhir; (3) estimasi risiko eksposur denda hukum (UU PDP hingga 2% pendapatan tahunan); (4) sajikan proyeksi ROI konservatif 12 bulan.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan fintech memiliki 15 engineer dan analis data. Survei menunjukkan rata-rata 6 jam/minggu habis menanyakan arti kolom dan memperbaiki 4 insiden pipeline rusak per bulan (total 4.500 jam/tahun + 48 insiden) dengan asumsi biaya rata-rata Rp150.000/jam. Dengan investasi platform katalog terbuka dan waktu 1 Data Steward, perusahaan menghemat 40% waktu pencarian (0,40 * 4.500 * Rp150.000 = Rp270 juta/tahun) dan memangkas risiko insiden kepatuhan secara drastis. Latihan: hitung estimasi kerugian waktu tahunan jika 10 analis membuang 4 jam/minggu pada tarif Rp120.000/jam.</p>
<h4>Batas Cakupan</h4><p>Membahas penyusunan justifikasi bisnis program tata kelola data; tidak membahas akuntansi biaya perangkat keras.</p>
<h4>Keterkaitan</h4><p>Menjadi pengantar nilai strategis sebelum membahas peran dan akuntabilitas di Bab 2. Sumber: Data Governance: The Definitive Guide, Bab 2: Business Case (2021)</p>
<h4>Kesalahan umum</h4><p>Mengajukan anggaran alat katalog canggih hanya dengan alasan 'semua perusahaan besar memakainya' tanpa menghitung jam terbuang dan risiko regulasi.</p>
</details>
<details>
<summary><h3>E. Kesesuaian Skala Governance: Startup, Menengah, hingga Enterprise</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan bobot proses, jumlah komite, dan pilihan alat agar tata kelola tetap ringan bagi tim kecil namun kokoh bagi institusi teregulasi.</p>
<h4>Poin bahasan</h4><ul><li>Tahap Startup (&lt; 50 orang): fokus glosarium 10 KPI inti, tag PII sederhana, akses Git/SQL</li><li>Tahap Menengah (50–500 orang): pasang katalog terbuka (DataHub/Amundsen), lineage otomatis, Data Steward paruh waktu</li><li>Tahap Enterprise / Bank (&gt; 500 orang): dewan data lintas unit, otomasi kepatuhan UU PDP/OJK, kontrol akses granular</li><li>Tanda bahaya over-governance (birokrasi lebih besar dari nilai data)</li><li>Tanda bahaya under-governance (menjelang audit eksternal tanpa dokumentasi)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kematangan ideal tumbuh seiring jumlah sumber data N dan jumlah konsumen C: kompleksitas komunikasi tumbuh kuadratis mendekati N * C bila tidak ditengahi katalog terpusat.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyesuaian skala: (1) petakan jumlah sumber data, jumlah pengguna data, dan tingkat regulasi industri; (2) mulai dari paket paling sederhana yang menutup risiko utama; (3) tambah lapisan formalitas hanya ketika timbul friksi nyata antar-tim atau persyaratan audit baru.</p>
<h4>Contoh &amp; latihan</h4><p>Startup berisi 25 orang mencoba membentuk 3 komite data bulanan dengan 12 lembar formulir perubahan skema—membuat rilis produk mandek. Dengan menyederhanakan menjadi 1 halaman katalog 15 metrik utama, tag kolom sensitif di dbt, dan tinjauan mingguan 20 menit, tim tetap gesit sekaligus siap menghadapi audit pendanaan Seri A. Latihan: tentukan 3 prioritas tata kelola paling tepat untuk bank digital menengah berisi 200 pegawai.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada penyesuaian skala tata kelola data; tidak membahas pemilihan cloud provider.</p>
<h4>Keterkaitan</h4><p>Menutup fondasi Bab 1 dan mengantar ke arsitektur peran Bab 2. Sumber: Data Mesh, Bab 12: Federated Computational Governance (Dehghani, 2022)</p>
<h4>Kesalahan umum</h4><p>Menyalin kerangka birokrasi perbankan raksasa secara utuh ke perusahaan rintisan kecil sehingga inovasi terhenti.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Struktur Organisasi, Peran, dan Akuntabilitas Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan pembagian tanggung jawab yang tegas—mulai dari Data Owner, Data Steward, hingga Data Custodian—agar tidak ada aset data yang menjadi 'yatim piatu'.</p>
<details>
<summary><h3>A. Data Owner, Data Steward, dan Data Custodian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan mandat keputusan bisnis (Owner), penjagaan kualitas sehari-hari (Steward), dan pemeliharaan infrastruktur teknis (Custodian).</p>
<h4>Poin bahasan</h4><ul><li>Data Owner (eksekutif/kepala unit): berwenang menentukan siapa boleh mengakses dan definisi resmi</li><li>Data Steward (analis senior/ahli domain): merawat dokumentasi, glosarium, kualitas, dan triase isu</li><li>Data Custodian (data engineer/DBA): menjaga keamanan penyimpanan, backup, dan penerapan teknis RBAC</li><li>Mengapa satu orang boleh memegang dua peran di organisasi kecil tetapi tidak boleh kabur tanggung jawabnya</li><li>Memetakan kepemilikan hingga tingkat domain dan dataset Tier-0</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio kejelasan kepemilikan = (Jumlah dataset Tier-0 dengan Owner &amp; Steward bernama individu) / (Total dataset Tier-0) * 100%. Target sehat adalah 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penetapan peran: (1) daftar 20 dataset paling kritis perusahaan; (2) tetapkan satu Data Owner berdasarkan unit penghasil data (bukan tim IT); (3) tunjuk satu Data Steward yang memahami konteks kolom; (4) catat nama dan kanal kontak keduanya langsung di halaman utama katalog.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel <code>transaksi_kredit</code> sebelumnya tidak memiliki pemilik. Saat kolom <code>status_restrukturisasi</code> berubah nilai, tim Data Engineering menebak artinya tanpa konfirmasi. Setelah Kepala Risiko Kredit ditetapkan sebagai Data Owner, Analis Risiko senior sebagai Data Steward, dan DBA sebagai Data Custodian, setiap perubahan skema wajib melalui persetujuan Steward. Latihan: tentukan Owner, Steward, dan Custodian untuk data <code>penggajian_karyawan</code>.</p>
<h4>Batas Cakupan</h4><p>Membahas pembagian peran tata kelola data; tidak membahas penyusunan struktur organisasi HRD secara luas.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti model enabling governance Bab 1C dan mendukung matriks RACI pada Bab 2D. Sumber: DAMA-DMBOK2, Bab 3: Data Governance Roles &amp; Responsibilities (2017)</p>
<h4>Kesalahan umum</h4><p>Menunjuk 'Tim Data Engineering' sebagai pemilik arti bisnis semua tabel padahal mereka tidak menentukan logika bisnis transaksi.</p>
</details>
<details>
<summary><h3>B. Dewan Tata Kelola Data (Data Governance Council) yang Efektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang forum lintas divisi yang ramping, terukur, dan berfokus menyelesaikan sengketa definisi serta prioritas kebijakan.</p>
<h4>Poin bahasan</h4><ul><li>Komposisi ideal: perwakilan Bisnis, Risiko/Kepatuhan, Hukum/DPO, dan Teknik Data</li><li>Agenda rapat tetap 45 menit: tinjauan KPI kualitas, keputusan akses/kebijakan, resolusi konflik definisi</li><li>Batasan keputusan council (kebijakan strategis, bukan menyetujui satu per satu tiket harian)</li><li>Dokumentasi keputusan dalam Decision Log yang dapat diakses seluruh tim</li><li>Menjaga irama rapat bulanan atau dwimingguan agar tidak menjadi forum pasif</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efektivitas rapat dewan diukur dari rasio keputusan tuntas: jumlah isu yang selesai dengan pemilik aksi dan tenggat dibagi total agenda masuk.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur menjalankan dewan: (1) kirim bahan keputusan 48 jam sebelum rapat; (2) batasi agenda maksimal 3 isu strategis per pertemuan; (3) catat setiap keputusan definisi langsung ke glosarium katalog dalam 2 hari kerja; (4) bubarkan sub-komite bila tugas sementara sudah tuntas.</p>
<h4>Contoh &amp; latihan</h4><p>Sengketa definisi 'Churn Nasabah' antara Tim Kartu Kredit (90 hari tanpa transaksi) dan Tim Produk Digital (30 hari tanpa login) akhirnya diselesaikan dalam 15 menit rapat Data Governance Council dengan menetapkan dua istilah resmi terpisah: <code>Churn_Transaksi_90H</code> dan <code>Inaktif_Aplikasi_30H</code>. Latihan: susun 3 poin agenda untuk pertemuan perdana Data Governance Council di perusahaan asuransi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada tata kelola forum pengambilan keputusan data; tidak membahas rapat direksi korporat umum.</p>
<h4>Keterkaitan</h4><p>Melengkapi struktur peran Bab 2A. Sumber: Data Governance: The Definitive Guide, Bab 3: Organization &amp; Councils (2021)</p>
<h4>Kesalahan umum</h4><p>Mengundang 25 orang tanpa wewenang keputusan ke rapat dewan sehingga forum berubah menjadi sesi curhat tanpa kesepakatan.</p>
</details>
<details>
<summary><h3>C. Peran Data Protection Officer (DPO) dalam Tata Kelola Privasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mandat khusus Pejabat Pelindungan Data Pribadi (DPO/PPDP) sesuai UU PDP No. 27 Tahun 2022 dan GDPR.</p>
<h4>Poin bahasan</h4><ul><li>Tugas utama: memantau kepatuhan pemrosesan data pribadi, melakukan DPIA, dan menjadi penghubung regulator</li><li>Independensi DPO dalam memberi nasihat objektif tanpa konflik kepentingan</li><li>Kapan organisasi di Indonesia wajib menunjuk PPDP (skala besar, data spesifik, pemantauan sistematis)</li><li>Kolaborasi harian antara DPO, Data Owner, dan tim rekayasa katalog</li><li>Pencatatan Record of Processing Activities (RoPA) di dalam katalog data</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam UU No. 27 Tahun 2022 Pasal 53, penunjukan pejabat/petugas pelindungan data pribadi wajib bila pemrosesan untuk kepentingan publik, berskala besar dan sistematis, atau memuat data pribadi spesifik.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur kolaborasi DPO dan tim data: (1) daftarkan seluruh dataset yang memuat PII ke inventaris RoPA terpusat di katalog; (2) wajibkan tinjauan DPO (DPIA) sebelum meluncurkan fitur baru yang mengolah data biometrik, kesehatan, atau keuangan sensitif; (3) jalankan simulasi pelaporan insiden kebocoran dalam batas waktu hukum (3x24 jam di UU PDP).</p>
<h4>Contoh &amp; latihan</h4><p>Tim pemasaran ingin menggabungkan data riwayat transaksi nasabah dengan data lokasi ponsel pihak ketiga untuk iklan bertarget. Sebelum pipeline dibangun, katalog menandai atribut sebagai PII sensitif dan memicu review DPO. Hasil DPIA mensyaratkan persetujuan eksplisit (consent) nasabah terlebih dahulu sebelum pemrosesan diizinkan. Latihan: sebutkan 3 tanggung jawab utama DPO dalam peluncuran aplikasi kesehatan digital.</p>
<h4>Batas Cakupan</h4><p>Membahas peran DPO dalam konteks katalog dan tata kelola data; tidak membahas konsultasi hukum litigasi.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan organisasi menuju pembahasan mendalam UU PDP dan GDPR pada Bab 9. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022 (UU PDP), Pasal 53</a></p>
<h4>Kesalahan umum</h4><p>Menempatkan peran DPO sebagai tugas sampingan staf junior tanpa akses ke katalog data maupun kewenangan menghentikan pemrosesan berisiko.</p>
</details>
<details>
<summary><h3>D. Matriks RACI untuk Siklus Hidup Dataset</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan secara tegas siapa yang Responsible, Accountable, Consulted, dan Informed pada setiap aktivitas penting pengelolaan dataset.</p>
<h4>Poin bahasan</h4><ul><li>Aturan emas RACI: tepat satu pihak Accountable (A) untuk setiap aktivitas</li><li>Aktivitas inti: perubahan skema, klasifikasi PII, pemberian akses, perbaikan kualitas, penghapusan data</li><li>Mencegah celah abu-abu saat terjadi insiden data rusak</li><li>Menyematkan ringkasan RACI pada dokumentasi onboarding tim data</li><li>Meninjau ulang matriks RACI tiap tahun saat struktur organisasi berubah</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada setiap baris matriks RACI, jumlah huruf 'A' wajib tepat sama dengan 1 (sum(A) = 1); terlalu banyak 'A' menyebabkan saling lempar tanggung jawab.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan: (1) daftar 6–8 aktivitas utama siklus hidup data; (2) tempatkan peran (Owner, Steward, Custodian, DPO, Security) di kolom; (3) isi satu 'A' per baris dan minimal satu 'R'; (4) sepakati bersama seluruh pemimpin peran dan simpan di wiki/katalog.</p>
<h4>Contoh &amp; latihan</h4><p>Pada aktivitas 'Persetujuan Akses Kolom NIK', ditetapkan: Data Owner = A, Data Steward = C, Data Custodian = R (eksekutor teknis RBAC), DPO = C, dan Pemohon = I. Tidak ada lagi kebingungan apakah tim engineering boleh memberi izin langsung tanpa persetujuan unit bisnis. Latihan: lengkapi baris RACI untuk aktivitas 'Penghapusan Data Sesuai Permintaan Hak Subjek Data'.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada pembagian peran operasional dataset; tidak membahas penyusunan SOP HRD menyeluruh.</p>
<h4>Keterkaitan</h4><p>Merangkum keterkaitan peran Bab 2A–C menjadi aturan kerja praktis. Sumber: DAMA-DMBOK2, Bab 3: Accountability &amp; RACI (2017)</p>
<h4>Kesalahan umum</h4><p>Mengisi dua atau tiga pihak sebagai Accountable dalam satu aktivitas sehingga ketika terjadi kesalahan tidak ada pihak yang mengambil tanggung jawab.</p>
</details>
<details>
<summary><h3>E. Mengatasi Resistensi Budaya dan Membangun Komunitas Data Steward</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendorong adopsi tata kelola secara sukarela lewat pengakuan kinerja, pelatihan singkat, dan contoh manfaat langsung bagi pekerjaan sehari-hari.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa penunjukan Data Steward secara paksa tanpa pengurangan beban kerja sering gagal</li><li>Mengalokasikan 10–20% waktu kerja resmi untuk tugas stewardship</li><li>Menghadirkan penghargaan bulanan untuk dokumentasi dan perbaikan kualitas terbaik</li><li>Membuat sesi 'Office Hours' mingguan untuk membantu unit bisnis</li><li>Menunjukkan penghematan waktu nyata kepada manajer lini</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keberlanjutan peran steward ditentukan oleh tersedianya alokasi waktu resmi; steward dengan waktu kerja tambahan 0% cenderung mengabaikan pembaruan katalog dalam 60 hari.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur membangun komunitas: (1) pilih steward dari karyawan yang memang gemar merapikan data dan dihormati rekan timnya; (2) akui tugas stewardship dalam evaluasi kinerja tahunan; (3) buat kanal diskusi bersama untuk berbagi templat dokumentasi; (4) laporkan pencapaian nyata (misal penurunan 50% pertanyaan berulang) ke pimpinan.</p>
<h4>Contoh &amp; latihan</h4><p>Divisi operasi menugaskan seorang analis senior merapikan glosarium tanpa mengurangi beban laporan mingguannya—hasilnya dokumentasi terbengkalai. Setelah manajer menyetujui alokasi resmi 4 jam setiap Jumat pagi dan mencantumkannya di KPI semesteran, dalam 8 minggu seluruh 35 tabel inti divisi selesai terdokumentasi rapi. Latihan: sebutkan 2 insentif non-finansial yang efektif menjaga semangat Data Steward.</p>
<h4>Batas Cakupan</h4><p>Membahas adopsi budaya stewardship data; tidak membahas teori kepemimpinan umum.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dan menyiapkan kerangka klasifikasi aset data pada Bab 3. Sumber: Non-Invasive Data Governance, Bab 4: Stewardship Culture (Seiner, 2014)</p>
<h4>Kesalahan umum</h4><p>Mengumumkan program tata kelola lewat surat edaran wajib tanpa melatih maupun menyediakan waktu bagi orang yang menjalankannya.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Klasifikasi Data, Glosarium Bisnis, dan Manajemen Metadata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menstandarkan bahasa bisnis melalui glosarium, mengelompokkan tingkat sensitivitas data, serta mengelola tiga jenis metadata secara terstruktur.</p>
<details>
<summary><h3>A. Tiga Jenis Metadata: Teknis, Bisnis, dan Operasional</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan metadata teknis, bisnis, dan operasional serta memahami bagaimana ketiganya dikumpulkan untuk menciptakan pemahaman data utuh.</p>
<h4>Poin bahasan</h4><ul><li>Metadata teknis: nama tabel, tipe kolom, kunci primer/asing, skema Parquet/SQL</li><li>Metadata bisnis: definisi istilah, pemilik, klasifikasi sensitivitas, konteks KPI</li><li>Metadata operasional: waktu pembaruan terakhir, jumlah baris, status sukses ETL, frekuensi baca</li><li>Pengumpulan otomatis (teknis &amp; operasional) versus kurasi manusia (bisnis)</li><li>Prioritas pengayaan metadata pada 20% aset yang menghasilkan 80% penggunaan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prinsip Pareto katalog: fokuskan usaha kurasi manual metadata bisnis pada 20% tabel terpopuler (berdasarkan log kueri 90 hari) terlebih dahulu agar dampak cepat terasa.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pengumpulan: (1) jadwalkan ingestion otomatis tiap malam untuk metadata teknis dan operasional dari warehouse/orchestrator; (2) manfaatkan statistik pemakaian kueri untuk mengurutkan tabel paling populer; (3) minta Data Steward melengkapi metadata bisnis hanya untuk 20–50 tabel teratas pada tahap awal.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel <code>fct_settlement</code> memiliki metadata teknis lengkap (<code>trx_id STRING</code>, <code>amt DECIMAL</code>), namun tanpa metadata bisnis tidak ada yang tahu apakah <code>amt</code> sudah dipotong biaya admin atau belum. Penambahan 2 kalimat definisi bisnis plus metadata operasional 'terakhir diperbarui 04.12 WIB, 1,2 juta baris' langsung menghentikan kesalahan hitung laporan. Latihan: kelompokkan 6 atribut berikut ke metadata teknis, bisnis, atau operasional.</p>
<h4>Batas Cakupan</h4><p>Membahas taksonomi metadata dalam katalog data; tidak membahas perancangan skema basis data fisik.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi sebelum masuk ke arsitektur DataHub dan Amundsen di Bab 4–5. Sumber: DAMA-DMBOK2, Bab 12: Metadata Management (2017)</p>
<h4>Kesalahan umum</h4><p>Menulis deskripsi bisnis berulang secara manual untuk 5.000 tabel mentah staging yang tidak pernah dibaca pengguna bisnis.</p>
</details>
<details>
<summary><h3>B. Membangun Glosarium Bisnis dan Taksonomi Istilah Baku</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah salah tafsir antar-divisi dengan menyusun kamus istilah resmi perusahaan yang ditautkan langsung ke kolom tabel terkait.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan antara istilah bisnis (Customer, Revenue) dan kolom teknis (<code>cust_id</code>, <code>net_amt</code>)</li><li>Komponen satu entri glosarium: nama baku, sinonim terlarang, definisi lugas, rumus, pemilik</li><li>Mengelola status istilah: Draft → Approved → Deprecated</li><li>Menghindari dua istilah berbeda dengan arti sama (duplikasi glosarium)</li><li>Menautkan langsung istilah glosarium ke kolom tabel dan metrik dashboard</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indeks adopsi glosarium = (Jumlah istilah KPI utama dengan status Approved dan pemilik jelas) / (Total istilah KPI dalam laporan eksekutif) * 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan: (1) kumpulkan 30 istilah bisnis yang paling sering muncul di rapat pimpinan; (2) buat draf definisi maksimal 3 kalimat bebas jargon teknis; (3) minta persetujuan bersama Data Owner terkait; (4) tandai istilah lama yang tidak boleh dipakai lagi sebagai Deprecated lengkap dengan tautan penggantinya.</p>
<h4>Contoh &amp; latihan</h4><p>Istilah <code>Pendapatan Bersih</code> sebelumnya dipakai berbeda oleh Keuangan (setelah PPN dan retur) dan Pemasaran (hanya setelah diskon). Setelah glosarium menetapkan dua entri resmi—<code>Net_Revenue_Accounting</code> dan <code>GMV_Net_Discount</code>—serta menautkannya ke kolom masing-masing di katalog, kebingungan lintas tim berakhir. Latihan: tulis 1 entri glosarium lengkap (definisi, rumus, pemilik, pengecualian) untuk istilah <code>Pelanggan Aktif Bulanan</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penyusunan kamus bisnis di katalog; tidak membahas pemodelan ontologi semantik RDF/OWL kompleks.</p>
<h4>Keterkaitan</h4><p>Menghubungkan keputusan Data Governance Council Bab 2B ke artefak hidup di dalam katalog. Sumber: DAMA-DMBOK2, Bab 12: Business Glossary &amp; Taxonomy (2017)</p>
<h4>Kesalahan umum</h4><p>Menyalin langsung komentar kode SQL yang kaku sebagai definisi bisnis sehingga pengguna non-teknis tetap tidak memahaminya.</p>
</details>
<details>
<summary><h3>C. Tingkat Klasifikasi Data: Publik, Internal, Rahasia, dan Terbatas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan empat tingkat klasifikasi sensitivitas data yang jelas agar aturan penyimpanan, enkripsi, dan kontrol akses dapat diterapkan konsisten.</p>
<h4>Poin bahasan</h4><ul><li>Publik: aman dibagikan ke luar (katalog produk, pengumuman resmi)</li><li>Internal: hanya untuk karyawan (dokumentasi proses, data agregat non-sensitif)</li><li>Rahasia (Confidential): berdampak bisnis besar bila bocor (laporan keuangan belum rilis, harga modal)</li><li>Terbatas / Sangat Rahasia (Restricted): data pribadi sensitif/PII, rekam medis, kredensial</li><li>Aturan pewarisan (inheritance): tabel turunan mewarisi tingkat tertinggi dari sumbernya</li></ul>
<h4>Definisi &amp; notasi</h4><p>Aturan klasifikasi terkuat (high-water mark): bila sebuah tabel analitik menggabungkan 9 kolom Internal dan 1 kolom Terbatas (misal NIK), maka seluruh tabel diperlakukan minimal pada tingkat perlindungan kolom tersebut sampai kolom sensitif dipisahkan atau disamarkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi: (1) sepakati tabel definisi 4 tingkat bersama tim Keamanan dan Hukum; (2) pasang tag klasifikasi otomatis untuk pola umum (email, nomor telepon, NIK) lalu verifikasi manual; (3) terapkan kebijakan masking/akses otomatis berdasarkan tag tersebut; (4) audit ulang bila ada penambahan kolom baru.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel <code>profil_nasabah</code> awalnya ditandai 'Internal'. Saat tim menambah kolom <code>nomor_ktp</code> dan <code>penghasilan_bulanan</code>, klasifikasi otomatis naik ke 'Terbatas (Restricted)' sehingga akses baca mentah bagi analis umum langsung ditutup dan diganti tampilan tersamar (<code>3171********0004</code>). Latihan: tentukan tingkat klasifikasi tepat untuk 4 aset data (daftar cabang bank, jadwal shift internal, daftar margin per produk, rekam medis pasien).</p>
<h4>Batas Cakupan</h4><p>Membahas penandaan klasifikasi data dalam tata kelola; tidak membahas implementasi algoritma enkripsi AES/TLS (dibahas di Buku 13–18).</p>
<h4>Keterkaitan</h4><p>Menjadi input langsung bagi kebijakan akses kontrol RBAC/ABAC pada Bab 8 dan kepatuhan UU PDP Bab 9. Sumber: Data Governance: The Definitive Guide, Bab 4: Data Classification (2021)</p>
<h4>Kesalahan umum</h4><p>Memberi label 'Rahasia' untuk semua tabel tanpa seleksi sehingga staf tidak lagi membedakan mana data yang benar-benar berisiko tinggi.</p>
</details>
<details>
<summary><h3>D. Deteksi dan Penandaan Otomatis Data Pribadi (PII Tagging)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan pola ekspresi reguler (regex) dan pemindai metadata otomatis untuk menemukan kolom PII tersembunyi di ratusan tabel secara cepat.</p>
<h4>Poin bahasan</h4><ul><li>Jenis pengenal langsung (NIK, NPWP, email, nomor HP, rekening) vs tidak langsung (tanggal lahir + kode pos)</li><li>Penggunaan aturan regex terlokalisasi Indonesia (misal 16 digit NIK, awalan +62/08)</li><li>Proses tinjauan manusia untuk mengurangi false positive pada angka 16 digit bukan NIK</li><li>Menempelkan tag standar seperti <code>pii.direct.nik</code> atau <code>pii.contact.email</code></li><li>Menjadwalkan pemindaian ulang berkala setiap kali ada tabel baru dibuat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Presisi deteksi PII = (Kolom PII terkonfirmasi benar) / (Total kolom ditandai pemindai) * 100%. Komunitas steward meninjau kandidat skor rendah untuk menjaga akurasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penandaan: (1) aktifkan pemindai metadata (misal modul classifier katalog atau skrip DBT/SQL) pada seluruh skema baru; (2) kombinasikan pencocokan nama kolom (nik, ktp, phone, alamat) dengan sampel pola nilai (16 digit numerik); (3) kirim daftar temuan baru ke antrean review Steward mingguan; (4) kunci tag yang sudah dikonfirmasi agar memicu aturan masking.</p>
<h4>Contoh &amp; latihan</h4><p>Pemindaian otomatis pada 300 tabel log menemukan 14 kolom <code>catatan_cs</code> bertipe teks bebas yang ternyata sering berisi nomor telepon dan alamat rumah pelanggan yang diketik manual oleh agen. Tim segera membatasi akses tabel tersebut dan memasang penyamaran pola angka sebelum data masuk ke lapisan analitik. Latihan: sebutkan 3 risiko jika organisasi hanya memeriksa nama kolom tanpa memeriksa sampel isi data.</p>
<h4>Batas Cakupan</h4><p>Membahas pengidentifikasian PII untuk tata kelola katalog; tidak membahas teknik kriptografi tokenization tingkat mendalam.</p>
<h4>Keterkaitan</h4><p>Melengkapi klasifikasi Bab 3C dan memenuhi syarat pemetaan data pribadi UU PDP pada Bab 9C (RoPA). Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022 (UU PDP), Pasal 4</a></p>
<h4>Kesalahan umum</h4><p>Mengira kolom yang tidak bernama <code>email</code> atau <code>nik</code> pasti bebas data pribadi padahal kolom <code>keterangan_tambahan</code> berisi salinan identitas lengkap.</p>
</details>
<details>
<summary><h3>E. Domain Data dan Kepemilikan Terfederasi (Data Product Thinking)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelompokkan aset data berdasarkan domain bisnis (Pelanggan, Transaksi, Produk, Risiko) agar katalog mudah dijelajahi dan tidak menjadi tumpukan tabel datar.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan pengelompokan teknis (by database/schema) vs domain bisnis (by fungsi)</li><li>Konsep dataset sebagai produk data dengan SLA kesegaran dan pemilik jelas</li><li>Pembuatan halaman utama domain yang merangkum tabel resmi (Gold/Certified)</li><li>Penandaan lencana 'Verified / Certified' untuk membedakan data tepercaya dari eksperimen</li><li>Menghindari satu domain terlalu besar atau terlalu terpecah</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kualitas penemuan katalog membaik saat pengguna dapat menemukan dataset terverifikasi melalui maksimal 2 klik filter domain bisnis.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pengelompokan: (1) rancang 5–8 domain bisnis tingkat atas yang selaras dengan struktur organisasi; (2) masukkan seluruh tabel Gold ke domain terkait; (3) beri lencana 'Certified' hanya pada dataset yang sudah lengkap pemilik, definisi, lineage, dan uji kualitas; (4) sembunyikan tabel sementara (<code>tmp_</code>, <code>backup_</code>) dari pencarian default.</p>
<h4>Contoh &amp; latihan</h4><p>Di gudang data yang memiliki 1.200 tabel, mengetik 'order' memunculkan 45 hasil serupa (<code>orders_old</code>, <code>orders_test</code>, <code>fct_orders</code>, <code>stg_orders</code>). Dengan mengelompokkan <code>fct_orders</code> ke domain 'Transaksi' dan memberinya lencana 'Certified', analis baru langsung menemukan satu tabel resmi yang tepat di urutan pertama. Latihan: susun daftar 6 domain bisnis tingkat atas untuk sebuah marketplace daring.</p>
<h4>Batas Cakupan</h4><p>Membahas pengorganisasian domain katalog; tidak membahas implementasi penuh arsitektur data mesh infrastruktur.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dan menyiapkan implementasi platform katalog pada Bab 4 (DataHub) dan Bab 5 (Amundsen). Sumber: Data Mesh, Bab 10: Data Products &amp; Discoverability (Dehghani, 2022)</p>
<h4>Kesalahan umum</h4><p>Membiarkan seluruh hasil pencarian katalog menampilkan tabel pengujian dan cadangan dengan bobot sama seperti tabel produksi resmi.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Data Catalog Modern: Arsitektur dan Implementasi DataHub</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur, alur ingestion metadata, fitur kolaborasi, dan pengelolaan kebijakan di DataHub sebagai salah satu platform katalog data terbuka terkemuka.</p>
<details>
<summary><h3>A. Arsitektur DataHub: Metadata Model, Graph, dan Event Streaming</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana DataHub memodelkan entitas dan aspek metadata serta memproses pembaruan secara waktu nyata.</p>
<h4>Poin bahasan</h4><ul><li>Konsep URN (Uniform Resource Name) sebagai pengenal unik setiap aset data</li><li>Metadata Aspect: potongan informasi terpisah (skema, pemilik, tag, deskripsi, lineage)</li><li>Alur ingestion berbasis tarik (pull/batch) dan dorong waktu nyata (push/event)</li><li>Peran indeks pencarian (Elasticsearch/OpenSearch) dan graf relasi (Neo4j/SQL)</li><li>Perbedaan arsitektur pull pasif dengan arsitektur berbasis event DataHub</li></ul>
<h4>Definisi &amp; notasi</h4><p>Format URN dataset standar di DataHub mengikuti pola: urn:li:dataset:(urn:li:dataPlatform:&lt;platform&gt;,&lt;nama_dataset&gt;,&lt;env&gt;), contohnya <code>urn:li:dataset:(urn:li:dataPlatform:bigquery,proj.sales.orders,PROD)</code>.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pemodelan: (1) pastikan setiap sumber data memakai nama lingkungan konsisten (<code>PROD</code>, <code>DEV</code>); (2) manfaatkan fitur Metadata Change Proposal (MCP) untuk memperbarui aspek tertentu (misal hanya menambah tag) tanpa menimpa deskripsi lama; (3) arahkan sumber besar lewat penjadwal otomatis.</p>
<h4>Contoh &amp; latihan</h4><p>Saat pipeline dbt menambahkan satu kolom baru pada tabel <code>orders</code>, event pembaruan skema dikirimkan sebagai Metadata Change Proposal ke DataHub. Aspek skema langsung diperbarui dalam hitungan detik sementara aspek pemilik dan istilah glosarium yang dikurasi manual oleh Data Steward tetap utuh tidak tertimpa. Latihan: identifikasi 3 aspek berbeda yang dapat menempel pada satu URN dataset.</p>
<h4>Batas Cakupan</h4><p>Membahas konsep arsitektur fungsional DataHub; tidak membahas konfigurasi tuning klaster Kafka atau Elasticsearch internal.</p>
<h4>Keterkaitan</h4><p>Menerapkan taksonomi metadata Bab 3A ke dalam implementasi nyata DataHub. Sumber: DataHub Official Docs: Architecture &amp; Metadata Model</p>
<h4>Kesalahan umum</h4><p>Menghapus dan membuat ulang seluruh metadata secara paksa tiap hari sehingga deskripsi manual yang sudah dikerjakan tim bisnis hilang terhapus.</p>
</details>
<details>
<summary><h3>B. Ingestion Metadata Otomatis dari Warehouse, BI, dan Orchestrator</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonfigurasi resep (recipe) ingestion untuk menarik skema, statistik pemakaian, dan lineage dari BigQuery, Snowflake, Airflow, dbt, dan Looker/Superset.</p>
<h4>Poin bahasan</h4><ul><li>Struktur dasar file konfigurasi recipe YAML (source, transformers, sink)</li><li>Strategi ingestion bertahap: aktifkan skema dulu, lalu statistik pemakaian dan lineage</li><li>Menggunakan allow/deny pattern untuk menyaring tabel sementara dan sampah</li><li>Menjalankan jadwal ingestion via Airflow atau GitHub Actions secara andal</li><li>Memantau kegagalan job ingestion agar metadata tidak usang</li></ul>
<h4>Definisi &amp; notasi</h4><p>Saringan pola yang baik memangkas kebisingan katalog 40–60% dengan mengecualikan skema seperti <code>^tmp_.*</code>, <code>^staging_debug_.*</code>, atau tabel cadangan bertanggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyiapan recipe: (1) gunakan akun layanan baca-saja (read-only metadata role) untuk setiap sumber; (2) pasang <code>schema_pattern</code> dan <code>table_pattern</code> deny list untuk tabel sementara; (3) uji coba recipe di lingkungan uji sebelum dijadwalkan harian; (4) pantau log kegagalan ingestion di kanal alert tim data.</p>
<h4>Contoh &amp; latihan</h4><p>Recipe ingestion awal menarik seluruh 4.500 tabel termasuk 2.800 tabel backup harian (<code>orders_bak_20260101</code>). Setelah menambahkan pola pengecualian deny regex untuk <code>_bak_</code>, ukuran katalog turun menjadi 1.700 tabel aktif dan relevansi pencarian pengguna langsung melonjak. Latihan: sebutkan 3 hak akses minimum yang dibutuhkan akun ingestion metadata di data warehouse.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pola konfigurasi ingestion DataHub; tidak membahas pengajaran lengkap manajemen Airflow.</p>
<h4>Keterkaitan</h4><p>Menghubungkan prinsip penyaringan tabel Bab 3E ke otomasi ingestion. Sumber: DataHub Official Docs: Metadata Ingestion Recipes</p>
<h4>Kesalahan umum</h4><p>Memakai kredensial superuser/admin produksi untuk menjalankan job ingestion katalog padahal hak baca metadata saja sudah cukup.</p>
</details>
<details>
<summary><h3>C. Kurasi Metadata: Tag, Terms, Domains, dan Assertions di DataHub</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan fitur kurasi di DataHub untuk menandai kepemilikan, mengelompokkan domain, menempelkan istilah glosarium, dan menampilkan hasil uji kualitas.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan penggunaan Tag (label bebas/cepat) vs Glossary Terms (istilah baku hierarkis)</li><li>Menghubungkan hasil uji kualitas (Assertions) dari dbt atau Great Expectations ke kartu dataset</li><li>Menambahkan dokumentasi Markdown lengkap beserta contoh kueri SQL aman</li><li>Penggunaan Status Deprecation untuk menandai tabel yang akan dimatikan</li><li>Fitur pencarian terfilter berdasarkan Domain, Owner, dan Tag PII</li></ul>
<h4>Definisi &amp; notasi</h4><p>Aturan penggunaan praktis: gunakan Glossary Terms untuk konsep hukum/bisnis baku (<code>PII.NIK</code>, <code>Active_User</code>), dan gunakan Tag untuk pengelompokan ringan (<code>team-growth</code>, <code>ready-for-bi</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur kurasi: (1) buat hierarki Glossary Terms dan Domains lebih dahulu sebagai kerangka resmi; (2) dorong pemilik tabel menulis minimal 1 paragraf fungsi tabel dan 1 contoh kueri benar di tab Documentation; (3) integrasikan Assertions kualitas agar lencana hijau/merah tampil langsung di halaman tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Analis membuka tabel <code>dim_pelanggan</code> di DataHub dan langsung melihat tiga penanda jelas: domain 'Pelanggan', term glosarium <code>PII.Email</code> pada kolom email, dan lencana hijau '12/12 Assertions Passed' dari eksekusi dbt pagi pukul 05.30 WIB. Ia langsung yakin data tersebut aman dan tepercaya untuk dianalisis. Latihan: tentukan apakah label <code>GDPR_Erasable</code> dan <code>campaign_ramadan</code> lebih cocok menjadi Glossary Term atau Tag.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada pemanfaatan fitur kurasi DataHub; tidak membahas pengembangan plugin antarmuka React DataHub.</p>
<h4>Keterkaitan</h4><p>Merealisasikan glosarium dan klasifikasi Bab 3B–C di dalam antarmuka DataHub. Sumber: DataHub Official Docs: Tags, Glossary Terms, Domains &amp; Assertions</p>
<h4>Kesalahan umum</h4><p>Membuat ratusan tag tanpa aturan penamaan sehingga muncul tag ganda seperti <code>pii</code>, <code>PII</code>, <code>data-pribadi</code>, dan <code>sensitif</code>.</p>
</details>
<details>
<summary><h3>D. Otomasi Governance dengan DataHub Actions (Event-Driven)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan tindakan otomatis ketika metadata berubah—seperti mengirim notifikasi Slack saat skema berubah atau tag PII ditambahkan.</p>
<h4>Poin bahasan</h4><ul><li>Pola kerja Actions Framework: Event → Filter → Action</li><li>Contoh aksi 1: kirim peringatan ke pemilik dashboard saat skema tabel hulu berubah</li><li>Contoh aksi 2: beri tag otomatis saat kolom baru mengandung kata kunci sensitif</li><li>Contoh aksi 3: catat seluruh perubahan hak kepemilikan ke log audit</li><li>Menghindari memicu terlalu banyak notifikasi bising dari perubahan kecil</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu respons perubahan skema turun dari hitungan hari (tahu saat dashboard error) menjadi hitungan detik begitu event perubahan diterima katalog.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan: (1) mulai dari 1 aksi bernilai tinggi (misal notifikasi perubahan skema hanya pada tabel ber-tag <code>Tier-0</code>); (2) arahkan notifikasi ke kanal pemilik domain, bukan kanal umum semua karyawan; (3) uji aturan filter selama 1 minggu sebelum menyalakan untuk seluruh perusahaan.</p>
<h4>Contoh &amp; latihan</h4><p>Ketika tim aplikasi menghapus kolom <code>metode_bayar_lama</code> di produksi, DataHub Actions langsung mendeteksi event penghapusan kolom pada dataset Tier-0 dan mengirim pesan otomatis ke kanal tim BI beserta daftar 3 dashboard yang merujuk kolom tersebut—sebelum laporan pagi sempat gagal. Latihan: rancang 1 aturan DataHub Action (event, filter, aksi) untuk menjaga kepatuhan kolom PII baru.</p>
<h4>Batas Cakupan</h4><p>Membahas pemanfaatan event-driven governance di DataHub; tidak membahas pemrograman framework Kafka Streams.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pemantauan metadata dengan respons proaktif lineage Bab 6. Sumber: DataHub Official Docs: Actions Framework (Event-Driven)</p>
<h4>Kesalahan umum</h4><p>Menyalakan notifikasi perubahan metadata untuk seluruh tabel staging sehingga tim mematikan pemberitahuan dalam dua hari.</p>
</details>
<details>
<summary><h3>E. Tata Kelola Akses dan Pemeliharaan Operasional DataHub</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola hak akses pengguna di dalam DataHub (Policies), mengintegrasikan SSO, dan menjaga performa katalog tetap sehat.</p>
<h4>Poin bahasan</h4><ul><li>Memisahkan Platform Policies (kelola sistem) dan Metadata Policies (siapa boleh ubah deskripsi/tag)</li><li>Integrasi SSO (OIDC/SAML) dengan grup peran organisasi</li><li>Menjaga hak edit terbatas untuk mencegah pengubahan sembarangan pada definisi resmi</li><li>Pemantauan kesehatan job ingestion dan indeks pencarian</li><li>Mengukur adopsi bulanan (pengguna aktif, pencarian berhasil, dataset terdokumentasi)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tingkat keberhasilan pencarian katalog = (Sesi pencarian yang berakhir dengan klik dataset) / (Total pencarian) * 100%. Target sehat di atas 75%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur operasional: (1) aktifkan SSO agar tidak ada akun lokal tertinggal saat karyawan keluar; (2) beri izin edit deskripsi kepada seluruh steward di domainnya dan izin baca ke semua pengguna; (3) tinjau statistik pencarian 'zero results' setiap bulan untuk menemukan dataset atau sinonim yang hilang.</p>
<h4>Contoh &amp; latihan</h4><p>Audit analitik pemakaian DataHub mengungkap kata kunci 'pendapatan' sering menghasilkan nol hasil karena seluruh tabel memakai istilah Inggris <code>revenue</code>. Menambahkan sinonim 'pendapatan' pada Glossary Term <code>Revenue</code> langsung menaikkan tingkat keberhasilan pencarian dari 58% menjadi 84%. Latihan: susun daftar 3 metrik adopsi untuk mengevaluasi keberhasilan implementasi katalog data kuartal pertama.</p>
<h4>Batas Cakupan</h4><p>Membahas administrasi fungsional dan adopsi DataHub; tidak membahas orkestrasi kontainer Kubernetes.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum membandingkan dengan pendekatan ringan Amundsen pada Bab 5. Sumber: DataHub Official Docs: Policies, RBAC &amp; Analytics</p>
<h4>Kesalahan umum</h4><p>Membuka hak hapus metadata dan ubah glosarium resmi kepada semua pengguna tanpa batas sehingga struktur katalog cepat berantakan.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Data Discovery dengan Amundsen dan Pemilihan Platform Katalog</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pendekatan penemuan data (data discovery) ala Amundsen serta kerangka evaluasi objektif memilih antara DataHub, Amundsen, OpenMetadata, atau katalog cloud.</p>
<details>
<summary><h3>A. Arsitektur Amundsen dan Filosofi Pencarian Berbasis Popularitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami desain ringan Amundsen yang mengutamakan pengalaman pencarian cepat mirip mesin pencari web berdasarkan frekuensi penggunaan kueri.</p>
<h4>Poin bahasan</h4><ul><li>Tiga layanan inti Amundsen: Frontend, Search Service, dan Metadata Service</li><li>Pemanfaatan databuilder untuk mengekstrak metadata secara batch</li><li>Peringkat pencarian (PageRank-like) berdasarkan jumlah kueri dan pengguna aktif</li><li>Fokus awal Amundsen pada penemuan aset (discovery) daripada tata kelola berat</li><li>Keterbatasan bawaan dibanding DataHub pada event real-time dan assertion kompleks</li></ul>
<h4>Definisi &amp; notasi</h4><p>Skor relevansi sederhana Amundsen menggabungkan kecocokan teks judul/deskripsi dengan bobot popularitas historis (jumlah pembaca unik 90 hari terakhir).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pemanfaatan: (1) hubungkan databuilder ke log kueri data warehouse agar skor popularitas akurat; (2) tampilkan pemilik, deskripsi singkat, dan daftar pengguna tersering di halaman detail tabel; (3) gunakan kartu 'Sering Dipakai' sebagai pintu masuk analis baru.</p>
<h4>Contoh &amp; latihan</h4><p>Ketika seorang analis mengetik 'transaksi', Amundsen secara otomatis menempatkan <code>fct_transaksi_harian</code> (diakses 45 analis, 1.200 kueri/bulan) di peringkat pertama, jauh di atas <code>tmp_transaksi_backup</code> (1 pengguna). Tanpa perlu banyak tag manual, pengguna langsung menemukan tabel resmi. Latihan: jelaskan mengapa log kueri historis sangat penting bagi kualitas pencarian katalog.</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip arsitektur Amundsen; tidak membahas konfigurasi deployment Neo4j/Atlas internal.</p>
<h4>Keterkaitan</h4><p>Membandingkan pendekatan pencarian batch Amundsen dengan event-driven DataHub pada Bab 4A. Sumber: Amundsen Official Docs: Architecture Overview</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan Amundsen tanpa mengimpor log frekuensi pemakaian sehingga hasil pencarian hanya diurutkan berdasarkan abjad.</p>
</details>
<details>
<summary><h3>B. Membangun Alur Kerja Databuilder di Amundsen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang pipeline ekstraksi, transformasi, dan pemuatan metadata menggunakan pustaka Databuilder untuk menjaga kesegaran informasi katalog.</p>
<h4>Poin bahasan</h4><ul><li>Tiga tahap Databuilder: Extractor (baca sumber), Transformer (olah/filter), Loader (simpan ke graf/indeks)</li><li>Integrasi umum: BigQuery, Snowflake, Postgres, Tableau, dan dashboard BI</li><li>Menarik informasi statistik kolom (min, max, null ratio) untuk profil data cepat</li><li>Penjadwalan harian menggunakan Airflow DAG</li><li>Penanganan error parsial agar satu tabel rusak tidak menggagalkan seluruh job</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keandalan ingestion batch diukur dari persentase jadwal harian sukses; bila kesegaran metadata tertinggal &gt; 48 jam, tampilkan peringatan pada antarmuka pengguna.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan: (1) mulai dari 1 Extractor warehouse dan 1 Loader metadata/search; (2) sisipkan Transformer untuk membersihkan awalan sensitif atau menyaring tabel sementara; (3) jadwalkan job pasca-selesainya pipeline ETL pagi agar statistik baris selalu mutakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Tim data menambahkan profil dasar (jumlah baris, persentase null per kolom) lewat Databuilder untuk 100 tabel inti. Saat analis hendak memakai kolom <code>kode_pos</code>, mereka langsung melihat bahwa 64% isinya kosong sebelum sempat menulis satu baris kueri pun. Latihan: urutkan 3 komponen utama Databuilder beserta tugas masing-masing.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada alur pemakaian Databuilder; tidak membahas penulisan ekstensi Python kustom tingkat mendalam.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman ingestion otomatis Bab 4B. Sumber: Amundsen Official Docs: Databuilder Framework</p>
<h4>Kesalahan umum</h4><p>Menjalankan pipeline metadata bersamaan dengan beban berat ETL malam sehingga memicu timeout pada kedua job.</p>
</details>
<details>
<summary><h3>C. Membandingkan DataHub, Amundsen, OpenMetadata, dan Katalog Cloud</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kelebihan, kekurangan, serta kecocokan biaya masing-masing opsi katalog berdasarkan skala dan ekosistem teknologi perusahaan.</p>
<h4>Poin bahasan</h4><ul><li>DataHub: kuat pada arsitektur event-driven, lineage dalam, assertion, dan skala besar</li><li>Amundsen: ringan, cepat dipasang, kuat di UX pencarian sederhana</li><li>OpenMetadata: antarmuka modern terpadu, kuat di kualitas data &amp; kolaborasi</li><li>Katalog Cloud (Google Dataplex, AWS Glue Data Catalog, Unity Catalog): integrasi hak akses IAM bawaan</li><li>Kapan menggunakan katalog cloud sebagai fondasi teknis plus katalog terbuka sebagai lapisan bisnis</li></ul>
<h4>Definisi &amp; notasi</h4><p>Evaluasi platform memakai pembobotan 5 kriteria: Cakupan Konektor (25%), Kekuatan Lineage &amp; Kualitas (25%), Pengalaman Pengguna (20%), Beban Operasional (15%), dan Biaya Total (15%).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) daftar seluruh sumber data, alat BI, dan orchestrator yang wajib terhubung; (2) uji coba (PoC) 2 kandidat selama 2 minggu menggunakan 20 tabel nyata; (3) minta 5 analis bisnis mencoba mencari tabel dan memahami lineage-nya; (4) hitung biaya server dan waktu engineer pemeliharaan setahun.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah tim kecil 15 orang yang 100% berada di ekosistem BigQuery memilih memaksimalkan katalog bawaan cloud untuk kebijakan akses kolom lalu melengkapi lapisan bisnisnya dengan katalog terbuka ringan. Sebaliknya, bank dengan 40+ sumber campuran (Oracle, Kafka, Snowflake, Airflow, Power BI) memilih DataHub karena kebutuhan lineage lintas platform dan event actions. Latihan: pilih kandidat katalog terbaik untuk perusahaan multi-cloud dengan kebutuhan audit lineage ketat.</p>
<h4>Batas Cakupan</h4><p>Membahas evaluasi fungsional platform katalog data; tidak membahas negosiasi harga lisensi SaaS korporat.</p>
<h4>Keterkaitan</h4><p>Merangkum perbandingan praktis antara Bab 4 (DataHub) dan Bab 5 (Amundsen). Sumber: Data Governance: The Definitive Guide, Bab 5: Catalog Selection (2021)</p>
<h4>Kesalahan umum</h4><p>Memilih platform katalog paling kompleks hanya karena daftar fiturnya paling panjang, padahal tim tidak memiliki kapasitas engineer untuk merawatnya.</p>
</details>
<details>
<summary><h3>D. Mencegah Katalog Data Menjadi &#x27;Kuburan Metadata&#x27; (Catalog Adoption)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan strategi adopsi bertahap agar katalog benar-benar dibuka setiap hari oleh analis, engineer, dan tim bisnis.</p>
<h4>Poin bahasan</h4><ul><li>Penyebab gagal adopsi: kosongnya deskripsi saat rilis, tidak ada integrasi ke alur kerja harian</li><li>Strategi 'Empty Room Problem': isi 30–50 dataset terpenting sebelum mengundang seluruh perusahaan</li><li>Membiasakan respons pertanyaan di Slack dengan menempelkan tautan katalog (bukan jawaban lepas)</li><li>Menyematkan lencana tautan katalog langsung di deskripsi dashboard BI</li><li>Menunjuk Duta Katalog (champion) di tiap divisi bisnis</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tingkat retensi katalog diukur dari persentase pengguna aktif bulanan (MAU) dibanding total pegawai yang berinteraksi dengan data; target 90 hari pertama &gt;= 60%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur peluncuran: (1) lakukan kurasi intensif 50 tabel Tier-0 bersama steward; (2) adakan demo singkat 15 menit yang menunjukkan cara menemukan tabel dan mengecek lineage dalam 30 detik; (3) wajibkan tim data menjawab pertanyaan 'data ini ada di mana?' dengan tautan katalog; (4) ukur pencarian gagal tiap dua minggu.</p>
<h4>Contoh &amp; latihan</h4><p>Peluncuran katalog pertama gagal karena 95% tabel tidak memiliki deskripsi. Tim menghentikan promosi selama 3 minggu, mengisi lengkap 40 tabel terpopuler, lalu meluncurkan ulang. Setiap pertanyaan berulang di grup chat dibalas tautan langsung ke katalog. Dalam 2 bulan, rasio pengguna aktif mingguan melonjak dari 12% menjadi 68%. Latihan: tuliskan 3 taktik untuk menghidupkan kembali katalog data yang jarang dibuka.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada manajemen adopsi pengguna katalog; tidak membahas pemasaran produk eksternal.</p>
<h4>Keterkaitan</h4><p>Melengkapi strategi budaya stewardship Bab 2E. Sumber: DAMA-DMBOK2, Bab 12: Catalog Adoption Best Practices (2017)</p>
<h4>Kesalahan umum</h4><p>Mengumumkan katalog kosong kepada ratusan karyawan lalu berharap mereka akan mengisi seluruh deskripsinya secara sukarela.</p>
</details>
<details>
<summary><h3>E. Integrasi Katalog dengan Alur Kerja Harian (BI, dbt, Slack, dan Git)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan katalog data langsung ke tempat tim bekerja sehari-hari agar metadata selalu mutakhir tanpa kerja ganda.</p>
<h4>Poin bahasan</h4><ul><li>Prinsip single source of truth: tulis deskripsi sekali di <code>schema.yml</code> dbt lalu sinkronkan ke katalog</li><li>Menampilkan status kesegaran dan pemilik langsung di samping grafik dashboard BI</li><li>Integrasi bot Slack/Teams untuk mencari istilah atau melihat dampak perubahan skema</li><li>Menjaga konsistensi label lencana Verified dan status kesegaran pada tampilan BI</li><li>Menjaga alur pembaruan dua arah agar tidak menimbulkan konflik versi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Menempatkan definisi kolom dekat dengan kode transformasi (dbt/Git) menurunkan tingkat metadata usang (drift) secara drastis dibanding pengeditan manual terpisah di UI.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) jadikan repositori kode transformasi sebagai sumber utama deskripsi teknis dan tes kualitas; (2) sinkronkan otomatis ke katalog pada setiap rilis CI/CD; (3) aktifkan integrasi komentar dan permintaan akses langsung melalui bot chat kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Tim rekayasa data memelihara deskripsi kolom dan tag <code>owner</code> langsung di berkas <code>schema.yml</code> dbt sebagai satu sumber kebenaran, sehingga setiap rilis otomatis menyinkronkan metadata terbaru ke katalog, menampilkan lencana status kualitas di sebelah dashboard Looker/Tableau, serta memungkinkan bot Slack menjawab pertanyaan definisi dalam 5 detik. Latihan: sebutkan keuntungan menulis definisi kolom di dbt dibandingkan mengetiknya terpisah di UI katalog.</p>
<h4>Batas Cakupan</h4><p>Membahas alur kerja integrasi katalog dengan ekosistem data modern; tidak membahas pengajaran sintaks dbt lanjutan.</p>
<h4>Keterkaitan</h4><p>Menutup bagian katalog data Bab 4–5 dan mengantar ke pelacakan silsilah data (Lineage) pada Bab 6. Sumber: dbt Official Docs: Metadata &amp; Documentation Sync</p>
<h4>Kesalahan umum</h4><p>Membiarkan tim engineering menulis deskripsi di dbt sementara tim bisnis mengedit teks berbeda di UI katalog sehingga timbul dua versi yang saling menimpa.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Data Lineage: Konsep, Granularitas, dan Standar OpenLineage</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pentingnya melacak asal-usul serta aliran transformasi data dari sumber hingga dashboard menggunakan standar terbuka OpenLineage.</p>
<details>
<summary><h3>A. Jenis Lineage: Tabel, Kolom, dan Analisis Hulu-Hilir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan table-level lineage dari column-level lineage serta memilih tingkat rincian sesuai kebutuhan analisis dampak dan audit regulasi.</p>
<h4>Poin bahasan</h4><ul><li>Upstream lineage (dari mana data ini berasal?) vs downstream lineage (siapa yang terdampak?)</li><li>Table-level lineage: cepat dipetakan, cukup untuk gambaran umum ketergantungan job</li><li>Column-level lineage: melacak transformasi spesifik seperti <code>harga * qty = total</code> untuk audit PII</li><li>Lineage fisik (skema database) vs lineage logis (metrik bisnis &amp; dashboard)</li><li>Batas pelacakan ketika data diekspor keluar menjadi spreadsheet manual</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kedalaman dampak (blast radius) sebuah kolom = jumlah seluruh tabel, fitur ML, dan dashboard hilir yang dapat dijangkau dalam graf terarah (DAG) lineage dari kolom tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pemanfaatan: (1) gunakan table-level lineage sebagai peta awal untuk seluruh pipeline; (2) aktifkan column-level lineage pada tabel Tier-0 dan seluruh kolom ber-tag PII/finansial; (3) periksa graf hilir sebelum melakukan penghapusan atau perubahan tipe kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Pada perubahan kolom <code>status_nikah</code>, table-level lineage menunjukkan 40 tabel hilir perlu dicek—terlalu luas dan memakan waktu 2 hari. Dengan column-level lineage, ternyata hanya 3 tabel dan 1 laporan kredit yang benar-benar membaca kolom <code>status_nikah</code>, sehingga verifikasi selesai dalam 20 menit. Latihan: sebutkan 2 kasus nyata ketika column-level lineage wajib dipakai dibanding table-level.</p>
<h4>Batas Cakupan</h4><p>Membahas konsep dan granularitas pelacakan silsilah data; tidak membahas pengembangan parser SQL AST secara manual.</p>
<h4>Keterkaitan</h4><p>Melanjutkan katalog DataHub/Amundsen Bab 4–5 dan mengantar ke arsitektur OpenLineage Bab 6B. Sumber: <a href="https://openlineage.io/docs/">OpenLineage Official Documentation: Overview &amp; Lineage Levels</a></p>
<h4>Kesalahan umum</h4><p>Mengandalkan diagram manual Visio/draw.io untuk lineage yang langsung usang dalam satu minggu begitu ada pipeline baru.</p>
</details>
<details>
<summary><h3>B. Standar OpenLineage: Job, Run, Dataset, dan Facets</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami model objek inti OpenLineage agar informasi lineage dari Airflow, Spark, dbt, dan Flink dapat diseragamkan dalam satu backend katalog.</p>
<h4>Poin bahasan</h4><ul><li>Tiga entitas inti: Job (definisi proses), Run (eksekusi tunggal dengan runId), Dataset (input/output)</li><li>Konsep Facets: blok JSON terstruktur untuk metadata tambahan (schema, columnLineage, sql, dataQuality)</li><li>Enam tahap siklus hidup Run: START, RUNNING, COMPLETE, ABORT, FAIL, OTHER</li><li>Pemisahan namespace seragam agar dua klaster berbeda tidak bertabrakan</li><li>Alur pengiriman event ke backend seperti Marquez atau DataHub</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap event OpenLineage membawa identifikasi unik (<code>eventTime</code>, <code>eventType</code>, <code>run.runId</code>, <code>job.namespace</code>, <code>job.name</code>, <code>inputs</code>, <code>outputs</code>) dalam format JSON berversi skema.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur adopsi: (1) tetapkan konvensi <code>namespace</code> konsisten (misal <code>bigquery://proj_prod</code>, <code>postgres://db_core</code>); (2) aktifkan integrasi OpenLineage bawaan pada orchestrator (Airflow/Spark/dbt); (3) arahkan keluaran event ke Marquez atau DataHub; (4) verifikasi munculnya facets <code>schema</code> dan <code>columnLineage</code> pada satu job uji.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah organisasi menjalankan campuran job SQL di Snowflake, ETL Python di Airflow, dan pemrosesan streaming di Spark. Sebelum memakai OpenLineage, tiap alat menyimpan log lineage sendiri yang tidak tersambung. Setelah seluruhnya memancarkan event OpenLineage standar ke DataHub, satu graf utuh dari Kafka hingga dashboard Looker langsung terbentuk otomatis. Latihan: sebutkan 3 informasi wajib yang dimuat dalam satu objek RunEvent OpenLineage.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada spesifikasi dan model konseptual OpenLineage; tidak membahas penulisan plugin Java kustom.</p>
<h4>Keterkaitan</h4><p>Merujuk dokumentasi resmi OpenLineage dan menghubungkannya ke integrasi katalog Bab 4. Sumber: <a href="https://openlineage.io/docs/">OpenLineage Official Documentation: Spec (Job, Run, Dataset, Facets)</a></p>
<h4>Kesalahan umum</h4><p>Menggunakan nama namespace berbeda-beda antar-alat (misal <code>prod_db</code> di Airflow vs <code>db-produksi</code> di dbt) sehingga graf lineage terputus di tengah.</p>
</details>
<details>
<summary><h3>C. Menangkap Lineage dari SQL, dbt, Airflow, dan Alat BI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan metode ekstraksi lineage otomatis di seluruh lapisan arsitektur data—mulai dari ingestion, transformasi, hingga lapisan laporan.</p>
<h4>Poin bahasan</h4><ul><li>Ekstraksi berbasis manifest &amp; catalog dari dbt (sumber paling bersih untuk transformasi SQL)</li><li>Parsing SQL log (query history) dari data warehouse seperti BigQuery dan Snowflake</li><li>Ekstraksi otomatis operator Airflow via OpenLineage listener</li><li>Menghubungkan lapisan akhir BI (Looker, Superset, Tableau, Power BI) ke tabel sumber</li><li>Menangani celah lineage akibat kueri dinamis atau stored procedure kompleks</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio ketercakupan lineage ujung-ke-ujung = (Jumlah dashboard Tier-0 yang terhubung utuh ke tabel sumber mentah) / (Total dashboard Tier-0) * 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyambungan: (1) mulai dari lapisan tengah (dbt manifest) karena paling cepat dan akurat; (2) tambahkan ingestion log kueri warehouse untuk menangkap transformasi ad-hoc; (3) hubungkan konektor alat BI agar dampak ke laporan pimpinan terlihat; (4) catat pengecualian manual untuk skrip lama yang belum mendukung parsing otomatis.</p>
<h4>Contoh &amp; latihan</h4><p>Tim analitik menyambungkan <code>manifest.json</code> dbt dengan log kueri BigQuery dan metadata dashboard Looker. Kini saat terjadi angka ganjil di laporan eksekutif 'Margin Harian', analis langsung menelusuri garis mundur dari chart → view BI → tabel Gold → model Silver → sumber transaksi mentah hanya dalam 3 klik. Latihan: urutkan 4 lapisan pipeline yang perlu disambungkan agar lineage bersifat end-to-end.</p>
<h4>Batas Cakupan</h4><p>Membahas strategi ekstraksi lineage lintas alat; tidak membahas pengajaran sintaks SQL analitik (dibahas di Buku 25).</p>
<h4>Keterkaitan</h4><p>Melengkapi alur ingestion katalog Bab 4B. Sumber: <a href="https://openlineage.io/docs/">OpenLineage Official Documentation: Integrations (Airflow, Spark, dbt)</a></p>
<h4>Kesalahan umum</h4><p>Membangun lineage lengkap hanya sampai lapisan warehouse sehingga dampak perubahan tabel terhadap dashboard pimpinan tetap tidak terlihat.</p>
</details>
<details>
<summary><h3>D. Analisis Dampak (Impact Analysis) dan Pencegahan Schema Drift</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan graf lineage sebelum merilis perubahan skema agar tidak mematahkan pipeline hilir, model ML, maupun dashboard bisnis.</p>
<h4>Poin bahasan</h4><ul><li>Alur kerja aman sebelum mengubah kolom: Cek Lineage Hilir → Hubungi Pemilik → Migrasi Bertahap</li><li>Pola perubahan aman (expand-and-contract): tambah kolom baru dulu, beri masa transisi, baru hapus kolom lama</li><li>Integrasi pemeriksaan dampak otomatis di Pull Request CI/CD</li><li>Peringatan dini untuk perubahan tipe data, rename kolom, dan penghapusan field</li><li>Mencatat pengecualian perubahan darurat pasca-insiden</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu pemberitahuan aman (deprecation window) untuk perubahan kolom pada tabel Tier-0 umumnya minimal 14–30 hari sejak pemberitahuan terkirim ke seluruh konsumen hilir.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur perubahan skema: (1) identifikasi apakah perubahan bersifat breaking (hapus, ganti nama, persempit tipe data); (2) buka graf lineage hilir dan catat seluruh pemilik aset terdampak; (3) gunakan pola expand-and-contract (sediakan kolom lama &amp; baru paralel); (4) hapus kolom lama hanya setelah log kueri membuktikan 0 pembaca aktif selama 14 hari.</p>
<h4>Contoh &amp; latihan</h4><p>Tim backend berencana mengganti nama kolom <code>user_status</code> menjadi <code>account_state</code>. Pemeriksaan lineage otomatis menemukan 2 model ML deteksi churn dan 5 dashboard aktif membaca <code>user_status</code>. Dengan menerapkan expand-and-contract selama 21 hari, seluruh tim hilir bermigrasi tenang tanpa satu pun insiden produksi. Latihan: jelaskan perbedaan perubahan skema non-breaking vs breaking.</p>
<h4>Batas Cakupan</h4><p>Membahas penggunaan lineage untuk mengelola perubahan skema; tidak membahas alat migrasi database Flyway/Liquibase.</p>
<h4>Keterkaitan</h4><p>Memperkuat aksi event-driven DataHub Actions pada Bab 4D. Sumber: DataHub Official Docs: Impact Analysis &amp; Schema Evolution</p>
<h4>Kesalahan umum</h4><p>Langsung menjalankan perintah <code>ALTER TABLE DROP COLUMN</code> di produksi dengan asumsi 'sepertinya sudah tidak ada yang memakai kolom ini'.</p>
</details>
<details>
<summary><h3>E. Pelacakan Asal Data untuk Audit Regulasi dan Reproduksibilitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan riwayat lineage untuk membuktikan kepada auditor eksternal dari mana sebuah angka laporan keuangan atau risiko berasal.</p>
<h4>Poin bahasan</h4><ul><li>Menyimpan versi lineage historis (audit trail) bersama versi logika transformasi Git</li><li>Menjawab pertanyaan auditor: 'Dari sumber mana angka NPL laporan Q3 ini dihitung?'</li><li>Pelacakan penyebaran data pribadi (PII propagation) untuk memenuhi permintaan hapus data</li><li>Reproduksibilitas laporan lama ketika logika bisnis berubah di masa depan</li><li>Penyusunan paket bukti audit dalam waktu singkat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesiapan audit lineage terukur dari kecepatan menjawab penelusuran sumber suatu angka laporan resmi (target: &lt;= 1 jam lengkap dengan bukti kueri dan runId).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur kesiapan audit: (1) simpan riwayat event lineage minimal 1–3 tahun sesuai ketentuan regulasi industri; (2) pastikan setiap job mencatat <code>git_sha</code> atau versi kode transformasi sebagai facet; (3) lakukan simulasi audit penelusuran 1 angka laporan utama setiap 6 bulan.</p>
<h4>Contoh &amp; latihan</h4><p>Saat pemeriksaan kepatuhan perbankan, auditor mempertanyakan perhitungan rasio kecukupan modal pada laporan kuartal lalu. Dengan menarik arsip OpenLineage, tim menunjukkan secara persis sumber tabel core banking, tanggal tarik data, skrip transformasi SQL pada commit tertentu, serta bukti lulus uji kualitas—seluruh berkas tuntas dalam 35 menit. Latihan: sebutkan 3 bukti yang wajib ada untuk menjamin suatu angka laporan dapat direproduksi ulang.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada penggunaan lineage untuk kepatuhan audit; tidak membahas prosedur hukum pemeriksaan otoritas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengantar ke tata kelola kualitas data pada Bab 7. Sumber: <a href="https://openlineage.io/docs/">OpenLineage Official Documentation: Auditability &amp; Backends</a></p>
<h4>Kesalahan umum</h4><p>Hanya menyimpan kondisi graf lineage terbaru dan menimpa riwayat lama sehingga tidak bisa membuktikan bagaimana angka laporan tahun lalu dihasilkan.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Kualitas Data: Dimensi, Kontrak Data, dan Pengawasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan enam dimensi kualitas data, penetapan ambang ukur kuantitatif, data contracts antara produsen dan konsumen, serta visualisasi skor kualitas di katalog.</p>
<details>
<summary><h3>A. Enam Dimensi Utama Kualitas Data Secara Kuantitatif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur mutu dataset menggunakan enam dimensi objektif: Completeness, Accuracy, Consistency, Timeliness, Uniqueness, dan Validity.</p>
<h4>Poin bahasan</h4><ul><li>Completeness: proporsi nilai wajib yang tidak kosong (non-NULL)</li><li>Uniqueness: ketiadaan duplikasi kunci utama (primary key)</li><li>Validity: kesesuaian nilai terhadap format, domain, atau rentang hukum</li><li>Consistency: keselarasan nilai antar-tabel yang saling berhubungan</li><li>Accuracy &amp; Timeliness: ketepatan terhadap fakta nyata dan ketepatan waktu kedatangan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Completeness (%) = ((Total_Baris - Baris_NULL) / Total_Baris) * 100%; Uniqueness (%) = (Jumlah_Kunci_Unik / Total_Baris) * 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pengukuran: (1) pilih 3 dimensi paling berisiko tinggi bagi tiap tabel (jangan uji semua kolom secara acak); (2) tetapkan rumus SQL dan ambang batas lulus eksplisit (misal <code>nik</code> completeness &gt;= 99,5%); (3) jadwalkan pengujian otomatis setelah setiap kali tabel diperbarui.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel <code>nasabah</code> berisi 100.000 baris: ditemukan 400 baris dengan <code>email</code> kosong (Completeness = 99,6%) dan 150 baris memiliki <code>no_ktp</code> ganda (Uniqueness = 99,85%). Walaupun angkanya tampak tinggi, 150 KTP ganda tersebut berpotensi menimbulkan duplikasi pengiriman kartu dan temuan audit KYC. Aturan <code>uniqueness == 100%</code> wajib dipasang sebagai gerbang gagal pipeline. Latihan: tentukan dimensi kualitas yang tepat untuk masalah 'tanggal lahir bernilai tahun 2099'.</p>
<h4>Batas Cakupan</h4><p>Membahas definisi dan rumus dimensi kualitas data untuk tata kelola; tidak membahas teknik pembersihan data pandas/Spark.</p>
<h4>Keterkaitan</h4><p>Melengkapi lencana kualitas (Assertions) pada DataHub Bab 4C. Sumber: DAMA-DMBOK2, Bab 13: Data Quality Dimensions (2017)</p>
<h4>Kesalahan umum</h4><p>Menilai kualitas data secara subjektif ('datanya cukup bagus kok') tanpa pernah mendefinisikan persentase lulus yang terukur.</p>
</details>
<details>
<summary><h3>B. Data Contracts: Perjanjian Eksplisit Produsen dan Konsumen Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari kejutan perubahan skema dan penurunan mutu dari tim aplikasi hulu melalui kontrak data terstruktur (schema, SLA, semantik).</p>
<h4>Poin bahasan</h4><ul><li>Isi wajib Data Contract: skema kolom &amp; tipe, aturan kualitas, pemilik, SLA kesegaran, dan kebijakan perubahan</li><li>Menulis kontrak dalam format YAML/JSON terversi di Git</li><li>Verifikasi otomatis kontrak di pipeline CI sebelum kode aplikasi dirilis</li><li>Pola pemisahan skema internal aplikasi dari skema publik untuk analitik (interface contract)</li><li>Prosedur eskalasi dan karantina data (dead-letter) saat kontrak dilanggar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pelanggaran kontrak terjadi bila perubahan produsen melanggar minimal 1 syarat skema, SLA kesegaran, atau ambang batas kualitas yang disepakati bersama konsumen.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan: (1) mulai dari 3–5 aliran data paling kritis (misal event transaksi pembayaran); (2) sepakati skema kolom, arti bisnis, dan batas null bersama tim backend dan data; (3) simpan kontrak di repositori Git dan pasang pemeriksaan otomatis di CI/CD; (4) arahkan data melanggar kontrak ke tabel karantina agar tidak meracuni tabel utama.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelumnya, tim backend mengubah satuan kolom <code>amount</code> dari Rupiah utuh menjadi sen tanpa memberi tahu tim data—membuat laporan omzet harian mendadak melonjak 100 kali lipat. Setelah kontrak data menetapkan satuan eksplisit <code>amount_idr</code> bertipe integer positif dan memvalidasi rentang wajar di CI, kesalahan satuan tertangkap sebelum masuk produksi. Latihan: tuliskan 4 komponen utama kontrak data untuk event <code>pembayaran_berhasil</code>.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada konsep dan tata kelola kontrak data; tidak membahas implementasi broker schema registry Kafka secara teknis (dibahas di rumpun Rekayasa Data).</p>
<h4>Keterkaitan</h4><p>Memperkuat pencegahan schema drift Bab 6D. Sumber: Driving Data Quality with Data Contracts (Andrew Jones, 2023)</p>
<h4>Kesalahan umum</h4><p>Menganggap kontrak data hanya sebagai dokumen Word yang ditandatangani sekali tanpa validasi otomatis saat kode berubah.</p>
</details>
<details>
<summary><h3>C. Data Observability dan Deteksi Anomali Kualitas Otomatis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi masalah data yang tidak terduga (unknown unknowns) lewat lima pilar observabilitas: Freshness, Volume, Schema, Distribution, dan Lineage.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan pengujian aturan statis (known unknowns) vs observabilitas otomatis (unknown unknowns)</li><li>Memantau perubahan mendadak persentase NULL, nilai minimum/maksimum, dan jumlah kategori unik</li><li>Menghubungkan peringatan kualitas ke pemilik dataset di katalog</li><li>Mengurangi kebisingan peringatan dengan ambang musiman hari kerja vs akhir pekan</li><li>Alur triase insiden kualitas data agar tim bisnis cepat diberi peringatan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perubahan distribusi dapat dipantau dari selisih metrik statistik harian terhadap rentang kuartil historis (IQR) atau persentase perubahan volume baris dibanding median 14 hari.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pemantauan: (1) aktifkan uji statis (dbt tests / Great Expectations) untuk kunci utama dan domain nilai penting; (2) lapisi dengan observabilitas otomatis untuk mendeteksi anomali volume dan freshness; (3) tampilkan status 'Kualitas Sedang Diperiksa' di katalog dan dashboard agar analis tidak memakai data rusak.</p>
<h4>Contoh &amp; latihan</h4><p>Pada hari Senin, nilai rata-rata transaksi di kolom <code>discount_pct</code> tetap berada di rentang valid 0–100%, namun tiba-tiba bergeser dari rata-rata 8% menjadi 42% akibat bug konfigurasi promo. Uji validitas statis tidak menangkapnya, tetapi observabilitas distribusi mendeteksi lonjakan tak wajar dalam 10 menit dan langsung memberi tahu tim bisnis. Latihan: berikan 1 contoh masalah data yang lolos uji skema tetapi tertangkap oleh pemantauan distribusi.</p>
<h4>Batas Cakupan</h4><p>Membahas pengawasan kualitas dalam tata kelola data; tidak membahas pemantauan infrastruktur server (dibahas di Buku 27).</p>
<h4>Keterkaitan</h4><p>Menghubungkan pilar lineage Bab 6 dengan kesehatan dashboard operasional. Sumber: Data Quality Fundamentals, Bab 2: Five Pillars of Observability (Moses et al., 2022)</p>
<h4>Kesalahan umum</h4><p>Membiarkan pengguna bisnis menemukan angka aneh di rapat direksi lebih dulu daripada sistem peringatan tim data.</p>
</details>
<details>
<summary><h3>D. Integrasi Alat Uji Kualitas (dbt Tests &amp; Great Expectations) ke Katalog</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menampilkan hasil pengujian kualitas otomatis secara transparan di halaman dataset katalog sehingga konsumen tahu apakah sebuah tabel layak dipakai.</p>
<h4>Poin bahasan</h4><ul><li>Keunggulan menampilkan hasil tes tepat di samping definisi kolom katalog</li><li>Pengelompokan tingkat keparahan tes: <code>warn</code> (peringatan) vs <code>error</code> (hentikan pipeline)</li><li>Menulis pesan error yang menjelaskan dampak bisnis bagi steward</li><li>Menyimpan riwayat skor kualitas 30–90 hari untuk melihat tren perbaikan</li><li>Tautan cepat dari kartu peringatan menuju log kueri penyebab gagal</li></ul>
<h4>Definisi &amp; notasi</h4><p>Skor Kesehatan Tabel = (Jumlah uji kualitas lulus) / (Total uji kualitas aktif) * 100%. Dataset berlabel 'Certified' wajib menjaga skor &gt;= 99% selama 30 hari terakhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) rancang uji wajib (<code>unique</code>, <code>not_null</code>, <code>accepted_values</code>, <code>relationships</code>) pada setiap tabel Gold; (2) kirim hasil eksekusi pengujian melalui integrasi katalog (misal OpenLineage DataQuality facet atau DataHub Assertions); (3) tampilkan lencana warna di halaman katalog.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah tabel <code>fct_pinjaman</code> memiliki 15 aturan uji kualitas dbt yang berjalan otomatis tiap pukul 04.30 WIB. Pagi ini 14 lulus dan 1 gagal (<code>accepted_values</code> menemukan kode produk kredit baru <code>KTA_PROMO</code> yang belum didaftarkan). Status gagal otomatis muncul di DataHub beserta daftar 2 dashboard terdampak sehingga steward langsung memperbarui referensi dalam 15 menit. Latihan: tentukan aturan mana yang layak diberi tingkat <code>error</code> vs <code>warn</code> pada tabel transaksi.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada pelaporan hasil uji kualitas ke dalam katalog tata kelola; tidak membahas pengajaran lengkap framework Great Expectations.</p>
<h4>Keterkaitan</h4><p>Merealisasikan Assertions di DataHub Bab 4C. Sumber: DataHub Official Docs: dbt &amp; Great Expectations Assertions</p>
<h4>Kesalahan umum</h4><p>Menjalankan ratusan uji kualitas otomatis namun mengarahkan semua hasilnya ke folder log mati yang tidak pernah dilihat steward maupun analis.</p>
</details>
<details>
<summary><h3>E. Data Issue Management dan Perbaikan di Hulu (Root Cause Fixing)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun alur penyelesaian isu kualitas data yang rapi agar masalah diperbaiki di sistem sumber, bukan terus-menerus ditambal di SQL laporan.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa menambal data rusak di lapisan BI hanya menciptakan utang teknis berbahaya</li><li>Alur tiket kualitas: Deteksi → Triase Steward → Analisis Dampak Lineage → Perbaikan Hulu → Verifikasi</li><li>Menentukan SLA penyelesaian isu berdasarkan tingkat keparahan (P1–P3)</li><li>Melaporkan tren jumlah insiden kualitas berulang kepada Data Governance Council</li><li>Mencatat pengecualian data lama (historical debt) secara transparan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio perbaikan akar masalah = (Isu kualitas yang diperbaiki di sistem sumber/aplikasi) / (Total isu kualitas terselesaikan) * 100%. Target sehat adalah &gt;= 75%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur manajemen isu: (1) buka tiket berlabel dataset dan dimensi kualitas yang gagal; (2) periksa dampak hilir lewat lineage; (3) jika kesalahan berasal dari validasi formulir aplikasi yang lemah, arahkan perbaikan ke tim aplikasi; (4) verifikasi ulang bahwa skor kualitas kembali pulih sebelum menutup tiket.</p>
<h4>Contoh &amp; latihan</h4><p>Selama berbulan-bulan, lima analis berbeda masing-masing menambahkan filter <code>WHERE kode_kota != 'XX'</code> di kueri laporan mereka untuk menutupi bug pilihan wilayah di aplikasi cabang. Setelah steward mendokumentasikan kerugian waktu dan mengajukan perbaikan validasi langsung di aplikasi hulu, data kotor berhenti masuk untuk seterusnya. Latihan: jelaskan risiko menambal kesalahan data secara diam-diam di dashboard akhir.</p>
<h4>Batas Cakupan</h4><p>Membahas manajemen penyelesaian isu kualitas data; tidak membahas pengembangan aplikasi front-end.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dan mengantar ke manajemen akses kontrol Bab 8. Sumber: DAMA-DMBOK2, Bab 13: Root Cause Data Issue Management (2017)</p>
<h4>Kesalahan umum</h4><p>Menyalahkan analis data atas angka laporan yang meleset ketika akar masalah sebenarnya adalah ketiadaan validasi input di aplikasi operasional.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Kontrol Akses Data: RBAC, ABAC, dan Perlindungan Baris/Kolom</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan prinsip least privilege secara terukur melalui Role-Based dan Attribute-Based Access Control serta penyamaran data sensitif di gudang data.</p>
<details>
<summary><h3>A. Prinsip Least Privilege dan Zero Trust pada Akses Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membatasi hak baca dan tulis data seminimal mungkin sesuai kebutuhan tugas nyata serta melakukan peninjauan berkala agar hak akses tidak menumpuk.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan akses baca (SELECT), tulis (INSERT/UPDATE), ekspor massal, dan akses metadata</li><li>Risiko privilege creep saat karyawan berpindah divisi tanpa mencabut akses lama</li><li>Penerapan akses berbatas waktu (just-in-time / temporary access) untuk kebutuhan audit atau debug</li><li>Memisahkan akun layanan pipeline (service account) dari akun manusia</li><li>Kewajiban pencabutan akses otomatis saat offboarding karyawan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prinsip least privilege terukur dari rasio akun berhak akses berlebih (excess privilege ratio) = (Akun punya akses dataset yang tidak pernah dibaca 90 hari) / (Total akun) * 100%; target &lt;= 10%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penertiban akses: (1) kunci default akses ke 'Deny All' untuk dataset Rahasia dan Terbatas; (2) berikan akses hanya melalui grup peran, bukan per individu; (3) terapkan persetujuan berbatas waktu (misal 7 hari) untuk keperluan investigasi insiden; (4) jadwalkan peninjauan akses kuartalan (access recertification).</p>
<h4>Contoh &amp; latihan</h4><p>Audit akses kuartalan di sebuah bank menemukan 14 mantan staf pemasaran yang pindah ke divisi umum masih memegang izin baca penuh ke tabel kontak 500.000 nasabah karena tidak ada pencabutan otomatis. Setelah berpindah ke kontrol berbasis grup peran dari HRIS dan review 90 hari, celah tersebut tertutup total. Latihan: sebutkan 3 risiko ketika tim memberikan akses <code>SELECT *</code> seluruh skema kepada semua analis baru.</p>
<h4>Batas Cakupan</h4><p>Membahas kebijakan dan desain kontrol akses data; tidak membahas kriptografi autentikasi atau konfigurasi firewall (dibahas di Buku 13–18).</p>
<h4>Keterkaitan</h4><p>Menerapkan klasifikasi data Bab 3C pada pengelolaan izin. Sumber: Data Governance: The Definitive Guide, Bab 6: Access Control Principles (2021)</p>
<h4>Kesalahan umum</h4><p>Memberikan izin akses langsung kepada nama email individu secara ad-hoc sehingga mustahil diaudit saat tim membesar.</p>
</details>
<details>
<summary><h3>B. Role-Based Access Control (RBAC) vs Attribute-Based Access Control (ABAC)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih model kontrol akses yang paling bersih dan tahan skala antara pengelompokan peran (RBAC) dan kebijakan berbasis atribut/tag (ABAC).</p>
<h4>Poin bahasan</h4><ul><li>RBAC: izin diberikan pada peran pekerjaan (<code>role_finance_analyst</code>, <code>role_risk_lead</code>)</li><li>ABAC: izin dievaluasi dinamis berdasarkan atribut pengguna, lingkungan, dan tag data (<code>dept == region</code> &amp;&amp; <code>tag != pii</code>)</li><li>Kelemahan RBAC murni: ledakan jumlah peran (role explosion) di organisasi kompleks</li><li>Pola hibrida modern: RBAC untuk akses dasar + ABAC (berbasis tag katalog) untuk kolom sensitif</li><li>Penerapan Policy-as-Code yang disimpan di Git</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada model ABAC berbasis tag, 1 aturan global ('Masking semua kolom ber-tag <code>pii.direct</code> untuk peran non-DPO') secara otomatis melindungi 1.000 kolom baru begitu diberi tag di katalog.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur desain akses: (1) bangun 5–10 peran RBAC dasar mengikuti fungsi bisnis; (2) bila kombinasi wilayah/divisi menghasilkan &gt; 50 peran, beralihlah ke aturan ABAC berbasis atribut pengguna dan tag dataset; (3) simpan definisi kebijakan dalam Git agar setiap perubahan akses melalui proses review.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan dengan 12 cabang dan 4 divisi membutuhkan 48 peran terpisah di RBAC murni. Dengan menggabungkan 4 peran dasar (Analis, Manajer, Auditor, Admin) ditambah kebijakan ABAC berdasarkan atribut <code>cabang_pengguna == cabang_data</code>, jumlah peran yang dikelola turun dari 48 menjadi 4 dengan keamanan tetap setara. Latihan: tentukan apakah RBAC atau ABAC lebih tepat untuk aturan 'staf hanya boleh melihat data nasabah sesuai wilayah kerjanya'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada desain model kebijakan akses data; tidak membahas sintaks IAM spesifik tiap vendor cloud secara mendalam.</p>
<h4>Keterkaitan</h4><p>Menghubungkan tag klasifikasi PII Bab 3D dengan penegakan otomatis kebijakan akses. Sumber: NIST RBAC &amp; ABAC Reference Concepts; Data Governance Guide (2021)</p>
<h4>Kesalahan umum</h4><p>Membuat ratusan peran khusus seperti <code>role_analis_jakarta_kartu_kredit_tanpa_nik</code> yang mustahil dipelihara.</p>
</details>
<details>
<summary><h3>C. Row-Level Security (RLS) dan Column-Level Masking</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengamankan data dalam satu tabel tunggal agar pengguna berbeda hanya melihat baris dan nilai kolom sensitif yang sesuai dengan wewenangnya.</p>
<h4>Poin bahasan</h4><ul><li>Row-Level Security (RLS): menyaring baris otomatis (misal manajer cabang Bandung hanya melihat baris Bandung)</li><li>Column-Level Security: memblokir akses kolom sensitif atau menyamarkannya (dynamic data masking)</li><li>Contoh format masking aman: <code>email</code> → <code>a***@domain.com</code>, <code>nik</code> → <code>3171********0004</code>, <code>gaji</code> → NULL</li><li>Kelebihan satu tabel bersama dengan RLS dibanding menggandakan tabel per divisi</li><li>Menguji kebijakan RLS/masking menggunakan akun uji berbagai peran</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi penyimpanan meningkat signifikan karena 1 tabel tunggal ber-RLS menggantikan N salinan tabel terpisah untuk N cabang atau divisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur implementasi: (1) identifikasi kolom sensitif berdasarkan tag PII katalog; (2) terapkan kebijakan dynamic masking sehingga pengguna umum tetap bisa menghitung <code>COUNT(*)</code> atau agregasi tanpa melihat identitas mentah; (3) pasang kebijakan RLS pada tabel transaksi multi-cabang; (4) wajib uji tampilan hasil kueri dengan akun non-admin sebelum dirilis.</p>
<h4>Contoh &amp; latihan</h4><p>Tim analitik ingin membuat dashboard performa penjualan untuk 15 kepala cabang tanpa menggandakan 15 tabel. Dengan Row-Level Security pada kolom <code>kode_cabang</code> dan dynamic masking pada kolom <code>no_hp_pelanggan</code>, satu dashboard melayani seluruh 15 kepala cabang dengan aman—masing-masing hanya melihat angka cabangnya sendiri dan nomor HP tersamar. Latihan: tentukan pola penyamaran tepat untuk kolom <code>nomor_rekening</code> dan <code>tanggal_lahir</code>.</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip tata kelola RLS dan dynamic masking; tidak membahas algoritma hashing kriptografis (dibahas di Buku 13–18).</p>
<h4>Keterkaitan</h4><p>Melengkapi penerapan kebijakan akses Bab 8B dan mendukung prinsip minimasi data UU PDP pada Bab 9. Sumber: Data Governance: The Definitive Guide, Bab 6: Masking &amp; RLS (2021)</p>
<h4>Kesalahan umum</h4><p>Membuat puluhan view salinan terpisah per pengguna lalu lupa memperbarui filter ketika ada cabang atau kolom sensitif baru.</p>
</details>
<details>
<summary><h3>D. Alur Persetujuan Akses Mandiri (Self-Service Access Request)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempercepat proses pengajuan izin data yang sah sekaligus mempertahankan jejak audit lengkap tanpa melalui pesan chat informal.</p>
<h4>Poin bahasan</h4><ul><li>Alur standar: Cari di Katalog → Klik Minta Akses → Isi Alasan Bisnis → Persetujuan Data Owner → Eksekusi Otomatis</li><li>Persyaratan alasan bisnis dan masa berlaku izin (time-bound approval)</li><li>Integrasi tiket persetujuan ke Slack/Teams/Jira agar pemilik cepat merespons</li><li>Pembedaan jalur cepat (auto-approve untuk data Internal) vs ketat (Owner + DPO untuk data Terbatas)</li><li>Pencatatan riwayat siapa menyetujui apa dan kapan untuk keperluan audit</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kualitas layanan akses diukur dari median Time-to-Access (TTA): target &lt; 2 jam untuk data Internal dan &lt; 2 hari kerja untuk data Rahasia/Terbatas.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyiapan: (1) hapus kebiasaan meminta akses data lewat pesan pribadi di WhatsApp atau Slack; (2) arahkan semua permintaan melalui formulir terstandar di katalog/portal tiket; (3) wajibkan pencantuman tujuan penggunaan dan durasi; (4) otomatis cabut izin sementara saat masa berlaku berakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelum ada alur mandiri, permintaan akses ke tabel transaksi memakan rata-rata 6 hari dan tidak memiliki jejak alasan. Setelah disambungkan ke alur otomatis dengan persetujuan Data Owner di Slack, TTA turun menjadi 45 menit untuk akses analitik sah dan seluruh riwayat persetujuan siap dicetak saat audit. Latihan: rancang 4 bidang wajib dalam formulir permintaan akses dataset Rahasia.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada proses tata kelola permintaan akses; tidak membahas implementasi software ITSM.</p>
<h4>Keterkaitan</h4><p>Mewujudkan model enabling governance Bab 1C secara operasional. Sumber: DataHub Official Docs: Self-Service Access Workflows</p>
<h4>Kesalahan umum</h4><p>Menyetujui permintaan akses 'izin semua tabel untuk proyek baru' secara permanen tanpa batas waktu maupun alasan spesifik.</p>
</details>
<details>
<summary><h3>E. Audit Log Akses dan Deteksi Pola Pengambilan Data Tidak Wajar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencatat dan memantau seluruh aktivitas pembacaan data sensitif agar akses mencurigakan atau penyalahgunaan wewenang internal dapat segera terdeteksi.</p>
<h4>Poin bahasan</h4><ul><li>Log audit minimum: siapa (<code>user</code>), apa (<code>table/column</code>), kapan (<code>timestamp</code>), dari mana (<code>IP/app</code>), berapa baris</li><li>Mendeteksi anomali seperti pengunduhan jutaan baris PII di luar jam kerja</li><li>Pemisahan log audit di penyimpanan terisolasi (append-only) agar tidak bisa diubah administrator data</li><li>Laporan berkala kepada Data Owner mengenai siapa saja yang mengakses tabel Terbatasnya</li><li>Retensi log audit sesuai kebutuhan hukum dan regulasi (umumnya 1–5 tahun)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peringatan akses tidak wajar aktif ketika jumlah baris PII yang dibaca seorang pengguna dalam 1 jam melebihi ambang 5x median historis perannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pengawasan: (1) aktifkan pencatatan query audit log di seluruh warehouse dan BI; (2) tandai kueri yang menyentuh kolom ber-tag <code>Restricted/PII</code>; (3) kirim ringkasan mingguan kepada tim keamanan untuk meninjau ekspor volume besar; (4) lakukan uji penelusuran log secara acak per kuartal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada hari Minggu pukul 23.15 WIB, satu akun analis mengekspor 400.000 baris kolom email dan nomor telepon pelanggan dari data warehouse. Sistem pemantau audit log langsung memicu peringatan ke tim keamanan karena melampaui batas normal harian (rata-rata 500 baris agregat) sehingga akses akun tersebut segera dibekukan untuk verifikasi. Latihan: sebutkan 4 informasi wajib yang harus tercatat dalam log audit akses tabel sensitif.</p>
<h4>Batas Cakupan</h4><p>Membahas pemantauan tata kelola akses data; tidak membahas forensik siber mendalam.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dan menyiapkan fondasi kepatuhan regulasi privasi pada Bab 9–10. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022 (UU PDP), Pasal 35–39</a></p>
<h4>Kesalahan umum</h4><p>Mengaktifkan pencatatan audit log di semua tabel namun tidak pernah meninjau ataupun memasang peringatan untuk ekspor data sensitif berukuran besar.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Kepatuhan Regulasi Privasi: GDPR dan UU PDP Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah bagaimana katalog data, lineage, klasifikasi, dan kontrol akses diterapkan untuk memenuhi kewajiban nyata GDPR serta UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP).</p>
<details>
<summary><h3>A. Prinsip Utama UU PDP No. 27 Tahun 2022 bagi Pengelola Data</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami prinsip hukum pemrosesan data pribadi di Indonesia dan menerjemahkannya langsung ke aturan teknis di katalog serta pipeline data.</p>
<h4>Poin bahasan</h4><ul><li>Tujuh prinsip pemrosesan: terbatas &amp; spesifik, sah secara hukum, transparan, akurat, terjamin keamanannya, terbatas retensi, bertanggung jawab</li><li>Perbedaan data pribadi umum (nama, email, jenis kelamin) vs data pribadi spesifik (kesehatan, biometrik, keuangan, anak, catatan kejahatan)</li><li>Peran Pengendali Data Pribadi (Data Controller) vs Prosesor Data Pribadi (Data Processor)</li><li>Kewajiban dasar pemrosesan sah (persetujuan eksplisit, kontrak, kewajiban hukum, kepentingan vital/publik/sah)</li><li>Sanksi administratif hingga denda maksimal 2% pendapatan tahunan bagi pelanggaran berat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada UU No. 27 Tahun 2022, sanksi denda administratif paling tinggi mencapai 2% dari pendapatan tahunan atau penerimaan tahunan terhadap variabel pelanggaran (Pasal 57).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan kepatuhan: (1) tandai seluruh kolom di katalog apakah termasuk data pribadi umum atau spesifik; (2) dokumentasikan dasar hukum pemrosesan (legal basis) dan tujuan spesifik untuk setiap tabel; (3) pastikan tidak ada data pribadi yang dipakai melampaui tujuan awalnya tanpa persetujuan baru.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah aplikasi fintech mengumpulkan data lokasi GPS dan daftar kontak saat pengajuan pinjaman. Katalog menandai data tersebut sebagai berisiko tinggi dan memaksa tim memverifikasi dasar hukum serta relevansinya (minimasi data). Kolom yang tidak relevan dengan penilaian risiko dihapus dari pipeline analitik. Latihan: klasifikasikan 4 kolom berikut ke data pribadi umum atau spesifik menurut UU PDP (alamat email, golongan darah/rekam medis, status perkawinan, data biometrik wajah).</p>
<h4>Batas Cakupan</h4><p>Membahas penerjemahan prinsip UU PDP ke dalam tata kelola data dan katalog; bukan nasihat hukum litigasi resmi.</p>
<h4>Keterkaitan</h4><p>Merujuk teks resmi UU No. 27 Tahun 2022 di JDIH BPK dan menghubungkan klasifikasi PII Bab 3D. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi (JDIH BPK)</a></p>
<h4>Kesalahan umum</h4><p>Mengira UU PDP hanya berlaku bagi perusahaan teknologi besar padahal seluruh entitas yang memproses data pribadi di Indonesia wajib mematuhinya.</p>
</details>
<details>
<summary><h3>B. Perbandingan Praktis GDPR dan UU PDP dalam Operasi Katalog</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan kesamaan dan perbedaan operasional antara GDPR (Uni Eropa) dan UU PDP Indonesia bagi organisasi yang beroperasi lintas wilayah.</p>
<h4>Poin bahasan</h4><ul><li>Kesamaan inti: prinsip minimasi, hak subjek data, kewajiban DPO/PPDP, pencatatan RoPA, dan notifikasi kebocoran</li><li>Batas waktu notifikasi kebocoran data: sama-sama 72 jam (3x24 jam) kepada otoritas dan subjek terdampak</li><li>Perbedaan batas sanksi: GDPR hingga 4% omzet global / EUR 20 juta; UU PDP hingga 2% pendapatan tahunan</li><li>Aturan transfer data lintas negara (cross-border data transfer) dan kecukupan perlindungan</li><li>Menjaga satu katalog terpadu yang memenuhi standar tertinggi dari keduanya</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dengan merancang tata kelola memenuhi syarat terketat (superset), perusahaan menghemat biaya pemeliharaan dua sistem kepatuhan terpisah untuk GDPR dan UU PDP.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyelarasan: (1) tambahkan atribut lokasi penyimpanan data (data residency region) pada setiap dataset di katalog; (2) catat apakah tabel melibatkan subjek data UE atau Indonesia; (3) jalankan prosedur DPIA dan notifikasi 72 jam seragam lintas wilayah.</p>
<h4>Contoh &amp; latihan</h4><p>Platform e-commerce regional memiliki pelanggan di Jakarta dan beberapa negara Eropa. Daripada membangun dua katalog terpisah, tim menempelkan tag yurisdiksi (<code>jurisdiction:ID</code>, <code>jurisdiction:EU</code>) pada tabel pelanggan dan menegakkan batas retensi serta SLA notifikasi 72 jam yang berlaku seragam. Latihan: sebutkan 3 kewajiban yang serupa antara GDPR dan UU PDP.</p>
<h4>Batas Cakupan</h4><p>Membahas perbandingan operasional katalog untuk GDPR dan UU PDP; tidak membahas hukum internasional perdata.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman peran DPO Bab 2C. Sumber: GDPR (EU 2016/679) &amp; <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022</a></p>
<h4>Kesalahan umum</h4><p>Mengasumsikan aturan privasi Eropa tidak relevan untuk pasar Indonesia padahal struktur kepatuhan UU PDP sangat selaras dengan standar global tersebut.</p>
</details>
<details>
<summary><h3>C. Record of Processing Activities (RoPA) Terintegrasi Katalog</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun inventaris resmi aktivitas pemrosesan data pribadi (RoPA) secara dinamis dari metadata katalog, bukan spreadsheet statis yang cepat usang.</p>
<h4>Poin bahasan</h4><ul><li>Field wajib RoPA: nama proses, tujuan, kategori subjek &amp; data, dasar hukum, penerima pihak ketiga, negara penyimpanan, masa retensi</li><li>Menarik aliran data aktual secara otomatis dari lineage untuk mengisi kolom 'aliran masuk/keluar'</li><li>Meninjau dan menandatangani ulang RoPA minimal tiap 6 bulan</li><li>Manfaat RoPA sebagai dokumen pertama yang diminta regulator saat audit</li><li>Menyinkronkan penambahan tabel PII baru dengan pembaruan RoPA</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kepatuhan RoPA = (Jumlah proses bisnis ber-PII yang tercatat lengkap dan aktif di katalog) / (Total proses bisnis ber-PII) * 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur otomatisasi RoPA: (1) definisikan templat metadata khusus 'RoPA' pada domain katalog; (2) tautkan tiap aktivitas pemrosesan ke dataset dan pihak ketiga penerima (misal vendor cloud, payment gateway); (3) ekspor laporan RoPA otomatis dalam format PDF/CSV setiap kuartal untuk arsip DPO.</p>
<h4>Contoh &amp; latihan</h4><p>Saat diminta memperlihatkan peta pemrosesan data nasabah, tim DPO tidak perlu mengirim kuesioner manual ke 15 divisi selama sebulan. Melalui tag domain dan lineage katalog, laporan RoPA lengkap mencakup 28 aktivitas pemrosesan beserta masa retensi dan lokasi server berhasil diekspor dalam 10 menit. Latihan: sebutkan 4 informasi wajib yang harus tercantum dalam catatan RoPA.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada penyusunan RoPA berbasis katalog data; tidak membahas pembuatan kebijakan privasi situs web.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pelacakan lineage Bab 6E dengan kewajiban administrasi UU PDP. Sumber: GDPR Pasal 30 (RoPA) &amp; <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU PDP Pasal 31</a></p>
<h4>Kesalahan umum</h4><p>Menyimpan RoPA di satu file Excel lokal yang tidak pernah diperbarui ketika pipeline baru atau vendor baru ditambahkan.</p>
</details>
<details>
<summary><h3>D. Memenuhi Hak Subjek Data (DSAR &amp; Hak Penghapusan Data)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan katalog dan lineage untuk menemukan, mengekspor, memperbaiki, atau menghapus data seorang individu di seluruh sistem dalam batas waktu hukum.</p>
<h4>Poin bahasan</h4><ul><li>Jenis hak subjek data: akses, koreksi, penghapusan (erasure), penarikan persetujuan, portabilitas</li><li>Mengapa menghapus data di database utama saja gagal bila salinannya masih tersebar di data warehouse</li><li>Memanfaatkan lineage untuk membangun daftar lengkap seluruh tabel yang menyimpan <code>user_id</code></li><li>Perbedaan hapus fisik (hard delete) vs anonimisasi (menjaga integritas angka agregat historis)</li><li>Pencatatan bukti penyelesaian permintaan tanpa menyimpan ulang isi data sensitif</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada sistem analitik, anonimisasi permanen (menghapus/mengacak pengenal pribadi sementara mempertahankan angka transaksi agregat) memungkinkan pemenuhan hak hapus tanpa merusak laporan keuangan masa lalu.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penanganan DSAR: (1) terima dan verifikasi identitas pemohon; (2) gunakan graf lineage ber-tag PII untuk menemukan seluruh tabel terkait <code>user_id</code> pemohon; (3) jalankan skrip penghapusan/anonimisasi terotomasi di sistem operasional dan data lake; (4) simpan catatan audit bukti penyelesaian (timestamp &amp; ID tiket) dalam batas waktu hukum (umumnya 3x24 jam konfirmasi / 30 hari tuntas sesuai aturan terkait).</p>
<h4>Contoh &amp; latihan</h4><p>Seorang mantan pelanggan meminta seluruh data pribadinya dihapus. Melalui graf lineage PII, tim menemukan data pelanggan tersebut ada di 4 tempat: database produksi, tabel analitik <code>dim_pelanggan</code>, cadangan ekspor CRM, dan arsip log pemasaran. Seluruhnya dibersihkan atau dianonimkan secara tuntas sehingga laporan pendapatan historis tetap akurat namun identitas pelanggan tidak lagi tersisa. Latihan: jelaskan mengapa anonimisasi lebih aman untuk tabel transaksi keuangan dibanding menghapus seluruh baris.</p>
<h4>Batas Cakupan</h4><p>Membahas alur tata kelola dan lineage untuk memenuhi hak subjek data; tidak membahas pemrograman API penghapusan aplikasi.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan column-level lineage Bab 6A dan PII tagging Bab 3D. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022, Pasal 5–13 (Hak Subjek Data)</a></p>
<h4>Kesalahan umum</h4><p>Menghapus baris transaksi dari database utama tanpa membersihkan salinan tabel di data warehouse dan cadangan CSV bulanan.</p>
</details>
<details>
<summary><h3>E. Kebijakan Retensi Data, Archiving, dan Notifikasi Kebocoran 72 Jam</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas waktu penyimpanan data pribadi agar tidak menumpuk risiko selamanya serta menyiapkan alur respons cepat 3x24 jam saat terjadi insiden data.</p>
<h4>Poin bahasan</h4><ul><li>Menentukan masa retensi per kategori data sesuai hukum (misal data pajak/keuangan wajib disimpan lebih lama dari data log sementara)</li><li>Otomatisasi penghapusan atau anonimisasi saat masa retensi berakhir</li><li>Menyiapkan playbook respons insiden privasi 3x24 jam (UU PDP Pasal 46)</li><li>Menentukan fakta wajib dalam surat pemberitahuan kebocoran: data apa terungkap, kapan, dan langkah mitigasi</li><li>Meminimalkan dampak kebocoran melalui klasifikasi dan retensi ketat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Semakin lama data pribadi tak terpakai disimpan, semakin besar eksposur risiko kebocoran tanpa memberikan nilai bisnis tambahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur retensi &amp; kesiapan 72 jam: (1) cantumkan tag <code>retention_days</code> di setiap dataset PII katalog; (2) jalankan job pembersihan terjadwal otomatis untuk menghapus/menganonimkan data melewati batas; (3) lakukan latihan simulasi 1 kali setahun menggunakan katalog untuk menghitung cepat tabel dan jumlah subjek terdampak bila terjadi kebocoran.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah perusahaan menyimpan log transaksi penuh berisi alamat dan nomor HP selama 8 tahun padahal kebutuhan operasional hanya 1 tahun dan kewajiban arsip akuntansi tanpa PII cukup dengan ID transaksi. Memangkas retensi PII menjadi 1 tahun menurunkan risiko kebocoran sebesar 87,5% ((8 - 1) / 8 * 100%). Ketika terjadi insiden akses tidak sah pada satu tabel staging, tim langsung tahu tepat kolom mana yang terdampak dalam 20 menit berkat tag katalog. Latihan: susun 3 poin informasi inti wajib ada dalam laporan awal kebocoran data 72 jam.</p>
<h4>Batas Cakupan</h4><p>Membahas kebijakan retensi dan kesiapan respons kebocoran dalam tata kelola data; tidak membahas investigasi forensik siber atau hukum pidana.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 dan menyiapkan konteks regulasi Indonesia (perbankan dan pemerintah) pada Bab 10–11. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022, Pasal 46 (Notifikasi 3x24 Jam)</a></p>
<h4>Kesalahan umum</h4><p>Menyimpan seluruh data pribadi pelanggan selamanya dengan alasan 'siapa tahu suatu hari berguna', memperbesar denda dan kerusakan saat terjadi kebocoran.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Studi Kasus Indonesia: Sektor Perbankan dan Jasa Keuangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan tata kelola data, katalog, lineage, dan kontrol akses pada lingkungan perbankan Indonesia yang tunduk pada regulasi ketat OJK dan BI.</p>
<details>
<summary><h3>A. Kepatuhan POJK No. 40/POJK.03/2019 dan Penilaian Kualitas Aset</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan lineage utuh dan kontrol kualitas ketat pada data kredit, agunan, serta kolektibilitas agar pelaporan kualitas aset bank akurat dan dapat diaudit.</p>
<h4>Poin bahasan</h4><ul><li>Kaitan tata kelola data dengan transparansi penetapan kolektibilitas kredit (Lancar hingga Macet)</li><li>Pelacakan lineage dari core banking → data warehouse → laporan regulator (SLIK/LBU)</li><li>Validasi otomatis kelengkapan atribut agunan dan riwayat pembayaran</li><li>Penguncian definisi bisnis istilah <code>NPL</code>, <code>DPD</code>, dan <code>CKPN</code> di glosarium resmi bank</li><li>Pencatatan versi aturan perhitungan saat terjadi perubahan regulasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selisih rekonsiliasi antara total baki debet pada laporan regulator dan sistem core banking wajib bernilai tepat Rp0 sebelum pengiriman resmi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penjaminan mutu pelaporan: (1) kunci definisi <code>NPL</code> dan <code>DPD</code> sebagai Glossary Term berstatus Approved dengan pemilik Divisi Risiko; (2) pasang aturan kualitas harian untuk mendeteksi nilai agunan kosong atau negatif; (3) simpan arsip OpenLineage tiap kali batch pelaporan bulanan dijalankan.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelum memakai lineage terintegrasi, tim Risiko bank menghabiskan 3 hari kerja tiap akhir bulan mencocokkan selisih Rp1,2 miliar antara laporan SLIK dan buku besar. Dengan column-level lineage, penyebabnya langsung ditemukan dalam 20 menit: satu cabang memakai kode produk baru yang belum dipetakan pada tabel referensi. Latihan: sebutkan 3 aturan kualitas data wajib untuk dataset portofolio kredit bank.</p>
<h4>Batas Cakupan</h4><p>Membahas penerapan tata kelola dan lineage data di perbankan; tidak membahas analisis kredit atau akuntansi PSAK 71 secara mendalam.</p>
<h4>Keterkaitan</h4><p>Merujuk POJK No. 40/POJK.03/2019 (JDIH BPK) dan menerapkan standar lineage audit Bab 6E. Sumber: <a href="https://peraturan.bpk.go.id/Details/128448/peraturan-ojk-no-40pojk032019-tahun-2019">POJK No. 40/POJK.03/2019 (JDIH BPK)</a></p>
<h4>Kesalahan umum</h4><p>Membiarkan rumus kolektibilitas kredit ditulis ulang berbeda-beda di spreadsheet masing-masing divisi risiko.</p>
</details>
<details>
<summary><h3>B. Tata Kelola Data Pelaporan SLIK, Antasena, dan Audit Internal Bank</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menstandarkan alur persetujuan, verifikasi silang, dan jejak audit dari data mentah hingga file pelaporan ke OJK dan Bank Indonesia.</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan asal kolom wajib (mandatory fields) untuk laporan berkala ke otoritas</li><li>Penerapan empat-mata (maker-checker) untuk perubahan logika transformasi pelaporan</li><li>Menjaga konsistensi data antara divisi Kepatuhan, Keuangan, dan Risiko</li><li>Arsip permanen metadata laporan (tanggal tarik, versi kode, hasil uji kualitas, nama penyetuju)</li><li>Memangkas waktu persiapan menghadapi pemeriksaan tahunan auditor eksternal</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prinsip maker-checker mewajibkan 100% perubahan logika kueri pelaporan regulator disetujui oleh pejabat berbeda dari pembuatnya sebelum dieksekusi di produksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur operasional: (1) buat domain katalog khusus 'Regulatory Reporting'; (2) beri lencana 'Certified' dan kunci akses ubah hanya lewat Git/PR berpersetujuan ganda; (3) jalankan gerbang kualitas otomatis sebelum file ekspor dikirim; (4) simpan bukti kelulusan bersama laporan.</p>
<h4>Contoh &amp; latihan</h4><p>Ketika auditor internal memeriksa perubahan definisi rasio likuiditas, bank langsung menyajikan riwayat Git, bukti persetujuan maker-checker dari Kepala Risiko, dan grafik lineage sumber tabel core banking dalam 15 menit. Latihan: jelaskan mengapa prinsip maker-checker sangat krusial untuk kode transformasi laporan keuangan.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada tata kelola data pelaporan bank; tidak membahas penyusunan laporan hukum bank.</p>
<h4>Keterkaitan</h4><p>Melengkapi kepatuhan kualitas data Bab 7B dan kontrol akses Bab 8A. Sumber: <a href="https://peraturan.bpk.go.id/Details/128448/peraturan-ojk-no-40pojk032019-tahun-2019">POJK No. 40/POJK.03/2019</a>; DAMA-DMBOK2, Bab 3</p>
<h4>Kesalahan umum</h4><p>Mengekspor file pelaporan langsung dari kueri ad-hoc di laptop pribadi tanpa dokumentasi versi maupun uji kelengkapan kolom.</p>
</details>
<details>
<summary><h3>C. Klasifikasi Data Nasabah Bank dan Perlindungan Rahasia Bank</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menegakkan kontrol akses ketat, masking dinamis, dan pemisahan lingkungan produksi-pengembangan agar data nasabah bank tidak pernah bocor.</p>
<h4>Poin bahasan</h4><ul><li>Klasifikasi data identitas (NIK, nama ibu kandung, biometrik) dan finansial (saldo, mutasi rekening)</li><li>Larangan menyalin data nasabah mentah ke lingkungan pengujian/staging tanpa masking</li><li>Penerapan Dynamic Data Masking untuk staf call center dan analis umum</li><li>Pemantauan log akses anomali terhadap rekening VIP atau karyawan internal</li><li>Penyelarasan dengan UU PDP No. 27 Tahun 2022 dan prinsip kerahasiaan bank</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kebijakan data non-produksi mensyaratkan 0% data pribadi mentah berada di klaster pengembangan (<code>DEV</code>/<code>STAGING</code>) tanpa proses anonimisasi atau penyamaran otomatis.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur perlindungan: (1) beri tag <code>Restricted.BankSecret</code> pada seluruh kolom saldo, mutasi, dan identitas; (2) jalankan job penyamaran otomatis setiap kali data disalin ke staging untuk pengujian QA; (3) batasi akses mentah hanya pada peran spesifik dengan pencatatan audit lengkap.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelum penertiban, tim QA menguji fitur aplikasi baru menggunakan salinan database produksi utuh. Melalui pemindaian tag katalog, praktik ini dihentikan dan diganti dengan generator data sintetis/ter-masking yang menjaga struktur relasi tanpa membocorkan satu pun nomor rekening asli. Latihan: sebutkan 3 risiko menyalin database produksi mentah ke lingkungan pengembangan.</p>
<h4>Batas Cakupan</h4><p>Membahas kontrol tata kelola dan masking data bank; tidak membahas teknologi enkripsi HSM atau firewall perbankan (dibahas di Buku 13–18).</p>
<h4>Keterkaitan</h4><p>Menerapkan klasifikasi Bab 3C dan RLS/masking Bab 8C pada konteks perbankan. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022</a>; UU Perbankan (Rahasia Bank)</p>
<h4>Kesalahan umum</h4><p>Menampilkan nama ibu kandung dan nomor KTP penuh pada layar dashboard dukungan pelanggan umum padahal hanya butuh 4 digit terakhir untuk verifikasi.</p>
</details>
<details>
<summary><h3>D. Single Customer View (SCV) dan Tata Kelola Master Data Nasabah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatukan profil nasabah lintas produk (tabungan, kartu kredit, KPR, reksa dana) menggunakan tata kelola Master Data Management (MDM) ringan.</p>
<h4>Poin bahasan</h4><ul><li>Masalah duplikasi profil nasabah akibat perbedaan sistem produk warisan (legacy silos)</li><li>Penetapan 'Golden Record' nasabah berdasarkan kunci identitas terverifikasi (NIK + NPWP)</li><li>Aturan survivorship (nilai mana yang dipercaya bila alamat di tabungan berbeda dengan kartu kredit)</li><li>Pencatatan lineage penggabungan identitas agar dapat ditelusuri kembali bila salah gabung</li><li>Manfaat SCV bagi layanan nasabah dan kepatuhan anti-pencucian uang (APU-PPT)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio duplikasi nasabah = (Total_Profil_Ganda_Terdeteksi / Total_Entitas_Nasabah) * 100%. Target sehat MDM perbankan berada di bawah 0,5%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur tata kelola SCV: (1) sepakati aturan pencocokan identitas bersama unit Kepatuhan dan Produk; (2) tentukan aturan survivorship berdasarkan sumber terbaru yang telah terverifikasi KYC; (3) catat setiap penggabungan profil di log audit agar dapat dibatalkan (unmerge) jika keliru.</p>
<h4>Contoh &amp; latihan</h4><p>Satu nasabah tercatat sebagai 3 entitas berbeda karena perbedaan ejaan nama di sistem tabungan, KPR, dan deposito. Dengan menerapkan aturan Golden Record berbasis NIK terverifikasi di katalog MDM, bank memperoleh gambaran eksposur total nasabah yang akurat sekaligus mempercepat pelaporan APU-PPT. Latihan: tentukan aturan survivorship yang adil jika nomor HP di aplikasi mobile diperbarui kemarin sementara di core banking 3 tahun lalu.</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola Master Data nasabah; tidak membahas algoritme fuzzy matching record linkage mendalam.</p>
<h4>Keterkaitan</h4><p>Melengkapi konsistensi definisi bisnis Bab 3B. Sumber: DAMA-DMBOK2, Bab 10: Reference &amp; Master Data Management (2017)</p>
<h4>Kesalahan umum</h4><p>Menggabungkan dua profil nasabah hanya berdasarkan kemiripan nama tanpa memeriksa identitas unik sehingga dua orang berbeda tercampur datanya.</p>
</details>
<details>
<summary><h3>E. Tata Kelola Model Risiko Kredit dan AI di Perbankan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendokumentasikan asal data latih, versi fitur, serta perlindungan bias pada model skor kredit atau deteksi penipuan agar memenuhi prinsip tata kelola risiko.</p>
<h4>Poin bahasan</h4><ul><li>Kepatuhan validasi model risiko independen dan jejak persetujuan komite risiko bank</li><li>Memastikan tidak ada atribut terlarang/diskriminatif yang masuk diam-diam ke fitur model</li><li>Pemantauan kestabilan distribusi data input (feature drift) dibanding data latih</li><li>Kewajiban kejelasan alasan penolakan kredit (explainability) bagi nasabah</li><li>Penyimpanan snapshot data latih untuk audit ulang model oleh regulator</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jejak keterlacakan model mensyaratkan 100% model produksi tercatat di katalog lengkap dengan tautan dataset latih, versi fitur, pemilik bisnis, dan tanggal tinjauan validasi terakhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur tata kelola risiko perbankan: (1) wajibkan tinjauan validasi independen oleh unit Risiko sebelum model masuk produksi; (2) simpan arsip snapshot data keputusan dan kode alasan penolakan (reason codes) untuk audit regulator; (3) tautkan detail umum Model Card dan pelacakan bias dataset latih ke mekanisme AI Lineage pada Bab 12C.</p>
<h4>Contoh &amp; latihan</h4><p>Tim validasi risiko menemukan satu model persetujuan kredit memanfaatkan fitur <code>kode_pos_domisili</code> yang tidak sengaja berkorelasi tinggi dengan ketimpangan demografis. Berkat dokumentasi lineage fitur di katalog, fitur tersebut segera dievaluasi ulang dan diganti dengan indikator perilaku pembayaran yang objektif dan dapat dijelaskan. Latihan: sebutkan 3 metadata wajib untuk dataset pelatihan model risiko kredit.</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola metadata dan lineage untuk model data; tidak membahas pelatihan algoritme machine learning.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus perbankan Bab 10 sebelum beralih ke sektor pemerintahan Bab 11. Sumber: <a href="https://openlineage.io/docs/">OpenLineage Docs</a>; Governance Model Risiko Perbankan</p>
<h4>Kesalahan umum</h4><p>Melatih model kredit dari file CSV statis hasil tarikan ad-hoc yang tidak tercatat asal tabel maupun versi kuerinya.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Studi Kasus Indonesia: Pemerintahan dan Kebijakan Satu Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penerapan katalog data, metadata standar, interoperabilitas, dan perlindungan data warga pada instansi pemerintah Indonesia.</p>
<details>
<summary><h3>A. Prinsip Satu Data Indonesia: Standar Data, Metadata, Interoperabilitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan tata kelola data instansi pusat dan daerah dengan empat pilar utama Satu Data Indonesia (UU No. 28 Tahun 2026, yang memperbarui kerangka Perpres No. 39 Tahun 2019).</p>
<h4>Poin bahasan</h4><ul><li>Empat prinsip utama: Standar Data, Metadata Baku, Interoperabilitas, dan Kode Referensi/Data Induk</li><li>Peran Pembina Data (BPS, BIG, Kemenkeu), Walidata (Diskominfo/Pusdatin), dan Produsen Data (OPD/unit)</li><li>Menyelaraskan konsep Walidata dengan peran Data Steward di industri swasta</li><li>Mengatasi masalah data sektoral yang tidak dapat dibandingkan antar-dinas</li><li>Publikasi dataset terbuka yang sudah dibersihkan di portal Satu Data</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dataset dinyatakan memenuhi prinsip interoperabilitas apabila tersedia dalam format mesin terbuka (JSON/CSV/API terstandar), memakai kode referensi resmi wilayah, dan dilengkapi metadata baku.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur implementasi instansi: (1) tetapkan unit Walidata sebagai penjaga standar metadata dan kualitas; (2) wajibkan penggunaan kode wilayah Kemendagri/BPS yang seragam; (3) periksa kelengkapan metadata sebelum dataset dinaikkan ke portal Satu Data daerah/nasional.</p>
<h4>Contoh &amp; latihan</h4><p>Dinas Kesehatan dan Dinas Sosial di satu kabupaten semula memakai ejaan nama kecamatan berbeda sehingga bantuan sosial sulit dicocokkan silang. Setelah Walidata mewajibkan kolom kode referensi wilayah resmi BPS dan memvalidasinya lewat katalog metadata, penyelarasan data lintas dinas turun dari 2 minggu menjadi 10 menit. Latihan: padankan peran Pembina Data, Walidata, dan Produsen Data dengan peran Data Owner/Steward/Custodian.</p>
<h4>Batas Cakupan</h4><p>Membahas penerapan tata kelola dan metadata pada layanan publik Indonesia; tidak membahas perumusan kebijakan hukum pemerintahan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan peran stewardship Bab 2A dengan konteks sektor publik. Sumber: <a href="https://peraturan.bpk.go.id/Details/361191/uu-no-28-tahun-2026-satu-data-indonesia">UU No. 28 Tahun 2026 tentang Satu Data Indonesia</a> (sebelumnya Perpres No. 39 Tahun 2019)</p>
<h4>Kesalahan umum</h4><p>Mengunggah pindaian PDF tabel sebagai 'data terbuka' sehingga instansi lain dan peneliti tidak dapat mengolahnya secara otomatis.</p>
</details>
<details>
<summary><h3>B. Katalog Data Terbuka Publik versus Data Internal Terbatas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan secara tegas mana dataset publik yang aman diunduh masyarakat dan mana data penduduk terperinci yang wajib dilindungi UU PDP.</p>
<h4>Poin bahasan</h4><ul><li>Prinsip 'Open by Default, Closed by Exception' untuk data agregat non-pribadi</li><li>Teknik agregasi dan ambang sel minimum (k-anonymity sederhana) sebelum rilis publik</li><li>Menghindari risiko re-identifikasi ketika dua tabel terbuka digabungkan</li><li>Lisensi penggunaan data terbuka dan pencantuman sumber resmi</li><li>Tinjauan privasi oleh tim PPID dan PPDP/DPO sebelum publikasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk mencegah identifikasi ulang pada rilis data desa/kelurahan, sel agregat dengan jumlah warga n &lt; 5 wajib disamarkan atau digabungkan ke kategori ringkas.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi rilis publik: (1) pisahkan repositori data mentah penduduk (Terbatas) dari repositori publikasi statistik (Publik); (2) jalankan pengecekan otomatis untuk memastikan tidak ada kolom NIK, nama, atau koordinat rumah presisi yang terbawa ke file unduhan publik; (3) cantumkan tanggal pembaruan dan kontak Walidata.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah dinas hendak merilis data penerima beasiswa daerah dalam format CSV publik yang memuat nama lengkap, asal sekolah, dan tanggal lahir. Pemeriksaan klasifikasi katalog memblokir rilis tersebut karena melanggar UU PDP, lalu menggantinya dengan tabel agregat jumlah penerima per kecamatan dan jenjang sekolah yang tetap transparan namun aman. Latihan: tentukan apakah tabel 'Rekap jumlah puskesmas per kabupaten' atau 'Daftar nama &amp; alamat pasien puskesmas' yang layak berstatus Publik.</p>
<h4>Batas Cakupan</h4><p>Membahas klasifikasi keamanan rilis data pemerintah; tidak membahas hukum keterbukaan informasi sengketa sidang komisi.</p>
<h4>Keterkaitan</h4><p>Menerapkan klasifikasi Bab 3C dan prinsip agregasi UU PDP Bab 9A. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022 (UU PDP)</a>; Prinsip Keterbukaan Informasi</p>
<h4>Kesalahan umum</h4><p>Mengunggah file Excel mentah berisi sheet tersembunyi yang masih menyimpan daftar NIK warga ke situs web publik instansi.</p>
</details>
<details>
<summary><h3>C. Interoperabilitas Antar-Instansi dan Pelacakan Lineage Lintas K/L</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan aliran data antara dinas, kementerian, dan lembaga negara dengan kontrak API jelas serta pelacakan silsilah data yang transparan.</p>
<h4>Poin bahasan</h4><ul><li>Perjanjian berbagi pakai data (data sharing agreement) memuat tujuan, kolom, SLA, dan keamanan</li><li>Penetapan identitas unik kunci penghubung (seperti NIK untuk layanan warga, NIB untuk usaha)</li><li>Mencatat setiap akses tarik data antar-instansi dalam log audit bersama</li><li>Melacak lineage perubahan status data bantuan agar tidak terjadi penyaluran ganda</li><li>Menghindari pertukaran data warga menggunakan lampiran email atau flashdisk</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio keterpaduan layanan = (Persentase pertukaran data antar-unit yang melalui API/portal teraudit) / (Total pertukaran data lintas unit) * 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pertukaran data aman: (1) ganti pengiriman file CSV lewat aplikasi pesan menjadi akses API terautentikasi dengan batas kolom minimum; (2) dokumentasikan kontrak skema dan frekuensi pembaruan di katalog bersama; (3) catat setiap instansi pengambil data beserta tanggal dan jumlah baris.</p>
<h4>Contoh &amp; latihan</h4><p>Program verifikasi usaha mikro sebelumnya meminta dokumen yang sama berulang kali di tiga dinas berbeda karena data dikirim manual lewat file terpisah tiap bulan. Dengan katalog kontrak API antar-dinas berbasis kode NIB, verifikasi dilakukan otomatis dalam hitungan detik dan seluruh riwayat akses terekam rapi. Latihan: sebutkan 3 risiko utama pertukaran data kependudukan menggunakan lampiran chat atau media penyimpanan fisik.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada tata kelola pertukaran data antar-instansi; tidak membahas teknis protokol jaringan VPN pemerintah.</p>
<h4>Keterkaitan</h4><p>Menerapkan Data Contract Bab 7B dan audit log Bab 8E pada ekosistem publik. Sumber: <a href="https://peraturan.bpk.go.id/Details/361191/uu-no-28-tahun-2026-satu-data-indonesia">UU No. 28 Tahun 2026 tentang Satu Data Indonesia</a>: Interoperabilitas &amp; Berbagi Pakai Data (sebelumnya Perpres No. 39 Tahun 2019)</p>
<h4>Kesalahan umum</h4><p>Membuka akses penuh ke seluruh kolom database kependudukan untuk semua instansi peminta padahal mereka hanya memerlukan jawaban benar/salah (verifikasi).</p>
</details>
<details>
<summary><h3>D. Menjaga Kualitas Data Kependudukan dan Layanan Sosial Daerah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan aturan validasi, deteksi anomali, dan pembaruan berkala agar data dasar penerima layanan publik selalu tepat sasaran.</p>
<h4>Poin bahasan</h4><ul><li>Lima masalah klasik: NIK ganda, warga sudah meninggal masih aktif, pindah domisili belum tercatat, format tanggal campur, nilai kosong</li><li>Pemasangan gerbang validasi di aplikasi pelayanan tingkat kecamatan/desa</li><li>Penyelarasan data sektoral berkala (rekonsiliasi triwulanan)</li><li>Transparansi indikator skor kualitas data di papan pemantauan pimpinan daerah</li><li>Mekanisme koreksi mandiri oleh warga untuk meningkatkan akurasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indeks akurasi dasar layanan = 100% - Persentase catatan dengan error validitas format, duplikasi kunci, atau status kedaluwarsa yang tidak diperbarui.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur perbaikan kualitas: (1) jalankan skrip pemeriksaan otomatis untuk format NIK 16 digit dan duplikasi; (2) pisahkan catatan bermasalah ke daftar verifikasi lapangan; (3) perbaiki aturan input di formulir layanan agar kesalahan tidak masuk lagi bulan berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Audit kualitas menemukan 3,4% baris data penerima bantuan daerah memiliki kesalahan penulisan digit NIK dan 1,1% tercatat ganda akibat perbedaan penulisan spasi nama. Pembersihan terarah dan pemasangan validasi 16 digit numerik di loket input menurunkan error data baru hingga di bawah 0,2%. Latihan: rancang 3 aturan validasi otomatis untuk formulir pendataan fasilitas sekolah.</p>
<h4>Batas Cakupan</h4><p>Membahas pengelolaan kualitas data layanan publik; tidak membahas sistem administrasi kependudukan pusat.</p>
<h4>Keterkaitan</h4><p>Menerapkan enam dimensi kualitas data Bab 7A pada sektor pemerintahan. Sumber: DAMA-DMBOK2, Bab 13: Public Data Quality Controls (2017)</p>
<h4>Kesalahan umum</h4><p>Menghitung angka statistik daerah tanpa terlebih dahulu memeriksa duplikasi dan konsistensi kode wilayah antar-periode.</p>
</details>
<details>
<summary><h3>E. Membangun Kapasitas SDM Tata Kelola Data di Instansi Pemerintah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun program pelatihan praktis dan berkelanjutan agar aparatur di unit kerja mampu menjalankan peran Walidata dan Produsen Data secara konsisten.</p>
<h4>Poin bahasan</h4><ul><li>Tantangan mutasi pegawai rutin yang memutus kontinuitas pengetahuan dataset</li><li>Solusi utama: dokumentasi wajib di katalog agar pengetahuan tidak hilang bersama pindah tugas</li><li>Pelatihan singkat berbasis praktik langsung (mengisi metadata &amp; mengecek kualitas CSV)</li><li>Forum koordinasi bulanan antar-Walidata untuk berbagi templat baku</li><li>Mengaitkan kelengkapan dokumentasi data dengan penilaian kinerja unit kerja</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keberlanjutan tata kelola diukur dari waktu orientasi pegawai baru: dengan katalog terdokumentasi baik, pegawai mutasi baru dapat memahami dataset unitnya dalam &lt; 1 minggu.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur keberlanjutan: (1) wajibkan setiap perubahan pegawai menyertakan serah terima hak pemilik di katalog; (2) sediakan panduan 1 halaman Bahasa Indonesia sederhana berisi contoh pengisian metadata; (3) lakukan lokakarya praktik 2 jam tiap kuartal.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah dinas kehilangan satu-satunya staf yang paham isi tabel anggaran 5 tahun terakhir saat staf tersebut dimutasi. Setelah pimpinan mewajibkan seluruh skema dan arti kolom dicatat di katalog terpusat, pergantian staf berikutnya berjalan mulus tanpa menghambat penyusunan laporan tahunan. Latihan: sebutkan 3 langkah serah terima aset data saat seorang pejabat pengelola data berpindah tugas.</p>
<h4>Batas Cakupan</h4><p>Membahas pengembangan kapasitas internal tata kelola data publik; tidak membahas manajemen kepegawaian ASN secara luas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 dan mengantar ke tata kelola data di era AI pada Bab 12. Sumber: <a href="https://peraturan.bpk.go.id/Details/361191/uu-no-28-tahun-2026-satu-data-indonesia">UU No. 28 Tahun 2026 tentang Satu Data Indonesia</a>: Peran Pembina &amp; Walidata (sebelumnya Perpres No. 39 Tahun 2019)</p>
<h4>Kesalahan umum</h4><p>Menggantungkan seluruh pengetahuan struktur tabel pada ingatan satu orang operator tanpa pernah menuliskannya di katalog bersama.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Tata Kelola Data untuk AI, LLM, dan Analitik Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tantangan tata kelola modern ketika data organisasi digunakan untuk melatih model AI, sistem pencarian semantik (RAG), dan asisten cerdas perusahaan.</p>
<details>
<summary><h3>A. Tata Kelola Data untuk Sistem RAG dan Dokumen Tidak Terstruktur</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperluas cakupan katalog dan kontrol akses agar mencakup dokumen PDF, wiki, dan catatan internal yang diindeks oleh sistem AI perusahaan.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa dokumen tidak terstruktur sering menyimpan data rahasia lebih banyak daripada tabel SQL</li><li>Prinsip Access-Aware RAG: AI hanya boleh menjawab berdasarkan dokumen yang boleh dibuka oleh pengguna penanya</li><li>Pembersihan dan penghapusan dokumen kedaluwarsa dari indeks vektor secara berkala</li><li>Menempelkan tag klasifikasi dan pemilik pada sumber dokumen sebelum diindeks</li><li>Mencatat sitasi sumber dokumen pada setiap jawaban AI untuk keterlacakan (lineage jawaban)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kepatuhan akses AI mensyaratkan 0% kebocoran dokumen ber-tag <code>Confidential/HR</code> kepada pengguna yang tidak memiliki peran hak baca atas dokumen aslinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pengamanan RAG: (1) inventarisasi seluruh folder dokumen yang akan diindeks ke katalog; (2) saring dokumen kedaluwarsa dan tandai tingkat klasifikasinya; (3) sinkronkan izin baca (ACL) dokumen asli ke metadata vektor indeks; (4) wajibkan sistem AI selalu menyertakan tautan sumber asli.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan mengindeks seluruh Google Drive internal ke chatbot AI tanpa menyaring hak akses. Saat seorang karyawan baru bertanya tentang 'rencana penyesuaian gaji manajer', chatbot mengutip dokumen rahasia HR yang seharusnya terkunci. Dengan menyinkronkan ACL berbasis peran dari katalog dokumen ke indeks RAG, kebocoran tersebut tercegah sepenuhnya. Latihan: sebutkan 3 risiko jika dokumen SOP usang tetap dibiarkan dalam indeks RAG.</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola akses dan metadata dokumen AI; tidak membahas pemrograman embedding vektor atau prompt engineering.</p>
<h4>Keterkaitan</h4><p>Memperluas prinsip kontrol akses Bab 8A ke data tidak terstruktur. Sumber: Data Governance: The Definitive Guide, Bab 8: AI &amp; Unstructured Data (2021)</p>
<h4>Kesalahan umum</h4><p>Mengindeks seluruh folder bersama perusahaan secara massal ke sistem AI tanpa memeriksa siapa pemilik dan tingkat kerahasiaannya.</p>
</details>
<details>
<summary><h3>B. Mencegah Kebocoran PII ke Model AI Eksternal (Data Minimization)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pagar pengaman otomatis untuk menyaring atau menyamarkan data pribadi sebelum dikirim ke layanan API AI pihak ketiga.</p>
<h4>Poin bahasan</h4><ul><li>Risiko pengiriman data sensitif pelanggan (NIK, email, nomor kartu, rahasia dagang) ke prompt eksternal</li><li>Penerapan lapisan penyaringan/masking otomatis (PII redaction proxy) sebelum panggilan API</li><li>Perbedaan kontrak layanan API bisnis (zero data retention) vs akun konsumen gratis</li><li>Pencatatan log audit penggunaan prompt sensitif untuk tinjauan kepatuhan</li><li>Edukasi sederhana bagi karyawan mengenai kategori data yang dilarang ditempel ke AI publik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kebijakan minimasi AI: hanya atribut yang mutlak diperlukan untuk tugas penalaran yang dikirim, dengan 100% pengenal pribadi langsung diganti token sementara (<code>[USER_1]</code>, <code>[EMAIL_1]</code>).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pengamanan: (1) klasifikasikan jenis data yang boleh dan dilarang dikirim ke AI eksternal; (2) gunakan API tingkat enterprise yang menjamin data tidak dipakai melatih model publik; (3) pasang penyaring otomatis PII pada gateway AI internal; (4) jalankan audit acak berkala atas log lalu lintas AI.</p>
<h4>Contoh &amp; latihan</h4><p>Tim layanan pelanggan ingin meringkas ribuan tiket keluhan memakai LLM eksternal. Sebelum teks dikirim, gateway tata kelola otomatis mengganti seluruh nomor telepon, email, dan NIK dengan placeholder anonim. Ringkasan tetap sangat akurat tanpa satu pun data pribadi warga meninggalkan batas perusahaan. Latihan: tuliskan 3 aturan singkat 'Boleh &amp; Tidak Boleh' penggunaan AI bagi staf operasional.</p>
<h4>Batas Cakupan</h4><p>Membahas kebijakan privasi dan minimasi data AI; tidak membahas keamanan model adversarial.</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip minimasi UU PDP Bab 9A pada pemanfaatan teknologi AI. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022</a>; Prinsip Minimasi Data AI</p>
<h4>Kesalahan umum</h4><p>Membiarkan staf menyalin daftar transaksi nasabah lengkap berisi nama dan nomor rekening ke chatbot publik gratis demi mempercepat pembuatan laporan.</p>
</details>
<details>
<summary><h3>C. Katalog Model, Dataset Latih, dan Bias Data (AI Lineage)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melacak hubungan antara data mentah, dataset latih, fitur, model yang dihasilkan, dan keputusan bisnis agar sistem AI dapat diaudit secara utuh.</p>
<h4>Poin bahasan</h4><ul><li>Menyimpan tautan lineage penuh: Tabel Sumber → Dataset Latih (Snapshot) → Model → Endpoint Prediksi</li><li>Dokumentasi keterbatasan dataset (periode waktu, cakupan wilayah, kelompok yang kurang terwakili)</li><li>Deteksi bias historis yang dapat memperkuat ketidakadilan keputusan otomatis</li><li>Menetapkan Data &amp; Model Owner yang bertanggung jawab atas dampak keputusan AI</li><li>Pencatatan persetujuan penggunaan data latih (consent untuk pelatihan AI)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keterlacakan AI penuh memungkinkan tim menjawab dalam waktu singkat: 'Dataset versi mana yang melatih model versi 2.3, dan apakah subjek data X masuk ke dalamnya?'</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur dokumentasi AI: (1) daftarkan setiap dataset latih dan model ke dalam katalog perusahaan; (2) cantumkan versi snapshot, tanggal potong data, dan metrik evaluasi per sub-kelompok; (3) lakukan tinjauan bias bersama unit Risiko/Hukum sebelum model masuk produksi.</p>
<h4>Contoh &amp; latihan</h4><p>Model rekomendasi produk e-commerce dan kupon promo lebih sering mengabaikan pembeli dari kota kecil di luar Jawa meski frekuensi belanja mereka tinggi. Pemeriksaan lineage dataset latih mengungkap 92% sampel historis berasal dari kota besar di Jawa sehingga pola belanja wilayah lain kurang terwakili. Penyeimbangan ulang dataset latih dan evaluasi berkala mengatasi bias tersebut. Latihan: sebutkan 3 informasi wajib pada kartu dokumentasi dataset latih AI.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada tata kelola lineage dan keterlacakan data AI; tidak membahas teknik optimasi hyperparameter.</p>
<h4>Keterkaitan</h4><p>Melengkapi studi kasus model risiko perbankan Bab 10E. Sumber: <a href="https://openlineage.io/docs/">OpenLineage Docs</a>; Model Cards &amp; Dataset Lineage</p>
<h4>Kesalahan umum</h4><p>Menggunakan data pelanggan untuk melatih model AI baru tanpa memeriksa apakah persetujuan awal pelanggan mencakup tujuan pemrosesan tersebut.</p>
</details>
<details>
<summary><h3>D. Mengukur Kualitas Data bagi Performa Analitik dan AI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan kualitas data hulu (completeness, akurasi label, kesegaran) secara langsung dengan penurunan akurasi prediksi dan halusinasi AI.</p>
<h4>Poin bahasan</h4><ul><li>Prinsip Garbage In, Garbage Out pada skala model prediktif dan asisten teks</li><li>Menghitung dampak data kosong atau label salah terhadap kualitas jawaban</li><li>Memantau pergeseran distribusi data (data drift) sebagai peringatan kualitas baru</li><li>Proses umpan balik manusia (human-in-the-loop) untuk mengoreksi data sumber</li><li>Menjadikan skor kualitas data sebagai gerbang wajib sebelum pelatihan ulang otomatis</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambang pengaman retraining: pelatihan ulang model otomatis wajib dihentikan apabila skor kelengkapan atau volume data terbaru turun di bawah ambang lulus kualitas (misal &lt; 98%).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pengawasan: (1) tetapkan uji kualitas khusus bagi dataset sumber model AI; (2) pantau kesegaran dan konsistensi label setiap kali data baru masuk; (3) hentikan jadwal retraining otomatis bila kualitas sumber terdeteksi rusak agar model yang sehat tidak tertimpa model rusak.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah sistem rekomendasi mengalami penurunan rasio klik 40% tepat sehari setelah jadwal retraining mingguan. Pemeriksaan katalog mengungkap data kategori produk sedang kosong selama 2 hari karena perubahan API. Dengan memasang gerbang kualitas otomatis sebelum retraining, kejadian model belajar dari data rusak tidak lagi terulang. Latihan: jelaskan mengapa pelatihan ulang otomatis berbahaya tanpa gerbang uji kualitas data.</p>
<h4>Batas Cakupan</h4><p>Membahas peran kualitas data dalam melindungi pipeline AI; tidak membahas desain arsitektur MLOps secara mendalam.</p>
<h4>Keterkaitan</h4><p>Menerapkan dimensi kualitas Bab 7A pada siklus hidup model AI. Sumber: Data Quality Fundamentals, Bab 7: Data Quality for ML (2022)</p>
<h4>Kesalahan umum</h4><p>Mengalokasikan seluruh waktu tim untuk mengganti arsitektur model yang lebih canggih ketika akar masalah sebenarnya adalah 15% label data sumber yang salah.</p>
</details>
<details>
<summary><h3>E. Menetapkan Kebijakan Penggunaan AI Berbasis Risiko di Organisasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun klasifikasi tingkat risiko kasus penggunaan AI (rendah, sedang, tinggi) agar inovasi tetap cepat tanpa mengorbankan kepatuhan dan etika.</p>
<h4>Poin bahasan</h4><ul><li>Risiko rendah: ringkasan artikel publik, bantu draf internal tanpa PII (cukup pedoman ringan)</li><li>Risiko sedang: asisten pencarian dokumen internal, analitik agregat (perlu kontrol akses &amp; log)</li><li>Risiko tinggi: penilaian kredit, seleksi kerja, diagnosis medis (wajib DPIA, human review, audit lineage penuh)</li><li>Pembentukan daftar inventaris kasus penggunaan AI di katalog terpusat</li><li>Tinjauan berkala agar kebijakan selalu relevan mengikuti perkembangan teknologi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Semakin tinggi dampak keputusan AI terhadap hak atau kondisi finansial individu, semakin ketat persyaratan tata kelola data, audit lineage, dan pengawasan manusia.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan: (1) petakan seluruh proyek AI aktif berdasarkan dampaknya terhadap pelanggan; (2) terapkan persyaratan dokumentasi proporsional sesuai tingkat risiko; (3) pastikan selalu ada tombol eskalasi ke manusia untuk keputusan berisiko tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan memperbolehkan tim konten memakai AI untuk merangkum berita publik tanpa persetujuan panjang (risiko rendah), namun mewajibkan tinjauan DPO, audit data latih, dan verifikasi manusia pada model persetujuan kredit (risiko tinggi). Inovasi tetap cepat sementara risiko hukum terkendali. Latihan: klasifikasikan 3 proyek AI ke risiko rendah, sedang, atau tinggi (generator draf email promosi, asisten HR pencari kebijakan cuti, pemeringkat kandidat pelamar kerja otomatis).</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola kebijakan data AI tingkat organisasi; tidak membahas perancangan hukum regulasi AI internasional.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar ke pengukuran ROI tata kelola pada Bab 13. Sumber: Kerangka Manajemen Risiko AI (NIST AI RMF, adaptasi tata kelola)</p>
<h4>Kesalahan umum</h4><p>Membuat larangan total penggunaan AI sehingga karyawan diam-diam memakai akun pribadi tanpa kontrol keamanan (shadow AI).</p>
</details>
<details>
<summary><h3>F. Menjaga Kepatuhan Hak Cipta, Lisensi, dan Provenance Data Pelatihan AI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencatat asal lisensi setiap dataset eksternal maupun internal yang dipakai melatih model AI agar terhindar dari sengketa hak kekayaan intelektual.</p>
<h4>Poin bahasan</h4><ul><li>Mencatat jenis lisensi dataset (komersial, CC-BY, internal, publik terbatas) di katalog</li><li>Verifikasi klausul kontrak vendor apakah data boleh dipakai melatih model internal</li><li>Memisahkan dataset berlisensi riset (non-komersial) dari pipeline produksi</li><li>Menyimpan bukti tanggal perolehan dan tautan lisensi asli sebagai facet metadata</li><li>Meninjau ulang kepatuhan provenance sebelum merilis produk AI ke pasar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kepatuhan provenance mensyaratkan 100% dataset eksternal yang masuk ke pelatihan model produksi memiliki catatan lisensi aktif dan persetujuan hukum terdokumentasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan: (1) wajibkan pencatatan field <code>license_type</code> dan <code>allowed_use</code> pada setiap dataset eksternal di katalog; (2) beri tag peringatan otomatis pada dataset berstatus 'non-commercial'; (3) tinjau ulang lisensi bersama tim Hukum sebelum rilis model.</p>
<h4>Contoh &amp; latihan</h4><p>Tim data mengunduh dataset publik berlisensi CC-BY-NC (non-komersial) untuk melatih fitur klasifikasi produk berbayar. Pemeriksaan metadata provenance di katalog memblokir dataset tersebut sebelum masuk tahap produksi dan menggantinya dengan dataset internal berlisensi penuh. Latihan: sebutkan 3 informasi lisensi yang wajib dicatat saat mengimpor dataset eksternal ke katalog.</p>
<h4>Batas Cakupan</h4><p>Membahas pencatatan provenance lisensi di katalog data; bukan nasihat hukum hak kekayaan intelektual.</p>
<h4>Keterkaitan</h4><p>Melengkapi katalog dataset latih dan AI lineage pada Bab 12C. Sumber: DAMA-DMBOK2, Bab 2: Data Handling Ethics &amp; Provenance (2017)</p>
<h4>Kesalahan umum</h4><p>Mengunduh dataset bebas dari internet untuk pelatihan komersial tanpa pernah memeriksa ketentuan lisensinya.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Metrik Keberhasilan, Audit, dan Peta Jalan Implementasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu cara mengukur dampak nyata program tata kelola data melalui KPI objektif serta menyusun rencana bertahap 90 hari hingga 12 bulan.</p>
<details>
<summary><h3>A. KPI dan Scorecard Tata Kelola Data yang Bernilai bagi Direksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur hasil bisnis dari tata kelola data—bukan sekadar jumlah dokumen yang diketik—menggunakan metrik adopsi, efisiensi, kualitas, dan kepatuhan.</p>
<h4>Poin bahasan</h4><ul><li>Metrik Cakupan: % tabel Tier-0 yang memiliki Owner, deskripsi, tag PII, dan lineage</li><li>Metrik Kualitas: rata-rata skor uji kualitas dan jumlah insiden data kritis per bulan</li><li>Metrik Kecepatan: penurunan median waktu pencarian data dan Time-to-Access</li><li>Metrik Kepatuhan: % dataset PII masuk RoPA dan waktu respons uji DSAR</li><li>Menyajikan ringkasan scorecard 1 halaman tiap kuartal kepada pimpinan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Scorecard sehat menggabungkan indikator usaha (cakupan dokumentasi) dengan indikator hasil nyata (penurunan insiden data rusak dan percepatan akses aman).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pelaporan: (1) pilih maksimal 6 KPI yang paling relevan dengan prioritas direksi; (2) ukur angka baseline sebelum program dimulai; (3) laporkan tren kuartalan dalam 1 grafik ringkas disertai contoh penghematan nyata; (4) hindari menumpuk 30 metrik kecil yang sulit dipahami.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah 6 bulan implementasi, tim menyajikan 4 angka utama kepada CFO: cakupan dokumentasi tabel Tier-0 naik dari 20% ke 95%, median waktu pemberian akses turun dari 8 hari menjadi 4 jam, insiden dashboard rusak akibat schema drift turun dari 6/bulan menjadi 1/bulan, dan 100% dataset PII siap audit UU PDP. Latihan: pilih 3 KPI tata kelola data paling penting untuk diajukan ke direksi perusahaan logistik.</p>
<h4>Batas Cakupan</h4><p>Membahas pengukuran efektivitas program tata kelola data; tidak membahas audit keuangan korporat.</p>
<h4>Keterkaitan</h4><p>Menghubungkan justifikasi bisnis Bab 1D dengan evaluasi keberlanjutan. Sumber: DAMA-DMBOK2, Bab 3: Data Governance Metrics &amp; KPIs (2017)</p>
<h4>Kesalahan umum</h4><p>Melaporkan 'jumlah rapat komite yang sudah digelar' sebagai ukuran sukses tanpa menunjukkan penurunan insiden maupun perbaikan kualitas data.</p>
</details>
<details>
<summary><h3>B. Penilaian Tingkat Kematangan Tata Kelola Data (Maturity Model)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan posisi kematangan organisasi dari level ad-hoc hingga level terotomasi penuh agar investasi fokus pada celah yang paling berdampak.</p>
<h4>Poin bahasan</h4><ul><li>Level 1 (Ad-hoc): definisi berbeda antar-tim, tanpa katalog, akses manual tanpa audit</li><li>Level 2 (Dasar): inventaris spreadsheet awal, mulai ada pemilik pada beberapa tabel</li><li>Level 3 (Terstruktur): katalog aktif (DataHub/Amundsen), lineage otomatis, RBAC/masking dasar, RoPA awal</li><li>Level 4 (Terkelola): data contracts di CI/CD, observabilitas kualitas, ABAC berbasis tag, DSAR cepat</li><li>Level 5 (Teroptimasi): federated governance otomatis, skor kualitas jadi gerbang rilis, siap audit setiap saat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Organisasi tidak harus langsung melompat ke Level 5 di semua domain; menargetkan Level 3–4 terlebih dahulu pada data Pelanggan dan Keuangan memberi dampak terbesar.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur asesmen: (1) nilai 5 dimensi (Katalog, Lineage, Kualitas, Akses, Kepatuhan) pada skala 1–5; (2) libatkan perwakilan bisnis dan teknik agar skor objektif; (3) tentukan target realistis kenaikan 1 level dalam 6–12 bulan.</p>
<h4>Contoh &amp; latihan</h4><p>Bank digital menengah mendapati skor kematangan mereka saat ini adalah Katalog (3), Lineage (2), Kualitas (2), Akses (3), Kepatuhan UU PDP (2). Fokus tahun berjalan langsung diarahkan untuk mengangkat Lineage, Kualitas, dan Kepatuhan ke level 3–4 sebelum menambah fitur canggih lain. Latihan: nilai tingkat kematangan 1–5 untuk akses kontrol dan katalog di tempat kerja Anda.</p>
<h4>Batas Cakupan</h4><p>Membahas kerangka penilaian kematangan tata kelola data; tidak membahas sertifikasi ISO formal.</p>
<h4>Keterkaitan</h4><p>Menyiapkan dasar penyusunan peta jalan 90 hari pada Bab 13C. Sumber: DAMA-DMBOK2, Bab 15: Data Management Maturity Assessment (2017)</p>
<h4>Kesalahan umum</h4><p>Mencoba membeli alat paling mahal untuk mencapai Level 5 ketika fondasi kepemilikan data Level 2 pun belum disepakati.</p>
</details>
<details>
<summary><h3>C. Peta Jalan 90 Hari Pertama: Fokus Domain Prioritas dan Quick Wins</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun rencana eksekusi realistis tiga bulan pertama untuk membuktikan nilai cepat tanpa menimbulkan kelelahan birokrasi.</p>
<h4>Poin bahasan</h4><ul><li>Hari 1–30 (Fondasi): pilih 1 domain bisnis bernilai tinggi, tetapkan Owner/Steward, sepakati 15 istilah KPI inti</li><li>Hari 31–60 (Visibilitas): pasang katalog terbuka, tarik metadata otomatis 50 tabel Tier-0, petakan tag PII &amp; lineage awal</li><li>Hari 61–90 (Proteksi &amp; Nilai): pasang uji kualitas otomatis, perbaiki alur permintaan akses, publikasikan scorecard perdana</li><li>Menghindari proyek 'big bang' yang mencoba merapikan seluruh perusahaan sekaligus</li><li>Komunikasi hasil kemenangan kecil ke seluruh unit kerja pada hari ke-90</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pendekatan bertahap 1 domain (50 tabel inti) memiliki tingkat keberhasilan adopsi jauh lebih tinggi dibanding proyek sapu jagat ribuan tabel yang sering mandek di bulan ke-4.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pelaksanaan: (1) pilih domain dengan rasa sakit terbesar dan sponsor eksekutif paling mendukung (biasanya Keuangan atau Transaksi); (2) batasi ruang lingkup ketat selama 90 hari; (3) jadikan keberhasilan domain pertama sebagai contoh hidup untuk menarik domain berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Tim data memilih domain 'Pendapatan &amp; Tagihan' sebagai pilot 90 hari. Bulan 1 menyatukan 10 definisi KPI; bulan 2 menyambungkan DataHub dengan dbt &amp; BigQuery; bulan 3 memasang 25 uji kualitas dan masking kolom PII. Pada akhir kuartal, 3 divisi lain langsung meminta ikut bergabung. Latihan: pilih 1 domain paling strategis untuk dijadikan proyek percontohan 90 hari.</p>
<h4>Batas Cakupan</h4><p>Membahas perencanaan eksekusi awal program tata kelola; tidak membahas manajemen pengadaan tender enterprise.</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh langkah Bab 1–12 menjadi urutan eksekusi praktis. Sumber: Data Governance: The Definitive Guide, Bab 9: 90-Day Roadmap (2021)</p>
<h4>Kesalahan umum</h4><p>Mencoba mengklasifikasikan 10.000 tabel secara serentak pada kuartal pertama sehingga tim kewalahan dan tidak satu pun domain selesai tuntas.</p>
</details>
<details>
<summary><h3>D. Ekspansi Lintas Domain dan Otomasi Policy-as-Code (Bulan 4–12)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperluas standar yang berhasil di domain percontohan ke seluruh organisasi melalui otomasi kebijakan di pipeline CI/CD.</p>
<h4>Poin bahasan</h4><ul><li>Replikasi templat onboarding domain baru (paket 2 minggu per domain)</li><li>Mengukur biaya dan durasi onboarding tiap gelombang domain menggunakan templat baku</li><li>Menyambungkan aturan masking ABAC langsung ke tag katalog</li><li>Melaksanakan simulasi audit UU PDP/DSAR pertama pada bulan ke-9</li><li>Mengevaluasi ulang biaya penyimpanan dan manfaat efisiensi tahunan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setelah fondasi stabil, biaya onboarding tiap domain baru menurun drastis karena memakai kembali templat glosarium, resep ingestion, dan kebijakan akses yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur ekspansi: (1) dokumentasikan panduan praktis dari domain pilot menjadi templat 3 halaman; (2) jalankan gelombang onboarding 2 domain tiap kuartal; (3) pindahkan sebanyak mungkin pemeriksaan manual menjadi cek otomatis di Git/CI.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bulan ke-4 hingga ke-12, empat domain baru (Produk, Risiko, Operasional, Pemasaran) bergabung mengikuti templat pilot. Dengan memakai ulang templat glosarium dan resep ingestion domain pilot, durasi onboarding domain baru terpangkas dari 6 minggu menjadi 2 minggu per domain (hemat 66,7% waktu tim) tanpa menambah staf administrator tetap. Mekanisme teknis gerbang otomasi CI/CD dirinci terpisah pada Bab 15B. Latihan: hitung total waktu onboarding 4 domain baru bila dilakukan paralel 2 domain per gelombang.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada fase penskalaan tata kelola data; tidak membahas perancangan infrastruktur multi-region.</p>
<h4>Keterkaitan</h4><p>Melanjutkan rencana 90 hari Bab 13C. Sumber: Driving Data Quality with Data Contracts (Andrew Jones, 2023)</p>
<h4>Kesalahan umum</h4><p>Menambah jumlah staf administrator governance secara linear tiap kali ada domain baru alih-alih mengotomatisasi kebijakan.</p>
</details>
<details>
<summary><h3>E. Simulasi Audit Kesiapan dan Tinjauan Tahunan Tata Kelola</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melakukan uji kesiapan internal (mock audit) setiap tahun untuk memastikan dokumen, lineage, kontrol akses, dan kepatuhan regulasi benar-benar bekerja saat diuji.</p>
<h4>Poin bahasan</h4><ul><li>Memilih 3 skenario uji nyata: telusuri asal 1 angka laporan, jalankan simulasi hapus 1 data subjek, periksa hak akses 1 tabel Terbatas</li><li>Mengukur waktu aktual yang dibutuhkan tim menjawab tiap permintaan auditor</li><li>Menyusun daftar perbaikan temuan dengan tenggat jelas sebelum audit eksternal resmi</li><li>Meninjau relevansi klasifikasi, masa retensi, dan anggota Dewan Data</li><li>Merayakan peningkatan budaya kualitas data di seluruh organisasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesiapan audit sejati terbukti ketika 3 skenario mock audit dapat dijawab lengkap dengan bukti terverifikasi dalam waktu &lt; 2 jam tanpa kepanikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur simulasi tahunan: (1) jadwalkan sesi 2 jam bersama DPO, Steward, dan Engineer; (2) jalankan 3 skenario uji secara langsung di layar (bukan teori); (3) catat celah yang memakan waktu &gt; 1 jam untuk ditelusuri; (4) selesaikan perbaikan dalam 30 hari berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam mock audit tahunan, tim berhasil menarik bukti lineage laporan kredit dalam 25 menit dan memverifikasi daftar akses tabel nasabah dalam 10 menit, namun menemukan simulasi DSAR masih tertahan pada satu tabel cadangan lama. Temuan tersebut segera dibereskan sebulan sebelum audit eksternal resmi tiba. Latihan: rancang 1 skenario uji sederhana untuk memverifikasi kesiapan kepatuhan UU PDP di organisasi Anda.</p>
<h4>Batas Cakupan</h4><p>Membahas evaluasi akhir dan audit internal tata kelola data; tidak membahas sertifikasi audit hukum eksternal.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 sebelum menyempurnakan daftar pustaka dan panduan lanjutan pada Bab 14–18. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022</a>; Prosedur Audit Internal</p>
<h4>Kesalahan umum</h4><p>Baru pertama kali membuka kembali catatan RoPA dan menguji log akses tepat sehari sebelum auditor eksternal datang.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Metadata Bisnis: Manajemen KPI Terpadu dan Semantic Layer</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara mencegah konflik definisi metrik antar-dashboard melalui semantic layer terpusat yang tersambung langsung dengan katalog data.</p>
<details>
<summary><h3>A. Menyelesaikan Konflik Metrik melalui Semantic Layer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyimpan definisi rumus metrik (Pendapatan Bersih, Churn, LTV) di satu lapisan logika terpusat alih-alih diulang di puluhan dashboard BI.</p>
<h4>Poin bahasan</h4><ul><li>Masalah Metric Drift: rumus sama dihitung berbeda di Looker, Power BI, dan notebook Python</li><li>Arsitektur semantic layer: satu sumber kebenaran rumus terversi di Git</li><li>Sinkronisasi definisi metrik dari semantic layer ke glosarium katalog data</li><li>Pemisahan logika agregasi bisnis dari tabel fisik warehouse</li><li>Peningkatan kepercayaan rapat pimpinan pasca-konsolidasi metrik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio konsistensi metrik = (Dashboard yang menarik KPI dari semantic layer resmi) / (Total dashboard eksekutif) * 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan: (1) identifikasi 10 KPI paling sering diperdebatkan; (2) kunci rumus SQL dan pengecualian filternya di satu berkas semantic layer; (3) sambungkan semua alat BI ke lapisan tersebut; (4) tampilkan tautan definisi glosarium katalog di tiap kartu KPI.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelumnya, 3 divisi menghitung Tingkat Retensi dengan jendela berbeda (28 hari, 30 hari, bulan kalender). Setelah disatukan dalam satu metrik <code>retention_30d_rolling</code> pada semantic layer dan didokumentasikan di katalog, seluruh laporan direksi menampilkan angka identik. Latihan: sebutkan 3 risiko membiarkan rumus KPI ditulis ulang di tiap file dashboard.</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola metrik dan semantic layer; tidak membahas penulisan kueri BI tingkat lanjut (dibahas di Buku 25).</p>
<h4>Keterkaitan</h4><p>Melengkapi glosarium bisnis Bab 3B. Sumber: dbt Official Docs: Semantic Layer &amp; Metric Governance</p>
<h4>Kesalahan umum</h4><p>Mendefinisikan ulang metrik resmi di dalam kolom kalkulasi tersembunyi pada setiap workbook Excel atau Power BI secara terpisah.</p>
</details>
<details>
<summary><h3>B. Mengelola Versi Definisi KPI dan Deprecation Metrik Lama</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangani perubahan aturan bisnis pada metrik secara tertib tanpa membingungkan perbandingan historis.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa mengubah definisi metrik secara diam-diam merusak tren tahun-ke-tahun</li><li>Pemberian nomor versi eksplisit (<code>active_customer_v2</code>) dan catatan perubahan</li><li>Masa transisi paralel selama 1–2 kuartal</li><li>Pengumuman perubahan metrik di katalog dan catatan kaki dashboard</li><li>Pengarsipan definisi lama dengan alasan perubahan resmi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap perubahan rumus metrik yang menggeser nilai historis &gt;= 1% wajib melalui persetujuan Data Owner dan masa transisi paralel minimal 30 hari.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur perubahan metrik: (1) catat alasan bisnis dan hitung selisih terhadap angka lama selama 6 bulan terakhir; (2) terbitkan versi baru tanpa menimpa laporan historis lama; (3) pasang anotasi tanggal berlaku di grafik tren; (4) arsipkan versi lama setelah semua pihak sepakat.</p>
<h4>Contoh &amp; latihan</h4><p>Tim mengubah definisi Transaksi Sukses agar tidak memasukkan transaksi Rp0. Perbandingan 6 bulan menunjukkan selisih 2,4%. Pengumuman dan anotasi jelas di katalog mencegah direksi salah mengira penjualan tiba-tiba turun. Latihan: tulis catatan perubahan 2 kalimat untuk migrasi metrik <code>Gross_Margin_v1</code> ke <code>v2</code>.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada tata kelola versi metrik bisnis; tidak membahas versioning database.</p>
<h4>Keterkaitan</h4><p>Melengkapi pencegahan schema drift Bab 6D. Sumber: DAMA-DMBOK2, Bab 12: Metric Versioning &amp; Lifecycle (2017)</p>
<h4>Kesalahan umum</h4><p>Mengganti rumus KPI secara langsung pada tanggal 1 bulan baru sehingga grafik kuartalan tampak melonjak palsu tanpa penjelasan.</p>
</details>
<details>
<summary><h3>C. Menautkan Metrik ke Lineage Tabel Sumber dan SLA Kesegaran</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan setiap angka KPI di layar eksekutif dapat ditelusuri mundur ke tabel sumber, pemilik, dan status kualitas terbarunya.</p>
<h4>Poin bahasan</h4><ul><li>Rantai keterlacakan: Kartu KPI → Semantic Layer → Tabel Gold → Tabel Sumber</li><li>Lencana Terverifikasi/Segar langsung di samping angka KPI</li><li>Peringatan dini ke pimpinan apabila uji kualitas tabel hulu KPI gagal</li><li>Daftar pemilik tunggal bagi setiap metrik utama</li><li>Pemanfaatan informasi biaya kueri untuk mengoptimalkan metrik berat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keterlacakan metrik penuh = persentase KPI eksekutif yang menampilkan tautan lineage, waktu pembaruan terakhir, dan status lulus kualitas secara otomatis.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penautan: (1) hubungkan setiap metrik semantic layer ke dataset sumbernya di katalog; (2) terapkan propagasi peringatan kualitas dari hulu ke metrik hilir; (3) latih pengguna bisnis memeriksa lencana status sebelum mengambil keputusan besar.</p>
<h4>Contoh &amp; latihan</h4><p>Saat pipeline transaksi harian terlambat 2 jam, lencana merah 'Data Belum Mutakhir' otomatis muncul di sebelah KPI Pendapatan Hari Ini sehingga manajemen menunda rapat keputusan promo sampai angka lengkap masuk pukul 10.00 WIB. Latihan: urutkan 4 lapisan lineage dari angka KPI hingga sistem sumber.</p>
<h4>Batas Cakupan</h4><p>Membahas penyambungan KPI ke lineage dan kualitas; tidak membahas konfigurasi server BI.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pelacakan lineage Bab 6C dengan kepercayaan data eksekutif. Sumber: <a href="https://openlineage.io/docs/">OpenLineage Official Documentation</a>; End-to-End KPI Traceability</p>
<h4>Kesalahan umum</h4><p>Menyajikan KPI tanpa keterangan kapan data terakhir diperbarui sehingga pimpinan mengambil keputusan memakai angka kemarin yang dikira hari ini.</p>
</details>
<details>
<summary><h3>D. Dokumentasi Asumsi, Pengecualian, dan Konteks Bisnis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencatat nuansa penting seperti pengecualian transaksi uji coba, hari libur, atau perbedaan zona waktu agar metrik tidak salah ditafsirkan.</p>
<h4>Poin bahasan</h4><ul><li>Daftar pengecualian standar: akun tes internal, transaksi batal, pengembalian dana</li><li>Pencatatan zona waktu pemotongan hari (cut-off 00.00 WIB vs UTC)</li><li>Contoh pertanyaan tepat dan tidak tepat untuk tiap metrik</li><li>Panduan baca singkat di kartu glosarium</li><li>Menghindari jargon teknis SQL dalam penjelasan konteks bisnis</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketepatan konteks mengurangi selisih penafsiran antar-tim saat membandingkan angka harian yang dipengaruhi perbedaan batas jam cut-off (WIB vs UTC selisih 7 jam).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur dokumentasi: (1) cantumkan zona waktu cut-off dan mata uang pada setiap metrik keuangan; (2) tulis daftar pengecualian eksplisit; (3) minta satu rekan non-teknis membaca definisi untuk menguji kejelasannya.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan penjualan harian tim produk (UTC) berbeda 8–12% dari keuangan (WIB) karena transaksi 00.00–06.59 WIB masuk hari berbeda. Menstandarkan zona waktu cut-off ke WIB dan mencatatnya di katalog menghapus selisih tersebut. Latihan: sebutkan 3 pengecualian wajib pada definisi metrik <code>Jumlah Pesanan Selesai</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada dokumentasi konteks metrik; tidak membahas visualisasi grafik (dibahas di Buku 26).</p>
<h4>Keterkaitan</h4><p>Melengkapi entri glosarium Bab 3B. Sumber: DAMA-DMBOK2, Bab 12: Business Context &amp; Documentation (2017)</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan filter pengecualian penting di dalam komentar kode SQL sehingga pembaca bisnis salah menyimpulkan cakupan angka.</p>
</details>
<details>
<summary><h3>E. Tata Kelola Akses pada Lapisan Metrik dan Self-Service BI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur siapa yang berhak membuat, mengedit, dan mengesahkan metrik resmi agar katalog KPI tetap rapi.</p>
<h4>Poin bahasan</h4><ul><li>Membedakan metrik Resmi/Certified vs Eksplorasi/Sandbox</li><li>Review Pull Request untuk perubahan metrik resmi</li><li>Ruang sandbox bagi tim bereksperimen tanpa mengotori metrik global</li><li>Audit triwulanan mengarsipkan metrik tak terpakai</li><li>Menjaga aturan RLS/masking tetap berlaku di lapisan semantic layer</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kebijakan dua jalur menjaga keseimbangan antara eksplorasi cepat dan kestabilan metrik resmi untuk keputusan besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pengelolaan: (1) pisahkan folder Certified dan Sandbox; (2) wajibkan review Steward untuk promosi ke Certified; (3) pastikan tidak ada metrik baru yang melewati aturan Row-Level Security sumber.</p>
<h4>Contoh &amp; latihan</h4><p>Analis produk menemukan indikator <code>rasio_ulang_order_7h</code>, mengujinya 2 minggu di Sandbox, lalu mengajukannya ke Steward untuk dipromosikan menjadi Certified bagi seluruh perusahaan. Latihan: jelaskan perbedaan hak akses antara metrik Sandbox dan Certified.</p>
<h4>Batas Cakupan</h4><p>Membahas kontrol akses pada lapisan metrik; tidak membahas administrasi user alat BI.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dengan keterkaitan langsung ke kontrol akses Bab 8B. Sumber: Data Governance: The Definitive Guide, Bab 6: Self-Service Governance (2021)</p>
<h4>Kesalahan umum</h4><p>Membiarkan siapa saja menerbitkan metrik resmi bernama sama sehingga muncul 6 versi <code>CAC</code> berbeda di portal BI.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Operasional Metadata: Otomasi, CI/CD, dan Governance-as-Code</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah penerapan kontrol versi Git, pengujian otomatis, dan deklarasi YAML ke dalam tata kelola data.</p>
<details>
<summary><h3>A. Prinsip Governance-as-Code dan Keunggulannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah aturan akses, klasifikasi PII, kontrak data, dan definisi glosarium menjadi berkas deklaratif terversi di Git.</p>
<h4>Poin bahasan</h4><ul><li>Riwayat perubahan jelas, review sejawat, dan rollback cepat</li><li>Penerapan konsisten lintas DEV, STAGING, dan PROD</li><li>Menghilangkan klik manual di UI yang rawan keliru</li><li>Pemeriksaan kepatuhan terintegrasi ke alur rilis kode</li><li>Kapan kolaborasi awal di UI tetap berguna</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tingkat otomasi governance = (Kebijakan dikelola lewat Git/CI) / (Total kebijakan aktif) * 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur transisi: (1) simpan tag PII, kontrak data, dan kebijakan RBAC sebagai file YAML di Git; (2) terapkan alur Pull Request dengan persetujuan Steward/Security; (3) jalankan deployment otomatis ke katalog saat merge.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 25 aturan masking <code>no_ktp</code> dan PII yang sebelumnya dikelola lewat klik UI manual, 25/25 (100%) dipindah ke repositori Git dengan persetujuan wajib DPO pada Pull Request; waktu audit dan rollback aturan turun dari 3 jam menjadi 10 menit (hemat 94,4%). Latihan: jika 18 dari 24 kebijakan sudah dikelola lewat Git, hitung rasio otomasi Governance-as-Code (18/24 * 100% = 75%).</p>
<h4>Batas Cakupan</h4><p>Membahas pendekatan deklaratif tata kelola data; tidak membahas pengajaran Git/Terraform lanjutan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan integrasi harian dbt/Git Bab 5E dengan penskalaan Bab 13D. Sumber: Driving Data Quality with Data Contracts: Policy-as-Code (2023)</p>
<h4>Kesalahan umum</h4><p>Menyimpan versi aturan di dua tempat (UI manual dan Git) sehingga kondisi nyata saling bertentangan.</p>
</details>
<details>
<summary><h3>B. Gerbang Kepatuhan Otomatis di Pipeline CI/CD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memblokir rilis model data baru secara otomatis apabila melanggar standar deskripsi, pemilik, kontrak skema, atau tag PII.</p>
<h4>Poin bahasan</h4><ul><li>Tabel Gold wajib punya deskripsi, pemilik, dan tes <code>unique</code>/<code>not_null</code></li><li>Pengecekan breaking change skema terhadap graf lineage hilir</li><li>Validasi sintaks YAML data contract dan glosarium</li><li>Pesan error jelas dan actionable</li><li>Durasi cek CI di bawah 2 menit</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gerbang CI shift-left menangkap mayoritas masalah kelengkapan metadata sebelum tabel menyentuh produksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pemasangan: (1) buat linter ringan untuk 3 aturan wajib; (2) jalankan mode warn selama 2 minggu; (3) ubah menjadi pemblokir khusus model Tier-0 baru.</p>
<h4>Contoh &amp; latihan</h4><p>Pipeline CI menolak merge tabel baru <code>fct_refund</code> yang belum memiliki <code>meta.owner</code> dan deskripsi kolom; engineer melengkapinya dalam 3 menit dan metadata langsung sinkron ke katalog. Latihan: rancang 3 aturan linter metadata sederhana.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada pemeriksaan otomatis metadata di CI/CD; tidak membahas pengujian kode backend.</p>
<h4>Keterkaitan</h4><p>Melengkapi Data Contract Bab 7B. Sumber: dbt &amp; DataHub Official Docs: CI/CD Metadata Checks</p>
<h4>Kesalahan umum</h4><p>Memasang 40 aturan kaku sekaligus di hari pertama sehingga pengembang mencari jalan pintas menonaktifkan CI.</p>
</details>
<details>
<summary><h3>C. Sinkronisasi Metadata Real-Time vs Terjadwal (Batch Ingestion)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih strategi pembaruan metadata guna menyeimbangkan kesegaran informasi katalog dan biaya.</p>
<h4>Poin bahasan</h4><ul><li>Batch harian/per-jam untuk statistik kueri dan profil kolom</li><li>Event-driven/real-time untuk perubahan skema kritis dan gagal job</li><li>Pola hibrida hemat sumber daya</li><li>Backoff dan retry saat sumber sibuk</li><li>Peringatan metadata staleness</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambang sehat staleness: skema &amp; status gagal job &lt; 15 menit (event/CI), statistik popularitas &lt;= 24 jam (batch).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) push otomatis CI/CD untuk perubahan skema; (2) OpenLineage event untuk lineage &amp; status job; (3) batch malam untuk statistik pemakaian dan pemindaian PII mendalam.</p>
<h4>Contoh &amp; latihan</h4><p>Memindahkan profil penuh tabel 2 miliar baris dari tiap 15 menit ke mingguan memangkas biaya warehouse 92% sementara skema tetap real-time via CI. Latihan: tentukan jadwal pembaruan tepat untuk deskripsi tabel, hasil uji kualitas, dan statistik popularitas.</p>
<h4>Batas Cakupan</h4><p>Membahas penjadwalan pembaruan katalog; tidak membahas arsitektur Kafka (dibahas di rumpun Rekayasa Data).</p>
<h4>Keterkaitan</h4><p>Melengkapi ingestion DataHub Bab 4B dan Amundsen Bab 5B. Sumber: <a href="https://openlineage.io/docs/">OpenLineage Official Documentation</a>; Event vs. Batch Ingestion</p>
<h4>Kesalahan umum</h4><p>Membiarkan ingestion berjalan manual sehingga pemilik dan jumlah baris tertinggal berbulan-bulan.</p>
</details>
<details>
<summary><h3>D. Manajemen Versi Skema dan Arsip Metadata Historis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga catatan sejarah perubahan struktur tabel, pemilik, dan tag klasifikasi untuk audit jangka panjang.</p>
<h4>Poin bahasan</h4><ul><li>Riwayat metadata (time-travel) sama pentingnya dengan riwayat data</li><li>Melacak pengubahan klasifikasi PII atau kepemilikan</li><li>Pencadangan berkala dan restore drill repositori katalog</li><li>Retensi log perubahan metadata 1–5 tahun</li><li>Soft delete agar tautan audit lama tidak putus</li></ul>
<h4>Definisi &amp; notasi</h4><p>Soft delete menandai aset sebagai deprecated alih-alih menghapus permanen, mempertahankan 100% keterlacakan audit.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur arsip: (1) aktifkan soft delete; (2) backup harian database metadata; (3) lakukan uji restore tiap semester.</p>
<h4>Contoh &amp; latihan</h4><p>Saat auditor menanyakan riwayat akses 12 tabel nasabah bulan Mei dari 140 tabel produksi, tim menarik 100% snapshot metadata dan log Git (12/12 tabel) dalam 8 menit dibanding 3 hari pencarian manual. Latihan: hitung penghematan waktu audit dari 24 jam kerja ke 8 menit dan jelaskan perbedaan hard delete dan soft delete dalam audit katalog.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada pengarsipan metadata katalog; tidak membahas backup sistem operasi.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pelacakan historis lineage Bab 6E. Sumber: DataHub Official Docs: Soft Delete &amp; Metadata Backup</p>
<h4>Kesalahan umum</h4><p>Tidak pernah mencadangkan database katalog sehingga ribuan deskripsi bisnis hilang saat pembaruan versi gagal.</p>
</details>
<details>
<summary><h3>E. Pemantauan Kesehatan Ekosistem Governance (Meta-Governance)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan job ingestion katalog, pemindai PII, dan pipeline kualitas tetap sehat tanpa gagal diam-diam.</p>
<h4>Poin bahasan</h4><ul><li>Alert jika job ingestion gagal 2 kali berturut-turut</li><li>Pemantauan tabel tanpa pemilik (orphan tables) mingguan</li><li>Rasio cakupan uji kualitas dan tag PII pada tabel baru</li><li>Dashboard internal singkat tim Data Platform &amp; Steward</li><li>Tinjauan kuartalan aturan kebijakan usang</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio orphan tables = (Tabel produksi baru &gt; 14 hari tanpa pemilik) / (Total tabel produksi) * 100%; target &lt; 5%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur meta-governance: (1) pasang alert kegagalan sinkronisasi; (2) kirim laporan mingguan tabel baru tanpa pemilik; (3) tindak lanjuti dalam 14 hari.</p>
<h4>Contoh &amp; latihan</h4><p>Rotasi kunci akun layanan menghentikan ingestion BigQuery selama 10 hari sehingga 24 dari 400 tabel (6,0%) berstatus stale dan memicu 18 orphan tables (4,5% dari total tabel katalog) tanpa disadari; alert baru mendeteksi kegagalan dalam 5 menit. Latihan: hitung rasio orphan tables bila terdapat 15 tabel tanpa pemilik/aliran dari 300 tabel aktif (15/300 * 100% = 5%).</p>
<h4>Batas Cakupan</h4><p>Membahas pengawasan internal sistem katalog; tidak membahas monitoring SRE umum (dibahas di Buku 27).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dan mengantar ke interoperabilitas multi-cloud Bab 16. Sumber: Data Quality Fundamentals, Bab 5: Meta-Observability (2022)</p>
<h4>Kesalahan umum</h4><p>Menganggap pemasangan katalog sebagai proyek sekali selesai tanpa memantau job sinkronisasinya.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Interoperabilitas Multi-Cloud, Data Mesh, dan Ekosistem Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan tata kelola terfederasi pada arsitektur modern yang tersebar di banyak cloud dan domain bisnis.</p>
<details>
<summary><h3>A. Prinsip Federated Computational Governance pada Data Mesh</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeimbangkan otonomi tim domain dengan standar interoperabilitas, keamanan, dan privasi global.</p>
<h4>Poin bahasan</h4><ul><li>Posisi sentral Federated Governance dalam Data Mesh</li><li>Kebijakan global wajib vs keputusan lokal domain</li><li>Otomasi eksekusi kebijakan melalui platform mandiri</li><li>Dewan tata kelola federasi lintas domain</li><li>Mencegah silo baru akibat otonomi tanpa standar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kebijakan global menetapkan standar wajib yang tidak boleh ditawar, sementara domain bebas menentukan cara tercepat memenuhinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan: (1) susun daftar pendek standar global (ID seragam, tag PII, pemilik, SLO freshness); (2) sediakan templat platform siap pakai; (3) pantau kepatuhan otomatis tanpa menghambat rilis lokal.</p>
<h4>Contoh &amp; latihan</h4><p>Empat unit bisnis (Ritel, Digital, Korporasi, Kartu) berbagi 3 kebijakan global wajib (format ID pelanggan, tag UU PDP, dan SLA kontrak data) sementara mengelola 12 aturan metrik lokal per domain secara otonom—menjaga 100% kompatibilitas gabungan lintas divisi tanpa rapat koordinasi mingguan. Latihan: pisahkan 4 aturan ke kebijakan global vs lokal domain.</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola terfederasi; tidak membahas arsitektur teknis penuh Data Mesh.</p>
<h4>Keterkaitan</h4><p>Melengkapi struktur peran Bab 2A dan skala organisasi Bab 1E. Sumber: Data Mesh, Bab 12: Federated Computational Governance (Dehghani, 2022)</p>
<h4>Kesalahan umum</h4><p>Memberikan otonomi penuh tanpa standar interoperabilitas sehingga kembali melahirkan silo data lama.</p>
</details>
<details>
<summary><h3>B. Tata Kelola Data Lintas Multi-Cloud dan Hybrid (On-Premise + Cloud)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatukan visibilitas katalog, lineage, dan kebijakan akses di sistem lokal dan multi-cloud.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan IAM, metadata, dan yurisdiksi lokasi data</li><li>Katalog meta-layer sebagai jendela tunggal lintas cloud</li><li>Konsistensi tag sensitivitas dari DB lokal ke warehouse cloud</li><li>Pengawasan aturan data residency</li><li>Menghindari kebijakan akses bertentangan antar-platform</li></ul>
<h4>Definisi &amp; notasi</h4><p>Satu katalog tunggal menjamin 100% lokasi fisik penyimpanan data sensitif tercatat jelas lintas lingkungan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyatuan: (1) jadikan satu katalog sebagai lapisan kendali metadata; (2) petakan tag klasifikasi ke IAM masing-masing cloud; (3) tandai region negara pada aset data pribadi.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan asuransi memetakan 42 dataset ber-PII lintas region Jakarta (polis lokal) dan Singapura (analitik); 40/42 dataset (95,2%) telah terlabeli region negara dan 2 dataset tersisa (4,8%) memicu blokir otomatis sebelum transfer lintas batas tanpa dasar hukum. Latihan: sebutkan 3 tantangan utama tata kelola multi-cloud.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada tata kelola metadata multi-cloud; tidak membahas jaringan cloud interconnect.</p>
<h4>Keterkaitan</h4><p>Menghubungkan aturan lintas negara GDPR/UU PDP Bab 9B. Sumber: Data Governance: The Definitive Guide, Bab 7: Multi-Cloud Governance (2021)</p>
<h4>Kesalahan umum</h4><p>Mengelola kebijakan privasi terpisah di tiap cloud tanpa peta inventaris bersama.</p>
</details>
<details>
<summary><h3>C. Katalog dan Tata Kelola Format Tabel Terbuka (Iceberg, Delta Lake, Hudi)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami peran katalog metadata teknis pada arsitektur lakehouse terbuka modern.</p>
<h4>Poin bahasan</h4><ul><li>Pemisahan katalog teknis lakehouse dan katalog bisnis</li><li>Metadata snapshot untuk reproduksibilitas audit (time travel)</li><li>Penyelarasan skema dan akses lintas Spark, Trino, DuckDB</li><li>Pengelolaan siklus hidup partisi &amp; pembersihan snapshot</li><li>Integrasi metadata lakehouse ke DataHub/Amundsen</li></ul>
<h4>Definisi &amp; notasi</h4><p>Time-travel membuktikan kondisi persis dataset pada tanggal pelaporan historis tanpa menggandakan file fisik.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) gunakan katalog lakehouse terstandar; (2) sambungkan ke katalog bisnis untuk glosarium dan lineage; (3) selaraskan pembersihan snapshot dengan retensi UU PDP.</p>
<h4>Contoh &amp; latihan</h4><p>Tim memakai Apache Iceberg untuk 85 tabel analitik agar Spark dan Trino membaca salinan tunggal (hemat 42% biaya penyimpanan dibanding 2 salinan format berbeda) sementara DataHub mencatat 100% pemilik dan snapshot retensi 30 hari. Latihan: jika 1 tabel 1,2 TB tidak lagi diduplikasi ke 2 engine, hitung penghematan kapasitas penyimpanan.</p>
<h4>Batas Cakupan</h4><p>Membahas peran katalog dalam ekosistem lakehouse; tidak membahas internal format Parquet/Iceberg.</p>
<h4>Keterkaitan</h4><p>Melengkapi perbandingan platform katalog Bab 5C. Sumber: Apache Iceberg Official Docs: Table Catalogs &amp; Snapshots</p>
<h4>Kesalahan umum</h4><p>Lupa menghapus snapshot historis yang masih memuat data subjek pasca-penghapusan DSAR.</p>
</details>
<details>
<summary><h3>D. Berbagi Data Antar-Perusahaan (Data Clean Rooms &amp; Exchange)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola pertukaran dataset dengan mitra eksternal secara aman dan patuh privasi tanpa mengirim salinan mentah tak terkendali.</p>
<h4>Poin bahasan</h4><ul><li>File CSV mentah vs berbagi terkelola (clean room)</li><li>Perjanjian berbagi, batas tujuan, agregasi minimum, batas waktu</li><li>Pemantauan pembaca eksternal dan pencabutan akses instan</li><li>Mencegah kebocoran identitas individu dalam kueri gabungan</li><li>Pencatatan seluruh aliran eksternal di RoPA katalog</li></ul>
<h4>Definisi &amp; notasi</h4><p>Berbagi data terkelola mempertahankan 100% kendali pencabutan akses di tangan pemilik data.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur berbagi aman: (1) verifikasi dasar hukum bersama Hukum/DPO; (2) bagikan kolom minimum atau agregat teraudit; (3) pasang tanggal kedaluwarsa otomatis; (4) catat di RoPA katalog.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam evaluasi promo ritel–pemasok dengan ambang minimum 50 pelanggan/sel, dari 200 segmen produk–kota sebanyak 184 segmen (92%) lolos ditampilkan secara agregat, sedangkan 16 segmen kecil (8%, berisi &lt; 50 pelanggan) otomatis disupresi agar identitas pelanggan tidak dapat ditebak. Latihan: sebutkan 3 syarat sebelum menyetujui berbagi dataset ke mitra eksternal.</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola berbagi data eksternal; tidak membahas kriptografi komputasi multi-pihak.</p>
<h4>Keterkaitan</h4><p>Melengkapi berbagi pakai antar-instansi Bab 11C. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022</a>; Data Sharing Governance</p>
<h4>Kesalahan umum</h4><p>Mengirim spreadsheet berisi data pelanggan penuh lewat email tanpa kontrak maupun batas retensi.</p>
</details>
<details>
<summary><h3>E. Tren Masa Depan Tata Kelola Data: Katalog Aktif dan Otomasi Cerdas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempersiapkan organisasi menghadapi pergeseran menuju metadata aktif yang mempercepat penemuan dan kepatuhan.</p>
<h4>Poin bahasan</h4><ul><li>Draf deskripsi berbantuan AI dengan tinjauan wajib Steward</li><li>Rekomendasi otomatis aturan kualitas dan tag PII</li><li>Pencarian bahasa alami di katalog bagi pengguna non-teknis</li><li>Pengawasan manusia pada definisi hukum dan akses sensitif</li><li>Kesiapan terhadap evolusi regulasi data dan AI</li></ul>
<h4>Definisi &amp; notasi</h4><p>Otomasi memangkas waktu draf deskripsi awal 60–70% sementara tinjauan Steward menjaga akurasi makna bisnis 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur adopsi: (1) pakai asisten otomatis hanya untuk draf awal; (2) wajibkan persetujuan Steward sebelum status Approved; (3) jaga keterbukaan metadata agar fleksibel mengikuti standar baru.</p>
<h4>Contoh &amp; latihan</h4><p>Draf otomatis dari skema dan contoh kueri SQL yang ditinjau Steward menaikkan dokumentasi 200 tabel lama dari 25% ke 90% dalam 2 minggu. Latihan: sebutkan 1 area aman dibantu otomasi dan 1 area wajib diputuskan manusia.</p>
<h4>Batas Cakupan</h4><p>Membahas evolusi praktis metadata; tidak membahas spekulasi fiksi teknologi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dan mengantar ke studi kasus lintas industri Bab 17. Sumber: DataHub Official Docs: Active Metadata &amp; Automation</p>
<h4>Kesalahan umum</h4><p>Melabeli draf deskripsi buatan AI langsung sebagai 'Resmi' tanpa tinjauan ahli bisnis.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus Implementasi Lintas Industri (Non-Bank &amp; Non-Pemerintah)</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi contoh perbankan dan pemerintahan dengan studi kasus e-commerce, telekomunikasi, kesehatan, manufaktur, dan logistik.</p>
<details>
<summary><h3>A. E-Commerce: Tata Kelola Katalog Produk, Transaksi, dan Privasi Pembeli</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan tabel pesanan, ulasan, dan alamat pengiriman agar analitik berjalan aman.</p>
<h4>Poin bahasan</h4><ul><li>Pemisahan produk publik, transaksi internal, dan PII pengiriman</li><li>Hapus akun pembeli tanpa merusak riwayat keuangan penjual</li><li>Mencegah schema drift merusak laporan GMV harian</li><li>RLS agar penjual hanya melihat pesanan tokonya sendiri</li><li>Deteksi kolom PII pada catatan bebas pembeli</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada platform multi-penjual, RLS <code>seller_id == current_seller</code> wajib melindungi 100% tampilan analitik mitra.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur tata kelola: (1) beri tag <code>pii.restricted</code> pada alamat/HP pengiriman; (2) pasang data contract pada event pesanan; (3) anonimkan alamat setelah masa komplain 90 hari selesai.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 120.000 baris catatan kurir bulan berjalan, pemindai mendeteksi 1.800 baris (1,5%) memuat nomor HP cadangan mentah yang mengalir ke tabel analitik terbuka; seluruh kolom segera dipisah, disamarkan, dan diberi masa retensi 90 hari sementara ringkasan penjualan disimpan 5 tahun. Latihan: tentukan masa retensi wajar alamat pengiriman mentah vs ringkasan penjualan.</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola e-commerce; tidak membahas optimasi pencarian produk.</p>
<h4>Keterkaitan</h4><p>Menerapkan RLS Bab 8C dan kebijakan retensi Bab 9E. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022</a>; Governance E-Commerce</p>
<h4>Kesalahan umum</h4><p>Menyimpan alamat dan nomor HP pembeli di tabel analitik terbuka tanpa batas waktu.</p>
</details>
<details>
<summary><h3>B. Telekomunikasi: Volume CDR Masif dan Kepatuhan Privasi Pelanggan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola miliaran baris Call Detail Records dengan fokus anonimisasi, retensi, dan audit akses.</p>
<h4>Poin bahasan</h4><ul><li>Data lokasi menara dan komunikasi berstatus sangat sensitif</li><li>Agregasi dan anonimisasi sebelum analitik komersial</li><li>Lineage untuk ketepatan penagihan (billing)</li><li>Penghapusan otomatis CDR mentah pasca-masa retensi hukum</li><li>Audit akses ketat penelusuran nomor telepon individu</li></ul>
<h4>Definisi &amp; notasi</h4><p>Otomasi retensi metadata menekan biaya dan risiko kebocoran pada skala miliaran baris/hari.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pengelolaan: (1) pisahkan <code>msisdn</code> dari data sinyal lewat tabel pemetaan terproteksi; (2) agregasi spasial untuk studi mobilitas; (3) audit tiap akses ke tabel identitas.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan kepadatan kota mengagregasi 250 juta baris CDR harian menjadi 12.000 petak lokasi/jam (minimal 30 perangkat per petak) tanpa pengenal individu sehingga memangkas risiko kebocoran sekaligus volume penyimpanan analitik sebesar 99,9%. Latihan: jelaskan manfaat memisahkan tabel identitas dan aktivitas.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada tata kelola data telco; tidak membahas protokol jaringan inti.</p>
<h4>Keterkaitan</h4><p>Menerapkan minimasi dan anonimisasi Bab 9D. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022</a>; Anonimisasi CDR Telco</p>
<h4>Kesalahan umum</h4><p>Menggabungkan identitas pelanggan langsung di seluruh tabel log aktivitas jaringan.</p>
</details>
<details>
<summary><h3>C. Kesehatan: Tata Kelola Rekam Medis Elektronik dan Data Sensitif Spesifik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan perlindungan tertinggi untuk data pribadi spesifik kesehatan sesuai UU PDP.</p>
<h4>Poin bahasan</h4><ul><li>Status hukum data kesehatan sebagai data spesifik berisiko tinggi</li><li>Kontrol akses berbasis hubungan perawatan</li><li>Lineage dan persetujuan eksplisit untuk riset medis teranonimkan</li><li>Keunikan identitas pasien mencegah salah rekam medis</li><li>Pemisahan data billing dari rincian diagnosis klinis</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data spesifik kesehatan wajib pengamanan lebih tinggi dan DPIA untuk pemrosesan berskala besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur rumah sakit: (1) beri tag <code>Restricted.Health</code> pada diagnosis dan lab; (2) batasi staf keuangan hanya pada biaya tanpa diagnosis; (3) audit setiap pembukaan rekam medis.</p>
<h4>Contoh &amp; latihan</h4><p>Pemisahan tampilan dokter vs staf keuangan pada 180 kolom rekam medis membatasi staf tagihan hanya pada 14 kolom biaya (7,8% kolom), sehingga penagihan tetap lancar tanpa membuka diagnosis pasien. Latihan: sebutkan 3 risiko jika nomor rekam medis tidak unik.</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola data kesehatan; tidak membahas standar klinis medis.</p>
<h4>Keterkaitan</h4><p>Menerapkan kategori data spesifik UU PDP Bab 9A. Sumber: <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">UU No. 27 Tahun 2022, Pasal 4 (Data Pribadi Spesifik)</a></p>
<h4>Kesalahan umum</h4><p>Membuka riwayat penyakit seluruh pasien kepada semua akun staf rumah sakit tanpa alasan maupun log audit.</p>
</details>
<details>
<summary><h3>D. Manufaktur &amp; IoT: Kualitas Data Sensor dan Standar Master Produk</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola jutaan bacaan sensor mesin pabrik dan konsistensi master suku cadang.</p>
<h4>Poin bahasan</h4><ul><li>Kelengkapan, sinkronisasi timestamp, dan anomali fisik sensor</li><li>Standar kode SKU dan satuan ukur (mm vs inci, kg vs ton)</li><li>Lineage dari sensor pabrik hingga dashboard OEE</li><li>Plant steward sebagai pemilik arti kode gangguan mesin</li><li>Pengarsipan data mentah lama sambil menjaga ringkasan harian</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konsistensi satuan ukur mencegah kesalahan fatal 1.000x saat membandingkan performa antar-pabrik.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur manufaktur: (1) lengkapi metadata sensor (ID, lini, satuan, kalibrasi); (2) pasang validitas rentang fisik; (3) satukan kode SKU lintas gudang.</p>
<h4>Contoh &amp; latihan</h4><p>Pabrik A mencatat 500 kg bahan baku sedangkan Pabrik B mencatat 0,5 ton tanpa metadata satuan; penjumlahan mentah menghasilkan 500,5 (galat skala hingga 1.000x antara kg dan ton). Penambahan metadata satuan wajib dan konversi otomatis ke kg menormalkan total menjadi 1.000 kg (1 ton). Latihan: jika laporan pabrik mencatat 2,5 ton sebagai 2,5 kg, hitung selisih kesalahannya (2.497,5 kg).</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola metadata dan kualitas manufaktur; tidak membahas pemrograman PLC.</p>
<h4>Keterkaitan</h4><p>Menerapkan dimensi kualitas Bab 7A. Sumber: DAMA-DMBOK2, Bab 13: Sensor &amp; Master Data Quality (2017)</p>
<h4>Kesalahan umum</h4><p>Menggabungkan data pabrik berbeda tanpa memverifikasi satuan ukur di metadata.</p>
</details>
<details>
<summary><h3>E. Rantai Pasok &amp; Logistik: Ketertelusuran Status dan Kontrak Data Mitra</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatukan data pengiriman multi-kurir lewat kontrak data seragam dan pemetaan status baku.</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan kode status berbeda menjadi 5 status baku internal</li><li>Data Contract dan SLA pembaruan status mitra</li><li>Lineage perubahan estimasi tiba untuk transparansi</li><li>Membatasi akses alamat penerima saat pengiriman selesai</li><li>Audit berkala bukti serah terima (POD)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kualitas pemetaan diukur dari persentase event mitra yang terpetakan ke status baku tanpa jatuh ke UNKNOWN.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur logistik: (1) buat tabel referensi status baku di glosarium; (2) pantau kode status baru dari API mitra harian; (3) cabut akses alamat mitra saat status Selesai.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelum standardisasi, dari 50.000 resi/hari terdapat 4.250 baris (8,5%) gagal cocok karena variasi kode <code>DLV</code>, <code>DELIVERED</code>, <code>TERKIRIM</code>, dan <code>00</code>. Setelah tabel pemetaan baku dan uji <code>accepted_values</code> diterapkan, hanya 50 baris (0,1%) masuk karantina anomali sehingga akurasi status naik dari 91,5% ke 99,9% (49.950/50.000). Latihan: rancang 5 kode status baku siklus pengiriman paket.</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola standar data mitra; tidak membahas optimasi rute kendaraan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum masuk ke penutupan program Bab 18. Sumber: Driving Data Quality with Data Contracts (Andrew Jones, 2023)</p>
<h4>Kesalahan umum</h4><p>Menerima perubahan kode status vendor tanpa uji kualitas sehingga status paket menjadi 'tidak diketahui'.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Etika Data, Budaya Organisasi, dan Panduan Praktik Berkelanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum etika penggunaan data, kesadaran privasi karyawan, serta langkah pengembangan kompetensi lanjutan.</p>
<details>
<summary><h3>A. Etika Data Melampaui Kepatuhan Hukum (Legal vs Ethical)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kepatuhan hukum dari kelayakan etis agar kepercayaan pelanggan terjaga jangka panjang.</p>
<h4>Poin bahasan</h4><ul><li>Pertanyaan hukum ('Bolehkah?') vs etika ('Haruskah?')</li><li>Transparansi, keadilan, dan penghormatan otonomi pengguna</li><li>Menghindari dark patterns pada persetujuan data</li><li>Uji publik sederhana (newspaper test)</li><li>Kanal eskalasi etika internal</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemrosesan data layak dijalankan bila lulus syarat legal (UU PDP/GDPR) DAN syarat etis (adil, transparan, tidak merugikan).</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur tinjauan: (1) tambahkan 2 pertanyaan etika pada DPIA; (2) uji apakah pelanggan akan terkejut mengetahui tujuan pemakaian data; (3) libatkan beragam sudut pandang.</p>
<h4>Contoh &amp; latihan</h4><p>Mengubah berbagi lokasi default menjadi pilihan opt-in menurunkan izin lokasi dari 78% menjadi 46% di awal, namun retensi pengguna 90 hari naik dari 61% menjadi 68% (+7 poin persentase) karena kepercayaan meningkat. Latihan: berikan 1 contoh pemrosesan legal namun patut dipertanyakan secara etis.</p>
<h4>Batas Cakupan</h4><p>Membahas etika tata kelola data; tidak membahas filsafat hukum teoretis.</p>
<h4>Keterkaitan</h4><p>Melengkapi kepatuhan Bab 9 dan tata kelola AI Bab 12. Sumber: DAMA-DMBOK2, Bab 2: Data Handling Ethics (2017)</p>
<h4>Kesalahan umum</h4><p>Menggunakan teks persetujuan panjang berhuruf kecil untuk membenarkan pengumpulan data berlebihan.</p>
</details>
<details>
<summary><h3>B. Membangun Budaya Literasi Data dan Kesadaran Privasi Karyawan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih seluruh pegawai agar memahami label klasifikasi, cara meminta akses, dan pelaporan kebocoran.</p>
<h4>Poin bahasan</h4><ul><li>Orientasi 30 menit karyawan baru tentang klasifikasi dan UU PDP</li><li>Panduan saku 1 halaman mengenali PII dan akses resmi</li><li>Simulasi ringan tahunan penanganan file rahasia</li><li>Bahasa Indonesia akrab bebas jargon hukum kaku</li><li>Duta Privasi/Data di tiap unit kerja</li></ul>
<h4>Definisi &amp; notasi</h4><p>Budaya sehat diukur secara kuantitatif dari tingkat kelulusan pelatihan privasi (target &gt;= 95% karyawan aktif) dan penurunan insiden salah kirim data sensitif (target turun &gt;= 50% dalam 6 bulan) serta kenaikan rasio permintaan akses lewat portal resmi &gt;= 90%.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur edukasi: (1) ringkas aturan jadi 5 prinsip inti; (2) beri contoh sesuai tugas tiap divisi; (3) ulangi pengingat ringan tiap semester.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah 200 staf mengikuti orientasi privasi 30 menit (kelulusan 97%), insiden lampiran daftar pelanggan via email eksternal turun dari 12 kasus/kuartal menjadi 2 kasus/kuartal (turun 83,3%). Latihan: tulis 3 pengingat keamanan data untuk staf non-IT.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada kesadaran internal tata kelola; tidak membahas pelatihan phishing teknis.</p>
<h4>Keterkaitan</h4><p>Memperkuat adopsi stewardship Bab 2E. Sumber: Non-Invasive Data Governance, Bab 6: Awareness &amp; Training (2014)</p>
<h4>Kesalahan umum</h4><p>Mengadakan pelatihan pasal hukum 4 jam membosankan yang langsung dilupakan peserta.</p>
</details>
<details>
<summary><h3>C. Checklist Kesiapan Tata Kelola Sebelum Meluncurkan Produk Data Baru</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan daftar periksa 8 poin agar setiap tabel, dashboard, atau model AI baru patuh sejak hari pertama.</p>
<h4>Poin bahasan</h4><ul><li>Delapan poin: Pemilik &amp; Steward, Deskripsi, Klasifikasi/Tag PII, Lineage, Uji Kualitas, RBAC/RLS, Retensi, DPIA</li><li>Integrasi ke Definition of Done sprint</li><li>Pengecualian tertulis berbatas waktu</li><li>Review singkat 10 menit sebelum rilis produksi</li><li>Pembaruan berkala checklist</li></ul>
<h4>Definisi &amp; notasi</h4><p>Produk data siap rilis bila 8/8 poin checklist terpenuhi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pakai: (1) tempelkan checklist pada templat PR rilis; (2) isi bukti tautan katalog; (3) verifikasi Steward sebelum status Certified.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 25 produk data baru pada kuartal berjalan, penerapan checklist 8 poin memastikan 23 di antaranya (92%) lulus audit metadata sejak hari pertama; 2 sisanya tertunda rata-rata 2 hari kerja hanya untuk melengkapi tag retensi. Latihan: nilai 1 tabel kerja Anda dengan 8 poin tersebut.</p>
<h4>Batas Cakupan</h4><p>Membahas daftar periksa rilis produk data; tidak membahas checklist server SRE (dibahas di Buku 27).</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh pilar Buku 28 menjadi alat kerja satu halaman. Sumber: Data Governance: The Definitive Guide, Bab 9: Readiness Checklist (2021)</p>
<h4>Kesalahan umum</h4><p>Menunda dokumentasi dan kontrol akses dengan alasan 'nanti setelah rilis sempat'.</p>
</details>
<details>
<summary><h3>D. Mengatasi Hambatan Umum dan Kegagalan Program Data Governance</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali pola gagal tersering dan cara memutar haluan sebelum program berhenti.</p>
<h4>Poin bahasan</h4><ul><li>Fokus alat berlebihan tanpa pemilik data</li><li>Kurang sponsor pimpinan saat konflik definisi</li><li>Birokrasi kaku yang memperlambat analis</li><li>Tidak mengukur penghematan waktu</li><li>Strategi reset cepat pada 1 domain prioritas</li></ul>
<h4>Definisi &amp; notasi</h4><p>Aturan 70–20–10: keberhasilan program 70% manusia &amp; proses, 20% kualitas &amp; aturan, 10% perangkat lunak.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyelamatan: (1) hentikan sementara ekspansi luas; (2) wawancarai 5 analis dan 2 manajer; (3) pangkas formulir manual; (4) selesaikan 1 masalah nyata dalam 30 hari.</p>
<h4>Contoh &amp; latihan</h4><p>Saat program macet 8 bulan dengan tingkat adopsi katalog 14%, reset fokus ke penyeragaman 1 metrik Laba Kotor dan 3 tabel penjualan harian menaikkan adopsi analis menjadi 68% dalam 6 minggu (+54 poin persentase). Latihan: identifikasi hambatan non-teknis terbesar di organisasi Anda.</p>
<h4>Batas Cakupan</h4><p>Membahas manajemen risiko program tata kelola; tidak membahas restrukturisasi organisasi umum.</p>
<h4>Keterkaitan</h4><p>Melengkapi peta jalan Bab 13C dan KPI Bab 13A. Sumber: Non-Invasive Data Governance, Bab 3: Avoiding Governance Failures (2014)</p>
<h4>Kesalahan umum</h4><p>Menyalahkan perangkat lunak katalog saat program gagal karena ketiadaan kejelasan peran.</p>
</details>
<details>
<summary><h3>E. Langkah Lanjutan: Peta Kompetensi dan Pengembangan Karier Governance</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun jalur kompetensi praktis bagi Data Steward, Governance Lead, dan Data Engineer.</p>
<h4>Poin bahasan</h4><ul><li>Empat pilar: domain bisnis, regulasi UU PDP/GDPR, alat metadata/lineage, komunikasi lintas fungsi</li><li>Proyek portofolio mini 20 tabel lengkap dengan tag PII, lineage, dan kontrak data</li><li>Referensi standar global: DAMA-DMBOK, OpenLineage, JDIH BPK</li><li>Kolaborasi bersama Keamanan Siber, DPO, dan SRE</li><li>Menyeimbangkan kepatuhan dan inovasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kompetensi praktis terbukti melalui 1 siklus utuh: klasifikasi → lineage → akses → kualitas → bukti audit.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur belajar 30–60 hari: (1) jalankan instance lokal DataHub/Marquez; (2) buat glosarium 10 istilah dan 1 data contract YAML; (3) susun contoh RoPA UU PDP; (4) rangkum nilai bisnis 1 halaman.</p>
<h4>Contoh &amp; latihan</h4><p>Analis memetakan 12 model dbt dengan OpenLineage, 8 tag UU PDP, dan scorecard kualitas 6 dimensi dalam 6 minggu (skor kesiapan naik dari 40% menjadi 95%) sebagai portofolio nyata. Latihan: pilih satu proyek mini governance berisi minimal 5 tabel untuk dimulai minggu depan.</p>
<h4>Batas Cakupan</h4><p>Membahas pengembangan kompetensi tata kelola; tidak membahas sertifikasi advokat hukum.</p>
<h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 28 dari Bab 1 hingga Bab 18. Sumber: DAMA-DMBOK2, Bab 3; OpenLineage &amp; UU PDP Competency Map</p>
<h4>Kesalahan umum</h4><p>Menghafal teori kerangka kerja tanpa pernah memetakan metadata, lineage, dan akses pada satu dataset nyata.</p>
</details>
</details>
<h2>Sumber Utama &amp; Referensi</h2>
<ul><li>Republik Indonesia. (2022). <em>Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP)</em>. JDIH BPK RI. <a href="https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022">peraturan.bpk.go.id</a>.</li><li>Republik Indonesia. (2026). <em>Undang-Undang Nomor 28 Tahun 2026 tentang Satu Data Indonesia</em> (mencabut Perpres Nomor 39 Tahun 2019). JDIH BPK RI. <a href="https://peraturan.bpk.go.id/Details/361191/uu-no-28-tahun-2026-satu-data-indonesia">peraturan.bpk.go.id</a>.</li><li>Republik Indonesia. (2019). <em>Peraturan Presiden Nomor 39 Tahun 2019 tentang Satu Data Indonesia</em> (regulasi historis terdahulu). JDIH BPK RI. <a href="https://peraturan.bpk.go.id/Details/108813/perpres-no-39-tahun-2019">peraturan.bpk.go.id</a>.</li><li>Otoritas Jasa Keuangan. (2019). <em>Peraturan OJK Nomor 40/POJK.03/2019 tentang Penilaian Kualitas Aset Bank Umum</em>. JDIH BPK RI. <a href="https://peraturan.bpk.go.id/Details/128448/peraturan-ojk-no-40pojk032019-tahun-2019">peraturan.bpk.go.id</a>.</li><li>LF AI &amp; Data Foundation. <em>OpenLineage Official Documentation</em>. <a href="https://openlineage.io/docs/">openlineage.io/docs</a>.</li><li>DAMA International. (2017). <em>DAMA-DMBOK: Data Management Body of Knowledge</em> (edisi ke-2). Technics Publications.</li><li>Eryurek, Evren, Gilad, Uri, Lakshmanan, Valliappa, Kibunguchy-Grant, Anita, &amp; Ashdown, Jessi. (2021). <em>Data Governance: The Definitive Guide</em>. O'Reilly Media.</li><li>Seiner, Robert S. (2014). <em>Non-Invasive Data Governance: The Path of Least Resistance and Greatest Success</em>. Technics Publications.</li><li>Moses, Barr, Gavish, Lior, &amp; Vorwerck, Molly. (2022). <em>Data Quality Fundamentals</em>. O'Reilly Media.</li><li>Jones, Andrew. (2023). <em>Driving Data Quality with Data Contracts</em>. Packt Publishing.</li><li>Dehghani, Zhamak. (2022). <em>Data Mesh: Delivering Data-Driven Value at Scale</em>. O'Reilly Media.</li><li>Acryl Data / DataHub Project. <em>DataHub Official Documentation: Architecture, Ingestion, Policies &amp; Lineage</em>.</li><li>Amundsen Project (LF AI &amp; Data). <em>Amundsen Official Documentation: Architecture &amp; Databuilder</em>.</li></ul>
