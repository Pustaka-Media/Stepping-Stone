<h1>Panel Listrik dan Busbar: Desain dan Proteksi</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> Panel MDP/SDP; busbar tembaga/aluminium; MCCB/ACB; IP rating panel; busbar sizing; pewarnaan fasa (R-S-T-N-PE). TIDAK membahas panel PLC (dibahas di rumpun Instalasi Industri dan Pusat Kendali Motor (Instalasi, Proteksi, dan Keselamatan Listrik)). Buku ini juga tidak menggantikan pembahasan jalur feeder/riser gedung bertingkat (Buku 13) maupun otomasi rumah pintar berbasis IoT (Buku 15).</p>

<p><strong>Identitas &amp; Standar Acuan:</strong> Bidang 04. Kelistrikan — Cabang Instalasi, Proteksi, dan Keselamatan Listrik — Rumpun Instalasi Listrik Rumah dan Gedung. Seluruh perancangan, rumus, kode warna, dan daftar periksa mengacu pada edisi mutakhir IEC 61439-1:2020, IEC 61439-2:2020, IEC 60947-2:2024, IEC 60909-0:2016, IEC 60865-1:2011, IEC 60664-1:2020, IEC 60529, IEC 62262, IEC 60445:2021, IEC TR 60890:2022, DIN 43671/43670, serta regulasi nasional PUIL 2020 (SNI 0225:2020).</p>

<details>
<summary><h2>Bab 1: Posisi Panel MDP/SDP dan Kerangka Standar Rakitan Tegangan Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan hierarki panel distribusi tegangan rendah (MDP, SDP, dan DBO) beserta arsitektur standar IEC 61439-1:2020, IEC 61439-2:2020, dan PUIL 2020 (SNI 0225:2020) sebagai landasan legal dan teknis seluruh perancangan di buku ini.</p>

  <details>
  <summary><h3>A. Hierarki Distribusi: MDP, SDP, dan Panel Cabang Akhir</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fungsi teknis dan parameter desain antara Panel Induk (MDP), Sub-Panel (SDP), dan papan distribusi akhir (DBO).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan fungsi, batas arus pengenal (I_nA), dan kebutuhan keandalan antara MDP, SDP, serta DBO pada instalasi gedung dan industri ringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kedudukan MDP (Main Distribution Panel / PHB Utama) sebagai titik penerimaan daya dari sisi sekunder transformator distribusi atau sambungan PLN.</li>
    <li>Peran SDP (Sub Distribution Panel / PHB Cabang) dalam mendistribusikan daya per zona lantai, sayap gedung, atau kelompok beban daya.</li>
    <li>Perbedaan mendasar DBO (Distribution Board for Ordinary Persons, IEC 61439-3) terhadap PSC-assembly (IEC 61439-2) yang dioperasikan personel terlatih.</li>
    <li>Implikasi hierarki terhadap pemilihan gawai utama (ACB pada MDP berarus tinggi, MCCB pada SDP, dan MCB/RCBO pada cabang akhir).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_nA (arus pengenal rakitan, A); U_n (tegangan pengenal sistem, V); MDP (PHB utama penerima feeder transformator); SDP (PHB cabang penerima feeder dari MDP); PSC-assembly (Power Switchgear and Controlgear Assembly menurut IEC 61439-2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penentuan jenjang panel mengikuti kriteria: (1) hitung total beban tersambung dan faktor kebutuhan; (2) tetapkan arus pengenal rakitan I_nA ≥ I_b maksimum dengan margin ekspansi 20–25%; (3) tentukan kategori pengguna (personel berwenang vs orang awam) untuk memilih Bagian 2 atau Bagian 3 seri IEC 61439. Sumber: IEC 61439-2:2020; PUIL 2020 (SNI 0225:2020).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gedung perkantoran 4 lantai memiliki trafo 630 kVA (400 V AC, 50 Hz, I_n ≈ 909 A). MDP dirancang sebagai PSC-assembly ber-I_nA = 1.000 A dengan incoming ACB, sedangkan tiap lantai memperoleh SDP 250 A berbasis MCCB. Latihan: Klasifikasikan panel pompa hydrant gedung berarus 160 A dan tentukan apakah termasuk ranah IEC 61439-2 atau IEC 61439-3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas taksonomi panel tegangan rendah hingga 1.000 V AC / 1.500 V DC; perancangan fisik jalur kabel feeder/riser antar-lantai diserahkan ke Buku 13, dan panel PLC dikeluarkan ke rumpun Instalasi Industri dan Pusat Kendali Motor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik masuk bagi Bab 2 (pemisahan internal) dan Bab 10–11 (pemilihan MCCB/ACB); menuntut pemahaman dasar sistem 3-fasa 400/230 V.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut semua papan listrik gedung sebagai 'panel MDP' atau mencampurkan persyaratan keselamatan DBO untuk ruang kerja awam ke dalam PSC-assembly.</p>

  </details>

  <details>
  <summary><h3>B. Transisi IEC 60439-1 ke IEC 61439-1:2020 dan IEC 61439-2:2020</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perubahan filosofi verifikasi rakitan tegangan rendah dari skema TTA/PTTA lama ke verifikasi desain dan verifikasi rutin berbasis IEC 61439.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi perbedaan substansial antara IEC 60439-1 (lama) dan IEC 61439-1/2 (edisi 2020) saat menyusun spesifikasi tender atau meninjau berkas teknis panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghapusan istilah Type-Tested Assembly (TTA) dan Partially Type-Tested Assembly (PTTA) akibat penyalahgunaan interpretasi di lapangan.</li>
    <li>Struktur pasangan wajib: IEC 61439-1 sebagai aturan umum yang tidak dapat berdiri sendiri, dan IEC 61439-2 sebagai standar produk PSC-assembly.</li>
    <li>Pembaruan penting edisi 2020: penambahan ketentuan arus kelompok (group rated current), persyaratan arus searah (DC), serta klasifikasi proteksi kejut listrik Kelas I dan Kelas II.</li>
    <li>Tiga jalur verifikasi desain yang sah: pengujian fisik (testing), perbandingan dengan desain referensi yang sudah teruji, dan asesmen/perhitungan (assessment).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi desain (design verification) pada sampel representatif; verifikasi rutin (routine verification) pada setiap unit produksi; I_nc (arus pengenal sirkuit). Sumber: IEC 61439-1:2020 (Ed. 3.0); IEC 61439-2:2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi dokumen tender: (1) pastikan spesifikasi mencantumkan IEC 61439-1 dan IEC 61439-2 secara bersamaan; (2) periksa apakah laporan uji mencakup 13 butir verifikasi desain, bukan sekadar sertifikat komponen tunggal (MCB/MCCB/ACB); (3) tandai klaim 'TTA/PTTA' sebagai referensi usang yang wajib dikonversi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dokumen lelang hanya menulis 'sesuai IEC 61439-1'. Karena Bagian 1 tidak memuat aturan spesifik produk seperti bentuk pemisahan internal (Form 1–4b), revisi spesifikasi menjadi 'IEC 61439-1:2020 dan IEC 61439-2:2020'. Latihan: Periksa satu spesifikasi panel proyek dan buat daftar tiga klausa yang masih memakai istilah lama IEC 60439-1.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas struktur normatif IEC 61439-1 dan -2; rincian uji fisik masing-masing butir verifikasi dibahas pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Bertumpu pada klasifikasi panel di Subbab 1.A dan menjadi rujukan terminologi hukum-teknis bagi Bab 2, 3, 9, 16, dan 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sertifikat uji tipe satu komponen pemutus tenaga di dalam panel otomatis menjadikan seluruh rakitan panel memenuhi IEC 61439.</p>

  </details>

  <details>
  <summary><h3>C. Pembagian Tanggung Jawab: Original Manufacturer vs Assembly Manufacturer</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan batas kewenangan hukum dan teknis antara pabrikan sistem asli dan perakit panel (panel builder) dalam IEC 61439.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan dokumen pembuktian mutu yang wajib diserahkan oleh original manufacturer dibandingkan assembly manufacturer sebelum panel diserahterimakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi original manufacturer (OEM pemegang sistem teruji dan laporan verifikasi desain).</li>
    <li>Definisi assembly manufacturer (perakit panel yang memproduksi rakitan akhir sesuai aturan perakitan OEM).</li>
    <li>Kewajiban assembly manufacturer: merakit dalam amplop desain terverifikasi, melakukan verifikasi rutin 100% unit, menyimpan rekaman produksi, dan menerbitkan deklarasi kesesuaian.</li>
    <li>Konsekuensi teknis apabila perakit memodifikasi jarak busbar, mengganti merek pemutus tanpa uji perbandingan, atau menutup bukaan ventilasi rancangan OEM.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OM (Original Manufacturer); AM (Assembly Manufacturer); deklarasi kesesuaian (declaration of conformity); amplop desain terverifikasi (verified design envelope). Sumber: IEC 61439-1:2020 Klausul 3 & 10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pemeriksaan tanggung jawab: (1) verifikasi apakah perakit bertindak sebagai AM atas sistem OM tertentu atau sebagai OM sekaligus AM; (2) bila terjadi substitusi komponen di luar daftar terverifikasi, lakukan asesmen ulang kenaikan suhu dan ketahanan hubung singkat; (3) arsipkan bukti torsi, gambar as-built, dan hasil uji rutin. Sumber: Schneider Electric LV Switchgear Guide; IEC 61439-1:2020.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel builder mengganti ACB 1.600 A dari seri teruji OEM ke merek lain dengan dimensi dan rugi daya berbeda tanpa verifikasi ulang. Tanggung jawab verifikasi desain berpindah sepenuhnya ke panel builder tersebut. Latihan: Susun matriks pembagian dokumen serah-terima untuk kasus pengadaan MDP 2.000 A antara OEM enklosur, panel builder, dan kontraktor MEP.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aspek tanggung jawab teknis-dokumentasi sesuai IEC 61439; sengketa kontrak komersial atau hukum perdata di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 1.B dan langsung mendukung protokol inspeksi FAT/SAT pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminta panel builder mengulang uji hubung singkat laboratorium penuh (short-circuit type test) padahal mereka merakit tepat di dalam amplop desain terverifikasi milik OM.</p>

  </details>

  <details>
  <summary><h3>D. Posisi Regulasi Nasional: PUIL 2020 (SNI 0225:2020) dan Persyaratan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan standar internasional IEC dengan kerangka regulasi wajib ketenagalistrikan di Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelaraskan desain panel MDP/SDP terhadap ketentuan PUIL 2020 (SNI 0225:2020) dan prosedur verifikasi kelayakan instalasi di Indonesia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi PUIL 2020 (SNI 0225:2020) sebagai rujukan nasional harmonisasi seri IEC 60364 untuk instalasi tegangan rendah.</li>
    <li>Persyaratan umum perlengkapan hubung bagi dan kendali (PHB): kemudahan akses operasi, pengamanan sentuh langsung/tak langsung, dan penandaan sirkit.</li>
    <li>Hubungan antara desain panel sesuai IEC 61439 dengan pemenuhan inspeksi Sertifikat Laik Operasi (SLO) pada instalasi gedung.</li>
    <li>Harmonisasi dengan standar pendukung: IEC 60529 (IP), IEC 60947-2 (MCCB/ACB), dan IEC 60445 (identifikasi warna konduktor).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PHB (Perlengkapan Hubung Bagi); PUIL (Persyaratan Umum Instalasi Listrik); SNI 0225:2020; SLO (Sertifikat Laik Operasi). Sumber: BSN SNI 0225:2020 (PUIL 2020); Kementerian ESDM regulasi kelistrikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan kepatuhan regulasi: (1) identifikasi pasal relevan PUIL 2020 terkait pemilihan dan pemasangan perlengkapan (Bagian 5); (2) pastikan perlindungan arus lebih dan pembumian memenuhi persyaratan pemutusan otomatis suplai (Bagian 4); (3) lampirkan laporan uji panel IEC 61439 sebagai bukti pendukung pada pemeriksaan instalasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah panel SDP baru dipasang di koridor teknis tanpa penandaan sirkit permanen dan tanpa lembar diagram satu garis di pintu dalam. Kondisi ini melanggar ketentuan identifikasi PHB dan berpotensi menunda penerbitan SLO. Latihan: Petakan 5 elemen wajib pada bagian dalam dan luar panel SDP gedung agar lolos pemeriksaan visual awal mengacu PUIL 2020.</p>
  <h4>Batas Cakupan</h4>
  <p>Meninjau regulasi nasional yang relevan bagi panel MDP/SDP; kajian mendalam pasal per pasal PUIL/NEC untuk pengkabelan gedung luas berada pada rumpun Kode dan Standar Instalasi Listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kerangka IEC pada Subbab 1.B dengan penerapan nyata pada pewarnaan fasa (Bab 14), pembumian (Bab 13), dan audit kepatuhan (Bab 20).</p>
  <h4>Kesalahan umum</h4>
  <p>Masih merujuk secara eksklusif pada PUIL 2000 tanpa memeriksa pembaruan harmonisasi pada PUIL 2011 dan PUIL 2020.</p>

  </details>

  <details>
  <summary><h3>E. Alur Kerja Perancangan Panel Terintegrasi dari Data Beban ke Fabrikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta jalan rekayasa dari penerimaan single-line diagram (SLD) hingga gambar kerja fabrikasi panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan langkah perancangan panel MDP/SDP yang runtut sehingga tidak terjadi konflik antara desain elektrikal, termal, dan mekanikal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input desain wajib: tegangan sistem, frekuensi, arus beban maksimum, arus hubung singkat prospektif (I_k), sistem pembumian (TN-S/TT), dan kondisi lingkungan lokasi.</li>
    <li>Urutan kalkulasi rekayasa: seleksi pemutus & koordinasi → sizing busbar → cek gaya elektrodinamika & termal → penentuan Form pemisahan & IP → kalkulasi kenaikan suhu.</li>
    <li>Iterasi desain: bagaimana menaikkan rating IP dari IP31 ke IP54 memaksa evaluasi ulang ventilasi dan derating busbar/MCCB.</li>
    <li>Keluaran dokumen desain: SLD final, layout mekanis (tampak depan/dalam/samping), daftar komponen (BOM), jadwal torsi baut, dan rencana uji rutin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SLD (Single-Line Diagram); BOM (Bill of Materials); I_k (arus hubung singkat prospektif, kA); Form (tingkat pemisahan internal); IP (Ingress Protection). Sumber: IEC 61439-1:2020; IEC 61439-2:2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur iteratif 6 tahap: (1) kumpulkan data jaringan hulu dan profil beban; (2) kunci arus nominal dan I_cu/I_cs/I_cw pemutus; (3) tentukan penampang busbar Cu/Al dan jarak penyangga; (4) pilih Form dan IP sesuai lingkungan dan kebutuhan servis; (5) hitung rugi daya total W dan kenaikan suhu ΔT; (6) revisi ukuran boks atau ventilasi bila ΔT melampaui batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perancang langsung memilih lemari panel ukuran 800×600×2000 mm IP54 sebelum menghitung rugi daya 12 buah MCCB dan busbar 1.250 A. Setelah dihitung, rugi daya mencapai 780 W sehingga suhu internal melampaui 55 °C; lemari terpaksa diperbesar atau ditambah ventilasi paksa. Latihan: Gambarkan diagram alir keputusan 6 tahap untuk perancangan SDP 630 A di ruang genset berdebu.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai peta proses desain tingkat sistem; setiap blok perhitungan dikupas secara kuantitatif pada Bab 2 hingga Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum keterhubungan seluruh bab di Buku 14 agar pembaca melihat kaitan langsung antara listrik, mekanika, dan termal dalam satu panel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan enklosur baja terlebih dahulu berdasarkan estimasi ruang kosong semata sebelum perhitungan kenaikan suhu dan radius tekuk kabel selesai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Bentuk Pemisahan Internal Panel (Form 1 hingga Form 4b)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah tujuh konfigurasi pemisahan internal menurut IEC 61439-2 Tabel 104, mekanisme sekat isolasi/logam, serta kompromi biaya, ruang kabel, dan pembuangan panas.</p>

  <details>
  <summary><h3>A. Konsep Dasar Kompartemen, Penghalang, dan Proteksi IPXXB</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tujuan keselamatan dan batas fisik pemisahan internal antara busbar, unit fungsional, dan terminal kabel eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fungsi busbar, unit fungsional (functional unit), dan terminal konduktor eksternal serta persyaratan derajat proteksi sekat minimum IPXXB/IP2X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga entitas ruang utama dalam IEC 61439-2: busbar utama/distribusi, unit fungsional (pemutus beserta aksesori), dan terminal untuk konduktor eksternal.</li>
    <li>Perbedaan penghalang (barrier) dan partisi (partition) berbahan logam yang dibumikan vs bahan insulasi tahan panas.</li>
    <li>Syarat minimum proteksi sentuh terhadap bagian bertegangan tetangga: IPXXB (uji jari artikulasi Ø12 mm) atau IP2X (benda padat &gt;12,5 mm).</li>
    <li>Dua tujuan utama pemisahan: mencegah kontak tak sengaja saat perawatan terbatas dan membatasi perambatan busur listrik/benda jatuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unit fungsional (functional unit); IPXXB (proteksi akses jari sesuai IEC 60529); IP2X (proteksi benda padat &gt;12,5 mm); busbar riser/main busbar. Sumber: IEC 61439-2:2020 Klausul 8.101 & Tabel 104.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi sekat internal: (1) pastikan setiap bukaan untuk lewatnya konduktor memiliki grommet atau shroud sehingga tidak ada celah &gt;12 mm ke kompartemen bertegangan; (2) periksa jarak bebas udara (clearance) apabila sekat menggunakan pelat logam terbumi; (3) uji aksesibilitas visual dan mekanik bagi perawatan satu penyulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah partisi logam dipasang di antara kompartemen busbar vertikal dan ruang MCCB, tetapi menyisakan celah 25 mm di sekeliling baut sambungan. Celah ini gagal memenuhi syarat IPXXB sehingga klasifikasi Form yang diklaim gugur. Latihan: Identifikasi tiga titik penetrasi kabel yang paling sering merusak kepatuhan IPXXB pada sekat panel SDP.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemisahan mekanis internal sesuai IEC 61439-2; tidak menggantikan uji ketahanan busur api internal (internal arc fault) menurut IEC TS 61641.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hierarki panel Bab 1 dengan detail masing-masing konfigurasi Form pada Subbab 2.B–2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kompartemen Form 4b dengan panel tahan busur internal (arc-fault tested); keduanya adalah verifikasi yang berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Konfigurasi Form 1, Form 2a, dan Form 2b</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur pemisahan tingkat dasar dan menengah untuk panel distribusi sederhana hingga ruang trafo terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan menggambarkan skema sekat yang tepat antara Form 1, Form 2a, dan Form 2b sesuai kebutuhan pemadaman saat servis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Form 1: tanpa pemisahan internal; seluruh busbar, pemutus, dan terminal berada dalam satu ruang bersama.</li>
    <li>Form 2a: busbar dipisahkan dari unit fungsional, sedangkan terminal konduktor eksternal belum dipisahkan dari busbar.</li>
    <li>Form 2b: busbar dipisahkan dari unit fungsional sekaligus dipisahkan dari terminal konduktor eksternal.</li>
    <li>Aplikasi praktis: Form 1 untuk SDP kecil yang boleh padam penuh saat servis; Form 2b sebagai rekomendasi minimum pada panel incoming berarus sedang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan busbar-ke-unit (Form 2); terminal eksternal (T); ruang bersama (common compartment). Sumber: IEC 61439-2:2020 Tabel 104.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks pengecekan Form 1–2b: tanya apakah akses ke unit fungsional menuntut perlindungan terhadap busbar utama (ya → min. Form 2); lanjutkan apakah terminasi kabel keluar melewati dekat busbar utama (ya → wajib Form 2b agar terminal terisolasi dari busbar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP 250 A melayani beban penerangan koridor yang dapat dimatikan akhir pekan saat pemeliharaan. Pemilihan Form 1 atau Form 2b menghemat 15–25% biaya material baja dan ruang dibandingkan Form 4b. Latihan: Gambarkan skema blok tiga warna (busbar, unit fungsional, terminal) untuk Form 1, 2a, dan 2b berdampingan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas Form 1 sampai 2b; pemisahan antar-unit fungsional dibahas pada Subbab 2.C dan 2.D.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun fondasi visual dari Subbab 2.A menuju tingkat kompartementalisasi tinggi (Form 3 dan 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan Form 2a pada panel dengan banyak kabel masuk/keluar yang mengharuskan teknisi mendorong kabel melintasi area busbar terbuka.</p>

  </details>

  <details>
  <summary><h3>C. Konfigurasi Form 3a dan Form 3b</h3></summary>
  <p><strong>Catatan:</strong> Membahas pemisahan antar-unit fungsional dan posisi ruang terminal kabel untuk instalasi yang menuntut isolasi antar-penyulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tata letak Form 3a vs Form 3b dan menjelaskan batasan keselamatan ketika bekerja di area terminal kabel bersama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan kriteria utama pada Form 3: busbar dipisahkan dari unit fungsional, DAN setiap unit fungsional dipisahkan satu sama lain.</li>
    <li>Form 3a: terminal konduktor eksternal dipisahkan dari unit fungsional, tetapi tidak dipisahkan dari busbar maupun antar-terminal.</li>
    <li>Form 3b: terminal konduktor eksternal dipisahkan dari unit fungsional dan dari busbar, tetapi masih berbagi satu ruang kabel bersama (tidak dipisahkan antar-terminal).</li>
    <li>Skenario kerja: mengganti MCCB satu penyulang dapat dilakukan tanpa menyentuh MCCB tetangga, tetapi penarikan kabel di ruang terminal tetap menuntut kehati-hatian terhadap terminal penyulang lain yang aktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan unit-ke-unit; ruang terminal bersama (common cable alley/compartment). Sumber: IEC 61439-2:2020 Tabel 104.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi keputusan Form 3b: gunakan bila (1) penggantian pemutus cabang perlu diisolasi secara fisik dari pemutus tetangga, (2) penyambungan kabel eksternal dapat dijadwalkan saat pemadaman parsial ruang kabel, dan (3) anggaran/ruang belum memerlukan kompartemen terminal terpisah per sirkuit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik pengemasan menggunakan MDP Form 3b untuk memisahkan 8 outgoing MCCB. Saat 1 MCCB rusak, mekanisme pintu terkunci memungkinkan penggantian modul tanpa terpapar busbar utama. Namun, karena ruang terminal masih menyatu, penarikan kabel baru tetap wajib mengikuti prosedur LOTO. Latihan: Tentukan apakah Form 3b memadai bila manajemen mewajibkan penyambungan kabel feeder baru ketika 7 feeder lain tetap berbeban.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur kerja bertegangan (live working); kepatuhan Form 3 tidak otomatis mengizinkan pekerjaan tanpa pemadaman.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Form 2b (Subbab 2.B) ke pemisahan penuh Form 4a/4b (Subbab 2.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan Form 3b memisahkan terminal kabel antar-feeder sehingga aman untuk menyambung kabel feeder A sambil feeder B tepat di sebelahnya aktif.</p>

  </details>

  <details>
  <summary><h3>D. Konfigurasi Form 4a dan Form 4b untuk Infrastruktur Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemisahan tertinggi dalam IEC 61439-2 di mana terminal setiap unit fungsional diisolasi secara individual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan Form 4a atau Form 4b secara teknis layak dipilih serta membedakan posisi ruang terminal pada keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria pembeda Form 4: busbar terpisah dari unit fungsional, unit fungsional saling terpisah, DAN terminal konduktor eksternal tiap unit terpisah satu sama lain serta dari busbar.</li>
    <li>Form 4a: terminal konduktor eksternal ditempatkan di dalam kompartemen yang sama dengan unit fungsionalnya.</li>
    <li>Form 4b: terminal konduktor eksternal ditempatkan pada ruang tersendiri di luar kompartemen unit fungsional (memudahkan akses kabel tanpa membuka pintu pemutus).</li>
    <li>Aplikasi tipikal: pusat data, rumah sakit, fasilitas proses kontinu, dan MDP utama berarus besar (di atas 1.600 A).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompartementalisasi penuh (Form 4); terminal eksternal terisolasi individual (individual termination compartment). Sumber: IEC 61439-2:2020 Tabel 104.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan 4a vs 4b: pilih Form 4a jika ruang kedalaman/lebar terbatas dan pembukaan pintu unit untuk terminasi diterima; pilih Form 4b jika akses penyambungan kabel eksternal harus terpisah total dari ruang perangkat pemutus/relay.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang panel utama rumah sakit memilih MDP Form 4b untuk feeder ICU dan ruang operasi sehingga penambahan atau pengencangan kabel cadangan dilakukan di selubung terminal terpisah tanpa membuka pintu ACB/MCCB aktif. Latihan: Bandingkan jumlah sekat pelat dan kemudahan penarikan kabel 3×(4×185 mm²) pada Form 4a vs Form 4b.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan konsep kompartemen sesuai IEC 61439-2; tidak mencakup standar metal-clad tegangan menengah (IEC 62271-200) maupun pengujian busur internal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum pemisahan Bab 2 dan memberi input geometris ke evaluasi kenaikan suhu pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mewajibkan Form 4b pada panel distribusi kecil 100 A di ruko tanpa mempertimbangkan kesulitan tekuk kabel, kenaikan suhu internal, dan lonjakan biaya.</p>

  </details>

  <details>
  <summary><h3>E. Dampak Pemisahan Internal terhadap Termal, Ruang Tekuk Kabel, dan Biaya</h3></summary>
  <p><strong>Catatan:</strong> Menilai konsekuensi rekayasa dari penambahan partisi internal terhadap aliran konveksi, ukuran kabinet, dan biaya perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi trade-off pemilihan Form tinggi terhadap hambatan aliran udara, ruang terminasi kabel, dan kebutuhan dimensi kubikel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hambatan konveksi alami akibat sekat horizontal: udara panas terjebak di kompartemen atas sehingga memicu hot spot.</li>
    <li>Dampak pengurangan volume bebas terhadap penurunan kapasitas hantar arus (derating) busbar dan pemutus.</li>
    <li>Kebutuhan ruang tekuk kabel minimum (bending radius) yang sering terpotong oleh partisi sempit Form 4.</li>
    <li>Kenaikan bobot baja, waktu kerja perakitan, jumlah grommet/isolator, serta biaya verifikasi desain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi konveksi akibat partisi; hot spot; radius tekuk kabel minimum (minimum bending radius, umumnya 8×–12× diameter luar kabel sesuai pabrikan). Sumber: IEC 61439-1:2020; IEC TR 60890.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan keseimbangan desain: (1) tetapkan Form minimum yang benar-benar dibutuhkan oleh strategi operasi & pemeliharaan; (2) pastikan setiap kompartemen tertutup memiliki jalur pelepasan panas (lubang ventilasi ber-baffle, kipas, atau pembesaran luas permukaan pelat); (3) cek jarak vertikal dari lug pemutus ke dasar/sekat terhadap radius tekuk kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah rancangan MDP 1.600 A dari Form 2b ke Form 4b dengan ukuran lemari tetap menyebabkan kenaikan suhu terminal kabel melonjak 14 K mendekati batas 70 K IEC 61439-1. Solusi: menambah lebar kubikel kabel 200 mm dan memasang kipas buang terkontrol termostat. Latihan: Susun tabel perbandingan 4 kolom (aspek, Form 1, Form 3b, Form 4b) untuk SDP 800 A berisi 6 feeder.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi kualitatif dan prinsip rekayasa; rumus kenaikan suhu lengkap sesuai IEC TR 60890 dijabarkan pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Bab 2 (struktur dalam) menuju Bab 3 (enklosur luar IP/IK) dan Bab 16 (manajemen termal).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperketat sekat internal menjadi Form 4b sambil menutup seluruh bukaan ventilasi atas tanpa menghitung ulang kenaikan suhu kompartemen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Peringkat IP (IEC 60529), IK (IEC 62262), dan Ketahanan Lingkungan Enklosur</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas klasifikasi perlindungan enklosur panel terhadap benda padat, debu, air, benturan mekanis, korosi, radiasi UV, serta uji pemanasan abnormal material insulasi.</p>

  <details>
  <summary><h3>A. Kode IP Digit Pertama dan Kedua (IEC 60529) untuk Panel Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan arti teknis kode IP20, IP31, IP42, IP54, IP55, dan IP65 dalam spesifikasi panel MDP/SDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kode IP panel yang tepat berdasarkan paparan debu, kelembapan, dan semprotan air pada ruang instalasi tanpa melakukan over-specification.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur kode IP: digit pertama (proteksi sentuh dan masuknya benda padat 0–6) dan digit kedua (proteksi masuknya air 0–9).</li>
    <li>Perbandingan praktis: IP20 (dalam ruang terkunci/internal panel), IP31 (ruang panel bersih), IP42 (ruang mekanikal kering), IP54 (industri berdebu & cipratan air), IP55/IP65 (area cuci/outdoor).</li>
    <li>Arti huruf tambahan (A, B, C, D) khususnya IPXXB untuk proteksi jari di balik pintu panel terbuka.</li>
    <li>Perbedaan penting antara 'dust-protected' (IP5X, masuk terbatas tanpa merusak) dan 'dust-tight' (IP6X, nihil masuknya debu).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IP (Ingress Protection) sesuai IEC 60529; IP54 (terlindung debu terbatas dan cipratan air segala arah); IP65 (kedap debu dan terlindung semprotan air bertekanan rendah). Sumber: IEC 60529; IEC 61439-1:2020 Klausul 10.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penetapan kode IP: (1) audit kondisi lingkungan aktual (debu konduktif, hujan langsung, kondensasi, pencucian hose-down); (2) tetapkan IP minimum pada kulit luar enklosur (mis. IP54 untuk ruang pompa); (3) perhatikan bahwa menambah filter kipas atau louver yang tidak sesuai akan menurunkan peringkat IP enklosur asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP di basement parkir tertutup mengalami kebocoran pipa air dari langit-langit. Memasang panel IP20 menyebabkan korsleting; pilihan yang aman adalah IP42–IP54 dengan entri kabel dari sisi bawah (bottom entry) ber-cable gland tersegel. Latihan: Tentukan kode IP minimum untuk tiga lokasi: ruang server ber-AC, gudang semen kering, dan area outdoor tanpa kanopi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas peringkat IP untuk panel tegangan rendah stasioner; kode IP69K (DIN 40050-9 untuk kendaraan) tidak menjadi fokus utama panel gedung.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan perlindungan sekat dalam (Bab 2) dengan strategi pendinginan enklosur tertutup (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang entri kabel dari bagian atas panel IP54 tanpa seal gland yang setara sehingga air merembes langsung di atas busbar utama.</p>

  </details>

  <details>
  <summary><h3>B. Peringkat IK (IEC 62262) dan Kekuatan Mekanik Enklosur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perlindungan panel terhadap energi benturan eksternal serta kekakuan struktur kerangka/pengangkatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menentukan peringkat IK05–IK10 serta mengevaluasi ketahanan mekanik pintu, engsel, dan pengait angkat (lifting lug).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi skala IK00 hingga IK10 berdasarkan energi benturan dalam satuan Joule (mis. IK07 = 2 J, IK08 = 5 J, IK10 = 20 J).</li>
    <li>Pemetaan aplikasi: IK05–IK07 untuk ruang panel terbatas terkunci; IK08–IK10 untuk koridor publik, pabrik dengan lalu lintas troli/forklift, dan area luar ruangan.</li>
    <li>Verifikasi kekuatan mekanik sesuai IEC 61439-1 Klausul 10.2.5 (pengangkatan/lifting) dan 10.2.6 (benturan mekanik).</li>
    <li>Ketebalan pelat baja (mis. 1,5–2,0 mm untuk panel berdiri/free-standing) dan penguatan profil kerangka C/folded frame.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IK (Impact Protection) sesuai IEC 62262; energi benturan E (Joule); uji jatuh palu baja standar dari ketinggian terukur. Sumber: IEC 62262; IEC 61439-1:2020 Klausul 10.2.5–10.2.6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria verifikasi: (1) pastikan setelah benturan setara energi IK yang dinyatakan, enklosur tidak retak, jarak bebas udara internal tidak menyusut di bawah batas aman, dan peringkat IP tetap terjaga; (2) periksa kapasitas angkat mata derek (eyebolt) untuk sudut sling maksimum sesuai panduan pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP ditempatkan di tepi jalur troli barang gudang. Pelat tipis dengan IK05 penyok ketika tersenggol sehingga handle MCCB terhalang. Peningkatan ke enklosur IK10 (20 J) dengan bumper pelindung baja mencegah kerusakan mekanis. Latihan: Cari spesifikasi tiga enklosur baja lembaran 1,5 mm dan 2,0 mm serta catat peringkat IK resminya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas ketahanan mekanis luar enklosur; tidak membahas perhitungan seismik struktur gedung bertingkat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 3.A (IP) dalam mendefinisikan spesifikasi fisik lemari panel sebelum pengisian komponen.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang jendela kaca/polikarbonat tipis di pintu panel IK10 tanpa memeriksa bahwa peringkat IK keseluruhan panel turun mengikuti komponen terlemah.</p>

  </details>

  <details>
  <summary><h3>C. Ketahanan Korosi, Pelapisan Powder Coating, dan Radiasi UV</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis proteksi permukaan logam dan bahan polimer terhadap degradasi akibat kelembapan, uap garam, dan sinar matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sistem pelapisan logam (cat powder coating, galvanis, stainless steel AISI 304/316) serta uji ketahanan korosi IEC 61439-1 yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji ketahanan korosi IEC 61439-1 Klausul 10.2.2 (uji kabut garam/salt mist pada 35 ± 2 °C dan kelembapan tinggi).</li>
    <li>Perbedaan ketahanan lingkungan antara baja karbon ber-powder coating (standar 60–80 μm), hot-dip galvanized, dan stainless steel 304 vs 316L (pesisir/kimia).</li>
    <li>Degradasi polimer/GRP (Glass Reinforced Polyester) akibat paparan sinar UV untuk panel outdoor dan uji ketahanan UV (Klausul 10.2.4).</li>
    <li>Masalah korosi galvanik saat logam berbeda (mis. baut baja biasa pada rangka aluminium) bersentuhan di lingkungan lembap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kabut garam (salt mist test); tebal lapisan cat (DFT, μm); AISI 316L (baja tahan karat berkandungan molibdenum untuk lingkungan klorida). Sumber: IEC 61439-1:2020 Klausul 10.2.2 & 10.2.4; IEC 62208.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemilihan material luar: (1) petakan tingkat korosivitas lingkungan (normal dalam ruang, pesisir laut, atau area asam/kimia); (2) pilih baja powder coating untuk ruang normal, AISI 304 untuk area lembap bersih, atau AISI 316L/GRP untuk pesisir & pabrik kimia; (3) pastikan gasket pintu menggunakan EPDM atau poliuretan tahan cuaca.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel outdoor di wilayah pelabuhan yang memakai baja karbon cat biasa mengalami karat parah di sepanjang engsel dalam 18 bulan sehingga air hujan merembes ke dalam. Pergantian ke AISI 316L dengan gasket EPDM menjaga integritas IP65. Latihan: Susun kriteria pemilihan material pintu dan engsel untuk panel SDP di area kolam renang berklorin.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketahanan enklosur terhadap lingkungan umum; atmosfer eksplosif (ATEX/IECEx) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan perawatan preventif dan audit degradasi fisik pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan enklosur GRP tanpa sertifikasi stabilisasi UV di lokasi atap terbuka sehingga permukaan mengapur dan getas.</p>

  </details>

  <details>
  <summary><h3>D. Stabilitas Termal dan Uji Kawat Pijar (Glow-Wire Test) Material Insulasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat ketahanan material non-logam di dalam panel terhadap panas berlebih dan penyalaan api akibat kegagalan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan standar suhu uji kawat pijar (960 °C vs 650 °C) saat mengevaluasi isolator busbar, dudukan terminal, dan penutup isolasi internal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji stabilitas termal enklosur/bahan insulasi IEC 61439-1 Klausul 10.2.3.1 (70 °C selama 168 jam dengan sirkulasi udara alami).</li>
    <li>Uji kawat pijar (glow-wire test, Klausul 10.2.3.2): 960 °C untuk bagian yang menahan komponen berarus pada posisinya, dan 650 °C untuk bagian lain termasuk penahan konduktor proteksi.</li>
    <li>Peran material thermoset seperti DMC/SMC (Dough/Sheet Moulding Compound) dan epoksi dibanding plastik biasa yang mudah meleleh.</li>
    <li>Kriteria lulus uji: tidak ada retakan kasat mata, tidak ada penyalaan api berkelanjutan, dan tidak memicu rambatan api internal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Glow-wire test (uji ketahanan terhadap panas abnormal dan api); DMC/SMC (komposit thermoset insulasi); suhu uji 960 °C (bagian pemegang konduktor aktif) dan 650 °C (bagian non-aktif). Sumber: IEC 61439-1:2020 Klausul 10.2.3; IEC 60695-2-11.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi material insulasi panel: (1) pisahkan komponen insulasi yang menyangga busbar/terminal bertegangan (wajib tahan uji 960 °C) dari cover/ducting sekunder (min. 650 °C); (2) periksa lembar data material (UL94 V-0 atau laporan glow-wire IEC); (3) tolak penggunaan lem/akrilik rumah tangga atau kayu lapis sebagai sekat dalam panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Isolator penyangga busbar utama diganti dengan blok plastik PVC murah yang melunak pada suhu 75 °C. Saat beban puncak terjadi, busbar bergeser dan memicu hubung singkat fasa-ke-fasa. Latihan: Klasifikasikan 5 bagian non-logam dalam panel MDP (isolator busbar, kabel duct, tutup transparan akrilik, terminal blok, grommet PE) ke dalam ambang uji 960 °C atau 650 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Meninjau ketahanan termal material insulasi internal; bukan panduan desain sistem pemadam kebakaran gedung.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat material insulasi dengan jarak rambat dan CTI pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang lembar akrilik bening (PMMA) langsung menempel pada penyangga busbar berarus tinggi tanpa verifikasi tahan panas/api.</p>

  </details>

  <details>
  <summary><h3>E. Gasket, Pengkondisian Kondensasi, dan Pilihan Arah Entri Kabel</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah praktis masuknya uap air, kondensasi di iklim tropis Indonesia, dan penyegelan jalur masuk kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang detail penyegelan pintu, pemanas anti-kondensasi (space heater), serta pemilihan bottom entry vs top entry untuk menjaga IP panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme terjadinya kondensasi akibat perbedaan suhu siang-malam di iklim tropis lembap (kelembapan relatif &gt;80%).</li>
    <li>Solusi anti-kondensasi: pemasangan space heater berdaya kecil yang dikendalikan higrostat/termostat serta breather drain di pelat dasar.</li>
    <li>Perbandingan bottom entry (rekomendasi untuk lingkungan basah/outdoor) dan top entry (praktis pada busduct/cable tray atas dalam ruang kering).</li>
    <li>Pemilihan cable gland (poliamida/kuningan berlapis nikel) dengan peringkat IP setara atau lebih tinggi dari enklosur panel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik embun (dew point); breather drain (katup buang air kondensat yang tetap menahan debu/air masuk); cable gland IP68. Sumber: IEC 60529; panduan desain panel iklim tropis Schneider Electric.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi daya pemanas anti-kondensasi: pastikan suhu udara dalam panel dijaga 3–5 °C di atas suhu ambien saat panel berbeban rendah/siaga (aturan praktis 10–30 W per m² luas permukaan enklosur terpapar, tervalidasi oleh katalog pabrikan pemanas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP di gardu luar ruangan ber-IP55 justru dipenuhi tetesan air di bagian dalam langit-langit akibat kondensasi malam hari. Memasang breather drain di dasar plus space heater 40 W dengan kontrol higrostat (set point 65% RH) menghentikan kondensasi. Latihan: Rancang detail lubang entri kabel untuk 4 kabel NYY 4×95 mm² masuk dari bawah ke panel IP54 tanpa mengorbankan integritas segel.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada manajemen kelembapan pasif dan kabel masuk; perancangan ruang AC presisi untuk ruang data center berada di luar ruang lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek mekanik-lingkungan enklosur Bab 3 sebelum memasuki desain elektrikal konduktor busbar pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyegel panel outdoor sepenuhnya kedap udara tanpa breather drain atau pemanas sehingga uap air terjebak dan menetes ke MCB/MCCB.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Material Konduktor Busbar: Tembaga (Cu-ETP) vs Aluminium (Al 6101)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan sifat listrik, termal, mekanis, dan kimia antara busbar tembaga murni elektrolitik (Cu-ETP) dan paduan aluminium konduktor (Al 6101/EC), termasuk perlakuan permukaan dan pelapisan sambungan.</p>

  <details>
  <summary><h3>A. Sifat Listrik dan Fisik Inti: Cu-ETP vs Al 6101</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan konduktivitas, resistivitas, koefisien suhu, densitas, dan titik leleh kedua material busbar utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbandingan penampang dan massa antara busbar tembaga dan aluminium untuk hambatan DC per meter yang setara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Resistivitas listrik pada 20 °C: tembaga Cu-ETP ≈ 1,724 × 10⁻⁸ Ω·m (58 MS/m, ~100% IACS) vs aluminium Al 6101 ≈ 2,82–2,86 × 10⁻⁸ Ω·m (35 MS/m, ~61% IACS).</li>
    <li>Koefisien suhu resistivitas (α_20): tembaga ≈ 0,00393 /K vs aluminium ≈ 0,00403 /K.</li>
    <li>Massa jenis: tembaga ≈ 8.900–8.960 kg/m³ vs aluminium ≈ 2.700 kg/m³ (tembaga lebih dari 3× lebih berat).</li>
    <li>Konsekuensi desain ruang: busbar aluminium memerlukan luas penampang sekitar 1,6× lebih besar daripada tembaga untuk resistansi DC setara, namun bobotnya tetap sekitar 50% lebih ringan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ρ_20 (resistivitas listrik pada 20 °C, Ω·m); α_20 (koefisien suhu resistivitas, K⁻¹); σ (konduktivitas, MS/m); IACS (International Annealed Copper Standard). Sumber: DIN 43671; DIN 43670; IEEE Std 605.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus resistansi DC terhadap suhu: R_dc(T) = (ρ_20 · L / A) · [1 + α_20 · (T − 20)]. Untuk hambatan DC sama: A_Al / A_Cu = ρ_Al / ρ_Cu ≈ 2,86 / 1,724 ≈ 1,66, sedangkan rasio massa m_Al / m_Cu = (2.700 × 1,66) / 8.900 ≈ 0,50.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang tembaga 1×60×10 mm (600 mm²) sepanjang 1 m memiliki R_dc,20 = (1,724×10⁻⁸ × 1) / (600×10⁻⁶) = 28,73 μΩ dan massa ≈ 5,34 kg. Untuk resistansi DC setara, aluminium memerlukan penampang ≈ 996 mm² (mis. 1×100×10 mm, 1.000 mm²) dengan massa hanya ≈ 2,70 kg. Latihan: Hitung R_dc pada suhu kerja 85 °C untuk kedua batang di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas sifat intrinsik material pada kondisi tunak DC/dasar; efek kulit AC dibahas pada Bab 6 dan batas gaya hubung singkat pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data material dasar bagi perhitungan KHA (Bab 5), gaya hubung singkat (Bab 8), dan ketahanan termal (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio luas penampang 1:1 saat mengganti busbar tembaga dengan aluminium dengan asumsi ukuran geometrisnya sama.</p>

  </details>

  <details>
  <summary><h3>B. Karakteristik Mekanis, Kekuatan Luluh, dan Pemuaian Termal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan modulus elastisitas, kekuatan luluh, serta koefisien muai panjang yang menentukan stabilitas sambungan dan jarak penyangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan pemuaian panjang busbar akibat kenaikan suhu kerja dan memahami implikasi kekuatan luluh (R_p0.2) saat gangguan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Modulus elastisitas Young (E): Cu-ETP ≈ 110–120 GPa vs Al 6101 ≈ 68–70 GPa.</li>
    <li>Kekuatan luluh (R_p0.2) yang bervariasi menurut temper (setengah keras vs lunak) dan turun 10–15% pada suhu operasi 85–105 °C.</li>
    <li>Koefisien muai termal linier (α_L): tembaga ≈ 16,5 × 10⁻⁶ /K vs aluminium ≈ 23 × 10⁻⁶ /K (hampir 40% lebih besar).</li>
    <li>Kebutuhan sambungan fleksibel (braided/laminated flexible shunt) pada bentang busbar panjang untuk menyerap pemuaian dan mencegah tekanan pada terminal pemutus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E (modulus elastisitas, GPa); R_p0.2 (kekuatan luluh 0,2%, MPa); ΔL (pertambahan panjang termal, mm); α_L (koefisien muai panjang, K⁻¹). Sumber: IEC 60865-1:2011; Copper Development Association (CDA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemuaian panjang linier: ΔL = L · α_L · ΔT. Untuk busbar sepanjang 4 m yang mengalami kenaikan suhu ΔT = 55 K (dari 30 °C ke 85 °C): ΔL_Cu = 4.000 × 16,5×10⁻⁶ × 55 = 3,63 mm; ΔL_Al = 4.000 × 23×10⁻⁶ × 55 = 5,06 mm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rangkaian busbar aluminium sepanjang 6 m pada MDP besar dipasang kaku ke terminal ACB di kedua ujung tanpa flexible link. Saat beban puncak (ΔT = 60 K), pemuaian 8,28 mm menekan housing isolator ACB hingga retak. Solusi: memasang flexible braided shunt di antara busbar dan terminal ACB. Latihan: Hitung selisih pemuaian antara batang Cu 5 m dan Al 5 m untuk ΔT = 50 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Menganalisis pemuaian linier satu sumbu; tegangan lentur dinamis saat hubung singkat dibahas rinci di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 4.A dan langsung menjadi input verifikasi kelenturan konduktor pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap baut sambungan panel dapat menahan gaya dorong pemuaian termal busbar panjang secara kaku tanpa deformasi.</p>

  </details>

  <details>
  <summary><h3>C. Oksidasi Permukaan, Fenomena Creep Aluminium, dan Korosi Galvanik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab utama kegagalan sambungan busbar aluminium dan cara pencegahannya secara metalurgis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sifat lapisan oksida tembaga vs aluminium serta merancang perlindungan terhadap creep dan korosi bimetal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat oksida permukaan: oksida aluminium (Al₂O₃) terbentuk sangat cepat, keras, dan bersifat isolator listrik tinggi dibanding oksida tembaga.</li>
    <li>Fenomena creep (deformasi plastis lambat di bawah beban baut konstan) pada aluminium yang menyebabkan hilangnya gaya jepit baut seiring waktu.</li>
    <li>Risiko korosi galvanik saat tembaga dan aluminium bersentuhan langsung di hadapan uap lembap (perbedaan potensial elektrokimia).</li>
    <li>Mitigasi wajib: sikat kawat baja + pasta antioksidan (joint compound), ring pegas Belleville, dan pelat/ring bimetal (Cu-Al).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Al₂O₃ (aluminium oksida); creep (rayapan mekanis konduktor di bawah tekanan konstan); korosi galvanik (reaksi elektrokimia antar-logam berbeda). Sumber: IEEE Std 605; praktik penyambungan Copper Development Association.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur persiapan sambungan aluminium: (1) bersihkan permukaan dengan sikat kawat khusus aluminium sesaat sebelum dirakit; (2) oleskan joint compound penghambat oksidasi; (3) gunakan ring Belleville untuk mengkompensasi creep; (4) jika menyambung ke Cu, sisipkan pelat transisi bimetal Cu-Al.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi membaut lug tembaga langsung ke busbar aluminium telanjang tanpa ring bimetal dan tanpa ring pegas. Setelah 14 bulan di ruang lembap, resistansi kontak naik drastis, menghasilkan suhu titik sambungan 132 °C pada kamera termal. Latihan: Jelaskan urutan lapisan logam dari sisi baut hingga mur pada sambungan Cu-Al yang benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan mekanisme kimia-mekanik dasar pada permukaan sambungan; jadwal torsi baut dan witness mark dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat keselamatan utama bagi Subbab 4.D (pelapisan) dan Bab 17 (terminasi dan sambungan).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaut busbar aluminium menggunakan hanya ring datar tipis tanpa kompensasi pegas (Belleville) dengan anggapan torsi awal akan bertahan selamanya.</p>

  </details>

  <details>
  <summary><h3>D. Pelapisan Permukaan Busbar: Telanjang, Timah, Perak, dan Selongsong</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan opsi finishing permukaan busbar untuk menekan resistansi kontak, mencegah korosi, dan meningkatkan radiasi panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis finishing permukaan busbar yang paling efisien secara teknis dan ekonomis untuk tiap kelas arus dan lingkungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Busbar telanjang (bare copper): ekonomis, emisivitas rendah saat baru mengkilap (ε ≈ 0,15) dan naik saat teroksidasi alami (ε ≈ 0,4–0,6).</li>
    <li>Pelapisan timah (tin-plated, ~5–15 μm): standar industri untuk mencegah oksidasi, mempermudah sambungan Cu-Al, dan menekan perawatan.</li>
    <li>Pelapisan perak (silver-plated): konduktivitas kontak tertinggi pada arus sangat besar (ACB &gt;2.500 A) dan suhu kontak izin hingga 105–115 °C (IEC 61439-1).</li>
    <li>Selongsong penyusut panas (heat-shrink PVC/polyolefin) atau cat epoksi hitam: meningkatkan emisivitas radiasi (ε ≈ 0,85–0,90) dan memberi identifikasi fasa serta proteksi sentuh parsial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ε (emisivitas radiasi permukaan, tak bersatuan); tebal pelapisan (μm); busbar berlapis timah (Sn-plated); heat-shrink sleeve. Sumber: DIN 43671; IEC 61439-1:2020 Tabel 6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pemilihan finishing: (1) lingkungan korosif ringan/lembap → tin-plated; (2) kontak bergerak/arus puncak sangat tinggi (&gt;2.500 A) → silver-plated pada area kontak; (3) area busbar panjang terbuka dalam panel → bare Cu dicat/diselongsong sesuai kode warna fasa untuk memaksimalkan pendinginan radiasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggantian permukaan busbar tembaga mengkilap (ε = 0,15) menjadi dilapisi cat/selongsong isolasi matte (ε = 0,90) meningkatkan disipasi radiasi secara signifikan sehingga dapat menaikkan KHA sekitar 10–15% pada kondisi konveksi alami. Latihan: Tentukan jenis pelapisan paling tepat untuk busbar MDP 3.200 A di pabrik pengolahan makanan yang lembap.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas finishing permukaan busbar; aturan pewarnaan fasa R-S-T-N-PE lengkap diulas di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung memberi input parameter emisivitas (ε) ke model keseimbangan termal pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selongsong heat-shrink pada busbar menahan disipasi panas; pada ketebalan normal dengan emisivitas tinggi justru sering membantu radiasi permukaan.</p>

  </details>

  <details>
  <summary><h3>E. Analisis Pemilihan Ekonomi-Teknis: Tembaga vs Aluminium untuk MDP/SDP</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria keputusan rasional memilih tembaga atau aluminium berdasarkan arus, dimensi ruang, berat, dan total biaya kepemilikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun analisis keputusan teknis-ekonomis antara busbar Cu dan Al untuk proyek panel baru dengan mempertimbangkan harga, ukuran kubikel, dan perawatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan tembaga: dimensi kompak (hemat ruang kubikel), keandalan sambungan tinggi, kekuatan mekanis tinggi, dan standar bawaan mayoritas panel SDP/MDP di Indonesia.</li>
    <li>Keunggulan aluminium: biaya bahan per ampacity jauh lebih rendah dan massa sekitar 50% lebih ringan (mengurangi beban struktur lantai dan memudahkan instalasi arus besar).</li>
    <li>Biaya tersembunyi aluminium: ukuran lemari panel yang lebih besar karena penampang 1,6× lebih lebar, biaya pelapisan timah/bimetallic kit, serta frekuensi inspeksi termografi yang lebih ketat.</li>
    <li>Ambang praktis proyek: di bawah 630–800 A hampir selalu ekonomis memakai tembaga; di atas 1.600–2.500 A aluminium mulai kompetitif jika ruang panel tersedia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total Cost of Ownership (TCO) panel; biaya material per A·m; faktor ukuran ruang kubikel. Sumber: Copper Development Association; praktik manufaktur LV switchgear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbandingan: (1) tentukan ukuran batang Cu dan Al untuk KHA & ΔT yang sama; (2) hitung biaya total = harga konduktor + selisih biaya baja enklosur + biaya aksesori bimetal/Belleville + estimasi biaya inspeksi siklus hidup; (3) bandingkan bobot total terhadap batas beban lantai ruang panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP 2.500 A menggunakan busbar Cu membutuhkan 2×100×10 mm/fasa, sedangkan Al membutuhkan 2×120×10 mm atau 3×100×10 mm/fasa. Walaupun biaya logam Al bisa lebih hemat &gt;40%, bila ruang panel terbatas oleh dinding gedung, Cu tetap dipilih agar lebar kubikel tidak melebar 200 mm. Latihan: Buat matriks penilaian berbobot (biaya, ruang, bobot, pemeliharaan, kemudahan lokal) untuk SDP 400 A vs MDP 3.200 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis tekno-ekonomi bersifat rekayasa praktis; tidak mengutip fluktuasi harga pasar komoditas harian.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup evaluasi material Bab 4 dan membuka perhitungan kapasitas arus DIN 43671/43670 pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih busbar aluminium semata berdasarkan harga per kilogram tanpa menghitung peningkatan ukuran enklosur, isolator, dan perangkat keras sambungan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perhitungan Kuat Hantar Arus (KHA) dan Busbar Sizing Statis (DIN 43671 & 43670)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode termodinamika keseimbangan panas dan formula standar DIN 43671 (tembaga) serta DIN 43670 (aluminium) untuk menetapkan ukuran penampang busbar arus tunggal.</p>

  <details>
  <summary><h3>A. Keseimbangan Termal Tunak: Panas Joule vs Konveksi dan Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Membangun pemahaman fisika bahwa rating arus busbar adalah batas keseimbangan termal, bukan sekadar rapat arus konstan (A/mm²).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menjelaskan persamaan keseimbangan panas tunak antara disipasi rugi Joule (I²·R_ac) dengan laju pendinginan konveksi dan radiasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembangkitan panas konduktor: P_loss = I² · R_ac(T_c) per meter panjang busbar.</li>
    <li>Mekanisme pelepasan panas: konveksi alami (proporsional terhadap luas permukaan efektif dan ΔT^1,25) serta radiasi termal Stefan-Boltzmann (proporsional terhadap emisivitas ε dan T_c^4 − T_a^4).</li>
    <li>Mengapa aturan praktis 'rapat arus 1,6–2,0 A/mm²' gagal pada busbar lebar/tebal: rasio keliling terhadap luas penampang mengecil seiring bertambahnya ukuran batang.</li>
    <li>Batas suhu desain: suhu ambien referensi (35 °C menurut IEC/DIN, sering dinaikkan ke 40–45 °C di dalam panel tertutup atau iklim tropis).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_loss (rugi daya per meter, W/m); T_c (suhu permukaan konduktor, °C atau K); T_a (suhu udara sekitar busbar, °C atau K); σ_SB = 5,67×10⁻⁸ W/(m²·K⁴); S_eff (luas permukaan efektif per meter, m²/m). Sumber: IEEE Std 605; DIN 43671.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan keseimbangan tunak: I² · R_ac(T_c) = h_c · S_eff · (T_c − T_a)^1,25 + σ_SB · ε · S_eff · (T_c,K⁴ − T_a,K⁴). Untuk estimasi cepat ukuran awal, gunakan persamaan empiris DIN pada Subbab 5.B lalu verifikasi kenaikan suhu dalam enklosur pada Bab 16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua batang tembaga sama-sama berpenampang 200 mm²: batang 40×5 mm memiliki keliling 90 mm, sedangkan batang 20×10 mm hanya 60 mm. Karena luas pendinginan batang 40×5 mm 50% lebih besar, KHA-nya jauh lebih tinggi meski sama-sama 200 mm². Latihan: Hitung rasio keliling-terhadap-luas (P/A) untuk busbar 50×5 mm, 25×10 mm, dan 100×10 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengulas model tunak arus kontinu 50 Hz; fenomena transien adiabatik saat hubung singkat dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar fisika untuk Subbab 5.B–5.E dan Bab 6 (multi-batang paralel).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aturan baku kaku '1,5 A/mm² untuk semua tembaga' tanpa mempedulikan bentuk pipih/tebal, posisi, dan suhu ruang dalam panel.</p>

  </details>

  <details>
  <summary><h3>B. Formula dan Tabel Pendekatan DIN 43671 (Cu) dan DIN 43670 (Al)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perhitungan kapasitas hantar arus busbar persegi panjang tunggal menggunakan acuan standar DIN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memilih dimensi penampang standar busbar tembaga maupun aluminium berdasarkan arus beban dan target kenaikan suhu (ΔT).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi acuan standar DIN 43671 (tembaga) dan DIN 43670 (aluminium): udara terbuka diam, suhu ambien 35 °C, kenaikan suhu ΔT = 30 K (suhu busbar 65 °C) hingga 50 K (85 °C).</li>
    <li>Model empiris ringkas DIN untuk estimasi ukuran awal: I_max ≈ k · A^0,62 · ΔT^0,5 (dengan konstanta k bergantung material dan permukaan).</li>
    <li>Dimensi standar komersial batang tembaga di pasar Indonesia: 20×3, 25×5, 30×5, 40×5, 50×5, 60×10, 80×10, 100×10, 120×10 mm.</li>
    <li>Perhitungan rapat arus efektif (J = I/A) dan massa per meter (m' = ρ_m · A) untuk keperluan struktur dan estimasi biaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A (luas penampang busbar, mm²); ΔT (kenaikan suhu di atas ambien, K); J (rapat arus, A/mm²); DIN 43671 (tembaga); DIN 43670 (aluminium). Sumber: DIN 43671; DIN 43670.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan batang tunggal: (1) tetapkan arus desain I_b dan ambien T_a di dalam panel; (2) pilih ΔT izin (mis. 35 K atau 50 K); (3) pilih kandidat dimensi batang dari tabel pabrikan/DIN 43671 untuk memperoleh I_din ≥ I_b / (k_amb · k_enc); (4) cek rapat arus dan berat batang per meter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk busbar tembaga tunggal 1×40×5 mm (A = 200 mm²) pada referensi DIN 43671 (ambien 35 °C, ΔT = 30–35 K, orientasi vertikal terbuka), kapasitas arus tipikal berada di kisaran 380–400 A (J ≈ 1,9–2,0 A/mm², massa ≈ 1,78 kg/m). Latihan: Bandingkan dimensi batang aluminium DIN 43670 yang setara dengan tembaga 1×60×10 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel DIN mengasumsikan udara terbuka tanpa hambatan sekat rapat; nilai final dalam panel IP54 wajib dikoreksi sesuai Subbab 5.D dan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan sifat material dari Bab 4 dan diteruskan ke evaluasi multi-batang pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil langsung nilai ampacity tabel DIN udara terbuka (35 °C, IP00) untuk panel SDP tertutup IP54 bersuhu ruang 45 °C tanpa derating.</p>

  </details>

  <details>
  <summary><h3>C. Orientasi Pemasangan: Vertikal (Edge-to-Edge) vs Horizontal (Flat-Facing)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaruh arah penampang batang terhadap plume konveksi alami dan pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah pemasangan busbar persegi panjang dan menerapkan faktor koreksi jika kondisi ruang memaksa orientasi horizontal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme efek cerobong (chimney effect) pada pemasangan vertikal (sisi lebar tegak lurus lantai): udara panas naik bebas sepanjang permukaan lebar.</li>
    <li>Terperangkapnya lapisan udara stagnan di bawah dan atas batang pada pemasangan horizontal (datar).</li>
    <li>Besarnya penurunan perpindahan panas konveksi pada pemasangan horizontal: umumnya memerlukan derating arus sekitar 10–15% (penurunan koefisien konveksi ~20–28%).</li>
    <li>Kesesuaian dengan kekuatan mekanis: orientasi edge-to-edge sekaligus memaksimalkan momen inersia lentur terhadap gaya hubung singkat antar-fasa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Edge-to-edge (pemasangan sisi lebar vertikal); flat-facing (pemasangan sisi lebar datar horizontal); k_orient (faktor koreksi orientasi). Sumber: IEEE Std 605; DIN 43671.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penyesuaian kapasitas: I_terpasang = I_vertikal · k_orient, dengan k_orient ≈ 1,00 untuk vertikal dan tipikal 0,85–0,90 untuk horizontal (rujuk kurva pabrikan atau IEC TR 60890 bila ruang tertutup sempit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar tembaga 1×80×10 mm memiliki KHA vertikal terbuka sekitar 1.250 A (ΔT = 50 K). Jika dipasang mendatar untuk menyesuaikan jalur masuk terminal trafo, dengan k_orient = 0,85 maka kapasitas aman turun menjadi ≈ 1.062 A. Latihan: Jelaskan mengapa busbar vertikal selalu lebih disukai pada panel MDP di atas 1.000 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konveksi alami; pada sistem berventilasi paksa (kipas), perbedaan orientasi berkurang namun tetap memengaruhi hambatan aliran.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan orientasi kekakuan lentur busbar saat hubung singkat pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tiga lapis busbar fasa secara mendatar tanpa celah udara vertikal di antara batang sehingga panas saling terperangkap.</p>

  </details>

  <details>
  <summary><h3>D. Faktor Koreksi Suhu Ambien dan Tipe Enklosur Panel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung derating KHA busbar ketika beroperasi di dalam lingkungan panas tropis dan lemari panel tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan faktor koreksi suhu ambien (k_amb) dan koreksi enklosur tertutup (k_enc) agar suhu permukaan busbar tidak melampaui batas isolasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara suhu ambien tinggi dan sisa margin kenaikan suhu: ΔT_tersedia = T_maks − T_amb_internal.</li>
    <li>Rumus pendekatan koreksi suhu ambien berbasis akar kuadrat selisih suhu terhadap suhu referensi DIN 35 °C.</li>
    <li>Pengaruh derajat proteksi enklosur: panel berventilasi (IP00–IP31) vs panel tertutup rapat (IP54–IP65) yang memerangkap panas.</li>
    <li>Batas aman IEC 61439-1 Tabel 6: kenaikan suhu maksimum busbar tembaga telanjang 105 K (total 140 °C dari 35 °C), namun terminal kabel berisolasi PVC/XLPE dibatasi 70 K.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k_amb = √[(T_maks − T_amb_baru) / (T_maks − T_amb_ref)]; k_enc (faktor koreksi enklosur tertutup, tipikal 0,70–0,85 untuk IP54 tanpa kipas). Sumber: IEC 61439-1:2020 Tabel 6; DIN 43671.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh perhitungan faktor koreksi suhu: bila referensi T_maks = 85 °C dan T_amb_ref = 35 °C (ΔT_ref = 50 K), lalu suhu udara dalam panel naik ke 45 °C (ΔT_baru = 40 K), maka k_amb = √(40/50) = 0,894.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar berating terbuka 1.000 A (35 °C, ΔT = 50 K) dipasang dalam panel IP54 di ruang genset bersuhu ambien luar 40 °C dengan suhu udara internal 45 °C. Dengan k_amb ≈ 0,894 dan faktor ruang enklosur k_enc ≈ 0,82, kapasitas kontinu efektif turun ke ≈ 733 A. Latihan: Hitung k_amb bila batas suhu busbar hanya 70 °C (karena bersinggungan dengan insulasi PVC) dan suhu ruang 42 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode faktor koreksi cocok untuk seleksi awal; verifikasi akhir panel tertutup wajib mengacu IEC TR 60890 atau uji kenaikan suhu (Bab 16 & 19).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peringkat IP (Bab 3) dan suhu batas terminal (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan suhu busbar mencapai 140 °C (batas tembaga telanjang IEC) di titik sambungan langsung ke kabel PVC yang batas suhu kerjanya hanya 70–90 °C.</p>

  </details>

  <details>
  <summary><h3>E. Desain Busbar Netral dan Pertimbangan Termal Beban Tak Seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ukuran awal busbar netral berdasarkan profil beban satu-fasa dan distorsi harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus netral akibat ketidakseimbangan beban 3-fasa linier murni dan menetapkan rasio ukuran awal busbar netral terhadap busbar fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi ideal 3-fasa seimbang linier: ketiga arus fasa berjumlah vektor nol sehingga arus netral mendekati nol.</li>
    <li>Profil ketidakseimbangan arus fasa pada panel SDP gedung perkantoran, ruko, dan pencahayaan satu-fasa.</li>
    <li>Skenario ekstrem beban tunggal satu-fasa: arus netral sama besar dengan arus fasa tunggal yang aktif.</li>
    <li>Aturan awal ukuran busbar netral untuk beban linier: 50% (khusus beban motor 3-fasa murni) vs 100% (standar distribusi umum gedung); faktor koreksi harmonik dirujuk ke Bab 13.D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_N (arus netral rms, A); I_R, I_S, I_T (arus fasa L1, L2, L3, A); derajat ketidakseimbangan beban fasa (%). Sumber: PUIL 2020; IEC 60364-5-52.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus vektor ketidakseimbangan murni 3-fasa linier (pergeseran 120°): I_N = √(I_R² + I_S² + I_T² − I_R·I_S − I_S·I_T − I_T·I_R). Untuk verifikasi tambahan bila beban mengandung distorsi harmonik orde ke-3 (triplen), lanjutkan perhitungan menggunakan metode pada Bab 13.D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah SDP lantai melayani beban linier tak seimbang dengan I_R = 160 A, I_S = 90 A, dan I_T = 110 A. Arus netralnya adalah I_N = √(160² + 90² + 110² − 160·90 − 90·110 − 110·160) = √(45.800 − 41.900) = √3.900 ≈ 62,45 A. Apabila fasa S dan T mati total, I_N melonjak menjadi 160 A sehingga busbar netral 100% tetap diperlukan. Latihan: Hitung arus netral bila I_R = 200 A, I_S = 120 A, dan I_T = 120 A tanpa distorsi harmonik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan dasar termal busbar netral; aspek konfigurasi TN-S/TN-C-S dan ikatan PE dibahas khusus pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi penentuan ukuran fasa pada Subbab 5.B dan memperingatkan batas ukuran netral sebelum masuk ke konfigurasi paralel Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong ukuran busbar netral menjadi setengah ukuran busbar fasa (50%) di panel SDP gedung perkantoran modern yang didominasi beban elektronik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Efek Kulit, Efek Kedekatan, dan Konfigurasi Busbar Paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan fisika distribusi arus bolak-balik (AC) tidak merata pada penampang besar, penurunan efisiensi penambahan batang paralel, dan tata letak multi-batang yang optimal.</p>

  <details>
  <summary><h3>A. Efek Kulit (Skin Effect) dan Kedalaman Kulit pada Frekuensi 50 Hz</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ketebalan busbar yang melampaui kedalaman kulit menjadi 'zona mati' berhambatan tinggi pada arus AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedalaman kulit (δ) untuk tembaga dan aluminium pada frekuensi 50 Hz/60 Hz maupun harmonik orde tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme arus pusar (eddy current) yang mendorong kerapatan arus ke permukaan luar konduktor AC.</li>
    <li>Rumus kedalaman kulit (skin depth) δ terhadap resistivitas suhu kerja, frekuensi, dan permeabilitas magnetik.</li>
    <li>Nilai acuan 50 Hz pada 85 °C: tembaga δ ≈ 10,5 mm (pada 20 °C ≈ 9,3 mm); aluminium δ ≈ 13,3 mm.</li>
    <li>Alasan ketebalan standar busbar panel tegangan rendah jarang melebihi 10 mm; untuk arus besar lebih efisien menambah lebar atau batang paralel tipis dibanding satu batang tebal 20 mm.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>δ (kedalaman kulit, m); f (frekuensi sistem, Hz); μ_0 = 4π×10⁻⁷ H/m; μ_r ≈ 1,0 untuk Cu dan Al (non-feromagnetik); k_s (faktor efek kulit = R_ac / R_dc isolasi tunggal). Sumber: IEC 60287; IEEE Std 605.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kedalaman kulit: δ = √[ρ(T_c) / (π · f · μ_0 · μ_r)]. Pada Cu (T_c = 85 °C, ρ ≈ 2,16×10⁻⁸ Ω·m, f = 50 Hz): δ = √[2,16×10⁻⁸ / (π × 50 × 4π×10⁻⁷)] ≈ 0,01046 m = 10,5 mm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah busbar tembaga berpenampang 100×20 mm (2.000 mm²) memiliki ketebalan hampir 2× kedalaman kulit 50 Hz sehingga bagian inti hampir tidak membawa arus efektif. Dua batang 100×10 mm yang dipisah celah 10 mm memiliki luas sama tetapi faktor k_s jauh lebih rendah dan pendinginan lebih luas. Latihan: Hitung kedalaman kulit tembaga pada harmonik ke-5 (250 Hz) dan harmonik ke-7 (350 Hz) pada 85 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas perilaku elektromagnetik linier konduktor persegi; analisis elemen hingga (FEA) penuh berada di luar lingkup buku dasar-menengah ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan batasan fisik di balik hasil tabel tunggal Bab 5 dan menjadi landasan bagi konfigurasi paralel Subbab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk busbar tunggal setebal 20–25 mm untuk menghemat ruang lebar dengan anggapan R_ac selalu berbanding terbalik terhadap luas penampang.</p>

  </details>

  <details>
  <summary><h3>B. Efek Kedekatan (Proximity Effect) Antar-Fasa dan Antar-Subkonduktor</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis interaksi medan magnet yang menggeser kerapatan arus ke tepi busbar yang berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dampak jarak fasa dan jarak antar-subkonduktor terhadap faktor efek kedekatan (k_p) dan peningkatan rugi daya AC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi proximity effect: distorsi distribusi arus akibat fluks magnet dari batang konduktor tetangga (baik satu fasa maupun beda fasa).</li>
    <li>Perbandingan dampak jarak fasa (phase spacing) sempit vs lebar terhadap R_ac.</li>
    <li>Peran faktor k_p dalam menentukan rasio resistansi AC total: R_ac = R_dc(T_c) · k_s · k_p.</li>
    <li>Distribusi arus tidak merata pada tumpukan 3–4 batang paralel: batang paling luar cenderung membawa arus lebih besar daripada batang tengah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k_p (faktor efek kedekatan, ≥ 1,0); d (jarak sumbu antar-fasa, mm); a (jarak celah antar-subkonduktor dalam satu fasa, mm). Sumber: IEEE Std 605; IEC 60287-1-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kualitatif-kuantitatif: (1) periksa rasio jarak fasa terhadap lebar batang; (2) pada arus &gt;1.600 A, pertahankan celah antar-subkonduktor minimal sama dengan ketebalan batang (a ≥ t, tipikal a = 10 mm untuk batang 10 mm) untuk menekan k_p sekaligus membuka jalur udara; (3) gunakan panduan derating pabrikan untuk menghitung R_ac akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua batang tembaga per fasa dipasang rapat tanpa celah udara (a = 0). Selain konveksi bagian dalam mati, arus terkonsentrasi di sisi luar saja sehingga R_ac melonjak dan suhu titik tengah naik tak terkendali. Memberi celah 10 mm menurunkan suhu kerja secara nyata. Latihan: Gambarkan sketsa kualitatif kepadatan arus (shading gelap-terang) pada konfigurasi 3 batang/fasa yang rapat vs berjarak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan integral analitis Bessel/Dwight yang rumit; fokus pada pemahaman parameter fisik dan aturan tata letak rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 6.A (skin effect) dan mendahului perhitungan kapasitas non-linear paralel pada Subbab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Merapatkan jarak antar-fasa busbar arus tinggi demi memperkecil dimensi panel tanpa memperhitungkan lonjakan rugi daya proximity dan gaya hubung singkat.</p>

  </details>

  <details>
  <summary><h3>C. Kapasitas Multi-Batang Paralel (2, 3, dan 4 Batang per Fasa)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan faktor non-linearitas penambahan batang paralel dalam satu fasa akibat efek kedekatan dan halangan radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas efektif konfigurasi 2–4 batang paralel per fasa sesuai praktik DIN 43671 tanpa mengasumsikan perkalian linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa 2 batang paralel tidak menghasilkan 2× arus 1 batang (tipikal hanya 1,6× hingga 1,8×).</li>
    <li>Faktor pengali tipikal multi-batang pada tembaga telanjang (celah = tebal batang): 1 batang = 1,0; 2 batang ≈ 1,6–1,75; 3 batang ≈ 2,1–2,35; 4 batang ≈ 2,5–2,8.</li>
    <li>Perbedaan penurunan kapasitas pada busbar berlapis cat/selongsong dibandingkan busbar telanjang karena saling menghalangi radiasi permukaan dalam.</li>
    <li>Kapan konfigurasi 3–4 batang masih masuk akal vs beralih ke penampang profil khusus (C-channel/double-U) untuk arus &gt;4.000 A.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n_bar (jumlah batang paralel per fasa); faktor multi-batang (M_n); t (tebal batang, mm). Sumber: DIN 43671; Copper Development Association.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan seleksi paralel: I_paralel ≈ I_1_batang · M_n (dengan verifikasi pada tabel DIN 43671 untuk dimensi spesifik). Contoh praktis Cu 100×10 mm (ΔT = 50 K, terbuka): 1 batang ≈ 1.490 A; 2 batang ≈ 2.500 A (M_2 ≈ 1,68); 3 batang ≈ 3.400 A (M_3 ≈ 2,28).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perancang membutuhkan busbar MDP 3.200 A (ambien 35 °C, ΔT = 50 K). Mengalikan 1 batang 100×10 mm (1.490 A) × 2 hanya menghasilkan 2.500 A—kekurangan 700 A! Desain yang benar harus memakai minimal 3×100×10 mm atau ukuran lebih lebar (mis. 2×120×10 mm dengan verifikasi kenaikan suhu tertutup). Latihan: Hitung jumlah batang 80×10 mm minimum yang diperlukan untuk arus kontinu 2.000 A dalam panel tertutup (k_enc = 0,80).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup busbar persegi panjang datar (flat bar) paralel standar panel MDP/SDP; profil busduct modular pra-pabrik berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan hasil sizing batang tunggal Bab 5 ke aplikasi panel arus besar (ACB 1.600–4.000 A pada Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan KHA satu batang secara linear dengan jumlah batang (n × I_1) sehingga menyebabkan panas berlebih saat panel beroperasi penuh.</p>

  </details>

  <details>
  <summary><h3>D. Konfigurasi Susunan Fasa: Sebidang, Segitiga, dan Interleaved</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan geometri penataan tiga fasa terhadap induktansi, penurunan tegangan, keseimbangan arus, dan kemudahan percabangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih susunan fasa (sebidang horizontal/vertikal vs interleaved) sesuai kebutuhan arus, ukuran ruang, dan penurunan tegangan reaktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan sebidang (flat/in-line): paling mudah difabrikasi dan dicabang ke MCCB, tetapi fasa tengah memiliki impedansi sedikit berbeda dari fasa tepi.</li>
    <li>Susunan vertikal bertingkat di belakang panel (rear-mounted busbar) untuk mengoptimalkan lebar muka MDP.</li>
    <li>Konsep interleaving (R-S-T-R-S-T) pada arus sangat besar (&gt;2.500 A) untuk meminimalkan reaktansi induktif dan efek kedekatan fasa.</li>
    <li>Pengaruh jarak fasa terhadap kenyamanan pemasangan dropper bar ke unit fungsional di depan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L (induktansi per meter, μH/m); ΔV (jatuh tegangan, V); interleaved busbar (penataan fasa berselang-seling); dropper bar (busbar cabang penghubung ke pemutus). Sumber: IEEE Std 605; Schneider Electric Technical Note.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan tata letak fasa: (1) pastikan urutan fasa R-S-T (L1-L2-L3) konsisten dari incoming hingga seluruh outgoing; (2) jaga simetri panjang dropper bar untuk meminimalkan beban tak seimbang pada arus tinggi; (3) periksa akses obeng/kunci torsi ke setiap titik sambungan dropper.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP 4.000 A memakai susunan busbar sebidang tunggal R-S-T-R-S-T tanpa interleaving pada bentang 4 m, menghasilkan ketidakseimbangan arus antar-batang dalam fasa yang sama hingga 15–20%. Pengaturan ulang menjadi susunan interleaved dan pengencangan simetris menekan selisih tersebut. Latihan: Gambarkan tampak potongan melintang (cross-section) susunan busbar utama R-S-T-N-PE di bagian belakang MDP 1.600 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada panel MDP/SDP; kajian saluran transmisi tegangan tinggi tidak relevan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran paralel (Subbab 6.C) dengan perhitungan gaya magnet puncak antar-fasa pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi fasa L2 dan L3 pada salah satu bagian cabang busbar sehingga menyebabkan putaran balik motor 3-fasa di sisi hilir.</p>

  </details>

  <details>
  <summary><h3>E. Spacer Isolator Sub-Konduktor dan Stabilitas Jarak Celah</h3></summary>
  <p><strong>Catatan:</strong> Menjamin celah udara antar-batang paralel tetap konsisten dalam operasi normal maupun hentakan hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jenis, jarak pemasangan (l_s), dan ketahanan termal spacer isolator di antara sub-konduktor dalam satu fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi ganda spacer: menjaga celah pendinginan udara konstan pada operasi normal dan mencegah batang paralel saling menghantam/menempel (clashing) akibat gaya tarik hubung singkat.</li>
    <li>Perbedaan gaya antar-fasa (tolak/tarik tergantung arah arus) vs gaya antar-subkonduktor sefasa (selalu saling tarik menarik).</li>
    <li>Material spacer: isolator DMC/epoksi atau batang busbar kecil/spacer konduktif bila dikunci baut pada titik simpul tertentu.</li>
    <li>Penentuan jarak spacer (l_s) yang selalu lebih rapat daripada jarak penyangga utama antar-fasa (l).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>l_s (jarak antar-spacer sub-konduktor, m); l (jarak antar-penyangga isolator utama, m); F_s (gaya tarik antar-subkonduktor, N). Sumber: IEC 60865-1:2011.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip penempatan: pasang spacer di tengah bentang antara dua penyangga utama (minimal l_s ≤ l/2 atau sesuai perhitungan tegangan lentur IEC 60865-1) untuk mencegah batang dalam satu fasa melengkung dan saling menempel saat gangguan puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua batang tembaga 80×10 mm/fasa dipasang paralel dengan celah 10 mm dan bentang penyangga utama l = 800 mm tanpa spacer tengah. Saat gangguan 50 kA, gaya tarik antar-subkonduktor membengkokkan kedua batang hingga saling beradu. Menambahkan spacer setiap 400 mm menstabilkan celah tersebut. Latihan: Identifikasi material yang layak untuk spacer isolator di antara busbar bersuhu 90 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur matematis detail gaya tarik sub-konduktor dijelaskan bersama gaya antar-fasa di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mempersiapkan parameter geometri bagi perhitungan hubung singkat Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan potongan pipa PVC biasa sebagai spacer antara batang busbar paralel berarus besar.</p>

  </details>


  <details>
  <summary><h3>F. Perancangan Dropper Bar dari Busbar Utama ke Terminal Pemutus</h3></summary>
  <p><strong>Catatan:</strong> Membahas penentuan penampang, posisi mekanis, dan kekuatan hubung singkat batang percabangan (dropper bar) antara busbar utama dan MCCB/ACB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran dropper bar tembaga/aluminium serta menjaga kelenturan dan jarak bebas saat menuju terminal unit fungsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan fungsi busbar utama (membawa arus agregat rakitan I_nA) vs dropper bar (membawa arus nominal unit fungsional I_nc saja).</li>
    <li>Dimensi standar dropper bar untuk MCCB 100 A–630 A dan ACB 800 A–2.500 A dengan verifikasi KHA tertutup.</li>
    <li>Penggunaan sambungan lentur (flexible laminated copper shunt) pada sudut tekuk sempit atau transisi ke terminal pemutus yang tidak sejajar.</li>
    <li>Kekuatan hubung singkat dropper bar: bentang pendek tanpa penyangga tambahan tetap harus diperhitungkan terhadap gaya kejut antar-fasa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dropper bar (batang cabang penghubung); I_nc (arus pengenal sirkuit cabang, A); laminated copper shunt. Sumber: IEC 61439-1:2020; DIN 43671; manual instalasi OEM switchgear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi dropper bar: (1) tetapkan arus pengenal I_nc sirkuit cabang; (2) pilih dimensi penampang sesuai tabel DIN 43671 dengan faktor enklosur tertutup; (3) pastikan panjang bebas tak tersangga ≤ batas kekuatan mekanis IEC 60865-1 terhadap I_pk; (4) jaga agar dropper tidak menyentuh tepi sekat logam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah outgoing MCCB 400 A dicabang dari busbar utama MDP 1.600 A (2×100×10 mm). Dropper bar tidak perlu sebesar busbar utama; cukup memakai tembaga 1×30×5 mm atau 1×40×5 mm (terkoreksi suhu internal) yang terpasang kaku atau memakai braided shunt. Latihan: Tentukan ukuran dropper bar tembaga yang sesuai untuk cabang MCCB 250 A dan MCCB 630 A dalam ruang tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup batang percabangan pendek di dalam satu kubikel panel; perancangan busbar riser vertikal antar-lantai gedung berada di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konfigurasi multi-batang Bab 6 dan menjadi input geometris penyambungan baut di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dropper bar berpenampang sama kecilnya untuk semua cabang tanpa membedakan arus nominal MCCB 100 A dan 630 A, atau menekuk batang tebal tanpa memeriksa celah ke pelat pintu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perhitungan Arus Hubung Singkat untuk Spesifikasi Panel (IEC 60909-0)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan metode perhitungan arus hubung singkat prospektif di busbar MDP dan SDP mengacu IEC 60909-0 untuk menetapkan I_cu, I_cs, I_cw, dan I_pk.</p>

  <details>
  <summary><h3>A. Arus Hubung Singkat Simetris Awal (I''_k) dari Transformator</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus gangguan 3-fasa maksimum di sisi sekunder transformator dan pengaruh impedansi jaringan hulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus nominal sekunder transformator dan arus hubung singkat simetris awal (I''_k) di busbar MDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter utama dari pelat nama trafo: daya semu (S_rT, kVA), tegangan sekunder (U_rT, V), impedansi hubung singkat (u_k, %), dan rugi tembaga (P_krT, kW).</li>
    <li>Faktor tegangan (c_max = 1,05 untuk tegangan rendah IEC 60909-0 pada perhitungan gangguan maksimum).</li>
    <li>Asumsi 'bus tak terhingga' (infinite bus) untuk estimasi konservatif cepat di busbar MDP saat data impedansi jaringan PLN tidak tersedia.</li>
    <li>Perhitungan kontribusi arus gangguan balik dari jaringan hulu vs motor induksi besar (bila relevan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I''_k (arus hubung singkat simetris awal, kA); S_rT (kVA); u_k (impedansi trafo, %); c_max (faktor tegangan = 1,05 untuk LV); Z_T (impedansi trafo, Ω). Sumber: IEC 60909-0:2016.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi cepat (infinite bus): I_n = S_rT / (√3 · U_rT); I''_k ≈ (c_max · I_n) / (u_k / 100). Dengan rugi tembaga P_krT: R_T = P_krT · U_rT² / S_rT², Z_T = (u_k/100) · U_rT² / S_rT², dan X_T = √(Z_T² − R_T²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator 1.000 kVA, 400 V, u_k = 6%, P_krT = 10,5 kW. Maka I_n = 1.000.000 / (√3 × 400) = 1.443,4 A. Dengan c_max = 1,05 dan infinite bus: I''_k = (1,05 × 1.443,4) / 0,06 = 25,26 kA. Latihan: Hitung I''_k untuk trafo 630 kVA, 400 V, u_k = 4% dan 1.600 kVA, 400 V, u_k = 6%.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyediakan perhitungan gangguan 3-fasa simetris maksimum di LV; pemodelan transien sub-transien generator sinkron kompleks di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data input krusial bagi Subbab 7.B (arus puncak i_p), Bab 8 (gaya busbar), dan Bab 10–11 (rating pemutus).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor tegangan c_max atau salah memakai u_k = 6% untuk trafo kecil 630 kVA yang umumnya memiliki u_k = 4% (sehingga menghasilkan gangguan 50% lebih tinggi).</p>

  </details>

  <details>
  <summary><h3>B. Arus Puncak Asimetris (i_p) dan Faktor Puncak (κ)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai arus puncak sesaat maksimum pada setengah siklus pertama gangguan yang menentukan gaya mekanis puncak pada busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio R/X jaringan, faktor puncak κ, dan arus hubung singkat puncak (i_p) sesuai IEC 60909-0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fenomena komponen DC (offset asimetris) akibat sifat induktif sistem tenaga saat gangguan terjadi mendekati titik nol tegangan.</li>
    <li>Hubungan antara rasio R/X dan kecepatan peluruhan komponen DC yang dirangkum oleh faktor puncak κ (1,0 hingga 2,0).</li>
    <li>Nilai acuan IEC 61439-1 Tabel 7: hubungan standar antara arus rms I_cw dan faktor pengali n (1,5–2,2) untuk menetapkan I_pk rakitan panel.</li>
    <li>Mengapa i_p adalah penentu utama kegagalan mekanis isolator busbar, bukan semata I''_k.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>i_p (arus hubung singkat puncak, kA); κ (faktor puncak IEC 60909-0); R/X (rasio resistansi terhadap reaktansi ekuivalen hingga titik gangguan). Sumber: IEC 60909-0:2016; IEC 61439-1:2020 Tabel 7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus IEC 60909-0: κ = 1,02 + 0,98 · e^(−3 · R/X); i_p = κ · √2 · I''_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari trafo 1.000 kVA pada Subbab 7.A: Z_T = 0,06 × 400² / 10⁶ = 9,6 mΩ; R_T = 10.500 × 400² / 10¹² = 1,68 mΩ; X_T = √(9,6² − 1,68²) = 9,45 mΩ. Rasio R/X = 0,178 → κ = 1,02 + 0,98 · e^(−0,534) = 1,595. Arus puncak i_p = 1,595 × 1,414 × 25,26 kA = 56,97 kA. Latihan: Hitung κ dan i_p bila gangguan terjadi pada feeder SDP dengan rasio R/X = 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada gangguan di busbar AC 50 Hz; perhitungan hubung singkat DC di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Nilai i_p langsung masuk ke persamaan gaya elektrodinamika busbar di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan I''_k hanya dengan √2 (mengabaikan offset DC κ) sehingga meremehkan gaya puncak mekanis busbar hingga 2,5 kali lipat (karena gaya sebanding dengan i_p²).</p>

  </details>

  <details>
  <summary><h3>C. Redaman Impedansi Kabel Feeder dari MDP ke SDP</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan arus hubung singkat di busbar SDP akibat resistansi dan reaktansi kabel feeder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan profil penurunan I''_k dan kenaikan rasio R/X dari MDP menuju SDP untuk efisiensi pemilihan MCCB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan impedansi kabel feeder: R_kabel = ρ(T) · L / A dan reaktansi induktif tipikal X_kabel ≈ 0,08 mΩ/m untuk kabel LV standar.</li>
    <li>Dampak panjang dan ukuran penampang kabel terhadap penurunan tajam I''_k di SDP.</li>
    <li>Kenaikan rasio R/X akibat sifat kabel yang lebih resistif dibandingkan trafo, sehingga menurunkan faktor κ.</li>
    <li>Implikasi ekonomi: memungkinkan penggunaan MCCB ber-I_cu 15–25 kA di SDP meski MDP berating 36–50 kA.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_k, X_k (impedansi kabel per fasa, mΩ); R_tot = R_hulu + R_k; X_tot = X_hulu + X_k; Z_tot = √(R_tot² + X_tot²). Sumber: IEC 60909-0:2016; IEC 60364-5-52.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur impedansi kumulatif: (1) jumlahkan resistansi dan reaktansi secara terpisah (bukan skalar Z_T + Z_k!); (2) hitung I''_k,SDP = (c_max · U_n) / (√3 · Z_tot); (3) hitung rasio baru R_tot/X_tot untuk menentukan i_p,SDP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari MDP trafo 1.000 kVA (R_T = 1,68 mΩ, X_T = 9,45 mΩ), kabel feeder tembaga 4×95 mm² sepanjang 50 m menuju SDP memiliki R_k ≈ 10,2 mΩ dan X_k ≈ 4,0 mΩ. Total: R_tot = 11,88 mΩ, X_tot = 13,45 mΩ, Z_tot = 17,95 mΩ. Arus I''_k,SDP = (1,05 × 400) / (√3 × 0,01795) = 13,51 kA (turun hampir separuh dari MDP). Latihan: Ulangi perhitungan untuk panjang kabel 20 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kajian aliran daya/drop tegangan penuh di Buku 13; fokus pada penentuan rating hubung singkat SDP.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data MDP (Subbab 7.A) dengan seleksi ekonomis MCCB cabang (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai magnitudo impedansi trafo dan kabel secara langsung (Z_T + Z_k) tanpa memisahkan komponen R dan X.</p>

  </details>

  <details>
  <summary><h3>D. Arus Termal Ekuivalen (I_th) dan Durasi Gangguan</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan lamanya waktu pemutusan gawai proteksi dengan energi termal kumulatif yang harus ditahan busbar dan kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus termal ekuivalen (I_th) untuk durasi gangguan tipikal (0,1 s hingga 1 s) guna verifikasi ketahanan termal panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi I_th: arus AC konstan rms yang menghasilkan energi panas identik selama durasi gangguan t_k.</li>
    <li>Peran faktor m (pengaruh komponen DC) dan faktor n (peluruhan komponen AC) dalam IEC 60909-0.</li>
    <li>Durasi gangguan tipikal: pemutusan instan MCCB/ACB (&lt;0,02–0,1 s), penundaan selektivitas waktu Kategori B (0,2–0,5 s), dan standar rating I_cw panel (1 s).</li>
    <li>Catatan: energi termal spesifik (let-through energy) I²·t menjadi penentu pemanasan adiabatik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_th = I''_k · √(m + n); t_k (durasi gangguan, s); I_cw (arus tahan waktu singkat terukur, kA selama 1 s atau 3 s). Sumber: IEC 60909-0:2016; IEC 61439-1:2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi konservatif di LV jauh dari generator besar: komponen AC cenderung tidak meluruh drastis (n ≈ 1,0), dan untuk durasi gangguan t_k ≥ 0,5 s pengaruh faktor DC (m) semakin kecil sehingga I_th mendekati I''_k. Untuk t_k sangat pendek (&lt;0,1 s), periksa kontribusi m dari kurva IEC 60909-0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP memiliki I''_k = 25,26 kA dan diproteksi ACB Kategori B dengan waktu tunda selektivitas 0,3 s. Panel harus dinilai mampu menahan I_cw ≥ 26–30 kA untuk 1 s (standar aman pasaran) sehingga memenuhi syarat I_th² · t_k ≤ I_cw² · t_cw. Latihan: Periksa apakah panel dengan I_cw = 20 kA (1 s) memenuhi syarat untuk gangguan 25 kA selama 0,5 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konsep dasar I_th; rumus kenaikan suhu adiabatik penampang minimum busbar diulas rinci pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil I''_k (Subbab 7.A) dengan uji ketahanan termal (Bab 9) dan rating ACB (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas arus pemutusan I_cu dengan arus tahan waktu singkat I_cw tanpa memeriksa durasi penundaan trip (t_k).</p>

  </details>

  <details>
  <summary><h3>E. Arus Gangguan Minimum untuk Verifikasi Pemutusan Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan gawai proteksi pada ujung terjauh SDP tetap mampu mendeteksi dan memutus gangguan fasa-ke-bumi atau fasa-ke-netral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus gangguan minimum (I_k,min) menggunakan faktor tegangan c_min = 0,95 dan suhu konduktor maksimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan perhitungan I_k,min (berbeda dari I_k,max): memastikan arus gangguan cukup besar untuk mengaktifkan trip magnetik seketika atau waktu pemutusan aman.</li>
    <li>Penggunaan faktor tegangan c_min = 0,95 serta resistansi kabel pada suhu operasi maksimum (mis. 70 °C PVC atau 90 °C XLPE).</li>
    <li>Perbandingan terhadap ambang trip magnetik/short-time pemutus (I_m atau I_sd).</li>
    <li>Risiko blind spot proteksi jika kabel cabang sangat panjang dan impedansi loop bumi (Z_s) tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_k,min (arus gangguan minimum, A); c_min = 0,95; Z_s (impedansi loop gangguan bumi, Ω); I_m (setelan trip magnetik pemutus, A). Sumber: IEC 60909-0:2016; PUIL 2020 Bagian 4-41.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus loop fasa-bumi sederhana: I_k1,min ≈ (c_min · U_0) / Z_s, dengan U_0 = 230 V (fasa-ke-netral). Syarat trip cepat: I_k1,min &gt; I_a (arus yang memicu pemutusan dalam waktu ≤ 0,4 s atau 5 s sesuai jenis sirkit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu sirkuit SDP memiliki tegangan fasa-netral 230 V dan impedansi loop gangguan bumi total Z_s = 0,45 Ω. Arus gangguan minimum I_k1,min = (0,95 × 230) / 0,45 = 485,6 A. Bila cabang memakai MCCB 100 A dengan setelan trip magnetik 10×I_n (1.000 A), gangguan tanah tidak akan trip seketika! Solusi: turunkan setelan I_sd/I_m atau tambahkan proteksi arus sisa (RCD/ELCB). Latihan: Hitung Z_s maksimum agar MCB 32 A kurva C (I_m = 5–10×I_n = 320 A) trip seketika.</p>
  <h4>Batas Cakupan</h4>
  <p>Meninjau verifikasi I_k,min pada level SDP; perancangan lengkap elektroda pembumian berada pada rumpun Pembumian dan Proteksi Petir.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis hubung singkat Bab 7 dan menjadi jembatan menuju evaluasi kekuatan mekanis busbar (Bab 8) serta koordinasi proteksi (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung arus hubung singkat maksimum (I''_k) dan melupakan pemeriksaan arus gangguan minimum pada feeder panjang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Gaya Elektrodinamika dan Desain Mekanis Busbar (IEC 60865-1)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur mekanika struktur busbar kaku (rigid conductor) di bawah beban gaya Lorentz saat hubung singkat puncak, termasuk resonansi dinamis, tegangan lentur, dan beban isolator.</p>

  <details>
  <summary><h3>A. Gaya Elektromagnetik Puncak Antar-Fasa (F_m)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya lateral puncak per bentang yang mendorong atau menarik busbar antar-fasa saat terjadi arus puncak i_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya elektromagnetik puncak (F_m) untuk gangguan 3-fasa maupun 2-fasa pada susunan busbar sejajar persegi panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum gaya Lorentz/Ampère untuk dua konduktor sejajar berarus: gaya berbanding lurus dengan i_p² dan berbanding terbalik dengan jarak sumbu fasa (a_m).</li>
    <li>Faktor puncak gangguan 3-fasa (F_m3) vs 2-fasa (F_m2): gangguan 3-fasa memberikan gaya maksimum ≈ 0,866× dari rumus dua kawat paralel penuh akibat pergeseran fasa 120°.</li>
    <li>Peran faktor koreksi bentuk penampang (k_1s) pada busbar persegi yang jarak fasanya sangat dekat.</li>
    <li>Efek dramatis pemendekan jarak fasa: memotong jarak fasa setengahnya menggandakan gaya mekanis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F_m (gaya puncak antar-fasa sepanjang bentang l, N); μ_0 = 4π×10⁻⁷ H/m; i_p3 (arus puncak 3-fasa, A); l (jarak antar-penyangga isolator, m); a_m (jarak efektif antar-sumbu fasa, m). Sumber: IEC 60865-1:2011 Klausul 5.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus IEC 60865-1 gangguan 3-fasa sebidang (konduktor tengah): F_m3 = (μ_0 / 2π) · (√3 / 2) · (i_p3² · l / a_m) ≈ 1,732×10⁻⁷ · (i_p3² · l / a_m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP berarus puncak i_p3 = 50 kA (50.000 A), jarak fasa a_m = 0,10 m (100 mm), bentang penyangga l = 0,50 m. Maka F_m3 = 1,732×10⁻⁷ × (50.000² × 0,50) / 0,10 = 2.165 N (setara beban ~221 kg gaya per bentang 0,5 m!). Latihan: Hitung lonjakan gaya F_m3 jika jarak bentang l diperbesar menjadi 0,80 m atau i_p3 naik menjadi 75 kA.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup busbar kaku sejajar dalam panel tegangan rendah; konduktor fleksibel (kawat/kabel tegangan tinggi luar ruang) di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai nilai i_p dari Bab 7 dan menjadi input gaya utama bagi tegangan lentur (Subbab 8.C) dan gaya isolator (Subbab 8.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan kekuatan gaya hubung singkat karena hanya membayangkan beban gravitasi statis berat batang tembaga.</p>

  </details>

  <details>
  <summary><h3>B. Momen Inersia, Modulus Penampang, dan Orientasi Sumbu Kuat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kekakuan lentur busbar persegi pada pemasangan edge-to-edge (sumbu kuat) vs flat-facing (sumbu lemah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung momen inersia (I_tot) dan modulus penampang elastis (Z_tot) untuk kedua orientasi pemasangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi geometris dimensi lebar (b) dan tebal (d) relatif terhadap arah gaya elektromagnetik antar-fasa.</li>
    <li>Sumbu kuat (edge-to-edge): gaya sejajar lebar (b), sehingga Z = d·b²/6 dan I = d·b³/12.</li>
    <li>Sumbu lemah (flat-facing): gaya sejajar tebal (d), sehingga Z = b·d²/6 dan I = b·d³/12.</li>
    <li>Perbandingan rasio kekakuan: untuk batang 80×10 mm, pemasangan sumbu kuat 8× lebih tahan lentur dan 64× lebih kaku terhadap lendutan daripada sumbu lemah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_tot (momen inersia area, m⁴); Z_tot (modulus penampang elastis, m³); b (lebar batang, m); d (tebal batang, m). Sumber: IEC 60865-1:2011; mekanika bahan standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh untuk 1 batang 80×10 mm (b = 0,08 m, d = 0,01 m): Sumbu kuat: Z = 0,01 × 0,08² / 6 = 1,067×10⁻⁵ m³; I = 0,01 × 0,08³ / 12 = 4,267×10⁻⁷ m⁴. Sumbu lemah: Z = 0,08 × 0,01² / 6 = 1,333×10⁻⁶ m³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan momen lentur yang sama akibat gangguan, busbar 80×10 mm yang dipasang datar (flat-facing) mengalami tegangan lentur 8 kali lebih tinggi daripada dipasang berdiri (edge-to-edge), mudah menyebabkan deformasi permanen. Latihan: Hitung Z_tot total untuk susunan 2 batang 60×10 mm paralel yang dipasang edge-to-edge dengan spacer.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas penampang persegi panjang standar panel LV; tidak membahas penampang pipa/U-channel tegangan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan orientasi termal terbaik di Bab 5.C dengan orientasi mekanis terkuat di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang busbar pada posisi sumbu lemah tanpa memperhitungkan penurunan modulus penampang sebesar rasio (b/d).</p>

  </details>

  <details>
  <summary><h3>C. Tegangan Lentur Konduktor (σ_m) dan Batas Kekuatan Luluh Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi apakah busbar akan mengalami bengkok permanen saat menanggung momen lentur maksimum selama hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung momen lentur maksimum (M_m), tegangan lentur (σ_m), serta membandingkannya terhadap kekuatan luluh (R_p0.2) terkoreksi suhu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor tumpuan balok kontinu (β): tumpuan sederhana di ujung (β = 8), balok kontinu banyak bentang (β = 10 atau 12 sesuai IEC 60865-1).</li>
    <li>Perhitungan momen lentur M_m = F_m · l / β (dengan satuan F_m dalam N total bentang l) dan tegangan lentur σ_m = V_σ · M_m / Z_tot.</li>
    <li>Batas tegangan izin IEC 60865-1: plastifikasi kecil terbatas diperbolehkan (faktor q · R_p0.2, tipikal q ≈ 1,5 untuk penampang persegi) namun tidak boleh gagal patah.</li>
    <li>Penurunan nilai kekuatan luluh (R_p0.2) sekitar 10–15% saat konduktor beroperasi pada suhu 85–105 °C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>M_m (momen lentur, N·m); σ_m (tegangan lentur, Pa atau MPa); V_σ (faktor amplifikasi dinamis tegangan); β (faktor tumpuan balok); R_p0.2 (kekuatan luluh material, MPa). Sumber: IEC 60865-1:2011 Klausul 5.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur verifikasi lentur: (1) hitung F_m (N) sepanjang bentang l (m); (2) hitung M_m = (F_m · l) / β; (3) hitung σ_m = V_σ · M_m / Z_tot; (4) pastikan σ_m ≤ q · R_p0.2(T). Jika gagal, turunkan l, naikkan a_m, atau ubah orientasi ke edge-to-edge.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gaya F_m = 2.165 N pada bentang l = 0,50 m (balok kontinu β = 10, V_σ = 1,0) menghasilkan M_m = 2.165 × 0,50 / 10 = 108,25 N·m. Pada batang tunggal 80×10 mm sumbu kuat (Z = 1,067×10⁻⁵ m³): σ_m = 108,25 / 1,067×10⁻⁵ = 10,15 MPa — sangat aman di bawah kekuatan luluh Cu-ETP (≈200–250 MPa). Latihan: Hitung σ_m bila orientasi diubah menjadi flat-facing (Z = 1,333×10⁻⁶ m³) dan l digandakan menjadi 1,0 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengevaluasi tegangan lentur elastis-plastis dasar; kombinasi beban angin/gempa di luar cakupan panel indoor.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan hasil gaya (Subbab 8.A) dan modulus penampang (Subbab 8.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kekuatan luluh tembaga suhu kamar 20 °C tanpa mempertimbangkan pelunakan material saat operasi kontinu suhu tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Frekuensi Pribadi Konduktor dan Penghindaran Resonansi 50/100 Hz</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penguatan getaran ekstrem ketika frekuensi pribadi bentang busbar berimpit dengan frekuensi arus 50 Hz atau harmonik gaya 100 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi pribadi lentur pertama (f_c) dan menentukan faktor amplifikasi dinamis (V_F, V_σ) secara sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal frekuensi pengganggu: gaya Lorentz sebanding dengan kuadrat arus (i²), sehingga bergetar pada frekuensi dasar (50 Hz) dan dua kali frekuensi sistem (100 Hz).</li>
    <li>Rumus frekuensi pribadi konduktor: f_c = (c / l²) · √(E · I_tot / m'), dengan koefisien tumpuan c ≈ 3,56 (tumpuan kontinu/terjepit).</li>
    <li>Rasio frekuensi η = f_c / f: wilayah aman tinggi ketika η ≥ 2,0 (atau jauh di luar 0,8–1,2 dan 1,8–2,2) sehingga V_F ≈ 1,0 dan V_σ ≈ 1,0.</li>
    <li>Strategi penyesuaian cepat jika terjebak resonansi: ubah jarak penyangga (l) beberapa sentimeter untuk menggeser f_c menjauhi 50/100 Hz.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f_c (frekuensi pribadi, Hz); m' (massa busbar per meter, kg/m); E (modulus elastisitas, Pa); V_F, V_σ (faktor amplifikasi dinamis gaya dan tegangan). Sumber: IEC 60865-1:2011 Klausul 5.3–5.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh: Batang tembaga 80×10 mm (m' = 7,12 kg/m, E = 120 GPa, I = 4,267×10⁻⁷ m⁴) dengan bentang kontinu l = 0,80 m (c = 3,56): f_c = (3,56 / 0,80²) · √(120×10⁹ × 4,267×10⁻⁷ / 7,12) = 5,56 × 84,81 = 471,5 Hz. Rasio η = 471,5 / 50 = 9,43 (sangat jauh dari 1 dan 2 → aman dari resonansi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar aluminium pipih panjang (l = 1,4 m) pada orientasi sumbu lemah dapat memiliki f_c sekitar 98 Hz. Saat gangguan 50 Hz, gaya harmonik 100 Hz memicu resonansi yang melipatgandakan lendutan hingga isolator pecah. Solusi: menambah satu isolator tengah (l = 0,7 m) menaikkan f_c sebesar 4 kali lipat. Latihan: Hitung f_c baru jika bentang l pada contoh Cu di atas diperpanjang menjadi 1,5 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis getaran fundamental balok seragam; permodelan multi-derajat kebebasan diserahkan ke perangkat lunak FEA.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi asumsi V_F = V_σ = 1,0 yang dipakai pada Subbab 8.C dan menentukan gaya kantilever aktual pada Subbab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih bentang penyangga semata-mata agar memenuhi tegangan statis tanpa memeriksa apakah f_c jatuh dekat 50 Hz atau 100 Hz.</p>

  </details>

  <details>
  <summary><h3>E. Beban Kantilever pada Isolator Penyangga dan Penyetelan Jarak</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kekuatan mekanis minimum isolator penopang busbar agar tidak patah saat menahan hentakan hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya reaksi dinamis (F_d) pada isolator penyangga dan memilih peringkat kekuatan kantilever (F_cant) dengan margin aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara gaya puncak bentang (F_m), faktor reaksi tumpuan (α_react ≈ 1,0–1,1 pada balok kontinu), dan faktor dinamis (V_F).</li>
    <li>Perhitungan beban kantilever pada isolator (F_d = V_F · α_react · F_m) dan perbandingan terhadap rating pabrikan isolator DMC/epoksi.</li>
    <li>Peran tinggi isolator (leverage arm): semakin tinggi isolator, semakin besar momen guling pada baut dudukan dasar.</li>
    <li>Empat tuas optimasi desain saat isolator gagal: perkecil bentang (l), perlebar jarak fasa (a_m), perkuat profil penyangga, atau tambahkan dukungan klem baja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F_d (gaya dinamis pada isolator penyangga, N); F_cant (kekuatan kantilever izin isolator, N atau kN); α_react (faktor reaksi tumpuan). Sumber: IEC 60865-1:2011 Klausul 5.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat lulus penyangga: F_d = V_F · α_react · F_m ≤ F_cant (sesuai data uji kantilever pabrikan isolator dan kekuatan tarik baut pengikat ke pelat kerangka).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk F_m = 2.165 N, V_F = 1,0, dan α_react = 1,1 maka F_d = 2.382 N (≈ 2,38 kN). Apabila dipilih isolator penyangga dengan rating kantilever 4,0 kN, tersedia margin keamanan mekanis yang kuat. Latihan: Tentukan berapa bentang maksimum (l) yang diizinkan jika F_cant isolator hanya 3,0 kN pada i_p3 = 65 kA dan a_m = 0,10 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas beban pada isolator busbar kaku LV; analisis baut angkur beton gardu berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup desain mekanis Bab 8 dan langsung berhubungan dengan ketahanan termal gangguan di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan isolator langsung pada pelat penutup tipis 1,0 mm sehingga bukan isolatornya yang patah melainkan pelat dudukan panel yang tercabik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Ketahanan Termal Hubung Singkat Busbar dan Konduktor PE</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode pemanasan adiabatik untuk memverifikasi penampang minimum busbar fasa dan konduktor proteksi (PE) terhadap energi termal hubung singkat, serta penetapan I_cw/I_pk pada panel.</p>

  <details>
  <summary><h3>A. Pemanasan Adiabatik dan Batas Suhu Akhir Hubung Singkat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asumsi adiabatik di mana seluruh energi Joule saat gangguan singkat tersimpan sebagai kenaikan suhu logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas suhu awal dan batas suhu akhir hubung singkat yang diizinkan untuk busbar Cu dan Al telanjang maupun berisolasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi adiabatik: selama gangguan sangat singkat (tipikal ≤ 1–5 s), perpindahan panas ke udara sekitar dapat diabaikan.</li>
    <li>Batas suhu awal: biasanya diambil pada suhu operasi beban penuh (mis. 65–85 °C untuk busbar telanjang atau 70/90 °C untuk konduktor berisolasi PVC/XLPE).</li>
    <li>Batas suhu akhir hubung singkat (IEC 60865-1 / IEC 60364): tembaga telanjang ≈ 200 °C (baut/timah) hingga 300 °C (tanpa kerusakan isolasi sekitar); aluminium telanjang ≈ 180–200 °C.</li>
    <li>Alasan konduktor berisolasi PVC di dalam panel membatasi suhu akhir lebih ketat (160 °C) dibanding busbar telanjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>θ_i (suhu awal, °C); θ_f (suhu akhir hubung singkat, °C); c_th (kapasitas panas spesifik logam, J/(kg·K)); proses adiabatik. Sumber: IEC 60865-1:2011; IEC 60364-5-54.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria dasar: energi termal gangguan per satuan penampang (I²·t / S²) tidak boleh melampaui batas energi termal spesifik material k² yang ditetapkan berdasarkan pasangan suhu (θ_i, θ_f).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar tembaga telanjang yang berdekatan dengan kabel berisolasi PVC tidak boleh dibiarkan memanas hingga 300 °C saat gangguan karena akan melelehkan selongsong PVC di sekitarnya; batas konservatif 160–200 °C lebih aman untuk desain panel. Latihan: Jelaskan perbedaan batas suhu akhir hubung singkat pada konduktor PVC vs XLPE.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada proses adiabatik durasi pendek (&lt;5 s); perhitungan non-adiabatik durasi sangat panjang mengacu ke IEC 60949.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan nilai I_th (Bab 7.D) ke perhitungan penampang minimum (Subbab 9.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan busbar yang lulus KHA kontinu (arus normal) pasti otomatis lulus uji ketahanan termal hubung singkat.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan Penampang Minimum Adiabatik (S_min = I·√t / k)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung luas penampang minimum busbar fasa dan PE untuk menahan energi hubung singkat spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung S_min menggunakan faktor k standar IEC 60364/60865-1 dan membandingkannya dengan penampang hasil sizing KHA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan fundamental adiabatik: S_min = (I_k · √t) / k.</li>
    <li>Nilai acuan konstanta k tipikal (IEC 60364-5-54): tembaga PVC (70/160 °C) ≈ 115, XLPE (90/250 °C) ≈ 143, bare Cu (30/200 °C) ≈ 159–176; aluminium PVC ≈ 76, XLPE ≈ 94.</li>
    <li>Mengapa panel berbeban kecil tetapi terletak dekat trafo besar sering dikendalikan oleh syarat S_min hubung singkat, bukan KHA normal.</li>
    <li>Aturan akhir: S_desain = max(S_KHA, S_hubung_singkat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S_min (luas penampang minimum, mm²); I_k (arus hubung singkat efektif selama gangguan, A); t (durasi pemutusan gangguan, s); k (koefisien termal material, A·s^0,5/mm²). Sumber: IEC 60364-5-54 Tabel A.54.2–A.54.4; IEC 60865-1:2011.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tentukan I_k dan waktu pemutusan aktual t (dari kurva pemutus hulu); (2) pilih k sesuai material dan batas suhu insulasi; (3) hitung S_min = I_k · √t / k; (4) bandingkan terhadap penampang busbar atau kabel PE dari tabel beban normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP dekat trafo mengalami gangguan 20 kA dengan waktu pemutusan t = 0,2 s. Untuk busbar tembaga berbatasan dengan insulasi PVC (k = 115): S_min = (20.000 × √0,2) / 115 = 8.944 / 115 = 77,8 mm². Jika beban normal hanya membutuhkan 25×3 mm (75 mm²), maka penampang harus dinaikkan minimal ke 20×5 mm atau 30×3 mm (90–100 mm²). Latihan: Hitung S_min untuk busbar aluminium (k = 76) pada kondisi gangguan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung efek pendinginan selama gangguan; valid untuk durasi t ≤ 5 s.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil Bab 7 dan memverifikasi hasil Bab 5 sebelum mengunci dimensi final.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai durasi t = 0,01 s dari waktu trip instan untuk semua pemutus tanpa memeriksa waktu tunda Kategori B (mis. 0,3 s atau 0,5 s).</p>

  </details>

  <details>
  <summary><h3>C. Sizing Busbar Pembumian (PE) dan Kontinuitas Rangkaian Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan busbar PE dan jembatan pembumian pintu panel mampu mengalirkan arus gangguan tanah secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan tabel pendekatan IEC 60364 / PUIL 2020 maupun rumus adiabatik untuk menentukan ukuran busbar PE.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan proporsional praktis PUIL 2020 / IEC 60364-5-54 terhadap penampang fasa (S): S ≤ 16 mm² → S_PE = S; 16 &lt; S ≤ 35 mm² → S_PE = 16 mm²; S &gt; 35 mm² → S_PE ≥ S/2 (jika material sama).</li>
    <li>Koreksi bila material PE berbeda dari fasa (mis. busbar fasa aluminium, busbar PE tembaga): kalikan dengan rasio k_fasa / k_PE.</li>
    <li>Verifikasi ketahanan hubung singkat sirkuit proteksi sesuai IEC 61439-1 Klausul 10.5.3.</li>
    <li>Persyaratan kontinuitas efektif antara seluruh bagian konduktif terbuka (pintu, panel samping) dengan terminal PE utama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S_PE (luas penampang busbar PE, mm²); S_fasa (luas penampang busbar fasa, mm²); I_cw,PE (rating tahan hubung singkat sirkuit PE). Sumber: IEC 61439-1:2020 Klausul 10.5; PUIL 2020 Bagian 5-54.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penentuan PE: (1) hitung S_PE memakai rumus adiabatik berdasarkan arus gangguan tanah maksimum dan durasi pemutusan; (2) cek terhadap aturan tabel praktis S/2 (umumnya untuk tembaga S &gt; 35 mm²); (3) pilih nilai lebih aman dan pastikan baut pembumian diberi ring gerigi (serrated washer) menembus cat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP memiliki busbar fasa tembaga 2×100×10 mm (2.000 mm²). Berdasarkan aturan praktis S/2, busbar PE utama yang direkomendasikan adalah minimal 1.000 mm² (mis. 1×100×10 mm atau 2×50×10 mm tembaga) yang lalu diverifikasi terhadap arus gangguan tanah. Latihan: Tentukan ukuran minimum busbar PE tembaga bila busbar fasa berupa aluminium 1×100×10 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas busbar PE di dalam MDP/SDP; elektroda pentanahan gedung dan sistem penangkal petir dibahas pada rumpun Pembumian dan Proteksi Petir.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat keselamatan elektrikal Bab 1 dengan detail sambungan baut Bab 17 dan pengujian rutin Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kabel grounding pintu panel langsung ke permukaan cat powder coating tanpa mengupas cat atau memasang mur pengunci bergerigi.</p>

  </details>

  <details>
  <summary><h3>D. Rating Ketahanan Hubung Singkat Panel: I_cw, I_pk, dan I_cc</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga cara menyatakan ketahanan hubung singkat rakitan panel sesuai IEC 61439-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menentukan apakah spesifikasi panel menggunakan rating tak bersyarat (I_cw & I_pk) atau rating bersyarat (I_cc).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>I_cw (Rated Short-Time Withstand Current): arus hubung singkat rms yang mampu ditahan rakitan selama waktu tertentu (umumnya 1 s, atau 0,2 s / 3 s).</li>
    <li>I_pk (Rated Peak Withstand Current): arus puncak yang mampu ditahan secara mekanis sesuai faktor n pada IEC 61439-1 Tabel 7.</li>
    <li>I_cc (Rated Conditional Short-Circuit Current): rating panel ketika dilindungi di hulu oleh pemutus pembatas arus (SCPD) spesifik yang tidak boleh diganti sembarangan.</li>
    <li>Contoh tabel pengali n: pada I_cw = 20–50 kA, faktor n = 2,1 atau 2,2 sehingga I_cw 30 kA umumnya menuntut I_pk = 63 kA.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_cw (kA rms); I_pk = n · I_cw (kA puncak); I_cc (kA kondisional); SCPD (Short-Circuit Protective Device). Sumber: IEC 61439-1:2020 Klausul 5.3.5 & Tabel 7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan di pelat nama (nameplate): pastikan I_cw panel ≥ I''_k lokasi instalasi (untuk durasi t_cw ≥ waktu tunda selektivitas hulu) dan I_pk ≥ i_p lokasi. Bila memakai I_cc, tulis merek dan tipe persis SCPD pelindung di spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP 400 A yang dipasok melalui MCCB pembatas arus (current-limiting) dinyatakan lulus uji kondisional I_cc = 50 kA. Bila kontraktor mengganti MCCB hulu tersebut ke merek lain tanpa karakteristik I²t yang sama, jaminan I_cc 50 kA tersebut batal. Latihan: Tentukan nilai I_pk standar minimum untuk panel MDP dengan rating I_cw = 50 kA (1 s) mengacu IEC 61439-1.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada spesifikasi rating rakitan; pengujian fisik di laboratorium hubung singkat dibahas secara ringkas pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh perhitungan Bab 7–9 menjadi angka spesifikasi resmi pada nameplate panel (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan hanya 'panel 50 kA' pada dokumen tender tanpa menyebutkan apakah itu I_cw (dan berapa detiknya) atau sekadar I_cu pemutus utama.</p>

  </details>

  <details>
  <summary><h3>E. Pembebanan Energi Let-Through (I²t) dan Proteksi Pembatas Arus</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan karakteristik pembatasan arus MCCB/sekring untuk menurunkan kebutuhan tegangan termal dan mekanis busbar hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi manfaat penurunan energi I²t dan puncak arus terpotong (cut-off current) dari gawai pembatas arus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme current-limiting pada MCCB modern dan sekring HRC: memutus arus sebelum puncak asimetris pertama (i_p) tercapai.</li>
    <li>Perbandingan luas kurva I²t penuh (tanpa pembatasan) vs I²t terpotong (let-through).</li>
    <li>Keuntungan desain pada SDP: menurunkan stres mekanis busbar cabang dan memungkinkan penampang kabel/busbar lebih ekonomis.</li>
    <li>Pentingnya memverifikasi kurva limitasi resmi dari pabrikan (bukan asumsi umum).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I²t (energi termal spesifik / Joule integral, A²·s); i_c (cut-off current, kA puncak). Sumber: IEC 60947-2; katalog kurva limitasi pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi perlindungan termal menggunakan I²t: pastikan (I²t)_let-through pemutus ≤ k² · S² pada busbar/kabel hilir yang dilindunginya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel tembaga PVC 16 mm² (k = 115) memiliki batas energi adiabatik k²·S² = 115² × 16² = 3,39×10⁶ A²·s. Apabila gangguan 25 kA berlangsung 0,02 s penuh tanpa pembatasan, energi mencapai 12,5×10⁶ A²·s (rusak parah). MCCB pembatas arus membatasi I²t menjadi hanya ≈ 1,8×10⁶ A²·s sehingga kabel terselamatkan. Latihan: Cari kurva limitasi I²t satu MCCB 160 A dan cek apakah melindungi kabel NYY 10 mm² pada I_k = 20 kA.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemanfaatan kurva I²t untuk proteksi konduktor panel; selektivitas energi antar-pemutus dijelaskan di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari desain busbar (Bab 4–9) menuju bab-bab pemutus tenaga (Bab 10–12).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan efek pembatasan arus MCCB hulu padahal pemutus yang dipilih berjenis ACB Kategori B yang memang dirancang tidak membatasi arus demi tunda selektivitas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pemutus Tenaga MCCB (IEC 60947-2): Rating dan Mekanisme Trip</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas standar pemilihan Molded Case Circuit Breaker (MCCB) sebagai pemutus utama SDP dan outgoing utama MDP mengacu IEC 60947-2:2024.</p>

  <details>
  <summary><h3>A. Mengapa IEC 60947-2 dan Pembacaan Rating Tegangan/Arus MCCB</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembedaan parameter kelistrikan utama pada pelat nama MCCB dan kekeliruan umum dalam spesifikasi pengadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan makna U_e, U_i, U_imp, I_n, dan I_u serta alasan wajib mencantumkan IEC 60947-2 (bukan sekadar IEC 60947-1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan standar: IEC 60947-1 hanya memuat aturan umum, sedangkan persyaratan pengujian dan proteksi pemutus ada di IEC 60947-2.</li>
    <li>Perbedaan tegangan operasional pengenal (U_e), tegangan isolasi pengenal (U_i), dan tegangan ketahanan impuls (U_imp).</li>
    <li>Arti frame size (I_u / I_nm) vs arus trip pengenal (I_n) serta jumlah kutub (3P vs 4P).</li>
    <li>Keuntungan fitur isolasi (suitability for isolation) untuk keselamatan perawatan hilir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>U_e (tegangan kerja, V); U_i (tegangan isolasi, V, mis. 800 V); U_imp (ketahanan impuls petir/switching, kV, mis. 8 kV); I_n (arus pengenal, A); I_u (arus frame maksimum, A). Sumber: IEC 60947-2:2024.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa pembacaan datasheet MCCB: (1) pastikan klaim kepatuhan tertulis 'IEC 60947-2'; (2) verifikasi U_e ≥ tegangan sistem tertinggi (mis. 400/415 V AC); (3) pilih U_imp ≥ 6–8 kV untuk kategori tegangan lebih instalasi MDP/SDP; (4) pisahkan antara ukuran bingkai (mis. 250 A frame) dan setelan arus beban (mis. 160 A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua MCCB sama-sama diberi label '160 A', tetapi tipe A memiliki U_e = 415 V, U_i = 500 V, U_imp = 6 kV (frame 160 A), sedangkan tipe B memiliki U_e = 690 V, U_i = 800 V, U_imp = 8 kV (frame 250 A). Tipe B lebih tahan terhadap lonjakan tegangan transien di MDP. Latihan: Evaluasi datasheet satu MCCB 400 A dan catat nilai U_e, U_i, U_imp, I_n, dan I_u.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada MCCB sistem AC; pemutus tenaga MCB rumah tangga (IEC 60898-1) tidak dibahas mendalam di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka bahasan pemutus tenaga setelah Bab 7–9 menetapkan parameter hubung singkat sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui penawaran MCCB yang hanya mencantumkan 'Compliant to IEC 60947-1' tanpa menyertakan bagian produk IEC 60947-2.</p>

  </details>

  <details>
  <summary><h3>B. Kapasitas Pemutusan: I_cu vs I_cs dan Urutan Uji Standar</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan perbedaan krusial antara kapasitas pemutusan ultimit (I_cu) dan kapasitas pemutusan layanan (I_cs).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rasio I_cs/I_cu (50%, 75%, atau 100%) yang tepat berdasarkan tingkat kekritisan beban panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi I_cu (Ultimate Short-Circuit Breaking Capacity): urutan uji O − t − CO; setelah memutus arus I_cu, pemutus tidak diwajibkan tetap layak beroperasi penuh.</li>
    <li>Definisi I_cs (Service Short-Circuit Breaking Capacity): urutan uji O − t − CO − t − CO; setelah pengujian, pemutus wajib tetap mampu menghantarkan arus normal dan berfungsi aman.</li>
    <li>Nilai standar I_cs sebagai persentase I_cu: 25%, 50%, 75%, atau 100%.</li>
    <li>Aplikasi: fasilitas kritis (rumah sakit, data center, main feeder) lazim mensyaratkan I_cs = 100% I_cu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_cu (kA); I_cs (kA); O (buka/open); CO (tutup-buka/close-open); t (interval waktu uji). Sumber: IEC 60947-2:2024 Klausul 8.3.5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi: (1) pastikan I_cs ≥ I''_k lokasi untuk panel kritis agar pasca-gangguan dapat segera diuji dan dinormalkan; (2) untuk beban non-kritis, minimal I_cu ≥ I''_k dan I_cs direkomendasikan ≥ 75% I_cu; (3) perhatikan bahwa nilai I_cu selalu ditulis pada tegangan tertentu (mis. 50 kA pada 415 V vs hanya 10 kA pada 690 V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP memiliki I''_k = 28 kA pada 400 V. Kontraktor menawarkan MCCB dengan I_cu = 36 kA tetapi I_cs = 50% (18 kA). Jika gangguan 25 kA terjadi, MCCB tersebut memutus aman tetapi kemungkinan besar rusak internal dan harus diganti. Solusi: pilih model dengan I_cs = 100% I_cu (36 kA). Latihan: Bandingkan risiko operasional I_cs = 50% vs 100% pada main incoming SDP ruang operasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan konsep uji tipe pabrikan; bukan prosedur pengujian hubung singkat di lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari hasil I''_k Bab 7 dan mendasari seleksi ACB di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca angka I_cu tertinggi pada katalog (yang kadang tercatat pada 230 V) lalu menerapkannya pada jaringan 400 V.</p>

  </details>

  <details>
  <summary><h3>C. Unit Trip Termomagnetik (TMD/TMA) vs Elektronik (LSIG)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keandalan, presisi, dan kemampuan penyetelan kurva proteksi antara unit trip bimetal-magnetik dan mikroprosesor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis unit trip yang paling tepat sesuai kebutuhan selektivitas dan kestabilan suhu panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit trip termomagnetik (TMD tetap / TMA dapat disetel): elemen bimetal untuk beban lebih (L) dan kumparan solenoid untuk hubung singkat (I). Sensitif terhadap suhu ambien dalam panel.</li>
    <li>Unit trip elektronik (LSIG): pengaturan Long-time (I_r, t_r), Short-time (I_sd, t_sd), Instantaneous (I_i), dan Ground-fault (I_g, t_g) yang presisi.</li>
    <li>Penggunaan pengukuran True-RMS pada unit elektronik untuk menghindari nuisance tripping akibat harmonik beban non-linier.</li>
    <li>Integrasi komunikasi/monitoring daya pada unit elektronik modern (opsional pada MDP).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L (Long-time overload); S (Short-time delay); I (Instantaneous); G (Ground fault); I_r (arus setelan termal/beban lebih); I_sd (setelan tunda hubung singkat). Sumber: IEC 60947-2:2024; manual teknis ABB/Schneider/Siemens.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pemilihan: gunakan termomagnetik untuk feeder beban sederhana berarus kecil-menengah (16–250 A) di SDP; gunakan elektronik LSIG untuk incoming MDP atau feeder utama (≥250–400 A) ketika diperlukan koordinasi waktu selektif dengan pemutus hilir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah feeder 400 A menyuplai 6 unit SDP dengan beban dominan UPS. Penggantian MCCB termomagnetik ke unit elektronik True-RMS (LSIG) menghilangkan trip palsu dan memungkinkan pengaturan I_sd = 6×I_r dengan tunda t_sd = 0,1 s agar sinkron dengan MCCB hilir. Latihan: Petakan parameter L, S, I, dan G untuk proteksi feeder utama 630 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman komunikasi Modbus/BMS secara mendalam karena di luar cakupan buku desain dan proteksi panel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi teknik koordinasi kurva waktu-arus pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur setelan L (I_r) hingga lebih besar dari KHA kabel feeder yang dilindungi karena mengira ukuran frame MCCB adalah batas aman kabel.</p>

  </details>

  <details>
  <summary><h3>D. Derating Suhu Ambien dan Ketinggian Pemasangan MCCB</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan kapasitas arus kontinu MCCB saat dipasang rapat dalam panel tertutup bersuhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kurva derating suhu pabrikan untuk mencegah pemutus trip lebih awal pada beban normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu kalibrasi standar IEC 60947-2: biasanya 40 °C di udara bebas sekitar pemutus.</li>
    <li>Kenaikan suhu internal panel IP54 yang dapat mencapai 45–55 °C akibat rugi daya busbar dan pemutus tetangga (grouping factor).</li>
    <li>Perbedaan sensitivitas: unit trip termal bimetal mengalami derating signifikan (mis. MCCB 250 A turun ke ~225 A pada 55 °C), sedangkan unit elektronik lebih stabil namun tetap dibatasi suhu maksimum komponen.</li>
    <li>Ketinggian pemasangan (&gt;2.000 m dpl): penurunan kerapatan udara menurunkan daya pendinginan dan tegangan isolasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k_T (faktor derating suhu MCCB); suhu referensi 40 °C; ketinggian referensi ≤ 2.000 m dpl. Sumber: IEC 60947-2:2024; tabel derating pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi termal MCCB: (1) estimasi suhu udara lokal di dalam kompartemen MCCB (lihat Bab 16); (2) baca faktor derating suhu k_T pada lembar data tipe/frame spesifik; (3) pastikan I_n · k_T ≥ arus beban kontinu maksimum I_b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCCB termomagnetik 250 A (kalibrasi 40 °C) dipasang berjejer rapat dalam panel IP54 dengan suhu udara kompartemen 55 °C. Menurut kurva derating tipikal, kapasitas kontinu turun sekitar 10% (menjadi ~225 A). Bila beban aktual kontinu 235 A, pemutus akan sering trip! Solusi: perbaiki ventilasi atau naikkan ke frame 320/400 A. Latihan: Jelaskan perbedaan perilaku MCCB termomagnetik vs elektronik saat suhu panel naik dari 40 °C ke 50 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka persentase derating eksak selalu wajib merujuk kurva model pabrikan masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan derating suhu pemutus dengan perhitungan kenaikan suhu enklosur IEC TR 60890 pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jarak antar-MCCB (side-by-side clearance) sehingga panas buang pemutus sebelah kiri memicu trip dini pada pemutus sebelah kanan.</p>

  </details>

  <details>
  <summary><h3>E. Aksesori MCCB: Shunt Trip, UVT, Rotary Handle, dan Interlock Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi fungsi operasional dan keselamatan MCCB dalam sistem MDP/SDP gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih aksesori standar yang tepat untuk kebutuhan proteksi darurat, pengoperasian luar pintu, dan perpindahan sumber.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Shunt Trip (MX): kumparan pemutus jarak jauh yang bekerja ketika diberi tegangan kontrol (mis. sinyal alarm kebakaran/emergency stop).</li>
    <li>Undervoltage Release (UVT/MN): melepas pemutus secara otomatis ketika tegangan suplai turun di bawah batas (biasanya 35–70% U_n) untuk mencegah start tak terkendali saat listrik pulih.</li>
    <li>Extended rotary handle: mengoperasikan MCCB dari luar pintu panel dengan fitur door interlock (pintu tidak bisa dibuka saat posisi ON) dan gembok LOTO (padlockable OFF).</li>
    <li>Mechanical interlock dan plug-in/withdrawable kit untuk pemutus ganda (PLN-Genset / tie-breaker).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MX (shunt trip); MN/UVT (undervoltage release); OF/SD (kontak bantu status ON/OFF dan trip); LOTO (Lockout/Tagout). Sumber: IEC 60947-2:2024; manual aksesori MCCB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist spesifikasi aksesori: (1) pastikan tegangan koil MX/MN sesuai suplai kontrol (mis. 230 V AC atau 24 V DC); (2) wajibkan extended rotary handle dengan padlockable OFF pada panel utama agar memenuhi keselamatan kerja; (3) tambahkan mechanical interlock antar-incoming jika ada dua sumber listrik tanpa sinkronisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP melayani sistem ventilasi darurat kebakaran dan terhubung ke tombol Emergency Off gedung. Pemasangan shunt trip (MX) 230 V AC dengan kontak bantu status trip (SD) memungkinkan pemutusan otomatis dari ruang kontrol. Latihan: Tentukan aksesori minimum yang wajib dipasang pada incoming MCCB genset 630 A dan incoming PLN 630 A non-sinkron.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas aksesori elektrik-mekanis tingkat panel MDP/SDP; skema logika ATS otomatis berbasis PLC dibahas di rumpun Instalasi Industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fitur keselamatan pintu dan LOTO dengan standar tata letak panel di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang UVT pada panel utama beban darurat tanpa UPS kontrol sehingga pemutus selalu lepas saat terjadi kedip tegangan sesaat (voltage sag).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pemutus Tenaga ACB (Air Circuit Breaker): Konstruksi dan Aplikasi Arus Besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur, pemilihan, dan pengoperasian Air Circuit Breaker (ACB) sebagai pemutus utama panel MDP berarus tinggi (umumnya 630 A hingga 6.300 A) sesuai IEC 60947-2.</p>

  <details>
  <summary><h3>A. Perbedaan Arsitektural ACB vs MCCB dan Ambang Pemilihan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan perancang beralih dari MCCB ke ACB berdasarkan arus pengenal, nilai I_cw, dan kemudahan perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih secara rasional antara MCCB arus besar (800–1.600 A) vs ACB (800–6.300 A) untuk incoming MDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi ACB: rangka terbuka terisolasi dengan ruang pemadam busur (arc chute) yang dapat dilepas dan diservis, berbeda dari MCCB berwadah cetak tertutup (molded case).</li>
    <li>Keunggulan utama ACB: memiliki rating ketahanan waktu singkat (I_cw) tinggi (tipikal 50–100 kA selama 1 s) untuk mendukung selektivitas penuh Kategori B.</li>
    <li>Perbandingan area tumpang tindih 800–1.600 A: MCCB lebih kompak dan ekonomis; ACB dipilih untuk kemudahan perbaikan lapangan, siklus operasi tinggi, dan koordinasi waktu tunda.</li>
    <li>Umur mekanik dan elektrik ACB yang lebih panjang serta ketersediaan suku cadang ruang kontak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ACB (Air Circuit Breaker); arc chute (ruang pemadam busur); I_cw (arus tahan waktu singkat, kA/1 s); Kategori B (IEC 60947-2). Sumber: IEC 60947-2:2024; katalog ABB Emax 2 / Schneider MasterPact.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pemilihan incoming 800–1.600 A: pilih ACB bila (1) nilai I''_k tinggi dan membutuhkan tunda selektivitas waktu penuh dengan MCCB hilir, (2) aset memerlukan inspeksi kontak berkala dan keandalan servis jangka panjang, atau (3) panel berbentuk Form 3b/4b dengan draw-out isolation.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gedung rumah sakit dengan trafo 1.000 kVA (I_n ≈ 1.443 A) membutuhkan incoming 1.600 A. Walau MCCB 1.600 A lebih murah, pemilihan ACB 1.600 A (Kategori B, I_cw = 50 kA/1 s) memberikan selektivitas penuh terhadap semua MCCB outgoing sehingga satu gangguan lantai tidak memadamkan seluruh rumah sakit. Latihan: Bandingkan dimensi lebar kubikel dan umur mekanis antara satu MCCB 1.250 A vs ACB 1.250 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup ACB tegangan rendah hingga 1.000 V AC; VCB (Vacuum Circuit Breaker) tegangan menengah di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10 (MCCB) dan membuka fitur lanjut koordinasi pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih MCCB 1.600 A Kategori A sebagai incoming utama MDP hanya karena lebih murah tanpa memeriksa apakah koordinasi selektivitas waktu masih tercapai.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi Fixed Type vs Withdrawable (Draw-Out) Type</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keuntungan keselamatan isolasi fisik dan efisiensi biaya antara ACB terpasang tetap dan dapat ditarik keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu MDP memerlukan ACB withdrawable (dengan cradle/cassette) atau cukup fixed type.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fixed type: terpasang mati pada pelat/busbar; pemeliharaan menuntut pemadaman busbar utama dan pelepasan baut sambungan belakang.</li>
    <li>Withdrawable (draw-out) type: memiliki sasis tetap (cradle) dengan kontak tusuk (cluster contact) dan tiga posisi standar: Connected, Test, dan Disconnected.</li>
    <li>Posisi Test: sirkuit daya terputus fisik namun sirkuit kontrol dan uji trip tetap dapat diverifikasi dengan aman.</li>
    <li>Biaya tambahan, kedalaman lemari panel yang lebih besar, serta berat ekstra sasis withdrawable.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cradle/cassette (dudukan tetap ACB); posisi Connected/Test/Disconnected; racking handle (tuas engkol penarik); safety shutter (penutup otomatis kontak bertegangan). Sumber: IEC 60947-2:2024; manual instalasi ACB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan seleksi: pilih withdrawable untuk fasilitas kontinu (pabrik 24/7, data center, rumah sakit, bandara) di mana penggantian ACB harus berlangsung dalam hitungan menit tanpa membongkar busbar; pilih fixed type untuk instalasi dengan jadwal shutdown tahunan fleksibel dan ruang sempit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP 2.500 A di pabrik tekstil mengalami kerusakan koil/unit trip pada ACB utama. Dengan tipe withdrawable, unit rusak ditarik keluar ke posisi Disconnected dan diganti unit cadangan dalam 15 menit tanpa memotong suplai busbar bersama (bila sistem dual-incomer). Latihan: Sebutkan 3 fungsi keamanan safety shutter otomatis pada cradle ACB saat unit ditarik keluar.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan pilihan konstruksi mekanis ACB; rincian pengujian dielektrik cradle tercakup dalam uji rutin Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pemilihan Form 3b/4b (Bab 2) karena kompartemen withdrawable memudahkan pemeliharaan modular.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan ACB withdrawable ke dalam lemari panel berkedalaman kurang dari ruang bebas racking sehingga pintu tidak dapat ditutup saat posisi Test.</p>

  </details>

  <details>
  <summary><h3>C. Kapasitas I_cw, I_cm, dan Kurva Penyetelan LSIG pada ACB</h3></summary>
  <p><strong>Catatan:</strong> Membedah parameter tahan gangguan dan kemampuan konfigurasi kurva trip elektronik tingkat lanjut pada ACB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi nilai I_cw, I_cm (making capacity), dan menyetel parameter L, S, I, dan G ACB secara terkoordinasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>I_cm (Rated Short-Circuit Making Capacity): kemampuan ACB menutup tepat pada puncak gangguan asimetris pertama (berkaitan dengan I_cu dan faktor pengali n).</li>
    <li>Konfigurasi I_cw (umumnya 50–85 kA selama 1 s atau 3 s) yang memungkinkan pemutus 'menunggu' pemutus hilir bekerja lebih dulu.</li>
    <li>Penyetelan kurva S (short-time delay, mis. 0,1–0,4 s) dengan opsi kurva I²t ON vs OFF.</li>
    <li>Proteksi gangguan tanah (G/Ground Fault) internal melalui penjumlahan vektor arus CT 3 fasa (+ CT netral eksternal pada sistem 4-kawat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_cm (kA puncak); I_r, t_r (long-time); I_sd, t_sd (short-time); I_i (instantaneous); I_g, t_g (ground fault). Sumber: IEC 60947-2:2024; manual unit trip elektronik ACB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah awal penyetelan incoming ACB 2.000 A (beban 1.600 A): (1) I_r = 0,8–1,0 × I_n (sesuai KHA trafo/busbar); (2) tunda I_sd sedikit di atas arus start motor/penyulang terbesar dengan t_sd = 0,2–0,4 s; (3) pastikan I_i (atau DIN/MCR) diatur agar tidak memotong tunda selektivitas sebelum nilai I_cw terlampaui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Incoming ACB 2.500 A dengan I_cw = 65 kA (1 s) disetel I_r = 2.000 A, I_sd = 10 kA (t_sd = 0,3 s), dan fungsi I_i dinonaktifkan (OFF) selama I''_k lokasi (45 kA) masih di bawah I_cw (65 kA). Langkah ini menghasilkan selektivitas penuh terhadap semua MCCB di bawahnya. Latihan: Mengapa pada sistem 3-fasa 4-kawat wajib menambahkan CT netral eksternal agar fungsi G pada ACB tidak salah trip?</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas parameter utama unit trip ACB; pemodelan transien proteksi jaringan MV/trafo dibahas pada rumpun Sistem Proteksi dan Relai.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi basis teknis langsung bagi teknik koordinasi selektivitas pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan fungsi G (ground fault) aktif pada incoming ACB 4-kawat tanpa memasang CT netral eksternal sehingga beban 1-fasa normal terbaca sebagai arus bocor tanah.</p>

  </details>

  <details>
  <summary><h3>D. Motorized Charging, Koil Penutup/Pembuka, dan Zone Selective Interlocking (ZSI)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas fitur otomasi dasar dan keamanan internal ACB untuk operasi jarak jauh serta pemangkasan energi busur api.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pengawatan kontrol dasar koil closing/opening dan menjelaskan cara kerja sinyal ZSI antara ACB hulu dan pemutus hilir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme pengisian pegas (spring charging): manual tuas vs motor elektrik (M) untuk penutupan jarak jauh/otomatis.</li>
    <li>Tiga koil standar: Closing Coil (XF/CC), Opening/Shunt Trip Coil (MX/TC), dan Undervoltage Release (MN/UVR).</li>
    <li>Prinsip Zone Selective Interlocking (ZSI): pemutus hilir mengirim sinyal 'tahan/block' ke ACB hulu saat mendeteksi gangguan di zonanya.</li>
    <li>Manfaat ZSI: bila gangguan terjadi di busbar utama (tak ada sinyal dari hilir), ACB hulu trip cepat (~50 ms) tanpa menunggu t_sd penuh sehingga memangkas energi arc flash secara drastis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>XF (closing coil); MX (opening/shunt trip); M (spring charging motor); ZSI (Zone Selective Interlocking). Sumber: IEC 60947-2:2024; IEEE Std 1584 (referensi dampak waktu trip terhadap arc flash).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Logika kerja ZSI: (1) gangguan di outgoing SDP → outgoing mendeteksi dan mengirim sinyal interlock ke incoming → incoming menahan diri selama t_sd; (2) gangguan tepat di busbar MDP → tidak ada sinyal interlock dari outgoing → incoming memutus secepat mungkin pada mode unrestrained.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP memiliki tunda selektivitas 0,3 s untuk gangguan feeder. Dengan menambahkan kabel ZSI berpelindung antara incoming ACB dan 4 outgoing MCCB elektronik, gangguan langsung di busbar MDP diputus dalam 0,06 s alih-alih 0,3 s—menurunkan energi insiden busur api hingga lima kali lipat. Latihan: Gambarkan alur logika sinyal ZSI pada 1 ACB incoming dan 2 MCCB outgoing.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan konsep sinyal ZSI tingkat panel; perhitungan insiden energi arc flash (cal/cm²) dibahas khusus di rumpun K3 Kelistrikan dan Bahaya Arc Flash.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fitur kontrol ACB dengan mitigasi risiko keselamatan di Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung kabel sinyal ZSI menggunakan kabel tak berpelindung berdampingan paralel dengan busbar utama tanpa mempertimbangkan gangguan interferensi EMI.</p>

  </details>

  <details>
  <summary><h3>E. Pemeliharaan Ruang Busur (Arc Chute) dan Indikator Keausan Kontak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan inspeksi fisik utama yang menjaga kemampuan pemutusan ACB setelah bertahun-tahun beroperasi atau memutus gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas keausan kontak utama/busur dan langkah inspeksi aman arc chute pada saat pemadaman terjadwal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembersihan kerak karbon dan partikel tembaga di dalam kisi-kisi baja de-ion arc chute pasca-trip hubung singkat.</li>
    <li>Pemeriksaan visual indikator erosi kontak utama (contact wear indicator) yang tersedia di bagian depan sasis ACB.</li>
    <li>Pengukuran resistansi kontak (contact resistance / micro-ohm test) menggunakan DLRO untuk mendeteksi degradasi permukaan perak.</li>
    <li>Aturan penggantian wajib setelah pemutus mengalami gangguan besar mendekati I_cu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arc chute (bilik pemadam busur); DLRO (Digital Low Resistance Ohmmeter); erosi kontak; resistansi kontak (μΩ). Sumber: IEC 60947-2:2024; pedoman pemeliharaan pabrikan ACB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inspeksi berkala saat LOTO: (1) tarik ACB ke posisi Disconnected dan lepaskan arc chute; (2) periksa pelat splitter baja tidak meleleh atau retak; (3) bersihkan debu karbon dengan vakum kering/kain bebas serat (hindari udara tekan tinggi yang meniup debu konduktif ke elektronik); (4) catat nilai micro-ohm per fasa dan bandingkan dengan data komisioning awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah mengalami trip akibat hubung singkat 30 kA di MDP, ACB tampak masih dapat ditutup kembali. Inspeksi visual menunjukkan dua pelat arc chute hangus dan resistansi kontak fasa S naik 250% dibanding fasa R dan T. Pemutus dijadwalkan ganti komponen kontak sebelum dioperasikan penuh kembali. Latihan: Sebutkan 3 tanda visual yang mengharuskan penggantian arc chute.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup perawatan mekanik-listrik tingkat inspeksi panel; tidak mencakup perbaikan internal unit mikroprosesor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan operasional bagi program audit dan pemeliharaan preventif Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan semprotan pembersih kontak berminyak pada mekanisme pegas berpelumas khusus atau meniup debu karbon dengan kompresor udara ke ruang sirkuit elektronik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Koordinasi Proteksi, Kategori A/B, dan Selektivitas (IEC 60947-2)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi koordinasi antar-pemutus tenaga (hulu-hilir) agar hanya pemutus terdekat dengan titik gangguan yang trip, menjaga kontinuitas daya beban sehat.</p>

  <details>
  <summary><h3>A. Kategori Penggunaan A dan B serta Implikasi Koordinasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran koordinasi perangkat Kategori A (tanpa tunda sengaja) dan Kategori B (dengan tunda waktu sengaja dan I_cw).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kategori pemutus yang sesuai untuk setiap jenjang MDP dan SDP berdasarkan kebutuhan selektivitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Kategori A (IEC 60947-2): tidak dirancang memiliki penundaan waktu singkat yang disengaja untuk selektivitas hubung singkat; tidak memiliki rating I_cw selektivitas.</li>
    <li>Definisi Kategori B (IEC 60947-2): dirancang memiliki penundaan waktu singkat (short-time delay) yang disengaja dan dapat disetel, disertai rating I_cw teruji.</li>
    <li>Klarifikasi penting: Kategori A bukan berarti 'tidak bisa selektif sama sekali' — masih dapat mencapai selektivitas melalui pembatasan arus, energi I²t, atau perbedaan setelan arus.</li>
    <li>Kategori bukan peringkat mutu, melainkan klasifikasi tugas koordinasi dalam sistem proteksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kategori A; Kategori B; I_cw (arus tahan waktu singkat untuk selektivitas). Sumber: IEC 60947-2:2024 Klausul 4.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan arsitektur koordinasi: gunakan Kategori B pada incoming MDP atau titik pengumpul utama di mana gangguan satu feeder tidak boleh mematikan seluruh papan; gunakan Kategori A pada feeder cabang akhir yang menuntut pemutusan secepat mungkin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasang MCCB Kategori A sebagai incoming di atas 6 MCCB Kategori A yang identik seri dan ukurannya sering menyebabkan kedua pemutus trip bersamaan saat gangguan besar (non-selective). Mengganti incoming dengan pemutus Kategori B atau memeriksa tabel selektivitas energi pabrikan memulihkan keandalan. Latihan: Tentukan kategori paling tepat untuk incoming MDP 1.600 A, feeder SDP 400 A, dan cabang lampu 20 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada koordinasi LV sesuai IEC 60947-2; koordinasi relai arus lebih tegangan menengah (curve IEC 60255) berada di rumpun Sistem Proteksi dan Relai.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan definisi I_cw dari Bab 7 & 11 untuk membangun metode selektivitas pada Subbab 12.B–12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pemutus Kategori B memiliki kualitas manufaktur lebih tinggi daripada Kategori A sehingga selalu memasangnya di semua cabang kecil.</p>

  </details>

  <details>
  <summary><h3>B. Selektivitas Arus (Amperemetric) dan Selektivitas Waktu (Chronometric)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua metode koordinasi klasik menggunakan jarak ambang arus dan jeda waktu trip pada kurva waktu-arus (TCC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi rasio selektivitas arus dan menetapkan tangga waktu (time grading) antar-jenjang pemutus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selektivitas arus: mengandalkan rasio antara ambang trip magnetik/beban lebih hulu dan hilir; hanya efektif penuh hingga nilai arus gangguan tertentu (limit selektivitas I_s).</li>
    <li>Aturan praktis awal beban lebih: I_r,hulu ≥ 1,6 × I_r,hilir (atau cek langsung kurva TCC toleransi maksimum/minimum).</li>
    <li>Selektivitas waktu: menahan pemutus hulu (Kategori B) selama selang waktu Δt (umumnya 0,1–0,3 s) agar pemutus hilir sempat memutus gangguan terlebih dahulu.</li>
    <li>Batas atas selektivitas waktu: dibatasi oleh nilai I_cw pemutus hulu dan kekuatan termal busbar/kabel selama durasi penundaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TCC (Time-Current Characteristic Curve); I_s (batas arus selektivitas, kA); Δt (tangga jeda waktu, s). Sumber: IEC 60947-2:2024; IEC 60364-5-53.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengecekan TCC: (1) plot kurva trip maksimum (paling lambat) pemutus hilir dan kurva minimum (paling cepat) pemutus hulu pada grafik log-log; (2) pastikan kedua kurva tidak saling bersentuhan atau tumpang tindih pada rentang beban lebih dan tunda singkat; (3) catat margin jeda waktu minimum Δt ≥ 100 ms untuk pemutus elektronik presisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP menggunakan ACB Kategori B (t_sd = 0,3 s), SDP menggunakan MCCB elektronik (t_sd = 0,1 s), dan cabang akhir menggunakan MCB (trip instan &lt;0,02 s). Saat terjadi gangguan di cabang akhir, MCB memutus sebelum MCCB SDP maupun ACB MDP mencapai waktu tunda masing-masing. Latihan: Jelaskan mengapa penumpukan terlalu banyak jenjang tangga waktu (&gt;4 jenjang) membahayakan karena durasi gangguan hulu menjadi terlalu lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyediakan prinsip dasar pembacaan TCC; simulasi perangkat lunak ETAP/Ecodial penuh di luar cakupan teks ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metode utama sebelum melengkapi koordinasi gangguan sangat besar melalui selektivitas energi (Subbab 12.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan tangga waktu terlalu rapat (mis. Δt = 0,02 s) sehingga toleransi waktu pemutusan mekanis membuat pemutus hulu tetap ikut trip.</p>

  </details>

  <details>
  <summary><h3>C. Selektivitas Energi (I²t) dan Penggunaan Tabel Koordinasi Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana selektivitas melampaui batas arus magnetik melalui sifat pembatasan arus dinamik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca tabel selektivitas pabrikan untuk membedakan selektivitas parsial vs selektivitas total (full selectivity).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme selektivitas energi: ketika gangguan besar melampaui ambang instan kedua pemutus, kontak pemutus hilir terbuka sangat cepat dan membatasi energi I²t sehingga tidak cukup untuk membuka kait hulu.</li>
    <li>Perbedaan batas selektivitas parsial (T tertulis nilai I_s tertentu, mis. 20 kA) vs selektivitas total (T = total, hingga I_cu hilir).</li>
    <li>Mengapa selektivitas energi antar-pemutus hanya sah bila dibuktikan melalui uji fisik/tabel koordinasi resmi pabrikan.</li>
    <li>Keterbatasan pencampuran merek (mixed-brand): tidak ada jaminan selektivitas energi teruji bila menggabungkan MCCB merek A dan merek B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_s (limit selektivitas, kA); selektivitas total (T); energi let-through I²t (A²·s). Sumber: IEC 60947-2 Lampiran A; tabel koordinasi Schneider/ABB/Siemens.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi tabel: (1) temukan pasangan persis tipe pemutus hulu (upstream) dan hilir (downstream); (2) baca batas arus selektivitas I_s pada tegangan kerja proyek (mis. 400/415 V); (3) pastikan I_s ≥ I''_k maksimum pada titik gangguan di hilir agar tercapai selektivitas penuh di lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SDP ber-I''_k = 18 kA, pasangan MCCB hulu 250 A dan MCB hilir 32 A menurut tabel pabrikan memiliki batas selektivitas energi I_s = 25 kA. Karena 25 kA &gt; 18 kA, sistem mencapai selektivitas total tanpa perlu memakai pemutus Kategori B yang mahal. Latihan: Cari satu tabel koordinasi pabrikan untuk menentukan apakah pasangan MCCB 160 A dan MCB 16 A mencapai selektivitas total pada I''_k = 15 kA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel koordinasi bersifat spesifik per merek, seri, dan tegangan uji; jangan mengekstrapolasi angka antar-pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kurva I²t dari Bab 9.E dan menjadi pasangan pembanding bagi konsep cascading (Subbab 12.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua pemutus berbeda merek otomatis memiliki selektivitas energi karena rasio arus nominalnya ≥ 2:1.</p>

  </details>

  <details>
  <summary><h3>D. Cascading (Backup Protection) vs Selektivitas: Kapan Boleh Dipakai</h3></summary>
  <p><strong>Catatan:</strong> Membedakan teknik penghematan biaya cascading dari tujuan keandalan selektivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi syarat teknis dan konsekuensi operasional penggunaan cascading pada panel SDP beban non-kritis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi cascading (proteksi cadangan): menggunakan pemutus pembatas arus di hulu untuk memungkinkan pemutus hilir memiliki rating I_cu lebih rendah daripada I''_k lokasi.</li>
    <li>Prinsip kerja: saat gangguan besar melebihi kemampuan hilir, kedua pemutus (hulu dan hilir) bekerja bersama-sama membatasi dan memutus arus.</li>
    <li>Konsekuensi utama: cascading menghemat biaya perangkat hilir, tetapi mengorbankan selektivitas (beban sehat lain di bawah pemutus hulu ikut padam).</li>
    <li>Aturan wajib: hanya pasangan yang terdaftar resmi di tabel cascading pabrikan (IEC 60947-2 Lampiran A) yang diizinkan secara hukum/standar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cascading / backup protection; I_cu,enhanced (kapasitas pemutusan diperkuat bersama hulu). Sumber: IEC 60947-2:2024 Lampiran A; PUIL 2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat penerapan cascading yang sah: (1) pastikan tabel pabrikan menguji kombinasi seri-tipe pemutus hulu-hilir tersebut pada tegangan sistem; (2) pastikan beban tidak kritis (mis. dilarang untuk sirkuit darurat kebakaran, ICU rumah sakit, atau pusat data); (3) beri label peringatan pada panel SDP yang mengandalkan cascading agar tim pemeliharaan tidak mengganti pemutus hulu dengan merek lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah lantai perkantoran biasa memiliki I''_k = 20 kA. Menggunakan MCB 6 kA biasa langsung akan meledak jika ada hubung singkat. Dengan memanfaatkan MCCB pembatas arus 160 A (I_cu = 36 kA) di hulu yang teruji cascading hingga 25 kA, MCB 6 kA diizinkan dipakai — namun gangguan besar di satu stop kontak berisiko menjatuhkan MCCB lantai. Latihan: Tentukan apakah cascading boleh dipakai pada SDP ruang operasi rumah sakit.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi panel LV gedung; tidak membahas proteksi cadangan saluran transmisi.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan kontras operasional langsung terhadap selektivitas penuh di Subbab 12.B–12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti pemutus hulu yang rusak dengan merek berbeda pada panel yang didesain menggunakan skema cascading sehingga membatalkan perlindungan MCB hilir.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi Koordinasi Proteksi untuk Komisioning Panel</h3></summary>
  <p><strong>Catatan:</strong> Menyusun paket dokumentasi setelan proteksi yang jelas agar teknisi lapangan dapat menyetel dan memverifikasi MCCB/ACB secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat tabel jadwal setelan proteksi (protection setting schedule) lengkap untuk lampiran gambar kerja MDP/SDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen wajib jadwal setelan: tag perangkat (QF1, QF2, dst.), tipe/frame, I_n, I_cu/I_cs/I_cw, nilai dial L/S/I/G final, serta batas selektivitas.</li>
    <li>Penempelan label setelan final (sealed setting) pada penutup transparan unit trip setelah komisioning.</li>
    <li>Integrasi ringkasan TCC pada berkas as-built gedung untuk memudahkan audit atau penambahan beban baru di masa depan.</li>
    <li>Prosedur verifikasi setelan ulang setelah pemadaman gangguan atau penggantian pemutus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Protection setting schedule; tag IEC (mis. -Q1, -F1); kurva TCC gabungan. Sumber: IEC 60947-2:2024; praktik rekayasa MEP gedung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format tabel minimum: Kolom Tag | Fungsi | Tipe & Seri | In/Icu/Ics | Setelan Ir/tr | Setelan Isd/tsd | Setelan Ii | Catatan Selektivitas. Lampirkan catatan tanggal kalibrasi dan nama insinyur pengesah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi pemeliharaan mengganti dial I_r pada MCCB 400 A dari posisi 0,8 (320 A) ke 1,0 (400 A) karena mengira 'biar lebih awet', padahal kabel hilir hanya ber-KHA 350 A. Adanya tabel setelan bertanda tangan dan segel transparan pada dial mencegah perubahan tanpa izin tersebut. Latihan: Susun satu tabel jadwal setelan lengkap untuk 1 incoming ACB 1.000 A dan 3 outgoing MCCB (400 A, 250 A, 160 A).</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan struktur dokumentasi tingkat panel; prosedur uji injeksi sekunder (secondary injection test) dibahas singkat di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian Bab 10–12 (pemutus dan koordinasi) sebelum masuk ke sistem netral, PE, dan pewarnaan fasa pada Bab 13–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh dial penyetelan MCCB/ACB elektronik berada pada posisi default pabrik tanpa mencocokkannya dengan hasil studi koordinasi.</p>

  </details>


  <details>
  <summary><h3>F. Koordinasi Proteksi Arus Sisa (RCD/ELCB) Tipe AC, A, dan B di SDP</h3></summary>
  <p><strong>Catatan:</strong> Membahas integrasi selektivitas perangkat proteksi arus bocor tanah (RCCB/RCBO/relay earth leakage) di panel SDP terhadap beban elektronik modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tipe RCD (AC, A, F, atau B) dan menyusun selektivitas arus/waktu antara RCD induk (tipe S) dan RCD cabang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi tipe RCD sesuai bentuk arus sisa: Tipe AC (sinusoidal AC murni), Tipe A (AC + DC berdenyut dari penyearah 1-fasa), Tipe F (inverter 1-fasa), Tipe B (arus sisa DC halus dari UPS/EV charger/VFD 3-fasa).</li>
    <li>Pengertian selektivitas vertikal RCD: RCD hulu (tipe S / selective time-delayed) memiliki arus trip I_Δn,hulu ≥ 3 × I_Δn,hilir dan waktu tunda disengaja (mis. 130–500 ms).</li>
    <li>Mengapa memasang dua RCD 30 mA instan secara seri menyebabkan kedua-duanya trip bersamaan saat terjadi kebocoran arus.</li>
    <li>Penggunaan add-on earth leakage relay (CBCT + relay + shunt trip MCCB) untuk arus beban di atas 100–125 A di SDP.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RCD (Residual Current Device); I_Δn (arus sisa pengenal, mA); Tipe S (selektif tunda waktu); CBCT (Core Balance Current Transformer). Sumber: IEC 60947-2 Lampiran B (CBR); IEC 61008/61009; PUIL 2020 Bagian 4-41.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan koordinasi dua tingkat RCD: (1) tetapkan arus sisa cabang akhir 30 mA (proteksi sentuh langsung); (2) pasang RCD hulu di SDP berjenis Tipe S dengan rasio minimal 3× (mis. 100 mA atau 300 mA Tipe S) agar gangguan satu sirkit tidak memadamkan seluruh lantai; (3) pastikan tipe RCD cocok dengan profil beban elektronik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP melayani stop kontak umum (30 mA Tipe A) dan unit charger kendaraan listrik DC. Memasang RCD Tipe AC di hulu charger EV dapat mengalami kebutaan deteksi akibat arus bocor DC halus. Solusi: gunakan Tipe B (atau Tipe A + RDC-DD 6 mA) di cabang EV serta Tipe S 300 mA di incoming SDP. Latihan: Rancang kombinasi arus trip (I_Δn) dan tunda waktu agar dua jenjang RCD pada SDP gedung perkantoran bersifat selektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas koordinasi RCD/CBCT di tingkat panel SDP; detail desain instalasi charger EV penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi skema selektivitas arus/waktu/energi Bab 12 dan memperkuat keselamatan pemutusan gangguan tanah dari Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dua RCD 30 mA tanpa tunda waktu secara berurutan pada feeder SDP dan cabang stop kontak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Sistem Busbar Netral, Pembumian (PE/PEN), dan Arus Harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konfigurasi pengawatan pembumian TN-S, TN-C-S, dan TT di dalam MDP/SDP, pemisahan netral-PE, ikatan ekuipotensial, serta dampak arus harmonik terhadap busbar netral.</p>

  <details>
  <summary><h3>A. Konfigurasi TN-S, TN-C-S, dan TT pada Busbar Netral dan PE MDP</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tata letak penyambungan fisik busbar Netral (N), PE, dan titik ikatan N-PE (bonding jumper) di panel induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan susunan jembatan N-PE pada MDP untuk sistem TN-S, TN-C-S, dan TT tanpa menciptakan arus balik liar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem TN-S: konduktor N dan PE terpisah sejak sekunder transformator hingga seluruh SDP hilir; busbar N diisolasi penuh dari sasis panel.</li>
    <li>Sistem TN-C-S: penggabungan PEN hanya terjadi di hulu (trafo ke MDP), lalu dipisah menjadi N dan PE tepat satu kali di MDP (removable link N-PE); dilarang menyambung ulang N dan PE di SDP hilir!</li>
    <li>Sistem TT: netral trafo dibumikan terpisah dari pembumian lokal instalasi (busbar PE gedung); menuntut proteksi RCD karena impedansi loop tanah tinggi.</li>
    <li>Bahaya arus bocor/sirkulasi jika N dan PE terikat di lebih dari satu titik pada gedung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TN-S, TN-C-S, TT (klasifikasi IEC 60364-1 / PUIL 2020); N (busbar netral terisolasi); PE (busbar proteksi terikat bodi panel); N-PE link (tautan dapat dilepas untuk uji isolasi). Sumber: PUIL 2020 Bagian 3-312 & 4-41; IEC 60364-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tata letak fisik MDP: (1) pastikan busbar N selalu terpasang di atas isolator (insulated from chassis); (2) pasang busbar PE langsung terikat ke kerangka baja utama (bonded to frame); (3) jika sistem TN-C-S, pasang satu pelat tautan (link) berlabel jelas antara N dan PE yang dapat dilepas saat pengukuran resistansi isolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SDP lantai 2 sistem TN-S, kontraktor menghubungkan busbar N ke rangka panel menggunakan kabel hijau-kuning. Akibatnya, sebagian arus balik beban normal mengalir lewat struktur baja gedung dan kabel PE, memicu interferensi data serta trip palsu RCD. Latihan: Gambarkan skema busbar N, PE, dan tautan N-PE pada MDP 400 V sistem TN-C-S vs TT.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada arsitektur internal MDP/SDP; desain grid elektroda tanah luar gedung berada di rumpun Pembumian dan Proteksi Petir.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan ukuran konduktor PE Bab 9.C dan mendahului standar warna N/PE/PEN di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan busbar netral (N) ke busbar pembumian (PE) di dalam setiap SDP cabang pada sistem TN-S.</p>

  </details>

  <details>
  <summary><h3>B. Isolasi Busbar Netral dan Pertimbangan Pemutus 3P vs 4P</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan konduktor netral wajib ikut diputus oleh MCCB/ACB 4 kutub (4P) dan kapan cukup 3 kutub (3P).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pemutus 3P vs 4P pada MDP/SDP terutama untuk sistem dual-source (PLN-Genset), TT, dan pemeliharaan aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan busbar netral harus selalu dipasang di atas isolator (seperti fasa), karena netral tetap membawa arus beban dan dapat bertegangan saat gangguan atau netral putus.</li>
    <li>Sistem PLN + Genset (non-sinkron): wajib memakai pemutus 4P pada changeover agar netral kedua sumber tidak terhubung paralel membentuk jalur arus sirkulasi tanah.</li>
    <li>Sistem TT dan isolasi pemeliharaan: pemutusan netral wajib disediakan untuk menjamin isolasi penuh (full isolation) selama servis.</li>
    <li>Bahaya netral terputus sendiri tanpa memutus fasa: dilarang memasang sekring tunggal atau MCB 1P pada konduktor netral.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>3P (tiga kutub fasa); 4P (tiga fasa + netral, dengan varian 4P3t atau 4P4t proteksi netral); open neutral hazard. Sumber: PUIL 2020 Bagian 5-53; IEC 60364-5-53.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist keputusan 3P vs 4P: (1) sistem TT → wajib 4P; (2) dua sumber PLN-Genset dengan N-PE terhubung masing-masing → wajib 4P; (3) sistem TN-S satu sumber dengan busbar N kontinu utuh → 3P diperbolehkan (kecuali jika ada bahaya netral berlebih harmonik yang menuntut proteksi netral 4P4t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP menerima suplai PLN dan genset 500 kVA menggunakan pemutus 3P dengan busbar netral disatukan langsung. Timbul arus sirkulasi netral melalui bumi dan gangguan trip palsu pada proteksi ground fault genset. Penggantian ke ACB/MCCB 4P menyelesaikan masalah tersebut. Latihan: Mengapa netral pada pemutus 4P untuk sistem beban 1-fasa kadang dirancang 'early make, late break'?</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemilihan kutub pemutus di MDP/SDP; skema kontrol transfer ATS dibahas di rumpun Instalasi Industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip isolasi busbar netral (Subbab 13.A) ke pemilihan pemutus di Bab 10–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sekring tunggal pada jalur kabel netral untuk 'proteksi beban lebih', yang justru memicu lonjakan tegangan 380 V pada beban 1-fasa ketika sekring putus.</p>

  </details>

  <details>
  <summary><h3>C. Ikatan Ekuipotensial Pintu Panel, Rangka, dan Kompartemen</h3></summary>
  <p><strong>Catatan:</strong> Menjamin seluruh bagian logam terbuka pada panel berada pada potensial bumi yang sama dan aman disentuh saat gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang koneksi jumper pembumian pintu panel, pelat mounting, dan partisi logam sesuai IEC 61439-1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pintu panel berengsel yang dicat powder coating tidak boleh diandalkan sebagai jalur konduktor PE tanpa kabel jumper fleksibel.</li>
    <li>Pemilihan kabel jumper fleksibel hijau-kuning (atau copper braid) dengan luas penampang yang sesuai terhadap perangkat yang dipasang di pintu (power meter, lampu indikator, selector switch).</li>
    <li>Penggunaan ring bergerigi bintang (star/serrated lock washer) untuk menembus lapisan cat pada stud grounding pintu dan bodi.</li>
    <li>Batas verifikasi kontinuitas sirkuit proteksi IEC 61439-1: resistansi kurang dari 0,1 Ω antara bagian konduktif terbuka dan terminal PE utama. Sumber: IEC 61439-1:2020 Klausul 10.5.2; SNI 0225:2020 (PUIL 2020) Bagian 5-54.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ikatan ekuipotensial (equipotential bonding); copper braid strap; serrated washer; uji kontinuitas kurang dari 0,1 Ω. Sumber: IEC 61439-1:2020 Klausul 10.5.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perakitan bonding pintu: (1) gunakan stud las khusus grounding pada pintu dan bodi; (2) kerok sedikit lapisan cat di bawah ring atau gunakan washer bergerigi khusus; (3) pasang jumper fleksibel dengan loop tekuk secukupnya agar tidak patah akibat gerakan buka-tutup pintu berulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah power meter di pintu panel SDP mengalami korsleting internal fasa-ke-bodi. Karena pintu tidak diberi kabel jumper PE dan engsel tertutup cat, seluruh pintu panel menjadi bertegangan 230 V terhadap lantai. Latihan: Tentukan ukuran minimum kabel jumper pintu panel bila hanya terpasang lampu indikator 230 V yang diproteksi MCB 6 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup ikatan ekuipotensial internal panel; sistem bonding antar-pipa gedung berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke langkah uji rutin kontinuitas PE pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang baut bonding pintu hanya ke pelat akrilik atau sekrup self-tapping tipis ke tepi pintu yang berlapis cat tebal.</p>

  </details>

  <details>
  <summary><h3>D. Desain Busbar Netral untuk Beban Non-Linier dan Harmonik Orde Ketiga</h3></summary>
  <p><strong>Catatan:</strong> Memperdalam strategi pengukuran dan dimensi busbar netral pada fasilitas modern berbeban harmonik tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi rasio I_N/I_fasa pada panel dengan dominasi beban LED/IT/UPS dan menentukan apakah netral 200% diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme penjumlahan vektor arus harmonik orde 3, 9, 15 (zero-sequence harmonics) di busbar netral.</li>
    <li>Kondisi di mana arus netral dapat mencapai hingga √3 (1,73×) kali arus fasa RMS pada beban 1-fasa switching power supply berat.</li>
    <li>Kewajiban pengawasan suhu dan proteksi arus lebih netral (setelan sensor CT netral pada unit trip 4P) jika I_N melebihi kapasitas fasa.</li>
    <li>Pentingnya menyertakan ruang busbar netral yang memadai sejak awal layout panel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Zero-sequence harmonics (h = 3, 9, 15...); I_N/I_L (rasio arus netral terhadap fasa); faktor k-rating (konteks trafo hilir). Sumber: IEEE Std 519; IEC 60364-5-52 Annex E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan ukuran busbar netral menurut kandungan harmonik orde ke-3 (TH_3): jika TH_3 &lt; 15% → netral 100% (atau 50% untuk beban murni motor); jika 15% ≤ TH_3 ≤ 33% → netral 100% dengan proteksi termal; jika TH_3 &gt; 33% → pertimbangkan perbesaran netral hingga 150–200%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP lantai ruang komputer di gedung perkantoran memiliki arus fasa 150 A dengan kandungan harmonik ke-3 sebesar 45%. Estimasi arus harmonik netral ≈ 3 × 0,45 × 150 A = 202,5 A; total RMS netral melampaui arus fasa. Busbar netral diperbesar menjadi 200% atau dilengkapi filter harmonik pasif/aktif. Latihan: Mengapa trafo distribusi Δ-Y di hulu menyerap arus harmonik orde ke-3 dalam belitan delta namun tetap membebani busbar netral sisi sekunder Y?</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas dampak termal pada busbar netral MDP/SDP; perancangan filter harmonik aktif berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep awal dari Bab 5.E dan terhubung ke manajemen kenaikan suhu pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tang ampere rata-rata (non True-RMS) untuk mengukur arus netral beban elektronik sehingga menghasilkan pembacaan yang jauh di bawah arus panas sebenarnya.</p>

  </details>

  <details>
  <summary><h3>E. Jalur Pengkabelan PE ke Terminal Eksternal dan Bar Pembumian Bersama</h3></summary>
  <p><strong>Catatan:</strong> Menata kerapian, aksesibilitas, dan keandalan terminasi kabel PE masuk/keluar di bagian dasar atau samping panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tata letak busbar PE utama yang memudahkan pengujian lepas-sambung tanpa mengganggu jalur fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan standar busbar PE: sepanjang dasar kubikel (horizontal earth bar) yang menyatukan seluruh seksi panel MDP secara berkesinambungan.</li>
    <li>Satu baut/lug untuk satu kabel PE keluar (hindari menumpuk banyak kabel berbeda ukuran di satu baut).</li>
    <li>Penyediaan pelat tautan uji (disconnecting link) menuju elektroda bumi utama untuk memudahkan pengukuran resistansi pentanahan berkala.</li>
    <li>Pemberian label alfanumerik dan simbol bumi (IEC 60417-5019) secara permanen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MET (Main Earthing Terminal); horizontal earth bar; simbol bumi protektif. Sumber: PUIL 2020 Bagian 5-54; IEC 61439-1:2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist tata letak bar PE: (1) pastikan jarak tinggi dari lantai cukup untuk memasukkan kunci torsi dan lug kabel; (2) sambungkan seksi busbar PE antar-kubikel MDP memakai pelat sambung ber-2 baut; (3) pastikan warna dan simbol jelas di dekat terminal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lima kabel grounding cabang (10 mm², 16 mm², 35 mm², 70 mm², 95 mm²) ditumpuk pada satu baut M10 di busbar PE. Saat inspeksi, kabel kecil 10 mm² terlepas karena tekanan jepit tidak merata. Perbaikan: sediakan lubang baut individual untuk tiap kabel dengan ukuran baut sesuai lug. Latihan: Gambarkan susunan horizontal earth bar sepanjang 3 kubikel MDP yang saling terkoneksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penataan busbar PE internal panel; metode uji 3-kutub elektroda tanah luar gedung berada di rumpun Pembumian.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek pembumian Bab 13 sebelum memasuki aturan identifikasi warna konduktor Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan busbar PE di belakang busbar fasa utama sehingga teknisi harus menjangkau dekat bagian bertegangan saat melakukan terminasi grounding.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pewarnaan Fasa dan Identifikasi Konduktor (R-S-T-N-PE)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas standar identifikasi warna konduktor dan busbar R-S-T-N-PE mengacu PUIL 2020/2011, perbandingan transisi dari PUIL 2000, harmonisasi IEC 60445, serta aturan penandaan alfanumerik terminal.</p>

  <details>
  <summary><h3>A. Evolusi Warna Fasa Indonesia: PUIL 2000 vs PUIL 2011/2020</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan perubahan historis kode warna kabel fasa di Indonesia yang sering menimbulkan salah paham pada renovasi panel lama dan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan secara tepat kode warna fasa L1/R, L2/S, L3/T, N, dan PE antara PUIL 2000 dan PUIL 2011/2020.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PUIL 2000 (SNI 04-0225-2000): L1/R = Merah, L2/S = Kuning, L3/T = Hitam, N = Biru, PE = Hijau-Kuning.</li>
    <li>PUIL 2011 & PUIL 2020 (harmonisasi IEC): L1/R = Hitam, L2/S = Cokelat, L3/T = Abu-abu, N = Biru, PE = Hijau-Kuning.</li>
    <li>Perbandingan terhadap urutan umum IEC 60445/CENELEC (Eropa/UK): L1 = Cokelat, L2 = Hitam, L3 = Abu-abu, N = Biru, PE = Hijau-Kuning — penting saat menerima panel/mesin impor.</li>
    <li>Aturan keselamatan mutlak: jangan pernah berasumsi fungsi kabel hanya dari warna insulasi di instalasi lama atau campuran; selalu verifikasi dengan alat ukur tegangan/penguji urutan fasa!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L1/R, L2/S, L3/T (konduktor fasa); N (netral); PE (pembumian proteksi). Sumber: BSN SNI 0225:2020 (PUIL 2020); PUIL 2011; PUIL 2000; IEC 60445:2021.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi instalasi campuran (renovasi gedung lama): (1) identifikasi edisi PUIL yang berlaku saat panel lama dibangun; (2) ukur tegangan fasa-netral dan urutan fasa (phase sequence meter) sebelum penyambungan; (3) pasang selongsong/label alfanumerik (L1/L2/L3) dan keterangan skema warna di pintu dalam panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi menghubungkan kabel baru berstandar PUIL 2020 (Hitam-Cokelat-Abu-abu) ke panel lama berstandar PUIL 2000 (Merah-Kuning-Hitam). Warna hitam pada instalasi lama adalah fasa L3/T, sedangkan pada kabel baru adalah fasa L1/R! Kesalahan penyambungan tanpa label membalik urutan fasa. Latihan: Susun tabel perbandingan 5 kolom (Konduktor | PUIL 2000 | PUIL 2011/2020 | IEC 60445/CENELEC | Catatan Risiko).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sistem AC 3-fasa 400/230 V di Indonesia dan pembanding IEC; kode warna Amerika Utara (NEC) hanya disinggung sebagai kewaspadaan peralatan impor.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan dokumen regulasi PUIL 2020 (Bab 1.D) dan diterapkan pada pelabelan busbar/kabel (Subbab 14.C–14.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua kabel berwarna hitam di panel gedung pasti adalah fasa yang sama tanpa mengecek apakah itu L1 (PUIL 2020), L2 (IEC/Eropa), L3 (PUIL 2000), atau bahkan netral lama (UK pra-2004).</p>

  </details>

  <details>
  <summary><h3>B. Warna Eksklusif Netral (Biru), PE (Hijau-Kuning), dan Penandaan PEN</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan larangan mutlak penyalahgunaan warna biru dan hijau-kuning agar tidak memicu bahaya kejut listrik fatal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan identifikasi eksklusif konduktor N, PE, dan PEN sesuai IEC 60445 dan PUIL 2020.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Warna hijau-kuning (belang spiral sepanjang konduktor) hanya boleh digunakan untuk konduktor proteksi (PE) atau PEN; dilarang keras dipakai sebagai konduktor fasa, netral, atau kontrol.</li>
    <li>Warna hijau polos atau kuning polos sebaiknya dihindari bila berpotensi tertukar dengan hijau-kuning.</li>
    <li>Warna biru (light blue/biru muda) khusus untuk konduktor netral (N) bila netral tersedia dalam sirkit.</li>
    <li>Penandaan PEN (sistem TN-C): isolasi biru di seluruh panjang dengan penandaan hijau-kuning pada kedua ujung terminasinya (atau sebaliknya sesuai standar nasional).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hijau-kuning (bicolor PE eksklusif); biru muda (N); PEN (Protective Earth and Neutral). Sumber: IEC 60445:2021; PUIL 2020 Bagian 5-51.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist audit warna pengawatan: (1) pastikan nihil kabel hijau-kuning terhubung ke terminal L1/L2/L3 pemutus; (2) periksa jika ada kabel multi-inti tanpa warna biru dipakai sebagai netral (wajib diberi selongsong/label biru di setiap titik terminasi); (3) tandai ujung konduktor PEN secara permanen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam panel SDP ditemukan kabel NYY 4 inti yang kawat hijau-kuningnya dipakai sebagai fasa L3 untuk menghemat kabel 5 inti. Kondisi ini adalah pelanggaran keselamatan fatal karena teknisi pemeliharaan dapat menganggap kawat tersebut terbumi. Latihan: Jelaskan cara menandai kedua ujung kabel berisolasi hitam agar sah berfungsi sebagai konduktor netral sementara pada panel uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan warna eksklusif berlaku untuk konduktor daya AC; pengawatan kontrol internal tegangan rendah mengikuti konvensi tersendiri (Subbab 14.E).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung langsung keselamatan proteksi PE pada Bab 13 dan audit kepatuhan Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai isolasi lakban warna hijau-kuning tipis yang mudah lepas di ujung kabel fasa, atau menggunakan kabel biru sebagai fasa switched-live tanpa selongsong penanda ulang.</p>

  </details>

  <details>
  <summary><h3>C. Identifikasi Busbar Utama: Cat, Heat-Shrink Sleeve, dan Label Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kode warna fasa dan pelabelan yang tahan panas serta mudah dilihat pada batang busbar tembaga maupun aluminium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode penandaan warna busbar yang memenuhi syarat termal, keawetan, dan peningkatan radiasi panas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilihan penandaan busbar: selongsong heat-shrink warna sepanjang batang, pita penanda tahan panas pada tiap segmen, atau cat epoksi matte sesuai warna fasa.</li>
    <li>Catatan penting untuk area sambungan baut (joint area): wajib tetap telanjang/berlapis timah/perak tanpa cat atau selongsong yang terjepit di bawah lug.</li>
    <li>Penambahan label alfanumerik permanen (L1/R, L2/S, L3/T, N, PE) dari bahan akrilik/plastik tahan panas (grafir) agar tetap terbaca oleh teknisi buta warna.</li>
    <li>Kewajiban dokumentasi skema warna yang dipakai pada panel bila proyek menggunakan penandaan warna lokal lama (R=Merah, S=Kuning, T=Hitam).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Heat-shrink busbar sleeve (selongsong penyusut panas); label alfanumerik L1/L2/L3 (IEC 60445); area kontak bersih (bare joint zone). Sumber: IEC 61439-1:2020 Klausul 10.2.7; PUIL 2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aplikasi selongsong/penanda busbar: (1) pastikan rating suhu selongsong ≥ 105–125 °C; (2) beri jarak bebas yang bersih di sekeliling lubang baut sambungan agar selongsong tidak masuk ke bidang jepit listrik; (3) tempelkan label teks L1/L2/L3/N/PE di titik strategis setiap kubikel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel builder mengecat seluruh permukaan busbar hingga masuk ke area bidang kontak sambungan baut. Lapisan cat bertindak sebagai isolator parsial yang memicu panas berlebih (118 °C) di sambungan. Perbaikan: bersihkan area kontak dengan masking tape sebelum pengecatan. Latihan: Mengapa label teks L1/L2/L3 tetap diwajibkan meskipun busbar sudah diberi selongsong warna berbeda?</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penandaan busbar di dalam panel; kode warna busduct pra-pabrik mengikuti pabrikan masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aspek emisivitas termal finishing (Bab 4.D) dengan keterbacaan perawatan dan inspeksi (Bab 18 & 20).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan lakban PVC listrik biasa (batas suhu rendah ~80 °C) sebagai penanda fasa busbar MDP yang cepat mengering, mengelupas, dan jatuh ke dalam kontak pemutus.</p>

  </details>

  <details>
  <summary><h3>D. Penandaan Urutan Fasa dan Verifikasi Putaran Motor/Beban</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan mekanis peralatan hilir akibat tertukarnya urutan fasa R-S-T saat perakitan atau penyambungan feeder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan penataan posisi spasial fasa (kiri-ke-kanan, atas-ke-bawah, depan-ke-belakang) serta metode verifikasi urutan fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi tata letak spasial standar (IEC 61439 / praktik industri): dari depan ke belakang = L1-L2-L3; dari kiri ke kanan = L1-L2-L3; dari atas ke bawah = L1-L2-L3.</li>
    <li>Posisi standar busbar N dan PE: biasanya diletakkan di bagian bawah/paling kanan atau paling dekat bagian belakang sesuai rancangan kubikel.</li>
    <li>Verifikasi sebelum energisasi penuh menggunakan alat phase sequence indicator (urutan positif L1-L2-L3).</li>
    <li>Dampak kesalahan urutan fasa: pompa hydrant/chiller berputar terbalik, kompresor rusak, dan alarm relay proteksi urutan fasa (phase sequence relay) trip.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan fasa positif (clockwise/L1-L2-L3); phase sequence meter; tata letak spasial busbar. Sumber: IEC 60445:2021; PUIL 2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan urutan fasa: (1) pastikan urutan L1-L2-L3 konsisten sepanjang busbar utama hingga terminal masuk/keluar setiap MCCB; (2) sebelum mengoperasikan beban 3-fasa sensitif, ukur urutan fasa pada sisi keluaran incoming dan outgoing menggunakan phase rotation tester; (3) catat hasil di formulir SAT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar SDP disusun L1-L2-L3 dari atas ke bawah, tetapi teknisi menyambungkan kabel masuk terbalik menjadi L3-L2-L1 karena terburu-buru. Saat gedung dinyalakan, pompa air bersih berputar terbalik dan tidak menghasilkan tekanan. Latihan: Tentukan urutan fasa yang benar pada terminal incoming ACB bila busbar vertikal dipasang dari kiri ke kanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas urutan fasa pada MDP/SDP gedung; sinkronisasi paralel dua generator (phase angle) di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian wajib dari daftar periksa komisioning (SAT) pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyilangkan kabel fasa secara fisik di balik pelat belakang panel agar cepat terpasang tanpa memperbarui gambar as-built.</p>

  </details>

  <details>
  <summary><h3>E. Pengkodean Warna dan Ferrule untuk Pengkabelan Kontrol & Pengukuran Internal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kerapian, kemudahan troubleshooting, dan pembedaan cepat antara kabel daya, arus CT, tegangan kontrol AC, dan DC di dalam panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan skema warna dan penomoran ferrule standar (mis. IEC 60204-1 sebagai referensi praktis) pada rangkaian sekunder MDP/SDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan praktis rangkaian sekunder panel: hitam (sirkuit daya/pengukuran tegangan), merah (kontrol AC, mis. 230 V AC), biru gelap/tua (kontrol DC, mis. 24 V DC), oranye (sirkuit eksternal yang tetap bertegangan meski sakelar utama OFF).</li>
    <li>Aturan penomoran kabel (wire marker/ferrule) berbasis skema pengawatan (schematic reference): wajib di kedua ujung setiap kawat.</li>
    <li>Perbedaan penggunaan CT sekunder (umumnya kabel ukuran ≥ 2,5 mm² fleksibel) dan pengaman shorting block pada terminal CT.</li>
    <li>Menghindari warna hijau/kuning untuk kabel kontrol agar tidak tertukar dengan PE.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ferrule (selongsong ujung kabel crimped); wire marker; shorting terminal CT; IEC 60204-1 (referensi warna kontrol). Sumber: IEC 60204-1 Klausul 13.2; praktik perakitan panel MDP/SDP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pelabelan kontrol: (1) tetapkan skema warna tunggal pada dokumen legenda panel dan patuhi di seluruh kubikel; (2) cetak ferrule permanen pada kedua ujung kabel sesuai nomor terminal/node pada diagram skematik; (3) beri label peringatan kuning-oranye pada kabel dari sumber eksternal yang tetap aktif saat main breaker OFF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di pintu panel MDP terdapat kabel 230 V AC untuk lampu indikator yang berasal dari sisi hulu ACB (before main breaker) namun diberi warna hitam biasa seperti kabel kontrol lokal. Teknisi yang mematikan ACB utama mengira seluruh panel mati dan berisiko tersengat. Penggunaan warna oranye + label peringatan mencegah kecelakaan tersebut. Latihan: Susun legenda kode warna 5 baris untuk kabel internal satu panel MDP dengan kontrol 24 V DC, 230 V AC, CT, dan daya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pengkabelan sekunder pengukuran/kontrol dasar di MDP/SDP; pengawatan I/O panel PLC dibahas di rumpun Instalasi Industri.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung langsung kerapian perakitan dan terminasi Bab 17 serta tata letak gambar skematik Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kabel sekunder di dalam duct panel tanpa ferrule bernomor sehingga troubleshooting membutuhkan penelusuran fisik satu per satu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Jarak Bebas (Clearance), Jarak Rambat (Creepage), dan Isolasi (IEC 60664-1)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persyaratan jarak listrik minimum di udara dan sepanjang permukaan isolator untuk mencegah loncatan busur api (flashover) serta kebocoran arus permukaan (tracking) dalam panel.</p>

  <details>
  <summary><h3>A. Definisi Jarak Bebas (Clearance) vs Jarak Rambat (Creepage)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jalur terpendek melalui udara dari jalur terpendek mengikuti kontur permukaan isolator di antara dua bagian bertegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur dan memverifikasi jarak clearance dan creepage pada busbar, isolator bergerigi, dan terminal pemutus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak bebas (clearance): jarak terpendek di udara bebas antara dua bagian konduktif atau antara bagian konduktif dan pelat terbumi.</li>
    <li>Jarak rambat (creepage): jarak terpendek sepanjang permukaan material insulasi padat antara dua bagian konduktif.</li>
    <li>Mengapa isolator busbar memiliki sirip/lekukan (ribs/sheds): memperpanjang jalur rambat creepage tanpa menambah tinggi fisik isolator.</li>
    <li>Kegagalan akibat clearance kurang (loncatan impuls petir/switching) vs kegagalan akibat creepage kurang (pelacakan arus/carbon tracking karena debu lembap).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Clearance (d_cl, mm); creepage distance (d_cr, mm); flashover; tracking. Sumber: IEC 60664-1:2020; IEC 61439-1:2020 Klausul 8.3 & Tabel 1–2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inspeksi jarak: (1) identifikasi pasangan titik paling kritis (fasa-ke-fasa, fasa-ke-netral, fasa-ke-bumi/pintu/sekat logam); (2) ukur garis lurus terdekat melalui udara (clearance); (3) ukur panjang mengikuti seluruh lekukan permukaan isolator (creepage); (4) bandingkan terhadap batas minimum sesuai U_imp, U_i, tingkat polusi, dan CTI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarak udara antar-busbar fasa R dan S adalah 20 mm, namun keduanya dipasang di atas pelat insulasi datar tanpa sirip. Akibat debu lembap menempel pada permukaan datar, arus bocor menelusuri permukaan pelat tersebut (tracking) dan memicu kebakaran kecil. Pemasangan alur/sirip memperpanjang creepage menjadi &gt;32 mm. Latihan: Gambarkan sketsa perbandingan jalur clearance dan creepage pada isolator busbar bersirip.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup panel LV hingga 1.000 V AC; jarak isolasi gardu induk tegangan tinggi (IEC 60071) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan ketahanan material insulasi (Bab 3.D) dengan dimensi tata letak busbar (Bab 6 & 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak antar-baut busbar di permukaan luar lalu mengabaikan baut menonjol di sisi belakang yang justru memperpendek clearance ke pelat rangka baja.</p>

  </details>

  <details>
  <summary><h3>B. Tegangan Impuls Pengenal (U_imp) dan Kategori Tegangan Lebih (OVC)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan lokasi instalasi panel terhadap kebutuhan ketahanan lonjakan tegangan impuls dan jarak clearance minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kategori tegangan lebih (OVC I–IV), nilai U_imp, dan clearance minimum untuk MDP vs SDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kategori Tegangan Lebih (Overvoltage Category / OVC): OVC IV (titik masuk suplai/MDP utama), OVC III (distribusi tetap/SDP), OVC II (peralatan pengguna akhir), OVC I (elektronik sensitif).</li>
    <li>Nilai U_imp tipikal untuk sistem 3-fasa 230/400 V (IEC 60664-1 / IEC 61439-1): OVC IV = 6 kV (atau 8 kV untuk keandalan tinggi), OVC III = 4 kV.</li>
    <li>Nilai clearance minimum udara (PD 3) untuk acuan cepat IEC 61439-1: U_imp 4 kV → min. 3,0 mm; U_imp 6 kV → min. 5,5 mm; U_imp 8 kV → min. 8,0 mm; U_imp 12 kV → min. 14,0 mm.</li>
    <li>Catatan praktis: untuk kemudahan fabrikasi dan margin mekanis busbar utama MDP, praktik industri umumnya memakai jarak aman jauh lebih besar (mis. 15–25 mm atau lebih ke tanah/sekat).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>U_imp (kV puncak impuls 1,2/50 μs); OVC (Overvoltage Category I–IV); PD (Pollution Degree). Sumber: IEC 60664-1:2020 Tabel F.1; IEC 61439-1:2020 Tabel 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penetapan clearance: (1) tentukan OVC lokasi panel (MDP = OVC IV, SDP = OVC III); (2) baca nilai U_imp wajib sesuai tegangan fasa-ke-bumi; (3) tentukan nilai clearance minimum dari Tabel 1 IEC 61439-1; (4) tambahkan margin toleransi perakitan mekanis dan defleksi busbar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP 400 V berada langsung di hilir trafo distribusi (OVC IV, U_imp = 6–8 kV). Pada titik sambungan ke pelat sekat logam, clearance minimum standar adalah 8,0 mm (untuk 8 kV). Jika terjadi selisih perakitan pintu atau baut panjang menonjol hingga clearance tersisa 4 mm, panel gagal uji impuls 1,2/50 μs. Latihan: Tentukan nilai U_imp dan clearance minimum untuk SDP 400 V di ruang mekanikal gedung.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai clearance tabel mengasumsikan ketinggian ≤ 2.000 m dpl; di atas 2.000 m diperlukan faktor pengali koreksi ketinggian IEC 60664-1.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rating U_imp pemutus tenaga (Bab 10.A) dengan desain geometris rakitan panel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap clearance minimum 5,5 mm (uji laboratorium bersih) sudah pasti aman untuk jarak antar-busbar panjang yang dapat melengkung saat hubung singkat.</p>

  </details>

  <details>
  <summary><h3>C. Tingkat Polusi (Pollution Degree PD 1–4) dan Kondisi Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana debu, uap lembap, dan kontaminan konduktif mengubah persyaratan jarak rambat (creepage) di dalam panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan Pollution Degree (PD 1–4) yang realistis untuk panel di ruang ber-AC, gedung komersial, dan pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PD 1: tidak ada polusi atau hanya polusi kering non-konduktif (umumnya hanya komponen tersegel rapat).</li>
    <li>PD 2: biasanya hanya polusi non-konduktif, sesekali konduktif sementara akibat kondensasi (ruang kantor/panel ber-AC bersih).</li>
    <li>PD 3: terjadi polusi konduktif atau polusi kering non-konduktif yang menjadi konduktif akibat kondensasi — standar bawaan bagi mayoritas panel industri/MDP/SDP (IEC 61439-2)!</li>
    <li>PD 4: polusi konduktif terus-menerus (debu logam tebal, hujan, kabut garam tanpa proteksi enklosur memadai).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PD 1–4 (Pollution Degree); mikro-lingkungan (micro-environment di dalam enklosur). Sumber: IEC 60664-1:2020; IEC 61439-1:2020 Klausul 6.1.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi lingkungan mikro: ingat bahwa PD dihitung berdasarkan mikro-lingkungan *di dalam* panel, bukan hanya udara luar; enklosur IP54 tertutup ber-space heater dapat memperbaiki lingkungan mikro internal dari PD 3 ke PD 2 (namun desain konservatif PSC-assembly tetap mengacu PD 3 kecuali terverifikasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel MDP dipasang di ruang genset terbuka dekat area berdebu semen dan kelembapan malam tinggi. Mengklaim PD 2 pada desain isolator akan menyebabkan flashover permukaan dalam beberapa bulan. Pemilihan PD 3 memperbesar jarak rambat creepage yang diperlukan. Latihan: Tentukan tingkat polusi (PD) yang tepat untuk panel di ruang server ber-AC presisi vs pabrik pengecoran logam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan peringkat IP luar enklosur (Bab 3.A); keduanya bekerja bersama melindungi insulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan input wajib bersama CTI (Subbab 15.D) untuk membaca tabel creepage IEC 61439-1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan kelas PD dari PD 3 menjadi PD 2 hanya untuk memampatkan ukuran panel di lokasi industri berdebu.</p>

  </details>

  <details>
  <summary><h3>D. Kelompok Material Insulasi (CTI) dan Tabel Jarak Rambat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran Comparative Tracking Index (CTI) pada isolator dan hubungannya dengan panjang creepage minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kelompok material isolator (I, II, IIIa, IIIb) dan memeriksa syarat creepage untuk tegangan isolasi U_i = 400–690 V.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CTI (Comparative Tracking Index): tegangan maksimum di mana permukaan insulasi bertahan terhadap tetesan larutan elektrolit tanpa membentuk jalur karbon konduktif.</li>
    <li>Empat kelompok material (IEC 60664-1): Kelompok I (CTI ≥ 600), Kelompok II (400 ≤ CTI &lt; 600), Kelompok IIIa (175 ≤ CTI &lt; 400), Kelompok IIIb (100 ≤ CTI &lt; 175).</li>
    <li>Contoh nilai acuan creepage IEC 61439-1 Tabel 2 pada U_i = 400 V, PD 3: Kelompok I = 5,0 mm; Kelompok II = 5,6 mm; Kelompok IIIa = 6,3 mm. Pada U_i = 690 V, PD 3: Kelompok I = 8,0 mm; Kelompok IIIa = 10,0 mm.</li>
    <li>Keuntungan material DMC/SMC dan keramik: CTI tinggi (Kelompok I/II) dan tahan panas 960 °C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CTI (Comparative Tracking Index, V); U_i (tegangan isolasi pengenal, V); kelompok material I–IIIb. Sumber: IEC 60664-1:2020; IEC 61439-1:2020 Tabel 2; IEC 60112.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi isolator: (1) pastikan tegangan kerja kontinu U_e ≤ U_i; (2) tetapkan PD (umumnya PD 3 untuk MDP/SDP); (3) baca kelompok CTI dari lembar data isolator pabrikan; (4) pastikan jarak rambat fisik permukaan isolator ≥ nilai Tabel 2 IEC 61439-1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Isolator busbar dari material Kelompok I (CTI ≥ 600) memiliki jarak rambat minimum 8,0 mm untuk 690 V/PD 3. Jika diganti isolator plastik daur ulang tak bersertifikat (CTI rendah, Kelompok IIIb), risiko tracking meningkat tajam di ruang lembap. Latihan: Cari nilai CTI satu produk isolator busbar DMC komersial dan periksa apakah memenuhi Kelompok I atau II.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode pengujian tetesan elektrolit laboratorium IEC 60112 secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi sifat termal insulasi (Bab 3.D) dan menjadi verifikasi wajib pada inspeksi visual/desain Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan jarak rambat hanya menggunakan tegangan fasa-ke-netral (230 V) untuk isolator yang memisahkan dua busbar fasa-ke-fasa (400 V).</p>

  </details>

  <details>
  <summary><h3>E. Penghalang Fasa (Phase Barrier), Shroud Terminal, dan Uji Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan komponen tambahan pelindung busbar ketika ruang panel sangat padat dan metode pembuktian kekuatan isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan phase barrier, terminal shroud, dan memahami hubungan jarak bebas dengan uji tegangan frekuensi daya 50 Hz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Phase barrier (sekat antar-fasa insulasi): dipasang pada terminal MCCB/ACB untuk memperpanjang jarak rambat/flashover antar-fasa saat kabel besar diterminasi rapat.</li>
    <li>Terminal shroud/cover bening (polikarbonat): melindungi personel dari sentuh langsung (IPXXB) saat pintu terbuka.</li>
    <li>Selongsong isolasi heat-shrink sebagai proteksi tambahan (bukan selalu pengganti penuh clearance IEC bila tidak terverifikasi).</li>
    <li>Uji tegangan frekuensi daya (power-frequency withstand voltage, IEC 61439-1 Klausul 10.9.2): nilai acuan mis. 1.890 V AC (selama 5 s/1 menit) untuk U_i antara 300–690 V.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Phase barrier; terminal shroud; uji tegangan frekuensi daya (U_test, V AC). Sumber: IEC 61439-1:2020 Klausul 10.9 & Tabel 8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penerapan praktis: (1) selalu pasang phase barrier bawaan pabrikan di celah lug kabel masuk/keluar MCCB/ACB; (2) pastikan semua terminal busbar utama diberi penutup akrilik/polikarbonat transparan berlabel peringatan tegangan; (3) verifikasi hasil dengan uji dielektrik saat FAT (Bab 19).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel 1×185 mm² menggunakan lug lebar dipasang ke MCCB 400 A tanpa phase barrier bawaan. Jarak antar-lug logam menyusut menjadi hanya 3 mm sehingga rentan flashover saat switching. Memasang phase barrier polikarbonat memulihkan jarak rambat aman. Latihan: Sebutkan 3 titik di MDP yang wajib diberi phase barrier atau shroud transparan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pengamanan jarak fasa pada panel LV; rincian lengkap pelaksanaan uji hipot/megger dibahas di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup desain isolasi Bab 15 dan menjadi prasyarat bagi pembuangan panas panel tertutup Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas phase barrier bawaan MCCB agar kabel besar lebih mudah masuk tanpa memeriksa pengurangan jarak bebas fasa-ke-fasa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Manajemen Termal, Kenaikan Suhu, dan Ventilasi Panel (IEC TR 60890)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metode perhitungan rugi daya komponen, evaluasi kenaikan suhu udara internal panel menurut IEC TR 60890 (hingga 1.600 A), serta strategi ventilasi alami dan paksa.</p>

  <details>
  <summary><h3>A. Batas Kenaikan Suhu IEC 61439-1 Tabel 6 dan Risiko Overheating</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas kenaikan suhu (ΔT) resmi untuk setiap bagian rakitan panel terhadap suhu udara ambien luar 35 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan batas kenaikan suhu yang benar untuk busbar telanjang, terminal kabel, gagang operasi, dan permukaan luar panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Referensi ambien standar IEC 61439-1: rata-rata 24 jam maksimum 35 °C (puncak sesaat 40 °C).</li>
    <li>Batas kenaikan suhu Tabel 6 IEC 61439-1: busbar tembaga telanjang = 105 K (suhu absolut 140 °C); terminal konduktor eksternal berisolasi = 70 K (105 °C); gagang operasi logam = 15 K, insulasi = 25 K.</li>
    <li>Batas permukaan luar enklosur yang dapat disentuh operator: logam = 30 K, insulasi = 40 K (mencegah luka bakar).</li>
    <li>Mengapa batas terminal kabel (70 K) dan suhu kerja maksimal MCCB (40–55 °C) biasanya lebih dulu tercapai daripada batas busbar tembaga telanjang (105 K).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔT = T_bagian − T_amb (K); Tabel 6 IEC 61439-1; thermal runaway pada sambungan longgar. Sumber: IEC 61439-1:2020 Tabel 6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan verifikasi suhu lokal: hitung T_maks = T_amb_aktual + ΔT_uji. Apabila suhu ambien ruang panel tropis di Indonesia mencapai 40 °C (bukan 35 °C), maka ΔT izin harus dikurangi 5 K agar suhu absolut komponen tidak terlampaui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu busbar tembaga telanjang bekerja pada 115 °C di ruang panel 35 °C (ΔT = 80 K &lt; 105 K → aman untuk busbar). Namun tepat di titik sambungan ke kabel PVC 70 °C, suhu tersebut akan melelehkan isolasi kabel! Maka batas desain lokal di titik terminasi tetap dikendalikan oleh insulasi kabel dan pemutus. Latihan: Tentukan ΔT maksimum yang diizinkan pada terminal eksternal panel bila suhu ruang panel adalah 42 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas batas suhu tunak menurut IEC 61439-1; prosedur pengambilan foto termografi dijelaskan pada Bab 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas KHA busbar (Bab 5) dan derating MCCB (Bab 10.D) dengan perhitungan disipasi panas di Subbab 16.B–16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu pintu luar panel terasa hangat berarti kondisi masih aman tanpa memeriksa suhu udara di kompartemen atas bagian dalam.</p>

  </details>

  <details>
  <summary><h3>B. Inventarisasi Disipasi Daya Total (P_tot) di Dalam Panel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seluruh sumber panas internal panel sebagai input wajib perhitungan kenaikan suhu enklosur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun neraca rugi daya total (dalam Watt) dari busbar, ACB, MCCB, kabel internal, trafo arus, dan perangkat meter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen penyumbang panas utama: ACB/MCCB (P = P_katalog × (I_b / I_n)² × k_p), busbar utama/vertikal (I²·R_ac·L), kabel internal, kontaktor, SPD, power meter, dan catu daya.</li>
    <li>Perhitungan faktor beban kelompok (assumed loading factor / RDF — Rated Diversity Factor) agar tidak menghitung seluruh outgoing pada beban 100% secara tidak realistis.</li>
    <li>Contoh angka tipikal: 1 ACB 1.600 A ≈ 100–160 W pada beban penuh; 1 MCCB 250 A ≈ 15–30 W (3 kutub).</li>
    <li>Menambahkan margin rugi daya 10–15% untuk sambungan baut dan perubahan beban masa depan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_tot (total disipasi daya internal, W); RDF (Rated Diversity Factor, IEC 61439-1 Tabel 101); I_b (arus beban desain, A). Sumber: IEC 61439-1:2020; IEC TR 60890:2022.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus disipasi daya perangkat: P_aktual = P_rated · (I_b / I_n)². Jumlahkan seluruh sumber dalam kubikel: P_tot = Σ P_pemutus + Σ P_busbar + Σ P_kabel + Σ P_instrumen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah SDP berisi 1 MCCB incoming 630 A (beban 450 A, P_rated = 65 W → P_akt = 65 × (450/630)² = 33,2 W), 6 MCCB outgoing 160 A (RDF beban masing-masing 100 A, P_rated = 20 W → 6 × 20 × (100/160)² = 46,9 W), busbar internal 110 W, dan meter/aksesoris 20 W. Total P_tot ≈ 210 W. Latihan: Susun tabel neraca rugi daya lengkap untuk MDP 1.000 A dengan 1 ACB dan 5 MCCB.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada komponen distribusi MDP/SDP; rugi daya besar dari VFD/inverter berada pada rumpun Instalasi Industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data input utama langsung ke persamaan IEC TR 60890 pada Subbab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rugi daya busbar internal dan hanya menjumlahkan nilai rugi daya dari katalog MCCB sehingga total panas di bawah estimasi sebenarnya.</p>

  </details>

  <details>
  <summary><h3>C. Metode Perhitungan Kenaikan Suhu IEC TR 60890 (Hingga 1.600 A)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode kalkulasi analitis yang diakui IEC 61439-1 (Klausul 10.10.4.3) untuk memverifikasi suhu udara dalam panel tanpa uji laboratorium penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas permukaan efektif pendinginan (A_e) dan memperkirakan kenaikan suhu internal ΔT_0,5 dan ΔT_1,0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keberlakuan kalkulasi IEC TR 60890 pada IEC 61439-1: arus rakitan I_nA ≤ 1.600 A, distribusi rugi daya merata, dan arus tiap sirkuit ≤ 80% arus nominal komponen.</li>
    <li>Perhitungan luas permukaan pendinginan efektif enklosur (A_e, m²) dengan faktor pembobotan b sisi yang terbuka vs sisi menempel dinding/sebelah panel.</li>
    <li>Konstanta enklosur (k), faktor pengali bentuk/ventilasi (d), dan eksponen kurva (x = 0,804 untuk ventilasi alami).</li>
    <li>Perkiraan suhu udara di tengah tinggi panel (ΔT_0,5) dan di puncak atas panel (ΔT_1,0 = c · ΔT_0,5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_e (luas pendinginan efektif, m²); P_v (daya hilang efektif, W); ΔT_0,5 (kenaikan suhu tengah, K); ΔT_1,0 (kenaikan suhu atas, K). Sumber: IEC TR 60890:2022; IEC 61439-1:2020 Klausul 10.10.4.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan inti IEC TR 60890: ΔT_0,5 = k · d · P_v^x (dengan parameter k, d, x diturunkan dari kurva A_e, jumlah sekat horizontal, dan status ventilasi alami vs tanpa bukaan). Nilai ΔT_1,0 dihitung dengan mengalikan faktor distribusi temperatur vertikal c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel tunggal berdiri bebas ukuran 800×600×2.000 mm (luas depan/belakang/samping/atas terbuka) memiliki luas efektif A_e sekitar 4,5–5,0 m². Untuk P_tot = 210 W dalam enklosur tertutup IP54 tanpa kipas, kenaikan suhu tengah umumnya masih moderat (~10–15 K); namun jika P_tot melonjak menjadi 900 W, kenaikan suhu atas mudah melewati 35–40 K sehingga suhu internal melebihi 70 °C! Latihan: Identifikasi empat syarat agar IEC TR 60890 boleh digunakan menggantikan uji fisik pada panel 1.250 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk rakitan I_nA &gt; 1.600 A atau yang memiliki sekat sangat rapat tanpa distribusi daya merata, verifikasi fisik atau uji perbandingan OEM wajib dilakukan.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan hasil P_tot (Subbab 16.B) untuk menentukan apakah pendinginan paksa (Subbab 16.D) diperlukan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan metode perhitungan IEC TR 60890 untuk MDP 2.500 A atau pada panel berisi beban sangat terpusat di satu kompartemen kecil.</p>

  </details>

  <details>
  <summary><h3>D. Ventilasi Alami, Ventilasi Paksa (Kipas Berfilter), dan Perhitungan Aliran Udara</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapasitas debit aliran udara kipas (m³/jam) bila pendinginan konveksi alami tidak mencukupi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan debit udara pendinginan kipas (V̇) dan menata arah aliran masuk-keluar agar bebas korsleting udara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ventilasi alami: louver/kisi berfilter tanpa kipas hanya efektif jika suhu ruang luar jauh di bawah target suhu dalam panel.</li>
    <li>Aturan penempatan kipas berfilter (filter fan): udara dingin masuk dari sisi bawah depan (memasukkan udara bertekanan positif agar debu tak terisap lewat celah pintu) dan dibuang lewat kisi keluar di sisi atas berlawanan.</li>
    <li>Persamaan kebutuhan aliran udara volumetrik V̇ terhadap rugi daya berlebih dan selisih suhu yang diizinkan.</li>
    <li>Dampak kotornya mat filter terhadap penurunan drastis debit aliran udara dan jadwal pembersihan berkala.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V̇ (debit aliran udara, m³/jam); f_air ≈ 3,1 m³·K/(W·jam) pada permukaan laut; ΔT_iz = T_internal_maks − T_amb_luar (K). Sumber: pedoman thermal management Rittal/Schneider Electric.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus praktis debit kipas (ketinggian laut): V̇ = (3,1 · P_tot) / ΔT_iz (m³/jam). Beri margin 20–30% untuk rugi hambatan filter dan pengotoran ringan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP memiliki rugi daya total P_tot = 1.200 W. Suhu ambien ruang panel T_amb = 35 °C dan target suhu internal maksimum T_maks = 45 °C (ΔT_iz = 10 K). Debit udara minimum V̇ = (3,1 × 1.200) / 10 = 372 m³/jam. Dengan margin 25%, pilih kipas berfilter dengan kapasitas aktual ≥ 465 m³/jam (dengan mempertimbangkan rugi tekanan statis kisi buang). Latihan: Hitung V̇ jika suhu ruang naik ke 40 °C dan target internal tetap 45 °C (ΔT_iz = 5 K).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup ventilasi udara lingkungan; unit pendingin AC kabinet (closed-loop air conditioner) hanya diperlukan pada ruangan sangat panas (&gt;45 °C) atau udara korosif.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan integritas IP54 (Bab 3.A) dengan strategi pencegahan overheating panel (Subbab 16.A–C).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kipas hisap/buang tepat berdampingan di bagian atas panel sehingga udara dingin langsung keluar lagi tanpa melewati busbar dan MCCB di bawah (short-circuit airflow).</p>

  </details>

  <details>
  <summary><h3>E. Pencegahan Hot Spot di Ruang Panel dan Sirkulasi Udara Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Memperhatikan faktor lingkungan luar panel yang sering menggagalkan perhitungan termal di ruang mekanikal gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi jarak aman dinding, arah buang udara antar-panel, serta pendinginan ruang panel secara keseluruhan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak bebas minimum (clearance ruang) di belakang dan atas lemari panel untuk pembuangan panas alami dan udara kipas.</li>
    <li>Akumulasi panas pada deretan banyak kubikel MDP yang disusun rapat (efek dinding termal).</li>
    <li>Suhu ruang panel tertutup tanpa exhaust fan gedung yang terus meningkat sepanjang hari (heat buildup).</li>
    <li>Penggunaan termostat untuk menghidupkan kipas secara selektif (mengurangi penumpukan debu di dalam panel saat beban rendah).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Clearance eksternal kubikel; heat buildup ruang panel; set point termostat kipas (umumnya 35–40 °C). Sumber: IEC 61439-1:2020; panduan instalasi ruang listrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist ruangan panel: (1) sisakan jarak minimal 300–500 mm di atas atap panel untuk pembuangan udara panas (kecuali panel saluran buang khusus); (2) pastikan udara panas yang dibuang dari panel A tidak masuk ke intake kipas panel B; (3) sediakan ventilasi ruang/AC agar ambien tidak melewati 35–40 °C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP berventilasi kipas terpasang di lemari tangga sempit tertutup tanpa lubang angin luar. Kipas hanya memutar kembali udara 50 °C yang sama di ruangan itu sehingga suhu di dalam panel tidak pernah turun. Solusi: memasang exhaust fan ruangan yang membuang udara panas ke luar. Latihan: Evaluasi tata letak tiga kubikel MDP berhadapan dengan koridor servis selebar 1,2 m terkait potensi heat buildup.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada interaksi panel dengan ruang sekelilingnya; perancangan HVAC gedung penuh di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis termal Bab 16 sebelum masuk ke perakitan fisik sambungan baut dan pengkabelan di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan panel berdisipasi daya besar langsung terpapar sinar matahari barat tanpa kanopi atau pendingin ruangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Terminasi, Sambungan Baut, Torsi Pengencangan, dan Pengkabelan Internal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aspek kualitas pengerjaan (workmanship) paling kritis yang sering memicu kegagalan panel: sambungan baut busbar, torsi terukur, bimetal Cu-Al, sepatu kabel, dan kerapian wiring.</p>

  <details>
  <summary><h3>A. Geometri Sambungan Baut Busbar dan Overlap Minimum</h3></summary>
  <p><strong>Catatan:</strong> Menentukan dimensi tumpang tindih (overlap), ukuran baut, dan pola pengeboran agar resistansi kontak tetap minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pola lubang baut dan panjang overlap untuk sambungan busbar lurus maupun percabangan siku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang tumpang tindih standar: umumnya minimal sama dengan lebar batang (overlap = b) untuk menjaga jalur arus mulus.</li>
    <li>Pola jumlah baut: 1 baut hanya untuk batang sangat sempit (≤25 mm); 2 hingga 4 baut untuk batang lebar 40–120 mm agar tekanan jepit merata.</li>
    <li>Larangan pengeboran lubang terlalu besar yang memangkas penampang efektif konduktor secara berlebihan (aturan praktis: total diameter lubang sejajar ≤ 25–30% lebar batang).</li>
    <li>Penggunaan penghilang geram (deburring) pada permukaan kontak agar rata dan bebas tonjolan logam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Overlap (panjang tumpang tindih sambungan, mm); deburring; luas bidang kontak efektif. Sumber: Copper Development Association (CDA); DIN 43673.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tata letak baut: (1) pastikan jarak pusat lubang ke tepi batang ≥ 1,5 × diameter baut; (2) bersihkan seluruh bidang kontak dari debu, minyak, atau oksida sebelum disatukan; (3) pastikan jumlah dan diameter baut (M8, M10, M12) sesuai kelas lebar busbar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyambungan busbar tembaga 100×10 mm dilakukan hanya dengan 1 baut M12 tepat di tengah. Distribusi tekanan hanya terkonsentrasi di sekitar ring baut, sedangkan sudut luar tetap renggang dan cepat teroksidasi. Menggunakan 4 baut M10 simetris menghasilkan bidang kontak yang jauh lebih dingin. Latihan: Gambarkan pola pengeboran 4 baut simetris pada sambungan overlap busbar 80×10 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas sambungan baut mekanis standar LV; teknik las eksotermik/brazing untuk busbar tertutup di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat material (Bab 4) dengan spesifikasi torsi pengencangan (Subbab 17.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengebor lubang baut berdiameter terlalu besar di busbar sempit sehingga luas penampang tersisa turun di bawah batas KHA.</p>

  </details>

  <details>
  <summary><h3>B. Kelas Baut, Ring Pegas (Belleville), Torsi Pengencangan, dan Witness Mark</h3></summary>
  <p><strong>Catatan:</strong> Menjamin gaya jepit sambungan baut bertahan permanen melalui siklus pemanasan-pendinginan beban listrik harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih perangkat keras baut (kelas 8.8), urutan ring, torsi pengencangan standar, dan penandaan inspeksi (witness mark).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan material baut: baja mutu tinggi kelas 8.8 (berlapis seng/dikromat) atau baja tahan karat A2-70/A4-70 (dengan pelumas anti-seize karena torsi baja tahan karat berbeda).</li>
    <li>Peran penting ring datar tebal (flat washer) ditambah ring pegas (Belleville/conical spring washer) untuk menjaga tegangan jepit saat terjadi pemuaian termal dan relaksasi.</li>
    <li>Kisaran torsi acuan tipikal baut baja kelas 8.8 kering pada sambungan busbar tembaga: M6 ≈ 8–10 N·m; M8 ≈ 20–25 N·m; M10 ≈ 40–50 N·m; M12 ≈ 70–85 N·m (rujuk tabel pabrikan busbar/baut).</li>
    <li>Penerapan cat tanda periksa (torque seal / witness mark) melintang dari kepala baut ke pelat/ring sebagai bukti visual pengencangan dan deteksi kendor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas baut 8.8; ring Belleville (conical spring washer); torsi T (N·m); witness mark / torque seal. Sumber: DIN 43673; Copper Development Association; manual perakitan OEM switchgear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengencangan standar: (1) susun urutan: kepala baut → ring Belleville (sisi cembung ke kepala baut) → ring datar lebar → busbar → busbar → ring datar lebar → ring Belleville → mur; (2) kencangkan bertahap hingga nilai torsi target memakai kunci torsi terkalibrasi; (3) beri garis torque seal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi mengencangkan baut M10 sambungan busbar MDP hanya menggunakan kunci pas biasa 'sampai dirasa kuat' tanpa kunci torsi. Lima baut mencapai 25 N·m (longgar), dua baut lain over-torque hingga ulir rusak. Enam bulan kemudian dua titik longgar terbakar ringan. Latihan: Mengapa ring per/Belleville wajib dipasang bersama ring datar lebar pada busbar aluminium?</p>
  <h4>Batas Cakupan</h4>
  <p>Angka torsi pasti selalu wajib mengikuti spesifikasi OEM apabila berbeda (terutama untuk baut berpelumas atau terminal khusus pemutus).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik periksa utama pada prosedur FAT/SAT (Bab 19) dan investigasi hot spot termografi (Bab 20).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencangkan baut sambungan busbar memakai impact wrench berdaya besar tanpa memverifikasi torsi akhir menggunakan kunci torsi manual.</p>

  </details>

  <details>
  <summary><h3>C. Sambungan Transisi Bimetal (Cu-Al) dan Sepatu Kabel (Cable Lug)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah korosi galvanik dan panas berlebih saat kabel aluminium bertemu busbar tembaga (atau sebaliknya).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bimetallic lug, pelat bimetal (bimetallic washer), dan metode crimping sepatu kabel yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilihan sepatu kabel: Cu lug (khusus kabel tembaga), Al lug (khusus kabel aluminium), dan bimetallic lug (barrel aluminium disambung gesek ke palm tembaga untuk kabel Al ke busbar Cu).</li>
    <li>Larangan memasukkan kabel tembaga ke lug aluminium tanpa proteksi atau menempelkan lug aluminium langsung ke busbar tembaga telanjang tanpa pelat bimetal.</li>
    <li>Pemilihan alat crimping hidrolik dengan ukuran dies (cetakan) heksagonal yang persis sesuai penampang kabel (mis. 95, 120, 185, 240 mm²).</li>
    <li>Penggunaan isolasi heat-shrink pada leher barrel lug untuk mencegah kelembapan masuk ke serat kabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bimetallic lug (Al-Cu friction-welded); bimetallic washer; dies heksagonal crimping. Sumber: IEC 61238-1 (standar konektor tekan); PUIL 2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja terminasi kabel daya: (1) kupas isolasi tepat sesuai kedalaman barrel lug (hindari merusak urat kabel); (2) masukkan kabel penuh hingga batas dalam dan beri joint compound khusus untuk kabel Al; (3) crimp mulai dari arah palm menuju mulut barrel (mencegah pemanjangan tak rata); (4) pasang selongsong heat-shrink sesuai kode warna fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel feeder aluminium 4×185 mm² disambungkan ke busbar tembaga MDP menggunakan lug tembaga biasa yang dicrimp paksa. Selisih ukuran urat dan korosi galvanik memicu kenaikan suhu hingga 145 °C dalam setahun. Penggantian dengan bimetallic lug Al-Cu yang sesuai menghentikan masalah. Latihan: Gambarkan urutan penyusunan ring transisi bila bimetallic lug tidak tersedia dan terpaksa memakai Al lug ke busbar Cu (dengan pelat bimetal).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup sambungan tekan (crimping) kabel LV hingga 1.000 V; sambungan mekanis tegangan menengah di luar ruang lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip metalurgis korosi galvanik dari Bab 4.C ke praktik terminasi lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencrimp sepatu kabel 150 mm² menggunakan tang mekanis kecil atau dies ukuran berbeda sehingga menghasilkan sambungan longgar dan panas.</p>

  </details>

  <details>
  <summary><h3>D. Manajemen Ruang Tekuk Kabel (Bending Radius) dan Support Kabel</h3></summary>
  <p><strong>Catatan:</strong> Menghindari stres mekanis pada terminal pemutus dan kerusakan isolasi kabel akibat tekukan terlalu tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ruang kosong minimum di atas/bawah terminal pemutus untuk penarikan kabel masuk dan keluar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas radius tekuk minimum kabel (minimum bending radius): umumnya 8×–12× diameter luar kabel (multi-core vs single-core, kabel armored lebih besar).</li>
    <li>Dampak tekukan paksa: isolasi retak di sisi luar dan urat konduktor tergencet di sisi dalam, serta memberikan gaya ungkit terus-menerus pada terminal MCCB/ACB.</li>
    <li>Penggunaan klem penahan kabel (cable cleat/support bar) agar beban berat kabel feeder tidak bergantung pada baut terminal pemutus.</li>
    <li>Penggunaan cable ties tahan UV/panas yang rapi tanpa mencekik isolasi kabel daya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_bend,min (radius tekuk minimum, mm); D_kabel (diameter luar kabel, mm); cable cleat (klem penahan berat dan gaya hubung singkat kabel). Sumber: IEC 60364-5-52; data pabrikan kabel SPLN/IEC 60502.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi jarak ruang terminasi: jika kabel NYY 1×240 mm² memiliki diameter luar ± 28 mm dan aturan tekuk 10×D, maka radius tekuk minimumnya 280 mm. Pastikan tersedia ruang vertikal/horizontal cukup antara cable gland dasar panel ke terminal MCCB tanpa menyentuh tepi tajam sekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat kabel NYY 1×240 mm² dipaksa berbelok tajam dalam ruang setinggi hanya 150 mm di bawah MCCB 400 A. Gaya pegas kabel mencongkel pelat dudukan MCCB dan meretakkan housing plastiknya. Penambahan tinggi ruang kabel (plinth/ekstensi 400 mm) menyelesaikan stres tersebut. Latihan: Hitung radius tekuk minimum untuk kabel NYFGBY 4×95 mm² (D_luar ≈ 42 mm, aturan 12×D).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penataan kabel masuk/keluar di dalam panel; perancangan rak kabel (cable tray) luar panel berada di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis ruang Form 4b (Bab 2.E) dengan keandalan fisik terminasi MCCB/ACB.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh berat kabel vertikal sepanjang beberapa lantai digantung langsung pada terminal lug MCCB tanpa klem penahan kabel di pelat dasar panel.</p>

  </details>

  <details>
  <summary><h3>E. Perakitan Pengkabelan Sekunder, Ducting, dan Praktik Crimp Ferrule</h3></summary>
  <p><strong>Catatan:</strong> Menyusun standar kerapian dan keamanan jalur kabel kontrol/pengukuran di dalam panel MDP/SDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan pengisian kanal kabel (slotted trunking/duct), pemisahan kabel daya vs kontrol, dan terminasi ferrule.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan ruang ducting (wiring duct): batas pengisian disarankan maksimal 60–70% agar udara masih bersirkulasi dan memudahkan modifikasi kabel.</li>
    <li>Pemisahan fisik antara kabel daya arus tinggi dan kabel sinyal/pengukuran sensitif (CT, komunikasi meter) untuk mencegah interferensi EMI.</li>
    <li>Penggunaan ferrule/bootlace pin yang sesuai ukuran kawat fleksibel (NYAF) sebelum masuk ke terminal blok bersekrup atau pegas (dilarang melintir tembaga telanjang!).</li>
    <li>Loop pengaman (hinge loop) berpelindung spiral di sepanjang engsel pintu untuk kabel menuju power meter dan lampu indikator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Slotted wiring duct; bootlace ferrule; tingkat pengisian duct (fill ratio ≤ 70%); EMI separation. Sumber: IEC 61439-1:2020 Klausul 10.7; praktik manufaktur panel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist kerapian wiring: (1) pastikan setiap kawat fleksibel tunggal atau ganda memakai ferrule bertekanan rapat (uji tarik ringan); (2) pasang label di kedua ujung; (3) periksa jalur kabel melewati engsel pintu tidak terjepit saat pintu ditutup penuh; (4) tutup seluruh penutup duct setelah selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi memasukkan ujung kabel serabut NYAF 1,5 mm² langsung ke terminal blok MCB/meter tanpa ferrule. Saat sekrup dikencangkan, beberapa helai serabut putus dan mencuat keluar mendekati terminal sebelah hingga memicu hubung singkat kontrol. Latihan: Tentukan ukuran wiring duct minimum yang rapi untuk menampung 35 kawat NYAF 1,5 mm².</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengawatan internal standar MDP/SDP; kabel jaringan Ethernet/bus lapangan PLC tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kode warna kontrol Bab 14.E dan mempermudah inspeksi visual FAT pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk kabel daya 230 V/400 V bersama kabel komunikasi RS-485/analog dalam satu duct penuh sesak hingga tutup duct tidak dapat dikunci.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Tata Letak Panel, Komponen Instrumentasi Dasar, dan Dokumentasi Teknik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ergonomi tata letak komponen MDP/SDP, instrumen ukur dan proteksi tegangan lebih dasar (SPD), pembacaan gambar kerja, serta spesifikasi pelat nama (nameplate) sesuai IEC 61439-1.</p>

  <details>
  <summary><h3>A. Ergonomi Tata Letak MDP/SDP: Tinggi Operasi, Akses, dan Ruang Servis</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan pemutus tenaga, handle, dan layar ukur pada ketinggian yang aman dan nyaman bagi operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tata letak tampak depan (front view layout) MDP/SDP yang ergonomis dan mudah diakses saat darurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketinggian ergonomis alat ukur dan layar power meter: sekitar 1.400–1.800 mm dari lantai.</li>
    <li>Ketinggian handle pemutus tenaga utama (ACB/MCCB): umumnya 600–1.800 mm (jangan terlalu rendah menyentuh lantai atau terlalu tinggi di atas jangkauan bahu).</li>
    <li>Penempatan plinth dasar (tinggi 100–200 mm) untuk mengangkat rangka panel dari risiko genangan air tipis di lantai ruang panel.</li>
    <li>Akses perawatan: pilihan panel front-access only (bisa rapat ke dinding) vs front-and-rear access (memerlukan lorong belakang ≥ 800–1.000 mm).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Plinth (dudukan dasar panel); akses depan (front-access); ruang kerja aman (clearance depannya ≥ 1,0–1,2 m sesuai PUIL). Sumber: PUIL 2020; IEC 61439-1:2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan susunan vertikal standar kubikel MDP: zona bawah (plinth + ruang masuk kabel/bar PE) → zona tengah bawah/tengah (ACB/MCCB berat) → zona atas (meter, lampu indikator fasa, relai kontrol ringan) → ruang busbar utama (atas/belakang).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah SDP dipasang menempel lantai tanpa plinth dengan layar power meter diletakkan pada tinggi 2.150 mm. Selain menyulitkan pembacaan meter oleh operator bertinggi rata-rata, lantai ruang yang pernah tergenang air 3 cm langsung merusak kabel bawah. Latihan: Gambarkan sketsa tampak depan 1 kubikel MDP 800×800×2.000 mm (termasuk plinth 100 mm) lengkap dengan ketinggian ACB, meter, dan tombol.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas ergonomi fisik unit panel; desain tata ruang gedung gardu secara menyeluruh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil pemisahan Bab 2 dan tata letak kabel Bab 17.D ke gambar kerja fabrikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang ACB 2.500 A berbobot &gt;100 kg di kompartemen bagian paling atas panel sehingga menyulitkan pengangkatan servis dan mengangkat pusat massa (risiko terguling).</p>

  </details>

  <details>
  <summary><h3>B. Instrumentasi Panel Dasar: CT, Power Meter, Lampu Indikator, dan Fuse</h3></summary>
  <p><strong>Catatan:</strong> Memilih dan menyambungkan perangkat pemantauan arus, tegangan, dan status fasa di dalam MDP/SDP secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rasio CT, kelas akurasi meter, pengaman tegangan/indikator, dan aturan keselamatan sekunder CT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Current Transformer (CT): rasio arus primer/5 A atau /1 A, kelas akurasi (mis. 0,5/1,0 untuk pengukuran), beban rating (VA burden), dan kewajiban tidak pernah membiarkan sekunder CT terbuka (open-circuit) saat primer berarus!</li>
    <li>Digital Power Meter: pemantauan V, A, kW, kVA, PF, kWh, dan THD secara terpadu.</li>
    <li>Lampu indikator fasa (LED RST) dan voltmeter selektor yang wajib dilindungi sekring mini/MCB 2–6 A di sisi hulu.</li>
    <li>Pentingnya jarak aman kabel sekunder CT dan penempatan shorting terminal block untuk kalibrasi/penggantian meter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CT (Current Transformer); burden (VA); kelas akurasi 0,5/1,0; open-circuit secondary hazard. Sumber: IEC 61869-2 (CT); praktik instalasi panel MDP/SDP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan CT: (1) pilih arus primer CT sedikit di atas arus beban maksimum/nominal (mis. trafo 1.443 A → CT 1.600/5 A); (2) pastikan rating VA CT ≥ konsumsi daya meter + rugi kabel sekunder; (3) wajibkan shorting terminal block di jalur CT agar meter dapat dilepas tanpa risiko tegangan tinggi fatal pada sekunder CT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi melepas power meter MDP untuk penggantian sambil melupakan bahwa busbar primer masih membawa 900 A tanpa menghubung-singkat terminal CT. Sisi sekunder CT terbuka menimbulkan tegangan puncak berbahaya yang merusak isolasi kabel dan membahayakan keselamatan. Latihan: Tentukan rasio CT dan ukuran MCB pengaman meter/lampu indikator untuk SDP 400 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada instrumentasi pengukuran dasar; CT proteksi kelas 5P10/10P10 untuk relai tegangan menengah dibahas di rumpun Sistem Proteksi dan Relai.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan wiring sekunder Bab 14.E dan Bab 17.E ke perangkat panel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang lampu indikator RST langsung tersambung ke busbar utama tanpa MCB/sekring pengaman sehingga gangguan kecil di lampu memicu busur api penuh di busbar.</p>

  </details>

  <details>
  <summary><h3>C. Integrasi Surge Protective Device (SPD) Tipe 1 dan Tipe 2 di MDP/SDP</h3></summary>
  <p><strong>Catatan:</strong> Memasang proteksi surja transien petir/switching di dalam panel dengan panjang kabel sependek mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih posisi SPD Tipe 1/2, menentukan backup protection (MCB/fuse), dan menjaga aturan panjang kabel &lt; 0,5 m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hierarki SPD: Tipe 1 (atau 1+2) pada MDP utama untuk arus impuls petir parsial; Tipe 2 pada SDP untuk tegangan lebih transien lanjutan.</li>
    <li>Pentingnya pemutus cadangan (backup overcurrent protection) sesuai rekomendasi pabrikan SPD untuk mencegah kebakaran bila varistor rusak hubung singkat.</li>
    <li>Aturan emas instalasi: total panjang kabel penghubung dari busbar fasa → pemutus SPD → SPD → busbar PE wajib sesingkat mungkin (ideal ≤ 0,5 m) karena induktansi kabel menambah tegangan sisa (U_p) drastis.</li>
    <li>Pemantauan jendela status kerusakan (hijau/merah) dan kontak alarm jarak jauh (opsional).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SPD (Surge Protective Device); U_p (voltage protection level, kV); I_imp (arus impuls 10/350 μs, Tipe 1); I_n/I_max (8/20 μs, Tipe 2). Sumber: IEC 61643-11; IEC 60364-5-53 Klausul 534; PUIL 2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pemasangan SPD: (1) tempatkan SPD tepat di dekat busbar masuk dan busbar PE utama; (2) ukur total panjang kawat L_1 + L_2 + L_3; jika melebihi 0,5 m, susun ulang tata letak menggunakan koneksi V-shape (Kelvin connection) agar tegangan sisa tak melompat tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SPD Tipe 2 memiliki U_p = 1,5 kV. Jika dihubungkan dengan kabel sepanjang 2 m di dalam panel, lonjakan di/dt petir menambahkan jatuh tegangan induktif ~2 kV sehingga tegangan aktual di beban menjadi 3,5 kV—gagal melindungi peralatan sensitif! Pemindahan posisi SPD ke dekat busbar (&lt;0,4 m) memulihkan proteksi. Latihan: Gambarkan perbandingan skema wiring SPD biasa vs koneksi V-shape.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas integrasi SPD di dalam panel MDP/SDP; sistem penangkal petir eksternal (air terminal/down conductor) berada di rumpun Pembumian dan Proteksi Petir.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi arsitektur proteksi listrik MDP/SDP bersama MCCB/ACB (Bab 10–12).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang SPD pada panel MDP tanpa MCB/sekring pemutus cadangan sesuai buku petunjuk pabrikan.</p>

  </details>

  <details>
  <summary><h3>D. Pembacaan dan Konsistensi Paket Gambar Teknik Panel (SLD, Wiring, Layout)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kesesuaian 100% antara dokumen desain, panel fisik yang dirakit, dan gambar akhir (as-built).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan satu paket gambar kerja pabrikasi MDP/SDP sebelum proses produksi dimulai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat dokumen gambar inti: Diagram Satu Garis (SLD), Diagram Skematik Kontrol/Pengukuran, Tata Letak Mekanis (Front/Side/Internal View), dan Jadwal Kabel/BOM.</li>
    <li>Penandaan simbol standar IEC 60617 serta kode referensi tag perangkat (-Q1, -F1, -P1, -T1).</li>
    <li>Penyimpanan saku dokumen (document pocket) di bagian dalam pintu panel berisi cetakan laminasi SLD as-built terbaru.</li>
    <li>Revisi terkendali: setiap perubahan di lantai pabrik atau saat SAT wajib langsung direkam ke gambar as-built.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SLD (Single-Line Diagram); as-built drawing; tag referensi IEC 81346; document pocket. Sumber: IEC 61439-1:2020; IEC 60617.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist audit gambar sebelum fabrikasi: (1) cocokkan seluruh nilai I_n, I_cu/I_cs, dan jumlah kutub antara SLD dan BOM; (2) pastikan dimensi fisik MCCB/ACB cocok dengan lebar kompartemen layout; (3) periksa jalur busbar dari incoming hingga tiap cabang tidak bertabrakan dengan ducting/meter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gambar SLD mencantumkan incoming 4P 630 A, tetapi BOM yang dibeli tertulis 3P 630 A sehingga busbar netral tidak terputus dan ruang kompartemen tidak muat untuk perangkat 4P. Audit silang pra-fabrikasi mencegah keterlambatan proyek. Latihan: Identifikasi 5 informasi wajib yang harus tertera di kop gambar dan legenda SLD sebuah MDP.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan standar gambar kelistrikan dasar panel; permodelan BIM 3D penuh di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung saat proses uji rutin dan pemeriksaan kesesuaian visual Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan pintu dalam panel kosong tanpa salinan SLD terbaru sehingga teknisi darurat harus menebak fungsi setiap MCCB.</p>

  </details>

  <details>
  <summary><h3>E. Spesifikasi Pelat Nama (Nameplate) Panel Sesuai IEC 61439-1</h3></summary>
  <p><strong>Catatan:</strong> Memastikan identitas teknis dan legal rakitan panel tertulis permanen sesuai mandat standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun isi pelat nama resmi (nameplate) MDP/SDP yang memenuhi ketentuan penandaan IEC 61439-1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data wajib pada nameplate (IEC 61439-1 Klausul 6.1): nama/merek assembly manufacturer, nomor seri/identitas unik, tanggal pembuatan, standar acuan (IEC 61439-1 & -2).</li>
    <li>Rating listrik kunci: U_n, U_e, f_n, I_nA, I_cw/I_pk (atau I_cc), kode IP, dan Form pemisahan internal.</li>
    <li>Ketahanan dan permanensi bahan label (logam terukir atau akrilik grafir tahan pudar/panas) — bukan stiker kertas printer biasa.</li>
    <li>Pemasangan label peringatan keselamatan: tanda segitiga bahaya tegangan tinggi (ISO 7010 W012), nomor jalur sirkit tiap pemutus, dan label arc flash (bila tersedia hasil studinya).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nameplate; I_nA; I_cw/I_pk; ISO 7010 W012 (simbol bahaya listrik). Sumber: IEC 61439-1:2020 Klausul 6.1 & 10.2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist validasi nameplate: pastikan semua angka rating pada pelat nama cocok dengan laporan verifikasi desain dan deklarasi kesesuaian pabrik; pastikan teks tetap terbaca meski terkena usapan air/kain (uji gosok ringan sesuai Klausul 10.2.7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel baru diserahkan tanpa nameplate manufaktur maupun nilai I_cw/I_nA; hanya terdapat stiker bertuliskan 'MDP Gedung A'. Tanpa data ini, inspektur SLO atau auditor K3 tidak dapat memverifikasi kecocokan panel terhadap arus hubung singkat jaringan. Latihan: Rancang draf teks nameplate lengkap untuk MDP 1.250 A, 400 V, 50 Hz, Form 3b, IP54, I_cw 36 kA/1 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pelat nama wajib panel LV; desain papan peringatan K3 arsitektural berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perancangan dokumen dan identitas Bab 18 sebelum masuk ke tahap pengujian akhir Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan arus pemutus terbesar pada satu outgoing atau daya trafo sebagai I_nA panel tanpa memperhitungkan batas termal busbar utama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Verifikasi Desain, Uji Rutin Pabrik, dan Komisioning Panel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan 13 butir verifikasi desain (design verification) dari uji rutin 100% unit (routine verification), serta menjabarkan langkah pelaksanaan FAT, SAT, dan inspeksi awal berbeban.</p>

  <details>
  <summary><h3>A. Ringkasan Verifikasi Desain (Design Verification) IEC 61439-1</h3></summary>
  <p><strong>Catatan:</strong> Mengulas daftar lengkap kategori verifikasi desain yang menjadi tanggung jawab original manufacturer untuk membuktikan kelayakan arsitektur panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan 13 butir design verification IEC 61439-1 pada dokumen serah-terima pabrikan panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok konstruksi: (1) kekuatan material & bagian (korosi, stabilitas termal, glow-wire, UV, lifting, IK, marking); (2) derajat proteksi IP; (3) clearance; (4) creepage; (5) proteksi kejut listrik & kontinuitas PE; (6) integrasi komponen; (7) sirkuit & koneksi internal; (8) terminal eksternal.</li>
    <li>Kelompok performa: (9) sifat dielektrik (uji tegangan frekuensi daya & impuls); (10) batas kenaikan suhu; (11) ketahanan hubung singkat (I_cw/I_pk/I_cc); (12) EMC; (13) operasi mekanik (hingga siklus tertentu).</li>
    <li>Catatan penting: tidak semua butir harus melalui uji laboratorium penuh; beberapa butir (seperti kenaikan suhu ≤ 1.600 A atau jarak bebas) diizinkan lewat perhitungan/asesmen aturan desain.</li>
    <li>Verifikasi bahwa laporan uji diterbitkan oleh laboratorium terakreditasi atau disertai jejak bukti valid dari OEM.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Design verification (13 butir IEC 61439-1 Klausul 10); testing vs comparison vs assessment. Sumber: IEC 61439-1:2020 Klausul 10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah peninjauan berkas OEM: (1) periksa matriks 13 butir verifikasi desain terhadap spesifikasi sistem yang dipesan; (2) pastikan konfigurasi panel proyek masih berada dalam batas amplop teruji (arus, ukuran kubikel, IP, Form, merek pemutus); (3) tandai bila ada deviasi yang memerlukan asesmen tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemasok melampirkan sertifikat 'uji tipe IEC 61439' yang ternyata hanya menguji boks kosong (IEC 62208) tanpa uji kenaikan suhu atau ketahanan hubung singkat busbar. Dokumen tersebut belum memenuhi verifikasi desain PSC-assembly IEC 61439-2. Latihan: Kelompokkan 13 butir verifikasi desain IEC 61439-1 ke dalam kategori 'Konstruksi' vs 'Performa Elektrik-Termal'.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyediakan panduan peninjauan dokumen uji tipe; tidak menggantikan standar laboratorium penguji (ISO/IEC 17025).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh teori Bab 1–18 dengan pembuktian mutu resmi sebelum unit masuk ke uji rutin pabrik (Subbab 19.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima laporan uji desain milik model kubikel lain berating 630 A Form 1 sebagai bukti kepatuhan untuk MDP 2.000 A Form 4b.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi Rutin Pabrik (Routine Verification) dan FAT</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemeriksaan wajib yang harus dilakukan pada 100% setiap unit panel jadi di bengkel sebelum dikirim ke lokasi proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol Factory Acceptance Test (FAT) sesuai persyaratan verifikasi rutin IEC 61439-1 Klausul 11.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan konstruksi: IP, clearance & creepage visual, proteksi kejut & kontinuitas sirkuit PE, pemasangan komponen, sirkuit internal, terminal eksternal, dan operasi mekanik (pintu, kunci, interlock, racking ACB).</li>
    <li>Pemeriksaan performa elektrikal: uji dielektrik (power-frequency withstand voltage), uji resistansi isolasi (megger bila perlu sebagai pemeriksaan tambahan/pengganti kondisi khusus sesuai aturan), serta verifikasi pengawatan & uji fungsi kontrol.</li>
    <li>Pengecekan acak torsi baut busbar dan verifikasi visual seluruh tanda torque seal (witness mark).</li>
    <li>Penerbitan lembar hasil FAT bertanda tangan dan deklarasi kesesuaian (Declaration of Conformity).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Routine verification (IEC 61439-1 Klausul 11); FAT (Factory Acceptance Test); uji fungsi mekanik & elektrik. Sumber: IEC 61439-1:2020 Klausul 11.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pelaksanaan FAT efisien: (1) periksa kesesuaian BOM, dimensi, nameplate, dan label terhadap SLD; (2) uji fungsi mekanik seluruh handle, pintu, dan interlock; (3) uji kontinuitas PE; (4) lepas komponen elektronik sensitif/SPD lalu jalankan uji dielektrik; (5) pasang kembali SPD/meter lalu lakukan uji fungsi listrik kontrol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama FAT di pabrik, uji mekanik interlock PLN-Genset menemukan bahwa kedua pemutus masih bisa ditutup bersamaan akibat celah tuas mekanik 4 mm yang kendor. Temuan diperbaiki langsung di pabrik sebelum panel dikirim ke lokasi gedung. Latihan: Sebutkan 4 komponen elektronik dalam MDP yang wajib diputus/diisolasi sebelum melaksanakan uji tegangan tinggi dielektrik (hipot).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada protokol inspeksi pabrik; rincian uji tegangan/megger diuraikan pada Subbab 19.C.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi desain OEM (Subbab 19.A) dan mendahului pengiriman menuju SAT (Subbab 19.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan uji tegangan tinggi AC (1.890 V) dengan modul digital power meter dan SPD masih terhubung penuh sehingga merusak instrumen elektronik.</p>

  </details>

  <details>
  <summary><h3>C. Uji Resistansi Isolasi (Megger), Uji Dielektrik, dan Kontinuitas PE</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan nilai uji, alat ukur, dan kriteria lulus standar untuk tiga pengujian elektrikal keselamatan utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tegangan uji megger/hipot yang tepat dan menafsirkan kriteria lulus untuk uji isolasi serta kontinuitas PE.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji resistansi isolasi (Insulation Resistance / Megger): lazim memakai 500 V DC atau 1.000 V DC (untuk U_n ≤ 500 V AC); kriteria umum aman minimum ≥ 1 MΩ (praktik panel baru kering umumnya puluhan hingga ratusan MΩ).</li>
    <li>Uji tegangan ketahanan frekuensi daya (dielectric test, 50 Hz): tegangan uji tergantung U_i (mis. 1.890 V AC untuk 300 &lt; U_i ≤ 690 V) selama 1 detik pada uji rutin; lulus bila tak ada tembus isolasi (flashover/breakdown).</li>
    <li>Uji kontinuitas sirkuit proteksi (PE): menggunakan sumber arus uji untuk memastikan hambatan antar-pintu/bodi ke terminal PE utama &lt; 0,1 Ω.</li>
    <li>Aturan keselamatan pengujian: lepas semua beban eksternal, instrumen meter, unit trip elektronik (bila disyaratkan pabrikan), dan SPD sebelum tegangan tinggi diterapkan; lakukan pengosongan muatan (discharging) pasca-uji.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_iso (resistansi isolasi, MΩ); U_test (tegangan uji dielektrik, V AC); R_PE (resistansi kontinuitas bumi, Ω). Sumber: IEC 61439-1:2020 Klausul 10.9, 10.5.2 & 11.9–11.10; PUIL 2020 Bagian 6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji isolasi 6 kombinasi dasar: L1-L2, L2-L3, L3-L1, L1-N, L2-N, L3-N, serta masing-masing L1/L2/L3/N terhadap PE (dengan semua pemutus posisi ON dan beban dilepas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP baru setelah tiba di lokasi lembap menunjukkan hasil megger L2-PE sebesar 0,4 MΩ (&lt; 1 MΩ). Pemeriksaan menemukan serbuk gergaji/geram aluminium menempel di antara isolator fasa L2 dan rangka baja akibat pengeboran lubang kabel di lokasi. Pembersihan total menaikkan R_iso ke &gt;200 MΩ. Latihan: Tentukan nilai minimum R_iso dan tegangan uji megger untuk panel SDP 400 V sesuai PUIL 2020.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup prosedur uji panel tegangan rendah; uji tan-delta/partial discharge untuk tegangan menengah di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data teknis wajib yang dicantumkan dalam laporan FAT dan SAT (Subbab 19.B & 19.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengebor lubang tambahan pada atap panel jadi tanpa membentangkan terpal penangkap geram sehingga serpihan logam jatuh ke atas busbar dan merusak isolasi.</p>

  </details>

  <details>
  <summary><h3>D. Site Acceptance Test (SAT) dan Prosedur Pra-Energi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan panel tidak mengalami kerusakan selama transportasi, penyimpanan, dan pemasangan di lokasi gedung sebelum dialiri tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa pra-energi dan SAT secara disiplin sebelum menutup pemutus utama untuk pertama kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan fisik pasca-pengiriman: penyok enklosur, keretakan isolator akibat getaran truk, kekencangan baut yang bisa mengendur saat transport, dan kebersihan debu konstruksi.</li>
    <li>Uji ulang megger (IR), uji kontinuitas PE, dan uji urutan fasa (phase sequence) setelah seluruh kabel feeder masuk diterminasi.</li>
    <li>Verifikasi bahwa seluruh dial setelan L/S/I/G telah disetel tepat sesuai Protection Setting Schedule (Bab 12.E).</li>
    <li>Prosedur energisasi bertahap (step-by-step energization): incoming tanpa beban → cek tegangan antar-fasa & fasa-netral → hidupkan outgoing satu per satu sambil memantau arus awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SAT (Site Acceptance Test); pra-energi (pre-energization checklist); step-by-step energization. Sumber: IEC 61439-1; PUIL 2020 Bagian 6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aman energisasi perdana: (1) pastikan izin kerja (LOTO dilepas) dan seluruh personel menjauh dari muka panel; (2) nyalakan incoming utama sambil semua outgoing OFF; (3) ukur tegangan L1-L2, L2-L3, L3-L1 (~400 V), L-N (~230 V), dan cek urutan fasa; (4) nyalakan outgoing secara bertahap sambil mencatat arus awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama transportasi, mur penyangga busbar tengah MDP kendor setengah putaran. Pemeriksaan ulang visual dan torque check saat SAT mendeteksi hal tersebut sebelum panel dialiri daya 1.200 A. Latihan: Susun daftar periksa 8 butir utama pra-energi untuk SDP baru yang baru saja selesai ditarik kabel feedernya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas komisioning panel MDP/SDP gedung; pengujian sinkronisasi paralel generator di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil FAT pabrik (Subbab 19.B) dengan operasi perdana dan termografi pasca-beban (Subbab 19.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menutup incoming utama beserta seluruh outgoing beban gedung sekaligus pada penyalaan perdana tanpa mengukur tegangan dan urutan fasa terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>E. Inspeksi Termografi Awal dan Uji Beban Dasar Pasca-Energi</h3></summary>
  <p><strong>Catatan:</strong> Mengambil data baseline suhu panel pada beban stabil awal untuk mendeteksi cacat tersembunyi sebelum masa pemeliharaan berakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan pemindaian kamera termal inframerah (baseline thermal scan) dan mencatat parameter dasar beban panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan inspeksi baseline: menangkap sambungan kurang kencang, ketidakseimbangan arus fasa ekstrem, atau busbar berbeban berlebih sejak hari pertama operasi.</li>
    <li>Syarat beban valid: pemindaian termografi paling efektif saat panel beroperasi minimal 40–60% dari beban desain dan telah mencapai keseimbangan termal (≥ 1–2 jam stabil).</li>
    <li>Pengaturan kamera termal: koreksi nilai emisivitas (ε ≈ 0,95 pada permukaan cat/selongsong isolasi/lakban hitam listrik vs ε rendah 0,15–0,30 pada tembaga mengkilap!).</li>
    <li>Penyimpanan foto visual berdampingan dengan foto termal sebagai data pembanding (baseline) untuk audit tahunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Emisivitas (ε); ΔT (selisih suhu antara titik sambungan terhadap referensi sejenis/fasa tetangga); thermogram baseline. Sumber: panduan inspeksi termografi NETA MTS / ISO 18434-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pembacaan cepat selisih suhu antar-fasa sejenis (ΔT, pendekatan praktis pemeliharaan): ΔT &lt; 10 K = normal/pantau; 10–20 K = anomali sedang (jadwalkan pengecekan torsi saat shutdown berikutnya); &gt; 20–40 K = kritis (tindakan segera untuk mencegah kegagalan/kebakaran).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat inspeksi baseline MDP berbeban 55%, kamera termal membaca suhu busbar tembaga telanjang mengkilap tampak hanya 38 °C, sedangkan sambungan berselongsong di dekatnya terbaca 84 °C. Kesalahan pengaturan ε = 0,95 membuat logam mengkilap memantulkan suhu ruang yang sejuk sehingga menyamarkan panas sebenarnya! Solusi: gunakan target emisivitas terkoreksi (atau stiker uji hitam matte saat panel padam). Latihan: Jelaskan mengapa pemindaian termal saat beban baru 5% tidak dapat membuktikan sambungan baut benar-benar aman.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penggunaan dasar termografi sebagai inspeksi komisioning; sertifikasi analis termografi (Level I/II) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data awal wajib yang diteruskan ke pemeliharaan preventif Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengarahkan kamera termal langsung ke busbar tembaga telanjang mengkilap tanpa menyesuaikan pengaturan emisivitas sehingga suhu panas aktual tidak terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Pemeliharaan Preventif, Diagnostik Gangguan, dan Audit Kepatuhan Panel</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum program pemeliharaan berkala MDP/SDP, teknik diagnostik gangguan isolasi/sambungan, mitigasi risiko arc flash tingkat panel, serta daftar periksa audit kepatuhan PUIL 2020 & IEC 61439.</p>

  <details>
  <summary><h3>A. Program Pemeliharaan Preventif Berbasis Kondisi (PM Berkala)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun jadwal inspeksi tahunan dan bulanan untuk memperpanjang umur panel serta mencegah pemadaman tak terencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jadwal pemeliharaan preventif berlapis (visual tanpa padam vs pembersihan & pengencangan saat shutdown).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inspeksi rutin bulanan/kuartalan (tanpa padam): cek suara dengung abnormal/korona, bau ozon/hangus, pembacaan arus/tegangan/ketidakseimbangan fasa, indikator lampu, status SPD, dan kebersihan filter kipas.</li>
    <li>Inspeksi termografi inframerah (6–12 bulan sekali) pada beban puncak normal.</li>
    <li>Pemeliharaan tahunan (dengan shutdown & LOTO): pembersihan debu konduktif/sarang serangga, pengecekan tanda witness mark baut (hanya kencangkan ulang bila bergeser atau terdeteksi panas!), uji resistansi isolasi, dan uji fungsi mekanik pemutus.</li>
    <li>Evaluasi kondisi gasket pintu, breather drain, dan fungsi pemanas anti-kondensasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PM (Preventive Maintenance); LOTO (Lockout/Tagout); partial shutdown. Sumber: NFPA 70B (referensi praktis PM kelistrikan); NETA MTS; IEC 61439-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks tindakan PM: pisahkan secara tegas item yang boleh dikerjakan saat bertegangan (pembacaan meter luar pintu/termografi melalui jendela IR) dari item yang wajib mematikan sumber dan mengunci LOTO (pembersihan dalam, cek baut, cabut arc chute).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengencangan ulang (re-torquing) seluruh baut busbar tembaga secara membabi buta setiap tahun justru berisiko merusak ulir dan menghilangkan daya pegas ring Belleville. Praktik modern lebih mengandalkan inspeksi termografi ditambah pengecekan visual torque seal (witness mark). Latihan: Buat jadwal PM 12 bulan ringkas untuk MDP gedung perkantoran.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada panel MDP/SDP gedung dan industri ringan; perawatan gardu tegangan tinggi di luar ruang lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan baseline data SAT/termografi dari Bab 19 sebagai acuan pembandingan tren tahunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membersihkan debu di dalam panel menggunakan sapu berbulu sintetis penghasil listrik statis atau meniup debu ke komponen elektronik dengan kompresor udara basah.</p>

  </details>

  <details>
  <summary><h3>B. Diagnostik Gangguan Umum: Hot Spot, Korosi, Tracking, dan Nuisance Trip</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan pohon diagnosis cepat untuk mengidentifikasi akar masalah gangguan paling umum pada MDP/SDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanda fisik dan elektrikal antara kegagalan sambungan mekanis, degradasi isolator, beban lebih harmonik, dan trip palsu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Anomali hot spot lokal pada satu baut/lug → akar masalah umum: torsi kurang, oksidasi/creep Al, atau korosi bimetal Cu-Al.</li>
    <li>Pemanasan merata pada seluruh panjang busbar fasa tunggal → akar masalah: ketidakseimbangan beban 1-fasa ekstrem; pada busbar netral → arus harmonik orde ke-3.</li>
    <li>Jejak arang hitam bercabang seperti akar pada permukaan isolator → fenomena electrical tracking akibat debu lembap/PD berlebih.</li>
    <li>Trip berulang pemutus tanpa tanda hubung singkat → cek kenaikan suhu ambien kompartemen (derating), harmonik pada trip termomagnetik, atau setelan dial I_r/I_g yang keliru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Electrical tracking; imbalance ratio (%); nuisance tripping; thermal pattern diagnostics. Sumber: panduan diagnostik NETA MTS; IEC 60664-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur investigasi 4 langkah: (1) dokumentasikan kondisi saat kejadian (arus fasa, suhu ruang, cuaca lembap, perubahan beban terakhir); (2) isolasi area & periksa tanda warna logam (biru/ungu pada tembaga = overheating berat); (3) ukur parameter R_iso, kontinuitas, dan arus aktual True-RMS; (4) perbaiki akar penyebab, bukan sekadar mereset pemutus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu MCCB 250 A sering trip pukul 13.00–15.00 siang setiap hari kerja. Pengukuran menunjukkan arus beban stabil 215 A (di bawah I_n = 250 A), tetapi suhu udara di dalam lemari IP54 mencapai 58 °C akibat kipas berfilter tersumbat debu tebal. Pembersihan filter dan perbaikan ventilasi menghentikan trip tersebut. Latihan: Diagnosa dua kemungkinan akar penyebab bila busbar fasa R-S-T dingin namun busbar Netral bersuhu 92 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada diagnostik tingkat panel; investigasi forensik kebakaran kelistrikan hukum berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh ilmu kegagalan dari Bab 3–17 ke dalam kemampuan troubleshooting nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus-menerus menyalakan kembali pemutus yang trip atau menaikkan setelan arus trip tanpa menyelidiki penyebab panas/gangguan.</p>

  </details>

  <details>
  <summary><h3>C. Mitigasi Risiko Busur Api (Arc Flash) Tingkat Panel</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan langkah desain dan perangkat keras pada MDP/SDP yang mengurangi risiko cedera akibat busur api internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali perbedaan panel standar (Form 4b) vs panel teruji busur internal (IEC TS 61641) serta opsi pengurangan energi busur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peringatan batas konsep: kompartementalisasi Form 4b (IEC 61439-2) membantu membatasi perambatan busur, tetapi tidak setara dengan sertifikasi arc-fault containment (IEC TS 61641).</li>
    <li>Teknologi pengurangan energi busur pada desain panel: isolasi penuh busbar, sekat pengurang risiko jatuh alat, sistem ZSI (Bab 11.D), serta sakelar mode pemeliharaan (Maintenance Mode / ARMS).</li>
    <li>Pemasangan jendela inspeksi termografi (IR viewing window) agar pemindaian suhu dapat dilakukan saat pintu panel tetap tertutup terkunci.</li>
    <li>Tanggung jawab pelabelan peringatan batas bahaya kejut/arc flash di luar pintu MDP sesuai standar K3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IEC TS 61641:2014 (panduan uji busur internal LV); IR viewing window; ARMS/ERMS (Arc-flash Reduction Maintenance System); label peringatan. Sumber: IEC TS 61641; NFPA 70E (rujukan batas keselamatan kerja).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar mitigasi praktis pada pengadaan panel MDP baru: (1) pastikan proteksi sentuh IPXXB/shroud lengkap di seluruh area busbar; (2) aktifkan fitur ZSI atau maintenance mode untuk memangkas waktu trip saat ada pekerja di depan panel; (3) tambahkan IR viewing window pada kompartemen sambungan utama arus besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi melakukan inspeksi termografi dengan membuka penuh pintu MDP 2.000 A yang sedang aktif tanpa APD memadai. Pemasangan jendela inspeksi inframerah (IR window) pada pintu luar memungkinkan inspeksi rutin tanpa memaparkan tubuh ke bagian bertegangan. Latihan: Jelaskan mengapa panel berspesifikasi Form 4b tetap memerlukan label bahaya arc flash.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan pengenalan mitigasi tingkat desain panel; perhitungan energi insiden (cal/cm²) dan pemilihan kategori APD lengkap dibahas di rumpun K3 Kelistrikan dan Bahaya Arc Flash.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fitur ZSI (Bab 11.D) dan batasan Form 4 (Bab 2.D) ke keselamatan operator.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jendela kaca akrilik biasa di pintu panel dapat digunakan untuk pemindaian kamera termal inframerah (kaca/akrilik memblokir radiasi IR gelombang panjang).</p>

  </details>

  <details>
  <summary><h3>D. Strategi Peningkatan Kapasitas dan Retrofit Panel Existing</h3></summary>
  <p><strong>Catatan:</strong> Menangani penambahan beban gedung pada MDP/SDP lama tanpa melanggar batas termal dan hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kelayakan penambahan outgoing MCCB baru atau penggantian pemutus di panel existing secara aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kapasitas awal sebelum retrofit: periksa batas I_nA busbar utama, nilai I_cw/I_pk terhadap trafo saat ini (atau trafo yang baru diperbesar), dan sisa ruang disipasi panas.</li>
    <li>Masalah pencampuran komponen baru ke dalam amplop desain lama (modifikasi di luar verifikasi OEM).</li>
    <li>Dampak penggantian trafo gedung menjadi lebih besar (mis. 630 kVA ke 1.000 kVA): arus hubung singkat melonjak dan berpotensi melampaui I_cu/I_cw panel existing!</li>
    <li>Pilihan solusi aman: penambahan panel ekstensi terkoordinasi, upgrade MCCB ke seri pembatas arus, atau penggantian total rakitan panel usang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Retrofit panel; derating & uprating; verifikasi amplop kapasitas pasca-modifikasi. Sumber: IEC 61439-1:2020; PUIL 2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi retrofit: (1) hitung ulang beban total baru + rugi daya P_tot setelah tambahan komponen; (2) verifikasi ulang I''_k bila ada perubahan kapasitas trafo hulu; (3) periksa kesesuaian warna kabel baru (PUIL 2020) vs lama (PUIL 2000) dan beri penandaan jelas; (4) perbarui SLD as-built dan jalankan uji ulang isolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gedung mall menaikkan kapasitas trafo dari 800 kVA ke 1.600 kVA namun tetap memakai MDP lama ber-I_cw 25 kA. Karena arus hubung singkat melonjak di atas 35 kA, MDP lama berisiko hancur secara mekanis jika terjadi gangguan besar sebelum sempat diputus. Latihan: Sebutkan 4 hal teknis yang wajib dihitung ulang ketika menambahkan 2 MCCB outgoing 250 A pada satu SDP existing.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada evaluasi kelayakan teknis retrofit; kalkulasi biaya kapital konstruksi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kembali hampir seluruh bab (Bab 1, 5, 7, 9, 10, 14, 16) dalam skenario nyata peremajaan gedung.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melubangi busbar MDP existing untuk menambah penyulang baru tanpa memeriksa sisa KHA busbar, keseimbangan suhu, dan kapasitas lubang baut.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Audit Kepatuhan PUIL 2020 dan IEC 61439</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan instrumen audit akhir yang ringkas dan dapat langsung dipakai untuk menilai kelaikan satu unit MDP/SDP baru maupun existing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan audit kepatuhan panel secara menyeluruh mencakup aspek dokumen, elektrikal, termal, mekanikal, dan penandaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilar dokumen & identitas: keberadaan nameplate IEC 61439 lengkap, deklarasi kesesuaian, SLD as-built di saku pintu, dan jadwal setelan proteksi.</li>
    <li>Pilar elektrikal & proteksi: kecocokan I_cu/I_cs/I_cw, koordinasi hulu-hilir, isolasi busbar N, bonding pintu PE (&lt;0,1 Ω), dan pengamanan SPD/CT/lampu indikator.</li>
    <li>Pilar mekanikal & lingkungan: kesesuaian IP/IK aktual (kondisi gasket & gland), pemisahan internal IPXXB, clearance/creepage, serta phase barrier terpasang.</li>
    <li>Pilar identifikasi & termal: konsistensi kode warna R-S-T-N-PE dan label alfanumerik, witness mark baut, kondisi filter kipas, dan rekaman termografi bersih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit kepatuhan (compliance audit); temuan kritis (critical non-conformity) vs minor; tindakan korektif (CAPA). Sumber: PUIL 2020 (SNI 0225:2020); IEC 61439-1:2020; IEC 61439-2:2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem penilaian temuan audit: (1) Kritis (berisiko kejut/kebakaran langsung: mis. PE terputus, IPXXB bolong, I_cu &lt; I''_k, warna hijau-kuning dipakai sebagai fasa) → wajib perbaikan segera sebelum operasi dilanjutkan; (2) Mayor (berisiko kerusakan dini: hot spot &gt;20 K, tidak ada phase barrier, SPD tanpa pengaman) → perbaikan terjadwal dekat; (3) Minor (kelengkapan label/dokumen) → selesaikan pada siklus PM berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit pada satu SDP lantai gedung menemukan 1 temuan kritis (kabel hijau-kuning dipakai sebagai fasa lampu darurat), 1 mayor (selisih suhu baut incoming 28 K), dan 1 minor (SLD dalam pintu belum diperbarui). Seluruh temuan dicatat dengan foto bukti, lokasi tag, dan batas waktu perbaikan. Latihan: Terapkan daftar periksa 4 pilar ini untuk mengaudit secara konseptual satu panel SDP di fasilitas sekitar Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Instrumen audit teknis internal; tidak menggantikan penerbitan Sertifikat Laik Operasi (SLO) resmi dari Lembaga Inspeksi Teknik berwenang di Indonesia.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh pengetahuan Buku 14 menjadi alat kendali mutu lapangan yang siap pakai.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui panel beroperasi penuh hanya karena lampu indikator menyala dan tidak terjadi trip sesaat tanpa memeriksa rating hubung singkat, bonding PE, dan dokumentasi as-built.</p>

  </details>

</details>

<details>
<summary><strong>Daftar Pustaka Utama</strong></summary>
<ul>
  <li><strong>BSN.</strong> (2020). <em>SNI 0225:2020 — Persyaratan Umum Instalasi Listrik (PUIL 2020)</em>. Jakarta: Badan Standardisasi Nasional. (Serta perbandingan historis SNI 04-0225-2000/PUIL 2000 dan PUIL 2011).</li>
  <li><strong>IEC.</strong> (2020). <em>IEC 61439-1:2020 (Ed. 3.0) — Low-voltage switchgear and controlgear assemblies — Part 1: General rules</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC.</strong> (2020). <em>IEC 61439-2:2020 — Low-voltage switchgear and controlgear assemblies — Part 2: Power switchgear and controlgear assemblies</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC.</strong> (2024). <em>IEC 60947-2:2024 — Low-voltage switchgear and controlgear — Part 2: Circuit-breakers</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC.</strong> (2016). <em>IEC 60909-0:2016 — Short-circuit currents in three-phase a.c. systems — Part 0: Calculation of currents</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC.</strong> (2011). <em>IEC 60865-1:2011 — Short-circuit currents — Calculation of effects — Part 1: Definitions and calculation methods</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC.</strong> (2020). <em>IEC 60664-1:2020 — Insulation coordination for equipment within low-voltage supply systems — Part 1: Principles, requirements and tests</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC.</strong> (2022). <em>IEC TR 60890:2022 — A method of temperature-rise verification of low-voltage switchgear and controlgear assemblies by calculation</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC.</strong> (2021). <em>IEC 60445:2021 — Basic and safety principles for man-machine interface, marking and identification — Identification of equipment terminals, conductor terminations and conductors</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC.</strong> (2013). <em>IEC 60529 — Degrees of protection provided by enclosures (IP Code)</em>; dan <em>IEC 62262 — Degrees of protection provided by enclosures for electrical equipment against external mechanical impacts (IK Code)</em>.</li>
  <li><strong>IEC.</strong> (2018). <em>IEC 60364-5-52 / IEC 60364-5-54 — Low-voltage electrical installations: Selection and erection of electrical equipment, wiring systems, and earthing arrangements</em>.</li>
  <li><strong>IEC.</strong> (2014). <em>IEC TS 61641:2014 (Ed. 3.0) — Enclosed low-voltage switchgear and controlgear assemblies — Guide for testing under conditions of arcing due to internal fault</em>.</li>
  <li><strong>DIN.</strong> (1975). <em>DIN 43671 — Current-carrying capacity for copper busbars</em>; dan <em>DIN 43670 — Current-carrying capacity for aluminium busbars</em>. Deutsches Institut für Normung.</li>
  <li><strong>IEEE.</strong> (2008). <em>IEEE Std 605 — IEEE Guide for Bus Design in Air Insulated Substations</em>; dan <em>IEEE Std 519 — Recommended Practice and Requirements for Harmonic Control in Electric Power Systems</em>.</li>
  <li><strong>Copper Development Association (CDA).</strong> <em>Copper for Busbars: Guidance for Design and Installation</em>.</li>
</ul>
</details>
