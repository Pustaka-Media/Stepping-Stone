<h1>Api yang Terlihat: Termografi Inframerah untuk Pabrik</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Batas Cakupan:</strong> Program termografi: prinsip dan kamera IR; target (koneksi listrik longgar, motor, bearing, coupling, refractory, steam trap); emissivity dan refleksi; kriteria delta-T dan peringkat temuan; pelaporan dan tindak lanjut; integrasi dengan CMMS (milik Buku 24 (Rekayasa Terapan dan Keandalan)). TIDAK membahas desain kamera IR dan sensor (milik rumpun Sensor dan Aktuator di Kontrol Mekatronika dan Robotika), tidak membahas termografi bangunan resmi (di luar cakupan seri ini), dan tidak membahas kelistrikan detail (milik bidang 04 KELISTRIKAN)</p>

<p><strong>Rujukan Standar Utama:</strong></p>
<ul>
  <li>ISO 18434-1:2008, <em>Condition monitoring and diagnostics of machines — Thermography — Part 1: General procedures</em> (edisi pertama, 1 Maret 2008; rentang spektral 0,75–15 &mu;m, Lampiran A normatif metode reflektor).</li>
  <li>ISO 18436-7:2014, <em>Condition monitoring and diagnostics of machines — Requirements for qualification and assessment of personnel — Part 7: Thermography</em> (Kategori I: 32 jam/12 bulan; Kategori II: 64 jam/24 bulan; Kategori III: 96 jam/48 bulan).</li>
  <li>ANSI/NETA MTS-2023, Tabel 100.18, kriteria prioritas &Delta;<em>T</em> untuk inspeksi termografi peralatan listrik.</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan Termografi Inframerah dalam Perawatan Prediktif Pabrik</h2></summary>

<p><em>Konteks bab:</em> Bab pembuka memetakan peran termografi inframerah (IRT) dalam strategi perawatan berbasis kondisi pabrik, membedakan inspeksi kualitatif dan kuantitatif menurut ISO 18434-1:2008, serta menetapkan batas wewenang terhadap disiplin kelistrikan dan instrumen.</p>

  <details>
  <summary><h3>A. Posisi IRT pada kurva P-F dan strategi perawatan berbasis kondisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis posisi irt pada kurva p-f dan strategi perawatan berbasis kondisi agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional posisi irt pada kurva p-f dan strategi perawatan berbasis kondisi merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>&Delta;t</em><sub>P-F</sub> = <em>t</em><sub>F</sub> &minus; <em>t</em><sub>P</sub>; interval inspeksi <em>t</em><sub>insp</sub> &le; 0,5 &times; <em>&Delta;t</em><sub>P-F</sub>.</li>
    <li>Studi kasus angka pada posisi irt pada kurva p-f dan strategi perawatan berbasis kondisi dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menyamakan selang inspeksi termografi tahunan untuk semua aset tanpa memperhitungkan kekritisan dan laju degradasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan posisi irt pada kurva p-f dan strategi perawatan berbasis kondisi menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>&Delta;t</em><sub>P-F</sub> = <em>t</em><sub>F</sub> &minus; <em>t</em><sub>P</sub>; interval inspeksi <em>t</em><sub>insp</sub> &le; 0,5 &times; <em>&Delta;t</em><sub>P-F</sub>.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek posisi irt pada kurva p-f dan strategi perawatan berbasis kondisi.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika selang P-F sambungan busbar dari panas awal hingga kegagalan busur adalah 12 minggu, maka interval inspeksi maksimum adalah 0,5 &times; 12 = 6 minggu (atau bulanan untuk aset kritis).</p>
  <p><em>Latihan:</em> Hitung interval inspeksi maksimum bila suatu bantalan motor memiliki estimasi selang P-F termal 28 hari dan faktor pengaman manajemen 0,4.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 1.A hanya mencakup prosedur terapan posisi irt pada kurva p-f dan strategi perawatan berbasis kondisi (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 16 (integrasi CMMS) dan Buku 24 untuk penjadwalan order kerja preventif.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan selang inspeksi termografi tahunan untuk semua aset tanpa memperhitungkan kekritisan dan laju degradasi.</p>

  <p><strong>Catatan:</strong> Pastikan arsip posisi irt pada kurva p-f dan strategi perawatan berbasis kondisi mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan termografi kualitatif dan kuantitatif komparatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data perbandingan termografi kualitatif dan kuantitatif komparatif dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional perbandingan termografi kualitatif dan kuantitatif komparatif merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>&Delta;T</em><sub>komp</sub> = <em>T</em><sub>target</sub> &minus; <em>T</em><sub>acuan</sub> (pada beban dan emisivitas setara).</li>
    <li>Studi kasus angka pada perbandingan termografi kualitatif dan kuantitatif komparatif dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menarik kesimpulan suhu absolut akurat dari citra kualitatif tanpa koreksi emisivitas dan suhu refleksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang perbandingan termografi kualitatif dan kuantitatif komparatif menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan kedudukan termografi inframerah dalam perawatan prediktif pabrik (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>&Delta;T</em><sub>komp</sub> = <em>T</em><sub>target</sub> &minus; <em>T</em><sub>acuan</sub> (pada beban dan emisivitas setara).</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek perbandingan termografi kualitatif dan kuantitatif komparatif.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dua fasa pada sakelar pisau memiliki <em>T</em><sub>target</sub> = 78 &deg;C dan <em>T</em><sub>acuan</sub> = 41 &deg;C pada beban sama; diperoleh <em>&Delta;T</em><sub>komp</sub> = 37 &deg;C sehingga masuk perhatian serius tanpa harus mengestimasi emisivitas absolut secara sempurna.</p>
  <p><em>Latihan:</em> Tentukan <em>&Delta;T</em><sub>komp</sub> bila tiga fasa kabel masing-masing terbaca 44 &deg;C, 46 &deg;C, dan 69 &deg;C pada beban seimbang.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1.B dibatasi pada evaluasi kondisi perbandingan termografi kualitatif dan kuantitatif komparatif berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan mode inspeksi cepat di lapangan pada Bab 7 dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menarik kesimpulan suhu absolut akurat dari citra kualitatif tanpa koreksi emisivitas dan suhu refleksi.</p>

  <p><strong>Catatan:</strong> Gunakan hasil perbandingan termografi kualitatif dan kuantitatif komparatif untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>C. Kualifikasi personel inspeksi sesuai ISO 18436-7:2014</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung kualifikasi personel inspeksi sesuai iso 18436-7:2014 di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional kualifikasi personel inspeksi sesuai iso 18436-7:2014 merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Syarat jam pelatihan &amp; pengalaman: Kat. I (32 jam, 12 bln); Kat. II (64 jam, 24 bln); Kat. III (96 jam, 48 bln).</li>
    <li>Studi kasus angka pada kualifikasi personel inspeksi sesuai iso 18436-7:2014 dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menugaskan teknisi tanpa kualifikasi untuk menyusun batas alarm dan memvalidasi program termografi pabrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada kualifikasi personel inspeksi sesuai iso 18436-7:2014 mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji kedudukan termografi inframerah dalam perawatan prediktif pabrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Syarat jam pelatihan &amp; pengalaman: Kat. I (32 jam, 12 bln); Kat. II (64 jam, 24 bln); Kat. III (96 jam, 48 bln).</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek kualifikasi personel inspeksi sesuai iso 18436-7:2014.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Seorang teknisi dengan 40 jam pelatihan dan 18 bulan pengalaman kerja termografi memenuhi batas minimum Kategori I, tetapi belum memenuhi syarat jam dan pengalaman Kategori II.</p>
  <p><em>Latihan:</em> Evaluasi kelayakan seorang insinyur keandalan yang memiliki 70 jam pelatihan resmi dan 20 bulan pengalaman untuk maju ke uji kompetensi Kategori II.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 1.C mengulas kualifikasi personel inspeksi sesuai iso 18436-7:2014 sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pembagian tugas pengumpulan data, verifikasi laporan, dan persetujuan program pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menugaskan teknisi tanpa kualifikasi untuk menyusun batas alarm dan memvalidasi program termografi pabrik.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan kualifikasi personel inspeksi sesuai iso 18436-7:2014 agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>D. Lingkup target mekanik dan listrik dalam program pabrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk lingkup target mekanik dan listrik dalam program pabrik merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional lingkup target mekanik dan listrik dalam program pabrik merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Rasio cakupan aset: <em>C</em><sub>aset</sub> = (<em>N</em><sub>terjadwal</sub> / <em>N</em><sub>kritis</sub>) &times; 100%.</li>
    <li>Studi kasus angka pada lingkup target mekanik dan listrik dalam program pabrik dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mencampurkan desain sensor IR internal atau audit termografi bangunan resmi ke dalam program pemeliharaan mesin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti lingkup target mekanik dan listrik dalam program pabrik dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik kedudukan termografi inframerah dalam perawatan prediktif pabrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Rasio cakupan aset: <em>C</em><sub>aset</sub> = (<em>N</em><sub>terjadwal</sub> / <em>N</em><sub>kritis</sub>) &times; 100%.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek lingkup target mekanik dan listrik dalam program pabrik.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dari 180 panel dan mesin berputar kritis, sebanyak 162 unit telah masuk rute bulanan, sehingga cakupan program mencapai 90,0%.</p>
  <p><em>Latihan:</em> Jika pabrik menambah 20 motor pompa baru dan hanya 15 yang dimasukkan ke rute IR, hitung ulang cakupan totalnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 1.D membatasi diri pada lingkup target mekanik dan listrik dalam program pabrik untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Memandu pemetaan rute inspeksi untuk target spesifik pada Bab 8 sampai Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mencampurkan desain sensor IR internal atau audit termografi bangunan resmi ke dalam program pemeliharaan mesin.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis lingkup target mekanik dan listrik dalam program pabrik wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan fisik IRT dan pelengkap NDT lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada keterbatasan fisik irt dan pelengkap ndt lain berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional keterbatasan fisik irt dan pelengkap ndt lain merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Uji silang multi-teknik: IRT (panas permukaan) + vibrasi (gaya mekanik) + ultrasonik (gesekan/lucutan korona).</li>
    <li>Studi kasus angka pada keterbatasan fisik irt dan pelengkap ndt lain dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menganggap tidak adanya anomali termal membuktikan komponen bebas dari cacat mekanik atau listrik laten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi keterbatasan fisik irt dan pelengkap ndt lain membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan kedudukan termografi inframerah dalam perawatan prediktif pabrik konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Uji silang multi-teknik: IRT (panas permukaan) + vibrasi (gaya mekanik) + ultrasonik (gesekan/lucutan korona).</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek keterbatasan fisik irt dan pelengkap ndt lain.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Bantalan bola yang mulai mengalami spalling dini sering terdeteksi lebih dulu oleh ultrasonik dan vibrasi frekuensi tinggi sebelum suhu rumah bantalan naik 5 &deg;C pada kamera IR.</p>
  <p><em>Latihan:</em> Susun urutan prioritas konfirmasi NDT ketika ditemukan kenaikan suhu lokal 8 &deg;C pada motor induksi 75 kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1.E khusus menangani aplikasi lapangan keterbatasan fisik irt dan pelengkap ndt lain sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Berdampingan dengan bahasan pelengkap pada Bab 10 (motor) dan Bab 11 (bantalan).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap tidak adanya anomali termal membuktikan komponen bebas dari cacat mekanik atau listrik laten.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka keterbatasan fisik irt dan pelengkap ndt lain terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 1 (Kedudukan Termografi Inframerah dalam Perawatan Prediktif Pabrik) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 2: Fisika Radiasi Termal dan Spektrum Inframerah</h2></summary>

<p><em>Konteks bab:</em> Bab ini membangun dasar fisika radiasi elektromagnetik pada rentang spektral 0,75–15 &mu;m agar pembaca memahami mengapa suhu yang terbaca kamera sangat dipengaruhi emisivitas, pantulan, dan transmisi media.</p>

  <details>
  <summary><h3>A. Spektrum elektromagnetik dan jendela atmosfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data spektrum elektromagnetik dan jendela atmosfer dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional spektrum elektromagnetik dan jendela atmosfer merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>c</em> = <em>&lambda;</em> &middot; <em>f</em>, dengan <em>c</em> = 2,998 &times; 10<sup>8</sup> m/s; jendela LWIR 8–14 &mu;m dan MWIR 3–5 &mu;m.</li>
    <li>Studi kasus angka pada spektrum elektromagnetik dan jendela atmosfer dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengasumsikan kaca biasa transparan terhadap radiasi LWIR 8–14 &mu;m sehingga membidik panel listrik lewat jendela kaca standar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada spektrum elektromagnetik dan jendela atmosfer mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji fisika radiasi termal dan spektrum inframerah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>c</em> = <em>&lambda;</em> &middot; <em>f</em>, dengan <em>c</em> = 2,998 &times; 10<sup>8</sup> m/s; jendela LWIR 8–14 &mu;m dan MWIR 3–5 &mu;m.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek spektrum elektromagnetik dan jendela atmosfer.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (hukum fisika radiasi termal).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Radiasi pada panjang gelombang <em>&lambda;</em> = 10 &mu;m (tengah pita LWIR) memiliki frekuensi <em>f</em> = 2,998 &times; 10<sup>8</sup> / (10 &times; 10<sup>&minus;6</sup>) = 2,998 &times; 10<sup>13</sup> Hz (29,98 THz).</p>
  <p><em>Latihan:</em> Hitung frekuensi gelombang elektromagnetik pada panjang gelombang 4,0 &mu;m (pita MWIR) dan 12,0 &mu;m (pita LWIR).</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 2.A mengulas spektrum elektromagnetik dan jendela atmosfer sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan pemilihan pita spektral operasi pada Bab 3 dan transmisi gas buang pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengasumsikan kaca biasa transparan terhadap radiasi LWIR 8–14 &mu;m sehingga membidik panel listrik lewat jendela kaca standar.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan spektrum elektromagnetik dan jendela atmosfer agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Hukum Stefan-Boltzmann dan daya pancar benda hitam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung hukum stefan-boltzmann dan daya pancar benda hitam di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional hukum stefan-boltzmann dan daya pancar benda hitam merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>E</em><sub>b</sub> = <em>&sigma;</em> &middot; <em>T</em><sup>4</sup>, dengan <em>&sigma;</em> = 5,670 &times; 10<sup>&minus;8</sup> W/(m<sup>2</sup>&middot;K<sup>4</sup>) dan <em>T</em> dalam kelvin.</li>
    <li>Studi kasus angka pada hukum stefan-boltzmann dan daya pancar benda hitam dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: memasukkan suhu dalam derajat Celsius langsung ke pangkat empat tanpa mengonversinya ke kelvin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti hukum stefan-boltzmann dan daya pancar benda hitam dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik fisika radiasi termal dan spektrum inframerah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>E</em><sub>b</sub> = <em>&sigma;</em> &middot; <em>T</em><sup>4</sup>, dengan <em>&sigma;</em> = 5,670 &times; 10<sup>&minus;8</sup> W/(m<sup>2</sup>&middot;K<sup>4</sup>) dan <em>T</em> dalam kelvin.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek hukum stefan-boltzmann dan daya pancar benda hitam.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (hukum fisika radiasi termal).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada suhu 80 &deg;C (353,15 K), benda hitam memancarkan daya total <em>E</em><sub>b</sub> = 5,670 &times; 10<sup>&minus;8</sup> &times; 353,15<sup>4</sup> = 882,0 W/m<sup>2</sup>.</p>
  <p><em>Latihan:</em> Bandingkan daya pancar benda hitam pada suhu 40 &deg;C dan 120 &deg;C dalam satuan W/m<sup>2</sup>, lalu hitung rasionya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 2.B membatasi diri pada hukum stefan-boltzmann dan daya pancar benda hitam untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada perhitungan rugi radiasi isolasi refraktori di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memasukkan suhu dalam derajat Celsius langsung ke pangkat empat tanpa mengonversinya ke kelvin.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis hukum stefan-boltzmann dan daya pancar benda hitam wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>C. Hukum pergeseran Wien untuk penentuan pita dominan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk hukum pergeseran wien untuk penentuan pita dominan merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional hukum pergeseran wien untuk penentuan pita dominan merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>&lambda;</em><sub>maks</sub> &middot; <em>T</em> = 2.897,8 &mu;m&middot;K.</li>
    <li>Studi kasus angka pada hukum pergeseran wien untuk penentuan pita dominan dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengira benda di suhu ruang tidak memancarkan energi inframerah hanya karena tidak berpijar tampak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi hukum pergeseran wien untuk penentuan pita dominan membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan fisika radiasi termal dan spektrum inframerah konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>&lambda;</em><sub>maks</sub> &middot; <em>T</em> = 2.897,8 &mu;m&middot;K.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek hukum pergeseran wien untuk penentuan pita dominan.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (hukum fisika radiasi termal).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Target pabrik bersuhu 80 &deg;C (353,15 K) memancarkan puncak radiasi pada <em>&lambda;</em><sub>maks</sub> = 2.897,8 / 353,15 = 8,21 &mu;m, tepat berada dalam pita LWIR.</p>
  <p><em>Latihan:</em> Tentukan panjang gelombang puncak radiasi untuk permukaan pipa uap 200 &deg;C dan dinding tanur 900 &deg;C.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2.C khusus menangani aplikasi lapangan hukum pergeseran wien untuk penentuan pita dominan sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kesesuaian kamera LWIR untuk suhu lingkungan pabrik dan kamera MWIR untuk target sangat panas.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengira benda di suhu ruang tidak memancarkan energi inframerah hanya karena tidak berpijar tampak.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka hukum pergeseran wien untuk penentuan pita dominan terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>D. Keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>&varepsilon;</em> + <em>&rho;</em> + <em>&tau;</em> = 1; untuk benda buram (<em>&tau;</em> = 0) berlaku <em>&rho;</em> = 1 &minus; <em>&varepsilon;</em>.</li>
    <li>Studi kasus angka pada keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengabaikan sifat pantul tinggi pada busbar tembaga baru atau aluminium telanjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>&varepsilon;</em> + <em>&rho;</em> + <em>&tau;</em> = 1; untuk benda buram (<em>&tau;</em> = 0) berlaku <em>&rho;</em> = 1 &minus; <em>&varepsilon;</em>.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (hukum fisika radiasi termal).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pelat baja tahan karat mengilap buram dengan <em>&varepsilon;</em> = 0,20 memantulkan <em>&rho;</em> = 1 &minus; 0,20 = 0,80 (80%) radiasi dari sekitarnya.</p>
  <p><em>Latihan:</em> Sebuah film polimer tipis memiliki <em>&tau;</em> = 0,65 dan <em>&varepsilon;</em> = 0,25. Hitung nilai reflektivitas <em>&rho;</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 2.D hanya mencakup prosedur terapan keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti prosedur koreksi emisivitas dan metode reflektor pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan sifat pantul tinggi pada busbar tembaga baru atau aluminium telanjang.</p>

  <p><strong>Catatan:</strong> Pastikan arsip keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Hukum Kirchhoff pada kesetimbangan termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan hukum kirchhoff pada kesetimbangan termal secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional hukum kirchhoff pada kesetimbangan termal merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>&varepsilon;</em>(<em>&lambda;</em>, <em>T</em>) = <em>&alpha;</em>(<em>&lambda;</em>, <em>T</em>).</li>
    <li>Studi kasus angka pada hukum kirchhoff pada kesetimbangan termal dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menilai tinggi rendahnya emisivitas suatu permukaan logam semata-mata dari warna visualnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang hukum kirchhoff pada kesetimbangan termal menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan fisika radiasi termal dan spektrum inframerah (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>&varepsilon;</em>(<em>&lambda;</em>, <em>T</em>) = <em>&alpha;</em>(<em>&lambda;</em>, <em>T</em>).</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek hukum kirchhoff pada kesetimbangan termal.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (hukum fisika radiasi termal).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Permukaan dicat hitam doff dengan daya serap inframerah tinggi (<em>&alpha;</em> &approx; 0,95) juga merupakan pemancar inframerah yang baik (<em>&varepsilon;</em> &approx; 0,95).</p>
  <p><em>Latihan:</em> Jelaskan mengapa warna cat terang dan gelap di spektrum tampak tidak otomatis menentukan nilai emisivitas pada 8–14 &mu;m.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2.E dibatasi pada evaluasi kondisi hukum kirchhoff pada kesetimbangan termal berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi dasar pemahaman emisi pada Bab 5 dan teknik pelapisan pita uji.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menilai tinggi rendahnya emisivitas suatu permukaan logam semata-mata dari warna visualnya.</p>

  <p><strong>Catatan:</strong> Gunakan hasil hukum kirchhoff pada kesetimbangan termal untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 2 (Fisika Radiasi Termal dan Spektrum Inframerah) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 3: Parameter Operasional Kamera Termografi di Lapangan</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas penggunaan parameter kamera IR secara operasional—bukan desain sensor internal—agar citra tajam, fokus, dan memiliki resolusi ruang memadai terhadap target.</p>

  <details>
  <summary><h3>A. Resolusi spasial, IFOV, dan rasio jarak-terhadap-titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung resolusi spasial, ifov, dan rasio jarak-terhadap-titik di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional resolusi spasial, ifov, dan rasio jarak-terhadap-titik merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: IFOV = (HFOV<sub>rad</sub> / <em>N</em><sub>piksel,H</sub>) &times; 1.000 [mrad]; ukuran piksel <em>s</em> = IFOV &times; <em>d</em> [mm].</li>
    <li>Studi kasus angka pada resolusi spasial, ifov, dan rasio jarak-terhadap-titik dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengukur suhu baut kecil 6 mm dari jarak 6 m padahal target lebih kecil dari 1 piksel kamera.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi resolusi spasial, ifov, dan rasio jarak-terhadap-titik membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan parameter operasional kamera termografi di lapangan konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): IFOV = (HFOV<sub>rad</sub> / <em>N</em><sub>piksel,H</sub>) &times; 1.000 [mrad]; ukuran piksel <em>s</em> = IFOV &times; <em>d</em> [mm].</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek resolusi spasial, ifov, dan rasio jarak-terhadap-titik.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (spesifikasi operasional pabrikan kamera IR).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kamera 320 &times; 240 piksel dengan lensa HFOV 25&deg; (0,4363 rad) memiliki IFOV = 1,36 mrad. Pada jarak 3 m, satu piksel meliputi 4,1 mm; dengan aturan minimum 3&times;3 piksel, objek terkecil yang dapat diukur akurat adalah 12,3 mm.</p>
  <p><em>Latihan:</em> Hitung ukuran 1 piksel dan diameter objek minimum (aturan 3&times;3) pada jarak 8 m jika kamera memiliki IFOV 1,10 mrad.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3.A khusus menangani aplikasi lapangan resolusi spasial, ifov, dan rasio jarak-terhadap-titik sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan jarak berdiri aman di depan gardu listrik dan pipa uap tinggi pada Bab 8 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengukur suhu baut kecil 6 mm dari jarak 6 m padahal target lebih kecil dari 1 piksel kamera.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka resolusi spasial, ifov, dan rasio jarak-terhadap-titik terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Sensitivitas termal (NETD) dan pembedaan anomali tipis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk sensitivitas termal (netd) dan pembedaan anomali tipis merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional sensitivitas termal (netd) dan pembedaan anomali tipis merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>&Delta;T</em><sub>min</sub> terdeteksi praktis &ge; 3 &times; NETD.</li>
    <li>Studi kasus angka pada sensitivitas termal (netd) dan pembedaan anomali tipis dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menarik kesimpulan kerusakan dari perubahan 0,1 &deg;C pada kamera dengan NETD 0,15 &deg;C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan sensitivitas termal (netd) dan pembedaan anomali tipis menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>&Delta;T</em><sub>min</sub> terdeteksi praktis &ge; 3 &times; NETD.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek sensitivitas termal (netd) dan pembedaan anomali tipis.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (spesifikasi operasional pabrikan kamera IR).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kamera dengan NETD 0,05 &deg;C (50 mK) dapat membedakan beda suhu sangat kecil sekitar 0,15 &deg;C pada permukaan beremisivitas tinggi yang seragam.</p>
  <p><em>Latihan:</em> Jika sebuah kamera inspeksi dasar memiliki NETD 0,10 &deg;C, berapa beda suhu minimum yang layak diandalkan tanpa terjebak derau citra?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 3.B hanya mencakup prosedur terapan sensitivitas termal (netd) dan pembedaan anomali tipis (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan pemilihan kelas kamera untuk deteksi kebocoran isolasi halus dan bantalan dini.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menarik kesimpulan kerusakan dari perubahan 0,1 &deg;C pada kamera dengan NETD 0,15 &deg;C.</p>

  <p><strong>Catatan:</strong> Pastikan arsip sensitivitas termal (netd) dan pembedaan anomali tipis mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>C. Rentang suhu, rentang level, dan rentang dinamis (span)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada rentang suhu, rentang level, dan rentang dinamis (span) berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional rentang suhu, rentang level, dan rentang dinamis (span) merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Span = <em>T</em><sub>maks,skala</sub> &minus; <em>T</em><sub>min,skala</sub>; level = 0,5 &times; (<em>T</em><sub>maks</sub> + <em>T</em><sub>min</sub>).</li>
    <li>Studi kasus angka pada rentang suhu, rentang level, dan rentang dinamis (span) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: memakai skala otomatis (auto-range) ketika objek langit atau lampu halogen masuk ke tepi bidang pandang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang rentang suhu, rentang level, dan rentang dinamis (span) menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan parameter operasional kamera termografi di lapangan (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Span = <em>T</em><sub>maks,skala</sub> &minus; <em>T</em><sub>min,skala</sub>; level = 0,5 &times; (<em>T</em><sub>maks</sub> + <em>T</em><sub>min</sub>).</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek rentang suhu, rentang level, dan rentang dinamis (span).</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (spesifikasi operasional pabrikan kamera IR).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Untuk panel berdaya dengan suhu komponen 35–85 &deg;C, mengatur skala manual 30–90 &deg;C (span 60 &deg;C, level 60 &deg;C) memberi kontras jauh lebih tajam dibanding skala otomatis akibat latar belakang langit dingin.</p>
  <p><em>Latihan:</em> Tentukan nilai level dan span optimal bila permukaan rumah pompa berada antara 38 &deg;C dan 66 &deg;C.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3.C dibatasi pada evaluasi kondisi rentang suhu, rentang level, dan rentang dinamis (span) berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan keterbacaan termogram dalam laporan resmi pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memakai skala otomatis (auto-range) ketika objek langit atau lampu halogen masuk ke tepi bidang pandang.</p>

  <p><strong>Catatan:</strong> Gunakan hasil rentang suhu, rentang level, dan rentang dinamis (span) untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>D. Ketajaman fokus optik dan dampaknya pada pembacaan suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan ketajaman fokus optik dan dampaknya pada pembacaan suhu secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional ketajaman fokus optik dan dampaknya pada pembacaan suhu merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Galat akibat defokus: radiasi target tersebar ke piksel tetangga sehingga menurunkan <em>T</em><sub>puncak</sub> terukur.</li>
    <li>Studi kasus angka pada ketajaman fokus optik dan dampaknya pada pembacaan suhu dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengambil citra dalam kondisi blur lalu hanya mengandalkan penyesuaian palet warna di kantor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada ketajaman fokus optik dan dampaknya pada pembacaan suhu mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji parameter operasional kamera termografi di lapangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Galat akibat defokus: radiasi target tersebar ke piksel tetangga sehingga menurunkan <em>T</em><sub>puncak</sub> terukur.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek ketajaman fokus optik dan dampaknya pada pembacaan suhu.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (spesifikasi operasional pabrikan kamera IR).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sambungan kabel kecil yang terlihat kabur dapat menurunkan pembacaan suhu puncak dari 94 &deg;C menjadi 68 &deg;C karena energi termal dirata-ratakan bersama latar belakang dingin.</p>
  <p><em>Latihan:</em> Jelaskan mengapa fokus optik wajib disetel sebelum merekam citra dan tidak dapat diperbaiki secara memadai lewat perangkat lunak.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 3.D mengulas ketajaman fokus optik dan dampaknya pada pembacaan suhu sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi item pemeriksaan wajib daftar tilik pengambilan data di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengambil citra dalam kondisi blur lalu hanya mengandalkan penyesuaian palet warna di kantor.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan ketajaman fokus optik dan dampaknya pada pembacaan suhu agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan palet warna dan isoterm untuk interpretasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis pemilihan palet warna dan isoterm untuk interpretasi agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pemilihan palet warna dan isoterm untuk interpretasi merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Palet kontras tinggi (<em>ironbow</em>/<em>rainbow</em>) untuk anomali sempit; <em>grayscale</em> untuk gradien halus.</li>
    <li>Studi kasus angka pada pemilihan palet warna dan isoterm untuk interpretasi dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengubah palet warna antar citra perbandingan sebelum-sesudah sehingga pembaca salah menilai keparahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti pemilihan palet warna dan isoterm untuk interpretasi dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik parameter operasional kamera termografi di lapangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Palet kontras tinggi (<em>ironbow</em>/<em>rainbow</em>) untuk anomali sempit; <em>grayscale</em> untuk gradien halus.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek pemilihan palet warna dan isoterm untuk interpretasi.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (spesifikasi operasional pabrikan kamera IR).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Mode isoterm diaktifkan pada ambang 70 &deg;C untuk menyorot langsung semua terminal panel yang melampaui batas panas awal.</p>
  <p><em>Latihan:</em> Pilih palet warna paling efektif untuk mendeteksi retak tipis isolasi refraktori dan berikan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 3.E membatasi diri pada pemilihan palet warna dan isoterm untuk interpretasi untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung standar visual pelaporan pada Bab 15 agar tim lapangan cepat mengenali titik kritis.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengubah palet warna antar citra perbandingan sebelum-sesudah sehingga pembaca salah menilai keparahan.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis pemilihan palet warna dan isoterm untuk interpretasi wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>F. Laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Verifikasi kalibrasi tahunan: |<em>T</em><sub>baca</sub> &minus; <em>T</em><sub>benda hitam</sub>| &le; toleransi (umumnya &plusmn;2 &deg;C atau &plusmn;2%).</li>
    <li>Studi kasus angka pada laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengabaikan kalibrasi berkala kamera setelah kamera pernah terjatuh atau terkena getaran berat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan parameter operasional kamera termografi di lapangan konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Verifikasi kalibrasi tahunan: |<em>T</em><sub>baca</sub> &minus; <em>T</em><sub>benda hitam</sub>| &le; toleransi (umumnya &plusmn;2 &deg;C atau &plusmn;2%).</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (spesifikasi operasional pabrikan kamera IR).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika benda hitam referensi disetel pada 100,0 &deg;C dan kamera membaca 101,8 &deg;C, kamera masih dalam batas toleransi &plusmn;2,0 &deg;C (selisih +1,8 &deg;C).</p>
  <p><em>Latihan:</em> Uji apakah kamera dengan spesifikasi &plusmn;2 &deg;C atau &plusmn;2% masih lulus bila membaca 194 &deg;C pada sumber referensi 200 &deg;C.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3.F khusus menangani aplikasi lapangan laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian dokumentasi mutu dan audit program ISO 18434-1 pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan kalibrasi berkala kamera setelah kamera pernah terjatuh atau terkena getaran berat.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 3 (Parameter Operasional Kamera Termografi di Lapangan) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 4: Keselamatan Kerja dan Akses Inspeksi di Area Pabrik</h2></summary>

<p><em>Konteks bab:</em> Bab ini menegaskan protokol keselamatan listrik, panas, dan mekanik sebelum inspeksi dilakukan. Penjelasan kelistrikan detail tetap berada di bidang 04 KELISTRIKAN; fokus di sini adalah perlindungan inspektor termografi.</p>

  <details>
  <summary><h3>A. Jarak aman busur api listrik dan koordinasi APD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk jarak aman busur api listrik dan koordinasi apd merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional jarak aman busur api listrik dan koordinasi apd merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Batas jarak aman mengikuti label bahaya busur api (<em>arc flash boundary</em>) dan izin kerja listrik.</li>
    <li>Studi kasus angka pada jarak aman busur api listrik dan koordinasi apd dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: membuka panel listrik berenergi sendirian tanpa izin kerja dan tanpa APD tahan busur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang jarak aman busur api listrik dan koordinasi apd menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan keselamatan kerja dan akses inspeksi di area pabrik (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Batas jarak aman mengikuti label bahaya busur api (<em>arc flash boundary</em>) dan izin kerja listrik.</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek jarak aman busur api listrik dan koordinasi apd.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (pedoman K3 kerja panas dan batas busur api).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat membuka pintu panel tegangan rendah 400 V berenergi untuk pemindaian IR, inspektor wajib didampingi personel listrik berwenang dan mengenakan APD sesuai kategori energi insiden panel.</p>
  <p><em>Latihan:</em> Sebutkan tiga langkah verifikasi keselamatan sebelum membuka pintu kubikel untuk pemindaian termografi.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4.A dibatasi pada evaluasi kondisi jarak aman busur api listrik dan koordinasi apd berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada seluruh inspeksi target listrik di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membuka panel listrik berenergi sendirian tanpa izin kerja dan tanpa APD tahan busur.</p>

  <p><strong>Catatan:</strong> Gunakan hasil jarak aman busur api listrik dan koordinasi apd untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Penggunaan jendela inframerah (IR window) pada kubikel tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada penggunaan jendela inframerah (ir window) pada kubikel tertutup berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional penggunaan jendela inframerah (ir window) pada kubikel tertutup merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>T</em><sub>objek</sub> dikoreksi dengan faktor transmisi jendela <em>&tau;</em><sub>jendela</sub> (umumnya 0,55–0,90).</li>
    <li>Studi kasus angka pada penggunaan jendela inframerah (ir window) pada kubikel tertutup dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengukur melalui jendela IR tanpa memasukkan nilai transmisivitas sehingga suhu terbaca terlalu rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada penggunaan jendela inframerah (ir window) pada kubikel tertutup mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji keselamatan kerja dan akses inspeksi di area pabrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>T</em><sub>objek</sub> dikoreksi dengan faktor transmisi jendela <em>&tau;</em><sub>jendela</sub> (umumnya 0,55–0,90).</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek penggunaan jendela inframerah (ir window) pada kubikel tertutup.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (pedoman K3 kerja panas dan batas busur api).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika jendela IR berbahan CaF<sub>2</sub> atau polimer kristal memiliki transmisivitas 0,80 pada pita LWIR, nilai <em>&tau;</em> = 0,80 wajib dimasukkan ke pengaturan kamera atau perangkat lunak pasca-olah.</p>
  <p><em>Latihan:</em> Mengapa penggunaan jendela IR menurunkan risiko paparan busur api sekaligus mempercepat inspeksi rutin?</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 4.B mengulas penggunaan jendela inframerah (ir window) pada kubikel tertutup sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung desain rute inspeksi aman dan cepat pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengukur melalui jendela IR tanpa memasukkan nilai transmisivitas sehingga suhu terbaca terlalu rendah.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan penggunaan jendela inframerah (ir window) pada kubikel tertutup agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>C. Keselamatan di dekat mesin berputar dan area panas tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan keselamatan di dekat mesin berputar dan area panas tinggi secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional keselamatan di dekat mesin berputar dan area panas tinggi merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Hindari kontak fisik dan jarakkan tali kamera dari poros, kopling, sabuk, serta permukaan &gt;60 &deg;C.</li>
    <li>Studi kasus angka pada keselamatan di dekat mesin berputar dan area panas tinggi dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: condong terlalu dekat melewati pagar pengaman demi mengejar fokus jarak dekat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti keselamatan di dekat mesin berputar dan area panas tinggi dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik keselamatan kerja dan akses inspeksi di area pabrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Hindari kontak fisik dan jarakkan tali kamera dari poros, kopling, sabuk, serta permukaan &gt;60 &deg;C.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek keselamatan di dekat mesin berputar dan area panas tinggi.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (pedoman K3 kerja panas dan batas busur api).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada area kopling terbuka dan pipa uap telanjang 180 &deg;C, kamera diamankan dengan tali leher pelepas cepat (<em>breakaway</em>) agar tidak tersangkut.</p>
  <p><em>Latihan:</em> Susun daftar singkat potensi bahaya mekanik dan termal saat memeriksa rumah bantalan kipas sentrifugal.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 4.C membatasi diri pada keselamatan di dekat mesin berputar dan area panas tinggi untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku untuk inspeksi motor, bantalan, kopling, refraktori, dan perangkap uap pada Bab 10–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari condong terlalu dekat melewati pagar pengaman demi mengejar fokus jarak dekat.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis keselamatan di dekat mesin berputar dan area panas tinggi wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>D. Pencahayaan, kebisingan, dan ergonomika rute inspeksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis pencahayaan, kebisingan, dan ergonomika rute inspeksi agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pencahayaan, kebisingan, dan ergonomika rute inspeksi merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Gunakan lampu senter tambahan untuk identifikasi visual tanpa mengganggu citra IR (LED dingin).</li>
    <li>Studi kasus angka pada pencahayaan, kebisingan, dan ergonomika rute inspeksi dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menyalakan lampu kerja panas tepat di belakang inspektor saat memindai permukaan logam mengilap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi pencahayaan, kebisingan, dan ergonomika rute inspeksi membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan keselamatan kerja dan akses inspeksi di area pabrik konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Gunakan lampu senter tambahan untuk identifikasi visual tanpa mengganggu citra IR (LED dingin).</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek pencahayaan, kebisingan, dan ergonomika rute inspeksi.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (pedoman K3 kerja panas dan batas busur api).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat memotret citra tampak di lorong ruang boiler yang redup, senter LED membantu dokumentasi pelat nama mesin tanpa menaikkan radiasi termal latar.</p>
  <p><em>Latihan:</em> Mengapa lampu halogen panas yang diarahkan ke target logam dapat mengacaukan hasil pemindaian termografi?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4.D khusus menangani aplikasi lapangan pencahayaan, kebisingan, dan ergonomika rute inspeksi sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur dokumentasi visual pendamping pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyalakan lampu kerja panas tepat di belakang inspektor saat memindai permukaan logam mengilap.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka pencahayaan, kebisingan, dan ergonomika rute inspeksi terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi izin kerja (PTW) dan komunikasi ruang kontrol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data dokumentasi izin kerja (ptw) dan komunikasi ruang kontrol dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional dokumentasi izin kerja (ptw) dan komunikasi ruang kontrol merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Checklist pra-inspeksi: PTW aktif, pendamping operasional, beban unit tercatat, jalur evakuasi jelas.</li>
    <li>Studi kasus angka pada dokumentasi izin kerja (ptw) dan komunikasi ruang kontrol dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: memulai inspeksi saat unit baru saja dinyalakan sehingga suhu belum mencapai kondisi tunak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan dokumentasi izin kerja (ptw) dan komunikasi ruang kontrol menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Checklist pra-inspeksi: PTW aktif, pendamping operasional, beban unit tercatat, jalur evakuasi jelas.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek dokumentasi izin kerja (ptw) dan komunikasi ruang kontrol.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (pedoman K3 kerja panas dan batas busur api).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sebelum memindai tanur putar atau panel utama, inspektor melapor ke ruang kontrol untuk memastikan beban operasi stabil (&ge;40%–70% nominal) dan tidak ada manuver switching.</p>
  <p><em>Latihan:</em> Buat lima butir ringkas untuk pengarahan keselamatan lima menit sebelum inspeksi pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 4.E hanya mencakup prosedur terapan dokumentasi izin kerja (ptw) dan komunikasi ruang kontrol (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat awal pelaksanaan rute inspeksi pada Bab 7 dan pelaporan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memulai inspeksi saat unit baru saja dinyalakan sehingga suhu belum mencapai kondisi tunak.</p>

  <p><strong>Catatan:</strong> Pastikan arsip dokumentasi izin kerja (ptw) dan komunikasi ruang kontrol mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 4 (Keselamatan Kerja dan Akses Inspeksi di Area Pabrik) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 5: Emisivitas, Refleksi, dan Koreksi Pengukuran</h2></summary>

<p><em>Konteks bab:</em> Bab ini adalah inti metrologi termografi kuantitatif: mengestimasi emisivitas, mengukur suhu refleksi tampak menurut ISO 18434-1:2008 Lampiran A, dan menghitung suhu sebenarnya.</p>

  <details>
  <summary><h3>A. Pengaruh emisivitas terhadap suhu yang terbaca kamera</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada pengaruh emisivitas terhadap suhu yang terbaca kamera berdasarkan ISO 18434-1:2008 Lampiran A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pengaruh emisivitas terhadap suhu yang terbaca kamera merujuk ISO 18434-1:2008 Lampiran A.</li>
    <li>Persamaan atau kriteria inti: <em>W</em><sub>total</sub> = <em>&varepsilon;</em>&middot;<em>W</em>(<em>T</em><sub>obj</sub>) + (1 &minus; <em>&varepsilon;</em>)&middot;<em>W</em>(<em>T</em><sub>refl</sub>).</li>
    <li>Studi kasus angka pada pengaruh emisivitas terhadap suhu yang terbaca kamera dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menggunakan satu nilai emisivitas bawaan 0,95 untuk semua material tanpa memeriksa jenis permukaannya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti pengaruh emisivitas terhadap suhu yang terbaca kamera dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008 Lampiran A; setiap simbol dibakukan khusus untuk topik emisivitas, refleksi, dan koreksi pengukuran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008 Lampiran A): <em>W</em><sub>total</sub> = <em>&varepsilon;</em>&middot;<em>W</em>(<em>T</em><sub>obj</sub>) + (1 &minus; <em>&varepsilon;</em>)&middot;<em>W</em>(<em>T</em><sub>refl</sub>).</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek pengaruh emisivitas terhadap suhu yang terbaca kamera.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (metode reflektor ISO 18434-1:2008).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dua benda bersuhu sama 85 &deg;C — satu dicat hitam doff (<em>&varepsilon;</em> = 0,95) dan satu aluminium bersih (<em>&varepsilon;</em> = 0,10) — akan tampil sangat berbeda bila kamera disetel pada <em>&varepsilon;</em> = 0,95 karena aluminium memantulkan suhu ruang 28 &deg;C.</p>
  <p><em>Latihan:</em> Jelaskan mengapa permukaan logam oksida tua cenderung memberi pembacaan lebih stabil daripada logam baru yang mengilap.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 5.A membatasi diri pada pengaruh emisivitas terhadap suhu yang terbaca kamera untuk pemeliharaan pabrik (ISO 18434-1:2008 Lampiran A). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada pembacaan busbar (Bab 8) dan permukaan rumah pompa (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan satu nilai emisivitas bawaan 0,95 untuk semua material tanpa memeriksa jenis permukaannya.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis pengaruh emisivitas terhadap suhu yang terbaca kamera wajib diarsipkan beserta metadata ISO 18434-1:2008 Lampiran A pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>B. Metode reflektor untuk suhu refleksi tampak (ISO 18434-1 Lampiran A)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan metode reflektor untuk suhu refleksi tampak (iso 18434-1 lampiran a) secara sah menurut ISO 18434-1:2008 Lampiran A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional metode reflektor untuk suhu refleksi tampak (iso 18434-1 lampiran a) merujuk ISO 18434-1:2008 Lampiran A.</li>
    <li>Persamaan atau kriteria inti: Setel kamera pada <em>&varepsilon;</em> = 1,00 dan jarak 0 m; rata-ratakan suhu kertas aluminium kusut yang diletakkan di lokasi target.</li>
    <li>Studi kasus angka pada metode reflektor untuk suhu refleksi tampak (iso 18434-1 lampiran a) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menggunakan kertas aluminium halus licin (seperti cermin datar) alih-alih kertas aluminium kusut berhamburan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi metode reflektor untuk suhu refleksi tampak (iso 18434-1 lampiran a) membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 Lampiran A agar pelaporan emisivitas, refleksi, dan koreksi pengukuran konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008 Lampiran A): Setel kamera pada <em>&varepsilon;</em> = 1,00 dan jarak 0 m; rata-ratakan suhu kertas aluminium kusut yang diletakkan di lokasi target.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek metode reflektor untuk suhu refleksi tampak (iso 18434-1 lampiran a).</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (metode reflektor ISO 18434-1:2008).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kertas aluminium dapur yang diremas lalu dibuka kembali diletakkan rata menghadap posisi kamera; rata-rata suhu pada area reflektor terbaca 28,4 &deg;C, itulah nilai <em>T</em><sub>refl</sub>.</p>
  <p><em>Latihan:</em> Uraikan langkah demi langkah pelaksanaan metode reflektor dan syarat pencahayaan agar nilai <em>T</em><sub>refl</sub> tidak bias.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5.B khusus menangani aplikasi lapangan metode reflektor untuk suhu refleksi tampak (iso 18434-1 lampiran a) sesuai ISO 18434-1:2008 Lampiran A, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat wajib untuk metode pita pembanding emisivitas pada subbab berikut.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan kertas aluminium halus licin (seperti cermin datar) alih-alih kertas aluminium kusut berhamburan.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka metode reflektor untuk suhu refleksi tampak (iso 18434-1 lampiran a) terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008 Lampiran A).</p>

  </details>

  <details>
  <summary><h3>C. Metode kontak dan pita isolasi referensi untuk menentukan emisivitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis metode kontak dan pita isolasi referensi untuk menentukan emisivitas agar keputusan inspeksi sesuai ISO 18434-1:2008 Lampiran A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional metode kontak dan pita isolasi referensi untuk menentukan emisivitas merujuk ISO 18434-1:2008 Lampiran A.</li>
    <li>Persamaan atau kriteria inti: Tempelkan pita listrik hitam doff (<em>&varepsilon;</em> &approx; 0,95); ukur suhu pita, lalu geser ke permukaan asli dan ubah <em>&varepsilon;</em> hingga suhu cocok.</li>
    <li>Studi kasus angka pada metode kontak dan pita isolasi referensi untuk menentukan emisivitas dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menempelkan pita referensi pada peralatan listrik berenergi tanpa pemadaman dan izin kerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan metode kontak dan pita isolasi referensi untuk menentukan emisivitas menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008 Lampiran A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008 Lampiran A): Tempelkan pita listrik hitam doff (<em>&varepsilon;</em> &approx; 0,95); ukur suhu pita, lalu geser ke permukaan asli dan ubah <em>&varepsilon;</em> hingga suhu cocok.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek metode kontak dan pita isolasi referensi untuk menentukan emisivitas.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (metode reflektor ISO 18434-1:2008).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika pita referensi terbaca 76,2 &deg;C pada <em>&varepsilon;</em> = 0,95 dan titik logam sebelahnya cocok 76,2 &deg;C saat <em>&varepsilon;</em> diturunkan ke 0,62, maka emisivitas permukaan tersebut adalah 0,62.</p>
  <p><em>Latihan:</em> Tentukan syarat minimum suhu target dibandingkan suhu ruang agar penentuan emisivitas dengan pita referensi memiliki ketelitian baik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 5.C hanya mencakup prosedur terapan metode kontak dan pita isolasi referensi untuk menentukan emisivitas (ISO 18434-1:2008 Lampiran A). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membangun basis data emisivitas aset lokal di pabrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menempelkan pita referensi pada peralatan listrik berenergi tanpa pemadaman dan izin kerja.</p>

  <p><strong>Catatan:</strong> Pastikan arsip metode kontak dan pita isolasi referensi untuk menentukan emisivitas mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008 Lampiran A).</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan koreksi suhu sebenarnya akibat pantulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data perhitungan koreksi suhu sebenarnya akibat pantulan dengan acuan ISO 18434-1:2008 Lampiran A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional perhitungan koreksi suhu sebenarnya akibat pantulan merujuk ISO 18434-1:2008 Lampiran A.</li>
    <li>Persamaan atau kriteria inti: <em>T</em><sub>obj</sub> = [ (<em>T</em><sub>app</sub><sup>4</sup> &minus; (1 &minus; <em>&varepsilon;</em>) &middot; <em>T</em><sub>refl</sub><sup>4</sup>) / <em>&varepsilon;</em> ]<sup>1/4</sup> (suhu dalam K).</li>
    <li>Studi kasus angka pada perhitungan koreksi suhu sebenarnya akibat pantulan dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengabaikan koreksi suhu refleksi ketika suhu sekitar tinggi (dekat tanur atau boiler).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang perhitungan koreksi suhu sebenarnya akibat pantulan menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan emisivitas, refleksi, dan koreksi pengukuran (ISO 18434-1:2008 Lampiran A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008 Lampiran A): <em>T</em><sub>obj</sub> = [ (<em>T</em><sub>app</sub><sup>4</sup> &minus; (1 &minus; <em>&varepsilon;</em>) &middot; <em>T</em><sub>refl</sub><sup>4</sup>) / <em>&varepsilon;</em> ]<sup>1/4</sup> (suhu dalam K).</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek perhitungan koreksi suhu sebenarnya akibat pantulan.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (metode reflektor ISO 18434-1:2008).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Bila <em>T</em><sub>app</sub> = 62,0 &deg;C (335,15 K), <em>T</em><sub>refl</sub> = 28,0 &deg;C (301,15 K), dan <em>&varepsilon;</em> = 0,85, maka diperoleh <em>T</em><sub>obj</sub> = 67,0 &deg;C (naik 5,0 &deg;C dari nilai tampak).</p>
  <p><em>Latihan:</em> Hitung suhu sebenarnya <em>T</em><sub>obj</sub> bila <em>T</em><sub>app</sub> = 55 &deg;C, <em>T</em><sub>refl</sub> = 25 &deg;C, dan <em>&varepsilon;</em> = 0,70.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5.D dibatasi pada evaluasi kondisi perhitungan koreksi suhu sebenarnya akibat pantulan berdasarkan ISO 18434-1:2008 Lampiran A; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus koreksi standar dalam analisis kuantitatif pada Bab 6 dan laporan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan koreksi suhu refleksi ketika suhu sekitar tinggi (dekat tanur atau boiler).</p>

  <p><strong>Catatan:</strong> Gunakan hasil perhitungan koreksi suhu sebenarnya akibat pantulan untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008 Lampiran A).</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan akibat sudut pandang miring dan efek geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung kesalahan akibat sudut pandang miring dan efek geometri di lapangan sesuai kaidah ISO 18434-1:2008 Lampiran A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional kesalahan akibat sudut pandang miring dan efek geometri merujuk ISO 18434-1:2008 Lampiran A.</li>
    <li>Persamaan atau kriteria inti: Batas sudut pandang praktis terhadap normal permukaan: &theta; &le; 45&deg; (non-logam), &le; 30&deg; (logam halus).</li>
    <li>Studi kasus angka pada kesalahan akibat sudut pandang miring dan efek geometri dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengira efek rongga (<em>cavity effect</em>) pada celah baut sebagai titik panas murni tanpa verifikasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada kesalahan akibat sudut pandang miring dan efek geometri mengikuti definisi teknis ISO 18434-1:2008 Lampiran A, disertai satuan SI tunggal yang dipakai ulang pada lembar uji emisivitas, refleksi, dan koreksi pengukuran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008 Lampiran A): Batas sudut pandang praktis terhadap normal permukaan: &theta; &le; 45&deg; (non-logam), &le; 30&deg; (logam halus).</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek kesalahan akibat sudut pandang miring dan efek geometri.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (metode reflektor ISO 18434-1:2008).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Mengarahkan kamera pada sudut 75&deg; terhadap permukaan isolator porselen menurunkan emisivitas efektif dan meningkatkan pantulan langit atau plafon panas.</p>
  <p><em>Latihan:</em> Jelaskan mengapa inspeksi celah rongga kecil atau ulir baut sering tampak lebih panas daripada permukaan datar di sebelahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 5.E mengulas kesalahan akibat sudut pandang miring dan efek geometri sebatas praktik PdM pabrik (ISO 18434-1:2008 Lampiran A), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Memandu posisi pengambilan foto terbaik pada inspeksi refraktori (Bab 13) dan bushing (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengira efek rongga (<em>cavity effect</em>) pada celah baut sebagai titik panas murni tanpa verifikasi.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan kesalahan akibat sudut pandang miring dan efek geometri agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008 Lampiran A).</p>

  </details>

  <details>
  <summary><h3>F. Pengaruh kelembapan, uap, dan debu atmosfer pabrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk pengaruh kelembapan, uap, dan debu atmosfer pabrik merujuk ISO 18434-1:2008 Lampiran A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pengaruh kelembapan, uap, dan debu atmosfer pabrik merujuk ISO 18434-1:2008 Lampiran A.</li>
    <li>Persamaan atau kriteria inti: Kurangi jarak ukur <em>d</em> pada lingkungan berkabut, berdebu, atau berapi; kompensasi kelembapan relatif (RH) dan suhu udara.</li>
    <li>Studi kasus angka pada pengaruh kelembapan, uap, dan debu atmosfer pabrik dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: memindai langsung menembus kepulan uap pekat tanpa memindahkan posisi kamera atau menunggu aliran bergeser.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti pengaruh kelembapan, uap, dan debu atmosfer pabrik dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008 Lampiran A; setiap simbol dibakukan khusus untuk topik emisivitas, refleksi, dan koreksi pengukuran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008 Lampiran A): Kurangi jarak ukur <em>d</em> pada lingkungan berkabut, berdebu, atau berapi; kompensasi kelembapan relatif (RH) dan suhu udara.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek pengaruh kelembapan, uap, dan debu atmosfer pabrik.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (metode reflektor ISO 18434-1:2008).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemindaian pipa di dekat menara pendingin ber-RH 90% dari jarak 15 m mengalami atenuasi uap air lebih besar dibanding pada jarak 4 m.</p>
  <p><em>Latihan:</em> Sebutkan tiga parameter lingkungan yang harus dimasukkan ke kamera saat inspeksi luar ruang tropis.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 5.F membatasi diri pada pengaruh kelembapan, uap, dan debu atmosfer pabrik untuk pemeliharaan pabrik (ISO 18434-1:2008 Lampiran A). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada pemeriksaan area outdoor seperti gardu dan pipa uap luar gedung.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memindai langsung menembus kepulan uap pekat tanpa memindahkan posisi kamera atau menunggu aliran bergeser.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis pengaruh kelembapan, uap, dan debu atmosfer pabrik wajib diarsipkan beserta metadata ISO 18434-1:2008 Lampiran A pada tiket perawatan.</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 5 (Emisivitas, Refleksi, dan Koreksi Pengukuran) mengacu pada ISO 18434-1:2008 Lampiran A sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 6: Kriteria Delta-T, Koreksi Beban, dan Peringkat Temuan</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengubah pembacaan termogram menjadi keputusan tindakan berbasis risiko menggunakan standar ANSI/NETA MTS-2023 Tabel 100.18 dan koreksi beban arus.</p>

  <details>
  <summary><h3>A. Pengertian delta-T komparatif dan delta-T terhadap lingkungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan pengertian delta-t komparatif dan delta-t terhadap lingkungan secara sah menurut ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pengertian delta-t komparatif dan delta-t terhadap lingkungan merujuk ANSI/NETA MTS-2023 Tabel 100.18.</li>
    <li>Persamaan atau kriteria inti: <em>&Delta;T</em><sub>komp</sub> = <em>T</em><sub>panas</sub> &minus; <em>T</em><sub>serupa</sub>; <em>&Delta;T</em><sub>amb</sub> = <em>T</em><sub>panas</sub> &minus; <em>T</em><sub>amb</sub>.</li>
    <li>Studi kasus angka pada pengertian delta-t komparatif dan delta-t terhadap lingkungan dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: membandingkan komponen berbeban berat dengan komponen cadangan yang sedang tidak berbeban.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan pengertian delta-t komparatif dan delta-t terhadap lingkungan menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ANSI/NETA MTS-2023 Tabel 100.18): <em>&Delta;T</em><sub>komp</sub> = <em>T</em><sub>panas</sub> &minus; <em>T</em><sub>serupa</sub>; <em>&Delta;T</em><sub>amb</sub> = <em>T</em><sub>panas</sub> &minus; <em>T</em><sub>amb</sub>.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek pengertian delta-t komparatif dan delta-t terhadap lingkungan.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (ISO 18434-1:2008).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika satu terminal fasa R terbaca 82 &deg;C, fasa S terbaca 47 &deg;C, dan suhu ambien 32 &deg;C, maka <em>&Delta;T</em><sub>komp</sub> = 35 &deg;C dan <em>&Delta;T</em><sub>amb</sub> = 50 &deg;C.</p>
  <p><em>Latihan:</em> Hitung kedua jenis &Delta;<em>T</em> bila suhu target 58 &deg;C, komponen serupa 46 &deg;C, dan ambien 30 &deg;C.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 6.A hanya mencakup prosedur terapan pengertian delta-t komparatif dan delta-t terhadap lingkungan (ANSI/NETA MTS-2023 Tabel 100.18). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi parameter masukan utama bagi matriks prioritas ANSI/NETA pada subbab berikut.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membandingkan komponen berbeban berat dengan komponen cadangan yang sedang tidak berbeban.</p>

  <p><strong>Catatan:</strong> Pastikan arsip pengertian delta-t komparatif dan delta-t terhadap lingkungan mudah ditelusuri saat audit mutu tahunan (ANSI/NETA MTS-2023 Tabel 100.18).</p>

  </details>

  <details>
  <summary><h3>B. Peringkat prioritas temuan menurut ANSI/NETA MTS-2023 Tabel 100.18</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis peringkat prioritas temuan menurut ansi/neta mts-2023 tabel 100.18 agar keputusan inspeksi sesuai ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional peringkat prioritas temuan menurut ansi/neta mts-2023 tabel 100.18 merujuk ANSI/NETA MTS-2023 Tabel 100.18.</li>
    <li>Persamaan atau kriteria inti: P4: 1–3 &deg;C (komp) / 1–10 &deg;C (amb); P3: 4–15 / 11–20; P2: &gt;15 / 21–40; P1: &gt;15 / &gt;40 &deg;C.</li>
    <li>Studi kasus angka pada peringkat prioritas temuan menurut ansi/neta mts-2023 tabel 100.18 dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menggunakan ambang prioritas listrik NETA secara mentah untuk menilai suhu dinding refraktori atau bantalan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang peringkat prioritas temuan menurut ansi/neta mts-2023 tabel 100.18 menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan kriteria delta-t, koreksi beban, dan peringkat temuan (ANSI/NETA MTS-2023 Tabel 100.18).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ANSI/NETA MTS-2023 Tabel 100.18): P4: 1–3 &deg;C (komp) / 1–10 &deg;C (amb); P3: 4–15 / 11–20; P2: &gt;15 / 21–40; P1: &gt;15 / &gt;40 &deg;C.</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek peringkat prioritas temuan menurut ansi/neta mts-2023 tabel 100.18.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (ISO 18434-1:2008).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Temuan <em>&Delta;T</em><sub>komp</sub> = 35 &deg;C dan <em>&Delta;T</em><sub>amb</sub> = 50 &deg;C pada subbab A melampaui ambang 40 &deg;C terhadap ambien sehingga diklasifikasikan Prioritas 1 (perbaikan segera).</p>
  <p><em>Latihan:</em> Tentukan tingkat prioritas (P1–P4) untuk terminal dengan <em>&Delta;T</em><sub>komp</sub> = 12 &deg;C dan <em>&Delta;T</em><sub>amb</sub> = 18 &deg;C.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6.B dibatasi pada evaluasi kondisi peringkat prioritas temuan menurut ansi/neta mts-2023 tabel 100.18 berdasarkan ANSI/NETA MTS-2023 Tabel 100.18; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung hasil inspeksi listrik ke urgensi order kerja CMMS (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan ambang prioritas listrik NETA secara mentah untuk menilai suhu dinding refraktori atau bantalan.</p>

  <p><strong>Catatan:</strong> Gunakan hasil peringkat prioritas temuan menurut ansi/neta mts-2023 tabel 100.18 untuk memperbarui jadwal rute dan ambang pantau berikutnya (ANSI/NETA MTS-2023 Tabel 100.18).</p>

  </details>

  <details>
  <summary><h3>C. Koreksi beban arus (load correction) pada peralatan listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data koreksi beban arus (load correction) pada peralatan listrik dengan acuan ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional koreksi beban arus (load correction) pada peralatan listrik merujuk ANSI/NETA MTS-2023 Tabel 100.18.</li>
    <li>Persamaan atau kriteria inti: <em>&Delta;T</em><sub>koreksi</sub> = <em>&Delta;T</em><sub>ukur</sub> &times; (<em>I</em><sub>nominal</sub> / <em>I</em><sub>ukur</sub>)<sup><em>n</em></sup>, dengan <em>n</em> umumnya 1,8–2,0.</li>
    <li>Studi kasus angka pada koreksi beban arus (load correction) pada peralatan listrik dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengabaikan arus terukur sehingga temuan 6 &deg;C pada beban 30% dianggap aman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada koreksi beban arus (load correction) pada peralatan listrik mengikuti definisi teknis ANSI/NETA MTS-2023 Tabel 100.18, disertai satuan SI tunggal yang dipakai ulang pada lembar uji kriteria delta-t, koreksi beban, dan peringkat temuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ANSI/NETA MTS-2023 Tabel 100.18): <em>&Delta;T</em><sub>koreksi</sub> = <em>&Delta;T</em><sub>ukur</sub> &times; (<em>I</em><sub>nominal</sub> / <em>I</em><sub>ukur</sub>)<sup><em>n</em></sup>, dengan <em>n</em> umumnya 1,8–2,0.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek koreksi beban arus (load correction) pada peralatan listrik.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (ISO 18434-1:2008).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Bila <em>&Delta;T</em><sub>ukur</sub> = 12,0 &deg;C pada arus 120 A untuk rangkaian nominal 200 A (<em>n</em> = 2,0), maka proyeksi pada beban penuh adalah <em>&Delta;T</em><sub>koreksi</sub> = 12,0 &times; (200/120)<sup>2</sup> = 33,3 &deg;C.</p>
  <p><em>Latihan:</em> Hitung proyeksi &Delta;<em>T</em> pada beban penuh 400 A jika pada beban 250 A terukur &Delta;<em>T</em> = 9,0 &deg;C (gunakan <em>n</em> = 1,8).</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 6.C mengulas koreksi beban arus (load correction) pada peralatan listrik sebatas praktik PdM pabrik (ANSI/NETA MTS-2023 Tabel 100.18), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah lolosnya sambungan longgar kritis yang kebetulan diperiksa pada beban rendah.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan arus terukur sehingga temuan 6 &deg;C pada beban 30% dianggap aman.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan koreksi beban arus (load correction) pada peralatan listrik agar tren degradasi terbaca jelas antar periode (ANSI/NETA MTS-2023 Tabel 100.18).</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh kecepatan angin dan pendinginan paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung pengaruh kecepatan angin dan pendinginan paksa di lapangan sesuai kaidah ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pengaruh kecepatan angin dan pendinginan paksa merujuk ANSI/NETA MTS-2023 Tabel 100.18.</li>
    <li>Persamaan atau kriteria inti: Koreksi konveksi angin: kecepatan angin &ge;5 m/s dapat menurunkan <em>&Delta;T</em> terukur hingga 50% atau lebih.</li>
    <li>Studi kasus angka pada pengaruh kecepatan angin dan pendinginan paksa dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: membandingkan &Delta;<em>T</em> luar ruang berangin kencang langsung dengan ambang batas dalam ruang tanpa catatan koreksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti pengaruh kecepatan angin dan pendinginan paksa dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ANSI/NETA MTS-2023 Tabel 100.18; setiap simbol dibakukan khusus untuk topik kriteria delta-t, koreksi beban, dan peringkat temuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ANSI/NETA MTS-2023 Tabel 100.18): Koreksi konveksi angin: kecepatan angin &ge;5 m/s dapat menurunkan <em>&Delta;T</em> terukur hingga 50% atau lebih.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek pengaruh kecepatan angin dan pendinginan paksa.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (ISO 18434-1:2008).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Di area gardu luar ruang saat angin berhembus 6 m/s, sambungan busbar dengan &Delta;<em>T</em> tampak 10 &deg;C dapat menyembunyikan kenaikan suhu jauh lebih besar pada kondisi angin tenang.</p>
  <p><em>Latihan:</em> Sebutkan data cuaca minimum yang wajib dicatat saat memindai komponen listrik luar ruang.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 6.D membatasi diri pada pengaruh kecepatan angin dan pendinginan paksa untuk pemeliharaan pabrik (ANSI/NETA MTS-2023 Tabel 100.18). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pencatatan beban arus pada formulir inspeksi di Bab 7 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membandingkan &Delta;<em>T</em> luar ruang berangin kencang langsung dengan ambang batas dalam ruang tanpa catatan koreksi.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis pengaruh kecepatan angin dan pendinginan paksa wajib diarsipkan beserta metadata ANSI/NETA MTS-2023 Tabel 100.18 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>E. Batas suhu maksimum material (MTA) dan batas pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk batas suhu maksimum material (mta) dan batas pabrikan merujuk ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional batas suhu maksimum material (mta) dan batas pabrikan merujuk ANSI/NETA MTS-2023 Tabel 100.18.</li>
    <li>Persamaan atau kriteria inti: Margin termal: <em>M</em><sub>T</sub> = <em>T</em><sub>maks,material</sub> &minus; <em>T</em><sub>ukur</sub>.</li>
    <li>Studi kasus angka pada batas suhu maksimum material (mta) dan batas pabrikan dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: hanya melihat selisih &Delta;<em>T</em> tanpa memeriksa apakah suhu absolut telah mendekati batas leleh atau kelas isolasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi batas suhu maksimum material (mta) dan batas pabrikan membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ANSI/NETA MTS-2023 Tabel 100.18 agar pelaporan kriteria delta-t, koreksi beban, dan peringkat temuan konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ANSI/NETA MTS-2023 Tabel 100.18): Margin termal: <em>M</em><sub>T</sub> = <em>T</em><sub>maks,material</sub> &minus; <em>T</em><sub>ukur</sub>.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek batas suhu maksimum material (mta) dan batas pabrikan.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (ISO 18434-1:2008).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kabel isolasi PVC memiliki batas kontinu 70 &deg;C; bila suhu konduktor terukur 64 &deg;C, margin termalnya tinggal 6 &deg;C meskipun <em>&Delta;T</em><sub>komp</sub> terhadap fasa lain masih kecil.</p>
  <p><em>Latihan:</em> Bandingkan margin termal kabel PVC (70 &deg;C) dan XLPE (90 &deg;C) pada suhu sambungan terukur 68 &deg;C.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6.E khusus menangani aplikasi lapangan batas suhu maksimum material (mta) dan batas pabrikan sesuai ANSI/NETA MTS-2023 Tabel 100.18, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Dipergunakan bersama batas kelas isolasi motor listrik pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari hanya melihat selisih &Delta;<em>T</em> tanpa memeriksa apakah suhu absolut telah mendekati batas leleh atau kelas isolasi.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka batas suhu maksimum material (mta) dan batas pabrikan terhadap kondisi beban puncak sebelum eskalasi (ANSI/NETA MTS-2023 Tabel 100.18).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 6 (Kriteria Delta-T, Koreksi Beban, dan Peringkat Temuan) mengacu pada ANSI/NETA MTS-2023 Tabel 100.18 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 7: Perancangan Rute dan Program Inspeksi Termografi</h2></summary>

<p><em>Konteks bab:</em> Bab ini menjelaskan cara membangun rute inspeksi yang efisien, berulang, dan terukur agar waktu lapangan optimal dan data historis antar periode benar-benar sebanding.</p>

  <details>
  <summary><h3>A. Pengelompokan aset dan penentuan frekuensi inspeksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis pengelompokan aset dan penentuan frekuensi inspeksi agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pengelompokan aset dan penentuan frekuensi inspeksi merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Prioritas rute: Kelas A (bulanan), Kelas B (triwulanan), Kelas C (semesteran/tahunan).</li>
    <li>Studi kasus angka pada pengelompokan aset dan penentuan frekuensi inspeksi dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menetapkan frekuensi inspeksi seragam tahunan tanpa memisahkan aset kritis dan pendukung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada pengelompokan aset dan penentuan frekuensi inspeksi mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji perancangan rute dan program inspeksi termografi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Prioritas rute: Kelas A (bulanan), Kelas B (triwulanan), Kelas C (semesteran/tahunan).</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek pengelompokan aset dan penentuan frekuensi inspeksi.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (standar pemeliharaan berbasis kondisi pabrik).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Transformator utama, panel distribusi induk (MDP), dan motor penggerak utama masuk Kelas A karena dampaknya besar terhadap produksi.</p>
  <p><em>Latihan:</em> Klasifikasikan lima contoh aset pabrik ke Kelas A, B, atau C beserta alasan kekritisannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 7.A mengulas pengelompokan aset dan penentuan frekuensi inspeksi sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Tersinkronisasi dengan daftar aset dan jadwal preventif di CMMS (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menetapkan frekuensi inspeksi seragam tahunan tanpa memisahkan aset kritis dan pendukung.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan pengelompokan aset dan penentuan frekuensi inspeksi agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Penamaan titik ukur dan standardisasi penomoran aset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data penamaan titik ukur dan standardisasi penomoran aset dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional penamaan titik ukur dan standardisasi penomoran aset merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Format kode rute: <code>[AREA]-[SISTEM]-[ID_ASET]-[TITIK]</code> (contoh konsisten dengan CMMS).</li>
    <li>Studi kasus angka pada penamaan titik ukur dan standardisasi penomoran aset dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menyimpan ratusan citra kamera dengan nama bawaan pabrik (mis. FLIR0124) tanpa catatan lokasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti penamaan titik ukur dan standardisasi penomoran aset dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik perancangan rute dan program inspeksi termografi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Format kode rute: <code>[AREA]-[SISTEM]-[ID_ASET]-[TITIK]</code> (contoh konsisten dengan CMMS).</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek penamaan titik ukur dan standardisasi penomoran aset.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (standar pemeliharaan berbasis kondisi pabrik).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pola kode unik mencegah tertukarnya dua foto panel identik di gedung produksi yang sama saat diunggah ke sistem riwayat.</p>
  <p><em>Latihan:</em> Rancang contoh skema penomoran untuk tiga motor pompa paralel pada area utilitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 7.B membatasi diri pada penamaan titik ukur dan standardisasi penomoran aset untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan pelacakan tren suhu jangka panjang pada Bab 15 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpan ratusan citra kamera dengan nama bawaan pabrik (mis. FLIR0124) tanpa catatan lokasi.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis penamaan titik ukur dan standardisasi penomoran aset wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>C. Penjadwalan rute saat beban puncak operasi tunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung penjadwalan rute saat beban puncak operasi tunak di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional penjadwalan rute saat beban puncak operasi tunak merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Syarat tunak: beban &ge;40%–70% nominal berlangsung minimal 30–60 menit sebelum pemindaian.</li>
    <li>Studi kasus angka pada penjadwalan rute saat beban puncak operasi tunak dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: melakukan pemindaian saat mesin baru berjalan 5 menit lalu menyimpulkan tidak ada titik panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi penjadwalan rute saat beban puncak operasi tunak membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan perancangan rute dan program inspeksi termografi konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Syarat tunak: beban &ge;40%–70% nominal berlangsung minimal 30–60 menit sebelum pemindaian.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek penjadwalan rute saat beban puncak operasi tunak.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (standar pemeliharaan berbasis kondisi pabrik).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pengaturan jadwal inspeksi ruang panel pompa pukul 10.00–12.00 menangkap kondisi beban produksi penuh dibandingkan awal giliran pagi saat peralatan baru aktif.</p>
  <p><em>Latihan:</em> Mengapa inspeksi termografi sebaiknya tidak dilakukan segera setelah pemadaman atau pergantian shift?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7.C khusus menangani aplikasi lapangan penjadwalan rute saat beban puncak operasi tunak sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan koreksi beban arus di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melakukan pemindaian saat mesin baru berjalan 5 menit lalu menyimpulkan tidak ada titik panas.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka penjadwalan rute saat beban puncak operasi tunak terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>D. Estimasi waktu inspeksi dan kebutuhan sumber daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk estimasi waktu inspeksi dan kebutuhan sumber daya merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional estimasi waktu inspeksi dan kebutuhan sumber daya merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Total jam rute: <em>t</em><sub>rute</sub> = &Sigma; (<em>t</em><sub>akses</sub> + <em>t</em><sub>ukur</sub> + <em>t</em><sub>catat</sub>) &times; 1,15 (cadangan).</li>
    <li>Studi kasus angka pada estimasi waktu inspeksi dan kebutuhan sumber daya dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menyusun rute terlalu padat sehingga inspektor terburu-buru dan melewatkan fokus serta pencatatan beban.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan estimasi waktu inspeksi dan kebutuhan sumber daya menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Total jam rute: <em>t</em><sub>rute</sub> = &Sigma; (<em>t</em><sub>akses</sub> + <em>t</em><sub>ukur</sub> + <em>t</em><sub>catat</sub>) &times; 1,15 (cadangan).</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek estimasi waktu inspeksi dan kebutuhan sumber daya.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (standar pemeliharaan berbasis kondisi pabrik).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika 40 panel memerlukan rata-rata 6 menit per panel ditambah 30 menit pengarahan keselamatan, maka total waktu dengan cadangan 15% adalah (240 + 30) &times; 1,15 = 310,5 menit (&approx;5,2 jam).</p>
  <p><em>Latihan:</em> Hitung kebutuhan hari inspeksi (6 jam efektif/hari) untuk 90 aset motor-pompa dengan rata-rata 5 menit per aset dan cadangan 15%.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 7.D hanya mencakup prosedur terapan estimasi waktu inspeksi dan kebutuhan sumber daya (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan biaya tenaga kerja program dan ROI di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyusun rute terlalu padat sehingga inspektor terburu-buru dan melewatkan fokus serta pencatatan beban.</p>

  <p><strong>Catatan:</strong> Pastikan arsip estimasi waktu inspeksi dan kebutuhan sumber daya mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Daftar tilik lapangan dan pengambilan foto referensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada daftar tilik lapangan dan pengambilan foto referensi berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional daftar tilik lapangan dan pengambilan foto referensi merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Paket data per titik: 1 termogram IR + 1 foto visual + <em>T</em><sub>amb</sub> + arus/beban + <em>&varepsilon;</em> + <em>T</em><sub>refl</sub>.</li>
    <li>Studi kasus angka pada daftar tilik lapangan dan pengambilan foto referensi dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: hanya memotret layar anomali tanpa mengambil foto lokasi sehingga tim perbaikan salah titik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang daftar tilik lapangan dan pengambilan foto referensi menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan perancangan rute dan program inspeksi termografi (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Paket data per titik: 1 termogram IR + 1 foto visual + <em>T</em><sub>amb</sub> + arus/beban + <em>&varepsilon;</em> + <em>T</em><sub>refl</sub>.</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek daftar tilik lapangan dan pengambilan foto referensi.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (standar pemeliharaan berbasis kondisi pabrik).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pengambilan gambar ganda (IR dan visual) memastikan teknisi perbaikan langsung menemukan baut atau bantalan yang tepat di panel padat.</p>
  <p><em>Latihan:</em> Sebutkan empat data kontekstual wajib yang harus direkam setiap kali menemukan anomali Prioritas 2 atau 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7.E dibatasi pada evaluasi kondisi daftar tilik lapangan dan pengambilan foto referensi berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Format baku paket data ini langsung diteruskan ke penyusunan laporan pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari hanya memotret layar anomali tanpa mengambil foto lokasi sehingga tim perbaikan salah titik.</p>

  <p><strong>Catatan:</strong> Gunakan hasil daftar tilik lapangan dan pengambilan foto referensi untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>F. Integrasi pengumpulan data dasar (baseline)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan integrasi pengumpulan data dasar (baseline) secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional integrasi pengumpulan data dasar (baseline) merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>&Delta;T</em><sub>tren</sub> = <em>T</em><sub>sekarang</sub> &minus; <em>T</em><sub>baseline</sub> (dikoreksi ke beban yang sama).</li>
    <li>Studi kasus angka pada integrasi pengumpulan data dasar (baseline) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menggunakan foto saat peralatan baru diperiksa dalam kondisi tanpa beban sebagai baseline operasi penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada integrasi pengumpulan data dasar (baseline) mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji perancangan rute dan program inspeksi termografi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>&Delta;T</em><sub>tren</sub> = <em>T</em><sub>sekarang</sub> &minus; <em>T</em><sub>baseline</sub> (dikoreksi ke beban yang sama).</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek integrasi pengumpulan data dasar (baseline).</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (standar pemeliharaan berbasis kondisi pabrik).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor baru yang telah beroperasi normal 2 minggu direkam sebagai baseline; kenaikan 10 &deg;C terhadap baseline setahun kemudian menjadi peringatan dini.</p>
  <p><em>Latihan:</em> Kapan sebuah aset perlu diambil ulang citra baseline-nya?</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 7.F mengulas integrasi pengumpulan data dasar (baseline) sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan analisis tren untuk seluruh komponen mekanik dan listrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan foto saat peralatan baru diperiksa dalam kondisi tanpa beban sebagai baseline operasi penuh.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan integrasi pengumpulan data dasar (baseline) agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 7 (Perancangan Rute dan Program Inspeksi Termografi) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 8: Target Inspeksi: Koneksi Listrik Longgar dan Panel Distribusi</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguraikan pola panas khas pada sambungan listrik, sakelar, busbar, dan terminasi kabel dari sudut pandang inspeksi termografi pabrik, tanpa mendalami teori sistem tenaga listrik detail (bidang 04 KELISTRIKAN).</p>

  <details>
  <summary><h3>A. Mekanisme panas Joule akibat resistansi kontak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data mekanisme panas joule akibat resistansi kontak dengan acuan ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional mekanisme panas joule akibat resistansi kontak merujuk ANSI/NETA MTS-2023 Tabel 100.18.</li>
    <li>Persamaan atau kriteria inti: <em>P</em> = <em>I</em><sup>2</sup> &middot; <em>R</em><sub>kontak</sub> [W].</li>
    <li>Studi kasus angka pada mekanisme panas joule akibat resistansi kontak dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menganggap kenaikan arus kecil tidak berpengaruh besar terhadap panas sambungan padahal rugi naik kuadratik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi mekanisme panas joule akibat resistansi kontak membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ANSI/NETA MTS-2023 Tabel 100.18 agar pelaporan target inspeksi konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ANSI/NETA MTS-2023 Tabel 100.18): <em>P</em> = <em>I</em><sup>2</sup> &middot; <em>R</em><sub>kontak</sub> [W].</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek mekanisme panas joule akibat resistansi kontak.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (ISO 18434-1:2008).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sambungan kendor dengan resistansi kontak 2,5 m&Omega; yang dialiri arus 250 A menghasilkan panas lokal <em>P</em> = 250<sup>2</sup> &times; 0,0025 = 156,2 W, cukup untuk memanaskan baut dan mengeringkan isolasi kabel.</p>
  <p><em>Latihan:</em> Hitung daya panas lokal pada koneksi arus 400 A jika resistansi kontaknya naik menjadi 1,5 m&Omega;.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8.A khusus menangani aplikasi lapangan mekanisme panas joule akibat resistansi kontak sesuai ANSI/NETA MTS-2023 Tabel 100.18, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari alasan koreksi beban kuadratik pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap kenaikan arus kecil tidak berpengaruh besar terhadap panas sambungan padahal rugi naik kuadratik.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka mekanisme panas joule akibat resistansi kontak terhadap kondisi beban puncak sebelum eskalasi (ANSI/NETA MTS-2023 Tabel 100.18).</p>

  </details>

  <details>
  <summary><h3>B. Pola termal koneksi longgar vs ketidakseimbangan beban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung pola termal koneksi longgar vs ketidakseimbangan beban di lapangan sesuai kaidah ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pola termal koneksi longgar vs ketidakseimbangan beban merujuk ANSI/NETA MTS-2023 Tabel 100.18.</li>
    <li>Persamaan atau kriteria inti: Koneksi longgar: panas tajam terlokalisasi di baut/lug dan melandai sepanjang kabel; beban tidak seimbang: panas merata sepanjang satu fasa.</li>
    <li>Studi kasus angka pada pola termal koneksi longgar vs ketidakseimbangan beban dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: melaporkan setiap fasa hangat sebagai koneksi longgar tanpa memeriksa gradien panas sepanjang konduktor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan pola termal koneksi longgar vs ketidakseimbangan beban menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ANSI/NETA MTS-2023 Tabel 100.18): Koneksi longgar: panas tajam terlokalisasi di baut/lug dan melandai sepanjang kabel; beban tidak seimbang: panas merata sepanjang satu fasa.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek pola termal koneksi longgar vs ketidakseimbangan beban.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (ISO 18434-1:2008).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika seluruh panjang kabel fasa T dari pemutus hingga motor lebih hangat 8 &deg;C dibanding R dan S tanpa puncak tajam di terminal, kemungkinan besar penyebabnya adalah ketidakseimbangan beban, bukan baut longgar.</p>
  <p><em>Latihan:</em> Bagaimana membedakan pola panas akibat baut longgar dari pola panas akibat penampang kabel terlalu kecil?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 8.B hanya mencakup prosedur terapan pola termal koneksi longgar vs ketidakseimbangan beban (ANSI/NETA MTS-2023 Tabel 100.18). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah tindakan perbaikan keliru berupa pengencangan baut berlebih pada masalah beban.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melaporkan setiap fasa hangat sebagai koneksi longgar tanpa memeriksa gradien panas sepanjang konduktor.</p>

  <p><strong>Catatan:</strong> Pastikan arsip pola termal koneksi longgar vs ketidakseimbangan beban mudah ditelusuri saat audit mutu tahunan (ANSI/NETA MTS-2023 Tabel 100.18).</p>

  </details>

  <details>
  <summary><h3>C. Inspeksi pemutus sirkuit (MCB/MCCB/ACB) dan sekring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk inspeksi pemutus sirkuit (mcb/mccb/acb) dan sekring merujuk ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional inspeksi pemutus sirkuit (mcb/mccb/acb) dan sekring merujuk ANSI/NETA MTS-2023 Tabel 100.18.</li>
    <li>Persamaan atau kriteria inti: Perbandingan suhu antar kutub R-S-T pada sisi masuk (line) dan sisi keluar (load).</li>
    <li>Studi kasus angka pada inspeksi pemutus sirkuit (mcb/mccb/acb) dan sekring dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: membuka paksa atau mencongkel penutup isolasi MCCB saat masih berenergi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang inspeksi pemutus sirkuit (mcb/mccb/acb) dan sekring menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan target inspeksi (ANSI/NETA MTS-2023 Tabel 100.18).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ANSI/NETA MTS-2023 Tabel 100.18): Perbandingan suhu antar kutub R-S-T pada sisi masuk (line) dan sisi keluar (load).</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek inspeksi pemutus sirkuit (mcb/mccb/acb) dan sekring.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (ISO 18434-1:2008).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Titik panas pada sisi dalam rumah MCCB di salah satu kutub mengindikasikan kontak internal aus atau teroksidasi yang tidak akan sembuh hanya dengan mengencangkan baut terminal luar.</p>
  <p><em>Latihan:</em> Apa perbedaan tindak lanjut bila panas berada di baut luar sekring dibandingkan di tengah tabung sekring?</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8.C dibatasi pada evaluasi kondisi inspeksi pemutus sirkuit (mcb/mccb/acb) dan sekring berdasarkan ANSI/NETA MTS-2023 Tabel 100.18; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Prioritas temuan diklasifikasikan menggunakan ANSI/NETA MTS-2023 Tabel 100.18 pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membuka paksa atau mencongkel penutup isolasi MCCB saat masih berenergi.</p>

  <p><strong>Catatan:</strong> Gunakan hasil inspeksi pemutus sirkuit (mcb/mccb/acb) dan sekring untuk memperbarui jadwal rute dan ambang pantau berikutnya (ANSI/NETA MTS-2023 Tabel 100.18).</p>

  </details>

  <details>
  <summary><h3>D. Busbar, pisau pemutus, dan pantulan pada logam telanjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada busbar, pisau pemutus, dan pantulan pada logam telanjang berdasarkan ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional busbar, pisau pemutus, dan pantulan pada logam telanjang merujuk ANSI/NETA MTS-2023 Tabel 100.18.</li>
    <li>Persamaan atau kriteria inti: Gunakan sudut terbaik dan catat <em>T</em><sub>refl</sub> karena tembaga/aluminium telanjang memiliki <em>&varepsilon;</em> rendah (0,10–0,35).</li>
    <li>Studi kasus angka pada busbar, pisau pemutus, dan pantulan pada logam telanjang dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mempercayai angka suhu mutlak pada busbar telanjang mengilap ketika emisivitas kamera disetel 0,95.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada busbar, pisau pemutus, dan pantulan pada logam telanjang mengikuti definisi teknis ANSI/NETA MTS-2023 Tabel 100.18, disertai satuan SI tunggal yang dipakai ulang pada lembar uji target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ANSI/NETA MTS-2023 Tabel 100.18): Gunakan sudut terbaik dan catat <em>T</em><sub>refl</sub> karena tembaga/aluminium telanjang memiliki <em>&varepsilon;</em> rendah (0,10–0,35).</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek busbar, pisau pemutus, dan pantulan pada logam telanjang.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (ISO 18434-1:2008).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pita atau noda panas pada sambungan busbar berlapis perak atau aluminium sering tampak dingin palsu bila tidak dibandingkan pada sudut dan permukaan sejenis.</p>
  <p><em>Latihan:</em> Jelaskan cara menghindari kesalahan diagnosis titik panas palsu akibat pantulan lampu plafon pada busbar mengilap.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 8.D mengulas busbar, pisau pemutus, dan pantulan pada logam telanjang sebatas praktik PdM pabrik (ANSI/NETA MTS-2023 Tabel 100.18), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung koreksi reflektor ISO 18434-1 Lampiran A dari Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mempercayai angka suhu mutlak pada busbar telanjang mengilap ketika emisivitas kamera disetel 0,95.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan busbar, pisau pemutus, dan pantulan pada logam telanjang agar tren degradasi terbaca jelas antar periode (ANSI/NETA MTS-2023 Tabel 100.18).</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan transformator distribusi dan bushing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan pemantauan transformator distribusi dan bushing secara sah menurut ANSI/NETA MTS-2023 Tabel 100.18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pemantauan transformator distribusi dan bushing merujuk ANSI/NETA MTS-2023 Tabel 100.18.</li>
    <li>Persamaan atau kriteria inti: Bandingkan suhu antar bushing HV/LV, tangki radiator atas-bawah, dan sirip pendingin.</li>
    <li>Studi kasus angka pada pemantauan transformator distribusi dan bushing dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengabaikan perbedaan suhu sirip radiator karena fokus hanya mencari titik panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti pemantauan transformator distribusi dan bushing dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ANSI/NETA MTS-2023 Tabel 100.18; setiap simbol dibakukan khusus untuk topik target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ANSI/NETA MTS-2023 Tabel 100.18): Bandingkan suhu antar bushing HV/LV, tangki radiator atas-bawah, dan sirip pendingin.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek pemantauan transformator distribusi dan bushing.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (ISO 18434-1:2008).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Salah satu sirip radiator transformator yang tampak jauh lebih dingin dari sirip sebelahnya dapat mengindikasikan penyumbatan aliran oli pendingin atau kantong udara.</p>
  <p><em>Latihan:</em> Tentukan makna pola panas bila sisi bushing fasa tengah lebih panas 18 &deg;C daripada dua fasa samping.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 8.E membatasi diri pada pemantauan transformator distribusi dan bushing untuk pemeliharaan pabrik (ANSI/NETA MTS-2023 Tabel 100.18). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan temuan termal transformator dengan uji kualitas oli (DGA) pada program PdM.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan perbedaan suhu sirip radiator karena fokus hanya mencari titik panas.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis pemantauan transformator distribusi dan bushing wajib diarsipkan beserta metadata ANSI/NETA MTS-2023 Tabel 100.18 pada tiket perawatan.</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 8 (Target Inspeksi: Koneksi Listrik Longgar dan Panel Distribusi) mengacu pada ANSI/NETA MTS-2023 Tabel 100.18 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 9: Target Inspeksi: Motor Listrik dan Sistem Penggerak</h2></summary>

<p><em>Konteks bab:</em> Bab ini memfokuskan pemindaian termografi pada selubung motor induksi, kotak terminal, sistem pendinginan, dan pola beban berlebih tanpa masuk ke perancangan belitan motor.</p>

  <details>
  <summary><h3>A. Profil termal normal motor induksi dan batas kelas isolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung profil termal normal motor induksi dan batas kelas isolasi di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional profil termal normal motor induksi dan batas kelas isolasi merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Batas kenaikan suhu pabrikan: Kelas B (130 &deg;C), Kelas F (155 &deg;C), Kelas H (180 &deg;C); suhu rangka luar lebih rendah 15–30 &deg;C dari belitan.</li>
    <li>Studi kasus angka pada profil termal normal motor induksi dan batas kelas isolasi dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menyimpulkan belitan aman hanya karena suhu luar rumah motor masih di bawah batas kelas isolasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang profil termal normal motor induksi dan batas kelas isolasi menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan target inspeksi (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Batas kenaikan suhu pabrikan: Kelas B (130 &deg;C), Kelas F (155 &deg;C), Kelas H (180 &deg;C); suhu rangka luar lebih rendah 15–30 &deg;C dari belitan.</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek profil termal normal motor induksi dan batas kelas isolasi.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (batas kelas isolasi motor industri).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor kelas isolasi F dengan suhu rangka 112 &deg;C perlu diwaspadai serius karena suhu titik panas belitan di dalam dapat mendekati batas 155 &deg;C.</p>
  <p><em>Latihan:</em> Perkirakan apakah suhu rangka 88 &deg;C pada motor kelas B tergolong aman atau perlu investigasi lebih lanjut.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9.A dibatasi pada evaluasi kondisi profil termal normal motor induksi dan batas kelas isolasi berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan bersama batas margin termal material pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpulkan belitan aman hanya karena suhu luar rumah motor masih di bawah batas kelas isolasi.</p>

  <p><strong>Catatan:</strong> Gunakan hasil profil termal normal motor induksi dan batas kelas isolasi untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Anomali aliran udara pendingin dan sirip kotor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk anomali aliran udara pendingin dan sirip kotor merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional anomali aliran udara pendingin dan sirip kotor merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Perbedaan suhu sisi kipas vs sisi penggerak: &Delta;<em>T</em> meningkat tajam bila kisi masuk tersumbat.</li>
    <li>Studi kasus angka pada anomali aliran udara pendingin dan sirip kotor dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengganti motor terlebih dahulu sebelum memeriksa kebersihan sirip dan arah putaran kipas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada anomali aliran udara pendingin dan sirip kotor mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Perbedaan suhu sisi kipas vs sisi penggerak: &Delta;<em>T</em> meningkat tajam bila kisi masuk tersumbat.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek anomali aliran udara pendingin dan sirip kotor.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (batas kelas isolasi motor industri).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pembersihan kerak debu semen tebal 8 mm pada sirip motor 45 kW menurunkan suhu permukaan stator sebesar 14 &deg;C dalam 2 jam operasi.</p>
  <p><em>Latihan:</em> Sebutkan ciri visual termogram ketika penutup kipas belakang motor tersumbat serat atau kertas.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 9.B mengulas anomali aliran udara pendingin dan sirip kotor sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Tindakan korektif sederhana dijadwalkan melalui order kerja pembersihan rutin CMMS (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengganti motor terlebih dahulu sebelum memeriksa kebersihan sirip dan arah putaran kipas.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan anomali aliran udara pendingin dan sirip kotor agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan kotak terminal motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada pemeriksaan kotak terminal motor berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pemeriksaan kotak terminal motor merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Bandingkan suhu sambungan tiga fasa dan terminal pengardean di dalam kotak terminal yang tertutup rapat.</li>
    <li>Studi kasus angka pada pemeriksaan kotak terminal motor dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: memindai bagian luar kotak terminal logam saja lalu mengasumsikan sambungan di dalamnya pasti dingin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti pemeriksaan kotak terminal motor dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Bandingkan suhu sambungan tiga fasa dan terminal pengardean di dalam kotak terminal yang tertutup rapat.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek pemeriksaan kotak terminal motor.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (batas kelas isolasi motor industri).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Suhu puncak terlokalisasi di salah satu sambungan lug motor 90 kW mengindikasikan baut kendur atau crimp kabel memburuk.</p>
  <p><em>Latihan:</em> Mengapa kotak terminal sebaiknya tetap dibuka oleh personel listrik berwenang hanya bila diizinkan PTW?</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 9.C membatasi diri pada pemeriksaan kotak terminal motor untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikuti protokol keselamatan Bab 4 dan pola koneksi Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memindai bagian luar kotak terminal logam saja lalu mengasumsikan sambungan di dalamnya pasti dingin.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis pemeriksaan kotak terminal motor wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>D. Beban berlebih, ketidakseimbangan tegangan, dan panas rotor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan beban berlebih, ketidakseimbangan tegangan, dan panas rotor secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional beban berlebih, ketidakseimbangan tegangan, dan panas rotor merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Kenaikan suhu merata seluruh stator tanpa anomali lokal spesifik mengarah ke beban berlebih atau suhu ambien tinggi.</li>
    <li>Studi kasus angka pada beban berlebih, ketidakseimbangan tegangan, dan panas rotor dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menurunkan alarm suhu tanpa mencari tahu alasan beban mekanik pompa naik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi beban berlebih, ketidakseimbangan tegangan, dan panas rotor membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan target inspeksi konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Kenaikan suhu merata seluruh stator tanpa anomali lokal spesifik mengarah ke beban berlebih atau suhu ambien tinggi.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek beban berlebih, ketidakseimbangan tegangan, dan panas rotor.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (batas kelas isolasi motor industri).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Tiga motor pompa identik berjalan paralel; satu unit memiliki suhu stator merata 18 &deg;C lebih tinggi sehingga arus operasinya wajib diverifikasi.</p>
  <p><em>Latihan:</em> Bagaimana membedakan masalah ventilasi tersumbat dari masalah kelebihan beban listrik menggunakan termogram?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9.D khusus menangani aplikasi lapangan beban berlebih, ketidakseimbangan tegangan, dan panas rotor sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Berkoordinasi dengan pengukuran arus dan kualitas daya (bidang 04 KELISTRIKAN).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menurunkan alarm suhu tanpa mencari tahu alasan beban mekanik pompa naik.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka beban berlebih, ketidakseimbangan tegangan, dan panas rotor terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan motor dengan penggerak frekuensi variabel (VFD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis pemantauan motor dengan penggerak frekuensi variabel (vfd) agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pemantauan motor dengan penggerak frekuensi variabel (vfd) merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Kecepatan rendah menurunkan aliran kipas pendingin internal sehingga suhu stator dapat naik meski arus normal.</li>
    <li>Studi kasus angka pada pemantauan motor dengan penggerak frekuensi variabel (vfd) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menyamakan batas suhu motor berkecepatan tetap dengan motor VFD yang dioperasikan jauh di bawah frekuensi nominal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan pemantauan motor dengan penggerak frekuensi variabel (vfd) menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Kecepatan rendah menurunkan aliran kipas pendingin internal sehingga suhu stator dapat naik meski arus normal.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek pemantauan motor dengan penggerak frekuensi variabel (vfd).</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (batas kelas isolasi motor industri).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor tanpa kipas bantu independen yang dijalankan terus pada 25 Hz perlu dipantau lebih sering karena pendinginan berkurang drastis.</p>
  <p><em>Latihan:</em> Mengapa motor yang dikendalikan VFD sering memerlukan jadwal inspeksi termografi lebih rapat pada beban putaran rendah?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 9.E hanya mencakup prosedur terapan pemantauan motor dengan penggerak frekuensi variabel (vfd) (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kriteria jadwal rute pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan batas suhu motor berkecepatan tetap dengan motor VFD yang dioperasikan jauh di bawah frekuensi nominal.</p>

  <p><strong>Catatan:</strong> Pastikan arsip pemantauan motor dengan penggerak frekuensi variabel (vfd) mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 9 (Target Inspeksi: Motor Listrik dan Sistem Penggerak) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 10: Target Inspeksi: Bantalan (Bearing) dan Sistem Pelumasan</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengulas pembacaan suhu rumah bantalan untuk mendeteksi pelumasan kurang, pelumasan berlebih, pemasangan terlalu kencang, dan keausan dini.</p>

  <details>
  <summary><h3>A. Profil suhu normal rumah bantalan dan perbandingan sisi DE/NDE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk profil suhu normal rumah bantalan dan perbandingan sisi de/nde merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional profil suhu normal rumah bantalan dan perbandingan sisi de/nde merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>&Delta;T</em><sub>DE&minus;NDE</sub> &le; 10 &deg;C umum untuk bantalan identik berbeban sama; waspadai kenaikan &gt;5–10 &deg;C di atas baseline.</li>
    <li>Studi kasus angka pada profil suhu normal rumah bantalan dan perbandingan sisi de/nde dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengukur suhu poros baja mengilap alih-alih permukaan luar rumah bantalan yang dicat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti profil suhu normal rumah bantalan dan perbandingan sisi de/nde dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>&Delta;T</em><sub>DE&minus;NDE</sub> &le; 10 &deg;C umum untuk bantalan identik berbeban sama; waspadai kenaikan &gt;5–10 &deg;C di atas baseline.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek profil suhu normal rumah bantalan dan perbandingan sisi de/nde.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (pedoman pelumasan dan batas suhu bantalan).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Bantalan sisi penggerak (DE) motor 110 kW biasanya lebih hangat 3–6 &deg;C dari sisi non-penggerak (NDE) karena beban radial sabuk atau kopling.</p>
  <p><em>Latihan:</em> Jika baseline bantalan DE adalah 54 &deg;C dan pembacaan bulan ini 68 &deg;C pada ambien sama, berapa kenaikan trennya?</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 10.A membatasi diri pada profil suhu normal rumah bantalan dan perbandingan sisi de/nde untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data suhu bantalan dengan analisis vibrasi pada program PdM terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengukur suhu poros baja mengilap alih-alih permukaan luar rumah bantalan yang dicat.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis profil suhu normal rumah bantalan dan perbandingan sisi de/nde wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>B. Deteksi pelumasan kurang vs pelumasan berlebih (over-greasing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada deteksi pelumasan kurang vs pelumasan berlebih (over-greasing) berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional deteksi pelumasan kurang vs pelumasan berlebih (over-greasing) merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Lonjakan suhu cepat 10–25 &deg;C segera setelah pemompaan gemuk menandakan over-greasing (adukan fluida).</li>
    <li>Studi kasus angka pada deteksi pelumasan kurang vs pelumasan berlebih (over-greasing) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: terus memompa gemuk tambahan ke bantalan yang sudah panas akibat over-greasing.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi deteksi pelumasan kurang vs pelumasan berlebih (over-greasing) membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan target inspeksi konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Lonjakan suhu cepat 10–25 &deg;C segera setelah pemompaan gemuk menandakan over-greasing (adukan fluida).</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek deteksi pelumasan kurang vs pelumasan berlebih (over-greasing).</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (pedoman pelumasan dan batas suhu bantalan).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Setelah tim pelumasan menambahkan gemuk terlalu banyak, suhu rumah bantalan naik dari 52 &deg;C menjadi 74 &deg;C selama 3 jam sebelum turun perlahan saat kelebihan gemuk keluar.</p>
  <p><em>Latihan:</em> Bagaimana cara mengonfirmasi secara sederhana apakah kenaikan suhu bantalan berasal dari over-greasing atau kekurangan gemuk?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10.B khusus menangani aplikasi lapangan deteksi pelumasan kurang vs pelumasan berlebih (over-greasing) sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Memandu instruksi kerja tim pelumasan pada tiket CMMS (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari terus memompa gemuk tambahan ke bantalan yang sudah panas akibat over-greasing.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka deteksi pelumasan kurang vs pelumasan berlebih (over-greasing) terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>C. Bantalan gelinding vs bantalan luncur (journal bearing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan bantalan gelinding vs bantalan luncur (journal bearing) secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional bantalan gelinding vs bantalan luncur (journal bearing) merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Bantalan luncur mentransfer panas ke pelumas; pantau suhu rumah bantalan sekaligus suhu saluran oli keluar.</li>
    <li>Studi kasus angka pada bantalan gelinding vs bantalan luncur (journal bearing) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menunggu suhu luar blok bantalan besar melampaui 90 &deg;C baru melaporkan potensi masalah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan bantalan gelinding vs bantalan luncur (journal bearing) menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Bantalan luncur mentransfer panas ke pelumas; pantau suhu rumah bantalan sekaligus suhu saluran oli keluar.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek bantalan gelinding vs bantalan luncur (journal bearing).</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (pedoman pelumasan dan batas suhu bantalan).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kenaikan 8 &deg;C pada pipa oli balik bantalan turbin sering terdeteksi sebelum suhu rumah besi cor luarnya meningkat tajam.</p>
  <p><em>Latihan:</em> Sebutkan titik ukur termografi paling informatif pada rumah bantalan luncur berukuran besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 10.C hanya mencakup prosedur terapan bantalan gelinding vs bantalan luncur (journal bearing) (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap pemantauan temperatur RTD terpasang dan analisis oli pabrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menunggu suhu luar blok bantalan besar melampaui 90 &deg;C baru melaporkan potensi masalah.</p>

  <p><strong>Catatan:</strong> Pastikan arsip bantalan gelinding vs bantalan luncur (journal bearing) mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>D. Kesesuaian batas suhu gemuk dan oli pelumas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis kesesuaian batas suhu gemuk dan oli pelumas agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional kesesuaian batas suhu gemuk dan oli pelumas merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Batas oksidasi termal gemuk mineral umum &approx;80–100 &deg;C; tiap kenaikan 10–15 &deg;C memangkas umur pelumas kira-kira setengahnya.</li>
    <li>Studi kasus angka pada kesesuaian batas suhu gemuk dan oli pelumas dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengabaikan rekomendasi batas suhu atas pabrikan gemuk saat menetapkan ambang alarm.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang kesesuaian batas suhu gemuk dan oli pelumas menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan target inspeksi (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Batas oksidasi termal gemuk mineral umum &approx;80–100 &deg;C; tiap kenaikan 10–15 &deg;C memangkas umur pelumas kira-kira setengahnya.</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek kesesuaian batas suhu gemuk dan oli pelumas.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (pedoman pelumasan dan batas suhu bantalan).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika umur pelumas 4.000 jam pada 70 &deg;C, kenaikan suhu operasi menjadi 90 &deg;C dapat memangkas umur pakai gemuk ke kisaran ~1.000 jam.</p>
  <p><em>Latihan:</em> Jelaskan dampak operasi bantalan panas jangka panjang terhadap viskositas pelumas dan risiko kegagalan mendadak.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10.D dibatasi pada evaluasi kondisi kesesuaian batas suhu gemuk dan oli pelumas berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Batas suhu pelumas dicatat sebagai catatan teknis pada laporan temuan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan rekomendasi batas suhu atas pabrikan gemuk saat menetapkan ambang alarm.</p>

  <p><strong>Catatan:</strong> Gunakan hasil kesesuaian batas suhu gemuk dan oli pelumas untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Pemanasan konduksi dari poros atau peralatan tetangga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data pemanasan konduksi dari poros atau peralatan tetangga dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pemanasan konduksi dari poros atau peralatan tetangga merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Periksa gradien termal sepanjang poros dan rumah mesin untuk memisahkan sumber panas asli dari panas rambatan.</li>
    <li>Studi kasus angka pada pemanasan konduksi dari poros atau peralatan tetangga dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: membongkar bantalan sehat yang hanya menghangat akibat konduksi dari impeller fluida panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada pemanasan konduksi dari poros atau peralatan tetangga mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Periksa gradien termal sepanjang poros dan rumah mesin untuk memisahkan sumber panas asli dari panas rambatan.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek pemanasan konduksi dari poros atau peralatan tetangga.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (pedoman pelumasan dan batas suhu bantalan).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada pompa air panas 95 &deg;C, bantalan terdekat sisi pompa tampak hangat 78 &deg;C karena konduksi panas sepanjang poros, bukan karena bantalan rusak.</p>
  <p><em>Latihan:</em> Bagaimana membedakan panas konduksi dari pompa fluida panas versus panas gesekan internal bantalan?</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 10.E mengulas pemanasan konduksi dari poros atau peralatan tetangga sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Membutuhkan perbandingan suhu terhadap baseline dan pemeriksaan sisi seberang.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membongkar bantalan sehat yang hanya menghangat akibat konduksi dari impeller fluida panas.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan pemanasan konduksi dari poros atau peralatan tetangga agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>F. Penggunaan termografi bersama vibrasi dan ultrasonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung penggunaan termografi bersama vibrasi dan ultrasonik di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional penggunaan termografi bersama vibrasi dan ultrasonik merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Skema tri-teknik: ultrasonik (dini) &rarr; vibrasi (menengah) &rarr; termografi (lanjut/konfirmasi).</li>
    <li>Studi kasus angka pada penggunaan termografi bersama vibrasi dan ultrasonik dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menggunakan termografi sebagai satu-satunya alat uji untuk bantalan kritis putaran sangat tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti penggunaan termografi bersama vibrasi dan ultrasonik dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Skema tri-teknik: ultrasonik (dini) &rarr; vibrasi (menengah) &rarr; termografi (lanjut/konfirmasi).</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek penggunaan termografi bersama vibrasi dan ultrasonik.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (pedoman pelumasan dan batas suhu bantalan).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ketika bantalan naik 7 &deg;C dan amplitudo vibrasi frekuensi bantalan meningkat bersamaan, tingkat keyakinan diagnosis mencapai tahap tinggi untuk penjadwalan penggantian.</p>
  <p><em>Latihan:</em> Mengapa termografi paling tepat berperan sebagai pendeteksi anomali lanjut atau pemicu cepat bagi bantalan yang sulit dipasang sensor vibrasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 10.F membatasi diri pada penggunaan termografi bersama vibrasi dan ultrasonik untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pendekatan multi-teknik yang diperkenalkan di Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan termografi sebagai satu-satunya alat uji untuk bantalan kritis putaran sangat tinggi.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis penggunaan termografi bersama vibrasi dan ultrasonik wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 10 (Target Inspeksi: Bantalan (Bearing) dan Sistem Pelumasan) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 11: Target Inspeksi: Kopling, Sabuk, dan Transmisi Mekanik</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas inspeksi komponen penerus daya—kopling fleksibel, sabuk-V, dan kotak roda gigi—untuk menemukan ketidaksejajaran poros dan selip mekanik.</p>

  <details>
  <summary><h3>A. Pola panas pada kopling fleksibel akibat ketidaksejajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada pola panas pada kopling fleksibel akibat ketidaksejajaran berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pola panas pada kopling fleksibel akibat ketidaksejajaran merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>&Delta;T</em> elemen elastomer kopling terhadap rumah bantalan sebelahnya menandakan gesekan lentur berlebih.</li>
    <li>Studi kasus angka pada pola panas pada kopling fleksibel akibat ketidaksejajaran dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: melepas pelindung kopling saat mesin beroperasi penuh hanya untuk mendapatkan foto termal jarak dekat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan pola panas pada kopling fleksibel akibat ketidaksejajaran menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>&Delta;T</em> elemen elastomer kopling terhadap rumah bantalan sebelahnya menandakan gesekan lentur berlebih.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek pola panas pada kopling fleksibel akibat ketidaksejajaran.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (prosedur penjajaran poros dan transmisi daya).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Elastomer kopling bintang yang terbaca 64 &deg;C (22 &deg;C lebih panas dari suhu lingkungan kopling normal) mengisyaratkan ketidaksejajaran sudut atau paralel poros.</p>
  <p><em>Latihan:</em> Mengapa inspeksi termografi kopling berputar wajib memotret dalam kondisi aman di balik pelindung atau segera setelah berhenti?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 11.A hanya mencakup prosedur terapan pola panas pada kopling fleksibel akibat ketidaksejajaran (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Temuan kopling panas selalu diteruskan ke perintah penjajaran poros (<em>laser alignment</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melepas pelindung kopling saat mesin beroperasi penuh hanya untuk mendapatkan foto termal jarak dekat.</p>

  <p><strong>Catatan:</strong> Pastikan arsip pola panas pada kopling fleksibel akibat ketidaksejajaran mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Deteksi selip dan ketegangan tidak merata pada sabuk-V</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan deteksi selip dan ketegangan tidak merata pada sabuk-v secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional deteksi selip dan ketegangan tidak merata pada sabuk-v merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Panas gesekan terfokus pada alur puli dan satu atau beberapa sabuk yang bekerja terlalu keras.</li>
    <li>Studi kasus angka pada deteksi selip dan ketegangan tidak merata pada sabuk-v dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mencoba mengencangkan semua sabuk secara paksa tanpa memeriksa kondisi keausan alur puli.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang deteksi selip dan ketegangan tidak merata pada sabuk-v menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan target inspeksi (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Panas gesekan terfokus pada alur puli dan satu atau beberapa sabuk yang bekerja terlalu keras.</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek deteksi selip dan ketegangan tidak merata pada sabuk-v.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (prosedur penjajaran poros dan transmisi daya).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada penggerak 4 sabuk-V, dua sabuk bagian dalam tampak 15 &deg;C lebih panas daripada dua sabuk luar karena keausan alur puli atau ketegangan tidak sama.</p>
  <p><em>Latihan:</em> Apa perbedaan penyebab bila seluruh permukaan sabuk panas merata dibandingkan hanya satu sabuk saja yang panas?</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11.B dibatasi pada evaluasi kondisi deteksi selip dan ketegangan tidak merata pada sabuk-v berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan inspeksi bantalan motor sisi penggerak pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mencoba mengencangkan semua sabuk secara paksa tanpa memeriksa kondisi keausan alur puli.</p>

  <p><strong>Catatan:</strong> Gunakan hasil deteksi selip dan ketegangan tidak merata pada sabuk-v untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan suhu kotak roda gigi (gearbox)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis pemeriksaan suhu kotak roda gigi (gearbox) agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pemeriksaan suhu kotak roda gigi (gearbox) merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Peta suhu rumah gearbox: zona roda gigi atas, zona bantalan poros, dan area perapat oli (seal).</li>
    <li>Studi kasus angka pada pemeriksaan suhu kotak roda gigi (gearbox) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengukur suhu tutup lubang intip yang terbuat dari plastik mengilap tanpa koreksi emisivitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada pemeriksaan suhu kotak roda gigi (gearbox) mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Peta suhu rumah gearbox: zona roda gigi atas, zona bantalan poros, dan area perapat oli (seal).</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek pemeriksaan suhu kotak roda gigi (gearbox).</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (prosedur penjajaran poros dan transmisi daya).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Titik panas lokal di area perapat poros keluar gearbox sering menjadi petunjuk awal keausan bibir seal atau kurangnya pelumasan.</p>
  <p><em>Latihan:</em> Jelaskan manfaat membandingkan suhu dasar bak oli gearbox dengan suhu rumah bantalan masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 11.C mengulas pemeriksaan suhu kotak roda gigi (gearbox) sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemantauan level oli dan analisis partikel aus (ferografi).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengukur suhu tutup lubang intip yang terbuat dari plastik mengilap tanpa koreksi emisivitas.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan pemeriksaan suhu kotak roda gigi (gearbox) agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>D. Pemanasan pada rantai, sproket, dan rem mekanik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data pemanasan pada rantai, sproket, dan rem mekanik dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pemanasan pada rantai, sproket, dan rem mekanik merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Bandingkan suhu sepanjang rantai dan kedua sisi cakram rem saat posisi lepas.</li>
    <li>Studi kasus angka pada pemanasan pada rantai, sproket, dan rem mekanik dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: memeriksa suhu rem hanya dari jarak jauh tanpa mempertimbangkan pantulan permukaan logam rem yang halus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti pemanasan pada rantai, sproket, dan rem mekanik dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Bandingkan suhu sepanjang rantai dan kedua sisi cakram rem saat posisi lepas.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek pemanasan pada rantai, sproket, dan rem mekanik.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (prosedur penjajaran poros dan transmisi daya).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Cakram rem crane yang terbaca 95 &deg;C saat seharusnya dalam kondisi terbuka penuh menunjukkan kaliper macet sebagian yang membuang energi.</p>
  <p><em>Latihan:</em> Tentukan bahaya keselamatan bila rem mekanik yang menyeret tidak segera ditindaklanjuti.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 11.D membatasi diri pada pemanasan pada rantai, sproket, dan rem mekanik untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keandalan sistem pengangkat dan konveyor pabrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memeriksa suhu rem hanya dari jarak jauh tanpa mempertimbangkan pantulan permukaan logam rem yang halus.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis pemanasan pada rantai, sproket, dan rem mekanik wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi hasil perbaikan setelah penjajaran ulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung verifikasi hasil perbaikan setelah penjajaran ulang di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional verifikasi hasil perbaikan setelah penjajaran ulang merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Indikator keberhasilan: penurunan <em>&Delta;T</em> kopling &ge;50% terhadap nilai sebelum perbaikan pada beban sama.</li>
    <li>Studi kasus angka pada verifikasi hasil perbaikan setelah penjajaran ulang dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menutup order kerja perbaikan tanpa melakukan pemindaian ulang verifikasi pasca-perbaikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi verifikasi hasil perbaikan setelah penjajaran ulang membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan target inspeksi konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Indikator keberhasilan: penurunan <em>&Delta;T</em> kopling &ge;50% terhadap nilai sebelum perbaikan pada beban sama.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek verifikasi hasil perbaikan setelah penjajaran ulang.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (prosedur penjajaran poros dan transmisi daya).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Setelah dilakukan laser alignment dari deviasi 0,35 mm menjadi 0,04 mm, suhu elemen kopling turun dari 66 &deg;C menjadi 42 &deg;C (penurunan &Delta;<em>T</em> 24 &deg;C).</p>
  <p><em>Latihan:</em> Jika sebelum perbaikan kopling bersuhu 70 &deg;C pada ambien 30 &deg;C, berapa suhu maksimum target setelah perbaikan untuk penurunan &Delta;<em>T</em> 60%?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11.E khusus menangani aplikasi lapangan verifikasi hasil perbaikan setelah penjajaran ulang sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus tindak lanjut pada sistem CMMS (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menutup order kerja perbaikan tanpa melakukan pemindaian ulang verifikasi pasca-perbaikan.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka verifikasi hasil perbaikan setelah penjajaran ulang terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 11 (Target Inspeksi: Kopling, Sabuk, dan Transmisi Mekanik) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 12: Target Inspeksi: Refraktori, Tanur, dan Isolasi Termal</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas penggunaan termografi untuk memetakan degradasi lapisan refraktori, hot spot pada cangkang tanur/boiler, dan kehilangan panas industri.</p>

  <details>
  <summary><h3>A. Pemetaan hot spot pada cangkang tanur dan kiln</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan pemetaan hot spot pada cangkang tanur dan kiln secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pemetaan hot spot pada cangkang tanur dan kiln merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>q</em><sub>rugi</sub> = <em>&varepsilon;&sigma;</em>(<em>T</em><sub>s</sub><sup>4</sup> &minus; <em>T</em><sub>amb</sub><sup>4</sup>) + <em>h</em><sub>k</sub>(<em>T</em><sub>s</sub> &minus; <em>T</em><sub>amb</sub>).</li>
    <li>Studi kasus angka pada pemetaan hot spot pada cangkang tanur dan kiln dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengabaikan kontribusi konveksi udara bebas saat menghitung total kerugian panas permukaan panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada pemetaan hot spot pada cangkang tanur dan kiln mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>q</em><sub>rugi</sub> = <em>&varepsilon;&sigma;</em>(<em>T</em><sub>s</sub><sup>4</sup> &minus; <em>T</em><sub>amb</sub><sup>4</sup>) + <em>h</em><sub>k</sub>(<em>T</em><sub>s</sub> &minus; <em>T</em><sub>amb</sub>).</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek pemetaan hot spot pada cangkang tanur dan kiln.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (neraca panas radiasi dan konveksi permukaan).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Cangkang baja tanur seluas 12 m<sup>2</sup> dengan <em>&varepsilon;</em> = 0,90 dan <em>h</em><sub>k</sub> = 10 W/(m<sup>2</sup>&middot;K) pada suhu ambien 30 &deg;C membuang panas 12,1 kW saat permukaan 85 &deg;C, namun melonjak menjadi 67,8 kW saat suhu mencapai 240 &deg;C akibat rontoknya refraktori.</p>
  <p><em>Latihan:</em> Hitung fluks rugi panas radiasi saja per m<sup>2</sup> pada suhu permukaan 200 &deg;C (473,15 K), ambien 30 &deg;C (303,15 K), dan emisivitas 0,90.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 12.A mengulas pemetaan hot spot pada cangkang tanur dan kiln sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar prioritas perbaikan penambalan refraktori pada jadwal pemadaman pabrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan kontribusi konveksi udara bebas saat menghitung total kerugian panas permukaan panas.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan pemetaan hot spot pada cangkang tanur dan kiln agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Interpretasi pola panas penipisan bata vs keretakan sambungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis interpretasi pola panas penipisan bata vs keretakan sambungan agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional interpretasi pola panas penipisan bata vs keretakan sambungan merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Penipisan luas: bercak gradasi halus melingkar; retak/bata lepas: garis atau persegi panjang tajam berbatas tegas.</li>
    <li>Studi kasus angka pada interpretasi pola panas penipisan bata vs keretakan sambungan dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: memperlakukan setiap noda cat terkelupas (perubahan emisivitas) sebagai hot spot penipisan refraktori.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti interpretasi pola panas penipisan bata vs keretakan sambungan dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Penipisan luas: bercak gradasi halus melingkar; retak/bata lepas: garis atau persegi panjang tajam berbatas tegas.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek interpretasi pola panas penipisan bata vs keretakan sambungan.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (neraca panas radiasi dan konveksi permukaan).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Anomali berbentuk kotak 30 cm &times; 20 cm dengan suhu 260 &deg;C di dinding boiler mengindikasikan satu bata isolasi telah lepas atau pecah.</p>
  <p><em>Latihan:</em> Gambarkan perbedaan bentuk termogram antara penipisan merata refraktori dan kebocoran gas panas melalui celah ekspansi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 12.B membatasi diri pada interpretasi pola panas penipisan bata vs keretakan sambungan untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu tim refraktori menyiapkan jumlah bata dan material cor yang tepat sebelum shutdown.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memperlakukan setiap noda cat terkelupas (perubahan emisivitas) sebagai hot spot penipisan refraktori.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis interpretasi pola panas penipisan bata vs keretakan sambungan wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh cat oksida, kerak, dan pantulan matahari luar ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data pengaruh cat oksida, kerak, dan pantulan matahari luar ruang dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pengaruh cat oksida, kerak, dan pantulan matahari luar ruang merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Lakukan pemindaian tanur atau tangki luar ruang pada pagi hari atau berawan untuk meniadakan panas surya.</li>
    <li>Studi kasus angka pada pengaruh cat oksida, kerak, dan pantulan matahari luar ruang dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: memindai cerobong luar ruang tepat tengah hari lalu melaporkan sisi menghadap matahari sebagai rusak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi pengaruh cat oksida, kerak, dan pantulan matahari luar ruang membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan target inspeksi konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Lakukan pemindaian tanur atau tangki luar ruang pada pagi hari atau berawan untuk meniadakan panas surya.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek pengaruh cat oksida, kerak, dan pantulan matahari luar ruang.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (neraca panas radiasi dan konveksi permukaan).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Cangkang tangki penyimpanan yang terkena sinar matahari langsung dapat menunjukkan selisih palsu 15–20 &deg;C antara sisi timur dan barat.</p>
  <p><em>Latihan:</em> Sebutkan tiga alasan mengapa perbedaan emisivitas antara baja berkarat dan baja bercat baru sangat mengganggu inspeksi refraktori.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12.C khusus menangani aplikasi lapangan pengaruh cat oksida, kerak, dan pantulan matahari luar ruang sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan koreksi sudut dan emisivitas pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memindai cerobong luar ruang tepat tengah hari lalu melaporkan sisi menghadap matahari sebagai rusak.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka pengaruh cat oksida, kerak, dan pantulan matahari luar ruang terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>D. Deteksi kerusakan isolasi pipa uap dan bejana proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung deteksi kerusakan isolasi pipa uap dan bejana proses di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional deteksi kerusakan isolasi pipa uap dan bejana proses merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Rugi panas pipa isolasi rusak dibandingkan baseline pipa utuh pada segmen berdiameter sama.</li>
    <li>Studi kasus angka pada deteksi kerusakan isolasi pipa uap dan bejana proses dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menyimpulkan pipa aman hanya karena lapisan jaket aluminium luar terlihat masih utuh dari bawah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan deteksi kerusakan isolasi pipa uap dan bejana proses menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Rugi panas pipa isolasi rusak dibandingkan baseline pipa utuh pada segmen berdiameter sama.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek deteksi kerusakan isolasi pipa uap dan bejana proses.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (neraca panas radiasi dan konveksi permukaan).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kehilangan 1 m isolasi wol mineral pada pipa uap berdiameter 150 mm bersuhu 180 &deg;C memicu lonjakan suhu permukaan luar dari 45 &deg;C ke 165 &deg;C.</p>
  <p><em>Latihan:</em> Susun urutan prioritas perbaikan tiga segmen isolasi pipa yang hilang berdasarkan suhu dan panjang bukaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 12.D hanya mencakup prosedur terapan deteksi kerusakan isolasi pipa uap dan bejana proses (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Berkontribusi langsung pada penghematan energi dan ROI program pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpulkan pipa aman hanya karena lapisan jaket aluminium luar terlihat masih utuh dari bawah.</p>

  <p><strong>Catatan:</strong> Pastikan arsip deteksi kerusakan isolasi pipa uap dan bejana proses mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan tren pertumbuhan area hot spot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk pemantauan tren pertumbuhan area hot spot merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pemantauan tren pertumbuhan area hot spot merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Laju perluasan area: <em>v</em><sub>A</sub> = (<em>A</em><sub>2</sub> &minus; <em>A</em><sub>1</sub>) / <em>&Delta;t</em> [m<sup>2</sup>/bulan].</li>
    <li>Studi kasus angka pada pemantauan tren pertumbuhan area hot spot dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: hanya mencatat suhu puncak satu piksel tanpa mencatat luas total area yang memanas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang pemantauan tren pertumbuhan area hot spot menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan target inspeksi (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Laju perluasan area: <em>v</em><sub>A</sub> = (<em>A</em><sub>2</sub> &minus; <em>A</em><sub>1</sub>) / <em>&Delta;t</em> [m<sup>2</sup>/bulan].</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek pemantauan tren pertumbuhan area hot spot.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (neraca panas radiasi dan konveksi permukaan).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika area hot spot di atas 220 &deg;C bertambah dari 0,4 m<sup>2</sup> menjadi 1,0 m<sup>2</sup> dalam 2 bulan, laju perluasannya adalah 0,3 m<sup>2</sup>/bulan sehingga perlu penjadwalan shutdown dipercepat.</p>
  <p><em>Latihan:</em> Hitung estimasi luas area hot spot 3 bulan ke depan bila tren pertumbuhan linier 0,25 m<sup>2</sup>/bulan dari luas saat ini 0,8 m<sup>2</sup>.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12.E dibatasi pada evaluasi kondisi pemantauan tren pertumbuhan area hot spot berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Membutuhkan penempatan titik referensi fisik atau peta koordinat pada dinding tanur.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari hanya mencatat suhu puncak satu piksel tanpa mencatat luas total area yang memanas.</p>

  <p><strong>Catatan:</strong> Gunakan hasil pemantauan tren pertumbuhan area hot spot untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 12 (Target Inspeksi: Refraktori, Tanur, dan Isolasi Termal) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 13: Target Inspeksi: Perangkap Uap (Steam Trap) dan Sistem Uap</h2></summary>

<p><em>Konteks bab:</em> Bab ini memandu deteksi kegagalan perangkap uap—gagal terbuka (bocor) maupun gagal tertutup (tersumbat)—dengan kombinasi termografi dan evaluasi aliran kondensat.</p>

  <details>
  <summary><h3>A. Prinsip operasi dan pola suhu masuk-keluar steam trap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis prinsip operasi dan pola suhu masuk-keluar steam trap agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional prinsip operasi dan pola suhu masuk-keluar steam trap merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Normal: <em>T</em><sub>in</sub> &approx; <em>T</em><sub>uap jenuh</sub>, <em>T</em><sub>out</sub> sedikit lebih rendah karena penurunan tekanan dan subcooling.</li>
    <li>Studi kasus angka pada prinsip operasi dan pola suhu masuk-keluar steam trap dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menentukan status steam trap hanya dari suhu sisi masuk tanpa mengukur suhu sisi keluar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi prinsip operasi dan pola suhu masuk-keluar steam trap membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan target inspeksi konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Normal: <em>T</em><sub>in</sub> &approx; <em>T</em><sub>uap jenuh</sub>, <em>T</em><sub>out</sub> sedikit lebih rendah karena penurunan tekanan dan subcooling.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek prinsip operasi dan pola suhu masuk-keluar steam trap.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (tabel sifat uap jenuh dan evaluasi steam trap).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada uap jenuh 8 bar(g) (~175 &deg;C), perangkap uap normal memiliki sisi masuk mendekati 175 &deg;C dan sisi keluar lebih rendah; bila sisi keluar hampir menyamai sisi masuk secara konstan, patut dicurigai gagal terbuka (<em>blow-through</em>).</p>
  <p><em>Latihan:</em> Bila uap masuk bersuhu 180 &deg;C dan sisi keluar terbaca 42 &deg;C mendekati suhu ruang, kondisi kegagalan apa yang paling mungkin terjadi?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13.A khusus menangani aplikasi lapangan prinsip operasi dan pola suhu masuk-keluar steam trap sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan termografi dengan metode ultrasonik untuk memastikan diagnosis perangkap uap.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menentukan status steam trap hanya dari suhu sisi masuk tanpa mengukur suhu sisi keluar.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka prinsip operasi dan pola suhu masuk-keluar steam trap terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap) dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap) merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Gagal terbuka: <em>T</em><sub>out</sub> &approx; <em>T</em><sub>in</sub> (panas terus); gagal tertutup: <em>T</em><sub>out</sub> &approx; <em>T</em><sub>amb</sub> (dingin).</li>
    <li>Studi kasus angka pada diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menganggap perangkap uap yang dingin berarti sedang bekerja efisien menghemat panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap) menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Gagal terbuka: <em>T</em><sub>out</sub> &approx; <em>T</em><sub>in</sub> (panas terus); gagal tertutup: <em>T</em><sub>out</sub> &approx; <em>T</em><sub>amb</sub> (dingin).</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap).</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (tabel sifat uap jenuh dan evaluasi steam trap).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Perangkap termodinamika yang terus mengalirkan uap panas membuat pipa kondensat hilir mendidih dan menimbulkan panas berlebih pada tangki pengumpul.</p>
  <p><em>Latihan:</em> Sebutkan risiko proses dan keselamatan akibat steam trap yang gagal tertutup pada jalur utama header uap.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 13.B hanya mencakup prosedur terapan diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap) (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Dampaknya langsung dihitung ke kehilangan biaya energi pada subbab berikut.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap perangkap uap yang dingin berarti sedang bekerja efisien menghemat panas.</p>

  <p><strong>Catatan:</strong> Pastikan arsip diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap) mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>C. Estimasi rugi energi dan biaya akibat kebocoran steam trap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung estimasi rugi energi dan biaya akibat kebocoran steam trap di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional estimasi rugi energi dan biaya akibat kebocoran steam trap merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: <em>Q</em><sub>rugi</sub> = (<em>&dot;m</em><sub>uap</sub> &middot; <em>h</em><sub>fg</sub>) / 3.600 [kW].</li>
    <li>Studi kasus angka pada estimasi rugi energi dan biaya akibat kebocoran steam trap dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: melaporkan kebocoran steam trap sebagai masalah minor karena tidak langsung menghentikan mesin produksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang estimasi rugi energi dan biaya akibat kebocoran steam trap menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan target inspeksi (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): <em>Q</em><sub>rugi</sub> = (<em>&dot;m</em><sub>uap</sub> &middot; <em>h</em><sub>fg</sub>) / 3.600 [kW].</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek estimasi rugi energi dan biaya akibat kebocoran steam trap.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (tabel sifat uap jenuh dan evaluasi steam trap).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kebocoran uap jenuh 8 bar(g) sebesar 14,5 kg/jam (<em>h</em><sub>fg</sub> = 2.048 kJ/kg) membuang daya termal <em>Q</em><sub>rugi</sub> = (14,5 &times; 2.048) / 3.600 = 8,25 kW; selama 8.000 jam/tahun ini setara ~66.000 kWh energi hilang.</p>
  <p><em>Latihan:</em> Hitung daya termal terbuang dalam kW bila laju kebocoran uap adalah 22 kg/jam dengan entalpi penguapan 2.015 kJ/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13.C dibatasi pada evaluasi kondisi estimasi rugi energi dan biaya akibat kebocoran steam trap berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi argumen finansial utama penganggaran program PdM pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melaporkan kebocoran steam trap sebagai masalah minor karena tidak langsung menghentikan mesin produksi.</p>

  <p><strong>Catatan:</strong> Gunakan hasil estimasi rugi energi dan biaya akibat kebocoran steam trap untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh tekanan balik (back pressure) dan flash steam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk pengaruh tekanan balik (back pressure) dan flash steam merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pengaruh tekanan balik (back pressure) dan flash steam merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Uap kilas (<em>flash steam</em>) terbentuk alami saat kondensat tekanan tinggi keluar ke tekanan lebih rendah.</li>
    <li>Studi kasus angka pada pengaruh tekanan balik (back pressure) dan flash steam dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menghakimi semua perangkap uap di satu header tertutup sebagai bocor hanya karena pipa buangnya panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada pengaruh tekanan balik (back pressure) dan flash steam mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Uap kilas (<em>flash steam</em>) terbentuk alami saat kondensat tekanan tinggi keluar ke tekanan lebih rendah.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek pengaruh tekanan balik (back pressure) dan flash steam.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (tabel sifat uap jenuh dan evaluasi steam trap).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Suhu pipa kondensat keluar dapat tetap tinggi meski perangkap uap baik bila beberapa perangkap bocor lain mengalir ke jalur pembuangan tertutup yang sama.</p>
  <p><em>Latihan:</em> Mengapa konfirmasi menggunakan detektor ultrasonik sangat membantu membedakan flash steam normal dari blow-through?</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 13.D mengulas pengaruh tekanan balik (back pressure) dan flash steam sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menekankan pendekatan tri-teknik PdM pada sistem pipa uap.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menghakimi semua perangkap uap di satu header tertutup sebagai bocor hanya karena pipa buangnya panas.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan pengaruh tekanan balik (back pressure) dan flash steam agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Catatan emisivitas pipa uap dan persiapan permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada catatan emisivitas pipa uap dan persiapan permukaan berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional catatan emisivitas pipa uap dan persiapan permukaan merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Cat hitam doff kecil atau pita suhu tinggi pada titik ukur pipa baja tahan karat/galvanis yang mengilap.</li>
    <li>Studi kasus angka pada catatan emisivitas pipa uap dan persiapan permukaan dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: membidik bodi katup baja mengilap dengan setting emisivitas 0,95 lalu membaca suhu seolah tepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti catatan emisivitas pipa uap dan persiapan permukaan dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik target inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Cat hitam doff kecil atau pita suhu tinggi pada titik ukur pipa baja tahan karat/galvanis yang mengilap.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek catatan emisivitas pipa uap dan persiapan permukaan.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (tabel sifat uap jenuh dan evaluasi steam trap).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pipa kondensat stainless steel baru sering memiliki emisivitas &lt;0,25 sehingga menempelkan strip referensi memberi angka jauh lebih stabil untuk perbandingan masuk-keluar.</p>
  <p><em>Latihan:</em> Pilih posisi terbaik pada pipa masuk dan keluar untuk memperoleh pembacaan yang tidak terganggu bodi valve panas.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 13.E membatasi diri pada catatan emisivitas pipa uap dan persiapan permukaan untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prinsip emisivitas dari Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membidik bodi katup baja mengilap dengan setting emisivitas 0,95 lalu membaca suhu seolah tepat.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis catatan emisivitas pipa uap dan persiapan permukaan wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 13 (Target Inspeksi: Perangkap Uap (Steam Trap) dan Sistem Uap) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 14: Target Inspeksi Tambahan: Penukar Panas, Tangki, dan Katup</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperluas penerapan termografi ke peralatan proses umum pabrik seperti penukar panas, level tangki, dan katup pengaman yang sering mengalami kebocoran dalam.</p>

  <details>
  <summary><h3>A. Evaluasi kebocoran internal pada katup (passing valve)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data evaluasi kebocoran internal pada katup (passing valve) dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional evaluasi kebocoran internal pada katup (passing valve) merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Periksa selisih suhu pipa hulu dan hilir katup saat posisi tertutup penuh.</li>
    <li>Studi kasus angka pada evaluasi kebocoran internal pada katup (passing valve) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengabaikan konduksi panas logam sepanjang 10–20 cm pertama di dekat bodi katup yang panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang evaluasi kebocoran internal pada katup (passing valve) menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan target inspeksi tambahan (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Periksa selisih suhu pipa hulu dan hilir katup saat posisi tertutup penuh.</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek evaluasi kebocoran internal pada katup (passing valve).</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (panduan inspeksi termal peralatan proses).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Katup isolasi air panas yang seharusnya tertutup penuh namun memiliki suhu pipa 2 m di hilirnya sebesar 78 &deg;C menandakan dudukan katup (<em>seat</em>) bocor.</p>
  <p><em>Latihan:</em> Sebutkan tiga jenis katup pabrik yang paling efisien dipantau dengan termografi untuk menemukan kebocoran dalam.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14.A dibatasi pada evaluasi kondisi evaluasi kebocoran internal pada katup (passing valve) berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada katup bypass steam trap (Bab 13) dan katup pelepas tekanan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan konduksi panas logam sepanjang 10–20 cm pertama di dekat bodi katup yang panas.</p>

  <p><strong>Catatan:</strong> Gunakan hasil evaluasi kebocoran internal pada katup (passing valve) untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Penentuan level fluida pada tangki penyimpanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung penentuan level fluida pada tangki penyimpanan di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional penentuan level fluida pada tangki penyimpanan merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Batas antarmuka cair-uap tampak sebagai garis kontras termal horizontal pada dinding tangki.</li>
    <li>Studi kasus angka pada penentuan level fluida pada tangki penyimpanan dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengira tangki dengan lapisan isolasi tebal masih mudah menampakkan garis level cairan dari luar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada penentuan level fluida pada tangki penyimpanan mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji target inspeksi tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Batas antarmuka cair-uap tampak sebagai garis kontras termal horizontal pada dinding tangki.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek penentuan level fluida pada tangki penyimpanan.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (panduan inspeksi termal peralatan proses).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat sore hari atau pengisian fluida hangat, perbedaan kapasitas panas antara fase cair dan uap menciptakan garis suhu tegas pada dinding tangki minyak atau bahan kimia.</p>
  <p><em>Latihan:</em> Kapan waktu harian terbaik untuk memeriksa level tangki luar ruang menggunakan termografi?</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 14.B mengulas penentuan level fluida pada tangki penyimpanan sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Bermanfaat sebagai pemeriksaan cepat ketika indikator level mekanik macet.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengira tangki dengan lapisan isolasi tebal masih mudah menampakkan garis level cairan dari luar.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan penentuan level fluida pada tangki penyimpanan agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>C. Deteksi penyumbatan pipa dan saluran penukar panas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk deteksi penyumbatan pipa dan saluran penukar panas merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional deteksi penyumbatan pipa dan saluran penukar panas merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Gradien suhu tidak merata antar lintasan tabung atau penyimpangan mendadak pada pipa vertikal.</li>
    <li>Studi kasus angka pada deteksi penyumbatan pipa dan saluran penukar panas dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menarik kesimpulan sumbatan pada tangki baja mengilap tanpa memperhitungkan pantulan latar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti deteksi penyumbatan pipa dan saluran penukar panas dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik target inspeksi tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Gradien suhu tidak merata antar lintasan tabung atau penyimpangan mendadak pada pipa vertikal.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek deteksi penyumbatan pipa dan saluran penukar panas.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (panduan inspeksi termal peralatan proses).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada penukar panas cangkang-dan-tabung, zona dingin tak simetris pada pelat penutup ujung mengindikasikan kerak (<em>fouling</em>) yang menyumbat sejumlah tabung.</p>
  <p><em>Latihan:</em> Jelaskan bagaimana termografi dapat membantu menjadwalkan pembersihan kimia (<em>chemical cleaning</em>) penukar panas.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 14.C membatasi diri pada deteksi penyumbatan pipa dan saluran penukar panas untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi data beda tekanan (&Delta;<em>P</em>) dan penurunan perpindahan panas.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menarik kesimpulan sumbatan pada tangki baja mengilap tanpa memperhitungkan pantulan latar.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis deteksi penyumbatan pipa dan saluran penukar panas wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan kotak konveyor, pengering, dan ruang proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada pemeriksaan kotak konveyor, pengering, dan ruang proses berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pemeriksaan kotak konveyor, pengering, dan ruang proses merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Bandingkan keseragaman suhu sepanjang rol pengering dan dinding oven.</li>
    <li>Studi kasus angka pada pemeriksaan kotak konveyor, pengering, dan ruang proses dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: memindai bagian dalam oven dengan lensa terbuka tanpa filter atau perlindungan panas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi pemeriksaan kotak konveyor, pengering, dan ruang proses membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan target inspeksi tambahan konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Bandingkan keseragaman suhu sepanjang rol pengering dan dinding oven.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek pemeriksaan kotak konveyor, pengering, dan ruang proses.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (panduan inspeksi termal peralatan proses).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penurunan suhu 18 &deg;C di satu sisi rol pengering kertas menunjukkan distribusi uap tidak merata atau perangkap uap sifon gagal.</p>
  <p><em>Latihan:</em> Bagaimana pemetaan termal membantu meningkatkan konsistensi mutu produk pada mesin pengering?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14.D khusus menangani aplikasi lapangan pemeriksaan kotak konveyor, pengering, dan ruang proses sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemeliharaan prediktif dengan pengendalian kualitas manufaktur.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari memindai bagian dalam oven dengan lensa terbuka tanpa filter atau perlindungan panas.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka pemeriksaan kotak konveyor, pengering, dan ruang proses terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Deteksi kebocoran udara tekan atau gas panas melalui isolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan deteksi kebocoran udara tekan atau gas panas melalui isolasi secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional deteksi kebocoran udara tekan atau gas panas melalui isolasi merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Perubahan pola suhu permukaan dinding/sambungan akibat jet fluida panas/dingin.</li>
    <li>Studi kasus angka pada deteksi kebocoran udara tekan atau gas panas melalui isolasi dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengandalkan kamera IR sebagai alat utama deteksi kebocoran udara tekan bersuhu ambien.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan deteksi kebocoran udara tekan atau gas panas melalui isolasi menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Perubahan pola suhu permukaan dinding/sambungan akibat jet fluida panas/dingin.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek deteksi kebocoran udara tekan atau gas panas melalui isolasi.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (panduan inspeksi termal peralatan proses).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kebocoran kecil gas panas pada saluran buang meninggalkan jejak lidah panas (<em>thermal plume</em>) pada isolasi logam luar.</p>
  <p><em>Latihan:</em> Mengapa kebocoran udara tekan suhu ruang sulit terlihat dengan IR kecuali terjadi ekspansi dingin kuat?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 14.E hanya mencakup prosedur terapan deteksi kebocoran udara tekan atau gas panas melalui isolasi (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perlunya kamera ultrasonik untuk survei kebocoran udara tekan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengandalkan kamera IR sebagai alat utama deteksi kebocoran udara tekan bersuhu ambien.</p>

  <p><strong>Catatan:</strong> Pastikan arsip deteksi kebocoran udara tekan atau gas panas melalui isolasi mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 14 (Target Inspeksi Tambahan: Penukar Panas, Tangki, dan Katup) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 15: Pelaporan Temuan Termografi yang Dapat Ditindaklanjuti</h2></summary>

<p><em>Konteks bab:</em> Bab ini menetapkan struktur laporan temuan baku sesuai ISO 18434-1:2008 agar setiap anomali langsung dapat dieksekusi oleh tim listrik dan mekanik tanpa ambiguitas.</p>

  <details>
  <summary><h3>A. Anatomi satu lembar laporan anomali standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung anatomi satu lembar laporan anomali standar di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional anatomi satu lembar laporan anomali standar merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Isi wajib: ID aset, lokasi, tanggal, termogram IR, foto tampak, &Delta;<em>T</em>, beban, <em>&varepsilon;</em>, prioritas, rekomendasi.</li>
    <li>Studi kasus angka pada anatomi satu lembar laporan anomali standar dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengirimkan berkas PDF 40 halaman berisi citra acak tanpa ringkasan prioritas di halaman depan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti anatomi satu lembar laporan anomali standar dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik pelaporan temuan termografi yang dapat ditindaklanjuti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Isi wajib: ID aset, lokasi, tanggal, termogram IR, foto tampak, &Delta;<em>T</em>, beban, <em>&varepsilon;</em>, prioritas, rekomendasi.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek anatomi satu lembar laporan anomali standar.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Satu lembar anomali ringkas mempermudah teknisi lapangan membawa lembar kerja ke panel target dan langsung memperbaiki baut fasa T yang ditandai panah.</p>
  <p><em>Latihan:</em> Sebutkan tiga elemen metadata kamera yang wajib dicantumkan di samping gambar termogram.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 15.A membatasi diri pada anatomi satu lembar laporan anomali standar untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Format ini menjadi lampiran langsung pada tiket order kerja CMMS (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengirimkan berkas PDF 40 halaman berisi citra acak tanpa ringkasan prioritas di halaman depan.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis anatomi satu lembar laporan anomali standar wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>B. Penulisan rekomendasi tindakan yang spesifik dan terukur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk penulisan rekomendasi tindakan yang spesifik dan terukur merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional penulisan rekomendasi tindakan yang spesifik dan terukur merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Pola kalimat: [Tindakan] + [Komponen tepat] + [Batas waktu sesuai prioritas] + [Verifikasi ulang].</li>
    <li>Studi kasus angka pada penulisan rekomendasi tindakan yang spesifik dan terukur dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menuliskan diagnosis pasti (mis. 'ganti MCB baru') padahal pemeriksaan dalam panel belum dilakukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi penulisan rekomendasi tindakan yang spesifik dan terukur membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan pelaporan temuan termografi yang dapat ditindaklanjuti konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Pola kalimat: [Tindakan] + [Komponen tepat] + [Batas waktu sesuai prioritas] + [Verifikasi ulang].</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek penulisan rekomendasi tindakan yang spesifik dan terukur.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Contoh baik: 'Buka isolasi, bersihkan oksida, kencangkan ulang baut lug fasa S pada MCCB-04 sesuai torsi pabrikan dalam 7 hari, lalu verifikasi IR pasca-perbaikan.'</p>
  <p><em>Latihan:</em> Ubah rekomendasi kabur 'Periksa panel segera karena panas' menjadi kalimat tindakan spesifik dan terukur.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15.B khusus menangani aplikasi lapangan penulisan rekomendasi tindakan yang spesifik dan terukur sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah bolak-balik komunikasi antara tim inspeksi dan tim eksekusi perbaikan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menuliskan diagnosis pasti (mis. 'ganti MCB baru') padahal pemeriksaan dalam panel belum dilakukan.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka penulisan rekomendasi tindakan yang spesifik dan terukur terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>C. Penanganan temuan non-anomali dan ringkasan eksekutif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada penanganan temuan non-anomali dan ringkasan eksekutif berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional penanganan temuan non-anomali dan ringkasan eksekutif merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Metrik ringkas: total aset dipindai, % selesai rute, jumlah P1/P2/P3/P4, temuan baru vs berulang.</li>
    <li>Studi kasus angka pada penanganan temuan non-anomali dan ringkasan eksekutif dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menyembunyikan daftar aset yang terlewat atau sedang mati saat rute inspeksi dilakukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan penanganan temuan non-anomali dan ringkasan eksekutif menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Metrik ringkas: total aset dipindai, % selesai rute, jumlah P1/P2/P3/P4, temuan baru vs berulang.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek penanganan temuan non-anomali dan ringkasan eksekutif.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ringkasan satu halaman bagi manajer pabrik langsung menampilkan 2 temuan P1, 5 temuan P2, dan potensi biaya henti yang berhasil dicegah.</p>
  <p><em>Latihan:</em> Buat kerangka tiga poin utama untuk bagian ringkasan eksekutif laporan termografi bulanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 15.C hanya mencakup prosedur terapan penanganan temuan non-anomali dan ringkasan eksekutif (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung tinjauan kinerja program pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyembunyikan daftar aset yang terlewat atau sedang mati saat rute inspeksi dilakukan.</p>

  <p><strong>Catatan:</strong> Pastikan arsip penanganan temuan non-anomali dan ringkasan eksekutif mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>D. Pengarsipan citra radiometrik asli (file sumber)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan pengarsipan citra radiometrik asli (file sumber) secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pengarsipan citra radiometrik asli (file sumber) merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Simpan file radiometrik mentah (bukan hanya tangkapan layar JPEG) untuk audit dan olah ulang.</li>
    <li>Studi kasus angka pada pengarsipan citra radiometrik asli (file sumber) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menghapus file mentah kamera setiap akhir bulan hanya karena keterbatasan ruang kartu memori.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang pengarsipan citra radiometrik asli (file sumber) menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan pelaporan temuan termografi yang dapat ditindaklanjuti (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Simpan file radiometrik mentah (bukan hanya tangkapan layar JPEG) untuk audit dan olah ulang.</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek pengarsipan citra radiometrik asli (file sumber).</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dengan file radiometrik asli, parameter emisivitas atau skala suhu dapat disesuaikan kembali di komputer saat data tambahan lapangan ditemukan.</p>
  <p><em>Latihan:</em> Mengapa tangkapan layar PNG/JPEG tidak memadai sebagai arsip tunggal bukti inspeksi termografi?</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15.D dibatasi pada evaluasi kondisi pengarsipan citra radiometrik asli (file sumber) berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin integritas jejak audit sesuai ISO 18434-1:2008.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menghapus file mentah kamera setiap akhir bulan hanya karena keterbatasan ruang kartu memori.</p>

  <p><strong>Catatan:</strong> Gunakan hasil pengarsipan citra radiometrik asli (file sumber) untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi mutu dan tanda tangan persetujuan laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis verifikasi mutu dan tanda tangan persetujuan laporan agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional verifikasi mutu dan tanda tangan persetujuan laporan merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Tinjauan sejawat (<em>peer review</em>) oleh personel berkualifikasi lebih tinggi (Kat. II/III) untuk temuan P1.</li>
    <li>Studi kasus angka pada verifikasi mutu dan tanda tangan persetujuan laporan dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengirim peringatan penghentian pabrik secara sepihak sebelum memverifikasi kemungkinan pantulan termal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada verifikasi mutu dan tanda tangan persetujuan laporan mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji pelaporan temuan termografi yang dapat ditindaklanjuti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Tinjauan sejawat (<em>peer review</em>) oleh personel berkualifikasi lebih tinggi (Kat. II/III) untuk temuan P1.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek verifikasi mutu dan tanda tangan persetujuan laporan.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Setiap temuan Prioritas 1 yang menuntut penghentian darurat jalur produksi ditinjau kembali fokus, emisivitas, dan beban arusnya oleh insinyur Kategori II sebelum dieksekusi.</p>
  <p><em>Latihan:</em> Sebutkan tiga pengecekan cepat yang wajib dilakukan peninjau sebelum mengesahkan laporan P1.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 15.E mengulas verifikasi mutu dan tanda tangan persetujuan laporan sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada matriks tanggung jawab personel ISO 18436-7:2014 pada Bab 1 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengirim peringatan penghentian pabrik secara sepihak sebelum memverifikasi kemungkinan pantulan termal.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan verifikasi mutu dan tanda tangan persetujuan laporan agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 15 (Pelaporan Temuan Termografi yang Dapat Ditindaklanjuti) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 16: Integrasi Program Termografi dengan CMMS</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguraikan alur kerja integrasi temuan termografi ke dalam Computerized Maintenance Management System (CMMS) agar tidak ada anomali yang berhenti sekadar menjadi laporan PDF. Konsep dasar CMMS merujuk pada Buku 24 (Rekayasa Terapan dan Keandalan).</p>

  <details>
  <summary><h3>A. Pemetaan hierarki aset dan kode rute CMMS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk pemetaan hierarki aset dan kode rute cmms merujuk Buku 24 (Rekayasa Terapan dan Keandalan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pemetaan hierarki aset dan kode rute cmms merujuk Buku 24 (Rekayasa Terapan dan Keandalan).</li>
    <li>Persamaan atau kriteria inti: Kesesuaian 1:1 antara ID titik rute kamera dan ID aset pada struktur CMMS.</li>
    <li>Studi kasus angka pada pemetaan hierarki aset dan kode rute cmms dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: membuat sistem penomoran terpisah khusus tim termografi yang tidak dikenali tim perencana.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan pemetaan hierarki aset dan kode rute cmms menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur Buku 24 (Rekayasa Terapan dan Keandalan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (Buku 24 (Rekayasa Terapan dan Keandalan)): Kesesuaian 1:1 antara ID titik rute kamera dan ID aset pada struktur CMMS.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek pemetaan hierarki aset dan kode rute cmms.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (ANSI/NETA MTS-2023 Tabel 100.18).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ketika inspektor menemukan titik panas pada MCCB-04, kode aset yang sama digunakan untuk membuka riwayat perbaikan sebelumnya di CMMS.</p>
  <p><em>Latihan:</em> Jelaskan masalah yang muncul jika penamaan panel di laporan termografi berbeda dengan penamaan di CMMS.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 16.A hanya mencakup prosedur terapan pemetaan hierarki aset dan kode rute cmms (Buku 24 (Rekayasa Terapan dan Keandalan)). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan pengelolaan data aset merujuk pada Buku 24 (Rekayasa Terapan dan Keandalan).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membuat sistem penomoran terpisah khusus tim termografi yang tidak dikenali tim perencana.</p>

  <p><strong>Catatan:</strong> Pastikan arsip pemetaan hierarki aset dan kode rute cmms mudah ditelusuri saat audit mutu tahunan (Buku 24 (Rekayasa Terapan dan Keandalan)).</p>

  </details>

  <details>
  <summary><h3>B. Alur konversi temuan menjadi notifikasi dan order kerja (WO)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada alur konversi temuan menjadi notifikasi dan order kerja (wo) berdasarkan Buku 24 (Rekayasa Terapan dan Keandalan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional alur konversi temuan menjadi notifikasi dan order kerja (wo) merujuk Buku 24 (Rekayasa Terapan dan Keandalan).</li>
    <li>Persamaan atau kriteria inti: Temuan P1/P2 &rarr; Notifikasi/WO otomatis dengan lampiran laporan 1 halaman dan batas SLA.</li>
    <li>Studi kasus angka pada alur konversi temuan menjadi notifikasi dan order kerja (wo) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menumpuk seluruh temuan P2 dan P3 di folder email tanpa dimasukkan ke jadwal kerja CMMS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang alur konversi temuan menjadi notifikasi dan order kerja (wo) menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan integrasi program termografi dengan cmms (Buku 24 (Rekayasa Terapan dan Keandalan)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (Buku 24 (Rekayasa Terapan dan Keandalan)): Temuan P1/P2 &rarr; Notifikasi/WO otomatis dengan lampiran laporan 1 halaman dan batas SLA.</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek alur konversi temuan menjadi notifikasi dan order kerja (wo).</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (ANSI/NETA MTS-2023 Tabel 100.18).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> SLA contoh: P1 ditangani &le;24 jam, P2 &le;14 hari, P3 dijadwalkan pada pemadaman terencana berikutnya, P4 dipantau pada rute berikutnya.</p>
  <p><em>Latihan:</em> Susun alur status tiket di CMMS sejak anomali ditemukan hingga diverifikasi lulus pasca-perbaikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16.B dibatasi pada evaluasi kondisi alur konversi temuan menjadi notifikasi dan order kerja (wo) berdasarkan Buku 24 (Rekayasa Terapan dan Keandalan); topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga agar setiap temuan pada Bab 15 memiliki penanggung jawab dan tenggat jelas.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menumpuk seluruh temuan P2 dan P3 di folder email tanpa dimasukkan ke jadwal kerja CMMS.</p>

  <p><strong>Catatan:</strong> Gunakan hasil alur konversi temuan menjadi notifikasi dan order kerja (wo) untuk memperbarui jadwal rute dan ambang pantau berikutnya (Buku 24 (Rekayasa Terapan dan Keandalan)).</p>

  </details>

  <details>
  <summary><h3>C. Umpan balik pasca-perbaikan (close-out) dan analisis akar masalah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan umpan balik pasca-perbaikan (close-out) dan analisis akar masalah secara sah menurut Buku 24 (Rekayasa Terapan dan Keandalan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional umpan balik pasca-perbaikan (close-out) dan analisis akar masalah merujuk Buku 24 (Rekayasa Terapan dan Keandalan).</li>
    <li>Persamaan atau kriteria inti: Wajib isi kode kerusakan aktual (mis. baut kendor, oksidasi, isolator retak) saat menutup WO.</li>
    <li>Studi kasus angka pada umpan balik pasca-perbaikan (close-out) dan analisis akar masalah dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menutup tiket CMMS hanya dengan status 'selesai' tanpa melampirkan bukti foto perbaikan atau termogram ulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada umpan balik pasca-perbaikan (close-out) dan analisis akar masalah mengikuti definisi teknis Buku 24 (Rekayasa Terapan dan Keandalan), disertai satuan SI tunggal yang dipakai ulang pada lembar uji integrasi program termografi dengan cmms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (Buku 24 (Rekayasa Terapan dan Keandalan)): Wajib isi kode kerusakan aktual (mis. baut kendor, oksidasi, isolator retak) saat menutup WO.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek umpan balik pasca-perbaikan (close-out) dan analisis akar masalah.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (ANSI/NETA MTS-2023 Tabel 100.18).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Data umpan balik selama 12 bulan mengungkap bahwa 60% titik panas listrik di area pengemasan berasal dari getaran mesin yang melonggarkan baut non-spring washer.</p>
  <p><em>Latihan:</em> Mengapa pencatatan akar masalah saat penutupan WO jauh lebih bernilai daripada sekadar menulis 'sudah dikencangkan'?</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 16.C mengulas umpan balik pasca-perbaikan (close-out) dan analisis akar masalah sebatas praktik PdM pabrik (Buku 24 (Rekayasa Terapan dan Keandalan)), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung analisis keandalan jangka panjang (Buku 24) dan evaluasi ROI (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menutup tiket CMMS hanya dengan status 'selesai' tanpa melampirkan bukti foto perbaikan atau termogram ulang.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan umpan balik pasca-perbaikan (close-out) dan analisis akar masalah agar tren degradasi terbaca jelas antar periode (Buku 24 (Rekayasa Terapan dan Keandalan)).</p>

  </details>

  <details>
  <summary><h3>D. Penjadwalan pemindaian ulang verifikasi (re-inspection)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis penjadwalan pemindaian ulang verifikasi (re-inspection) agar keputusan inspeksi sesuai Buku 24 (Rekayasa Terapan dan Keandalan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional penjadwalan pemindaian ulang verifikasi (re-inspection) merujuk Buku 24 (Rekayasa Terapan dan Keandalan).</li>
    <li>Persamaan atau kriteria inti: WO perbaikan P1/P2 otomatis memicu tugas verifikasi IR 7–30 hari setelah perbaikan.</li>
    <li>Studi kasus angka pada penjadwalan pemindaian ulang verifikasi (re-inspection) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menganggap perbaikan berhasil permanen tanpa pembuktian ulang suhu saat beban kembali penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti penjadwalan pemindaian ulang verifikasi (re-inspection) dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk Buku 24 (Rekayasa Terapan dan Keandalan); setiap simbol dibakukan khusus untuk topik integrasi program termografi dengan cmms.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (Buku 24 (Rekayasa Terapan dan Keandalan)): WO perbaikan P1/P2 otomatis memicu tugas verifikasi IR 7–30 hari setelah perbaikan.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek penjadwalan pemindaian ulang verifikasi (re-inspection).</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (ANSI/NETA MTS-2023 Tabel 100.18).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Setelah lug kabel diganti, pemeriksaan ulang memastikan <em>&Delta;T</em> telah turun ke bawah 3 &deg;C pada beban normal.</p>
  <p><em>Latihan:</em> Mengapa verifikasi ulang tidak boleh dilakukan pada saat beban motor masih 0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 16.D membatasi diri pada penjadwalan pemindaian ulang verifikasi (re-inspection) untuk pemeliharaan pabrik (Buku 24 (Rekayasa Terapan dan Keandalan)). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus penjaminan mutu mekanik/listrik pada Bab 8 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap perbaikan berhasil permanen tanpa pembuktian ulang suhu saat beban kembali penuh.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis penjadwalan pemindaian ulang verifikasi (re-inspection) wajib diarsipkan beserta metadata Buku 24 (Rekayasa Terapan dan Keandalan) pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>E. Dasbor KPI integrasi CMMS–Termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data dasbor kpi integrasi cmms–termografi dengan acuan Buku 24 (Rekayasa Terapan dan Keandalan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional dasbor kpi integrasi cmms–termografi merujuk Buku 24 (Rekayasa Terapan dan Keandalan).</li>
    <li>Persamaan atau kriteria inti: KPI inti: % kepatuhan jadwal rute, % WO selesai tepat waktu, rasio temuan terkonfirmasi benar (hit rate).</li>
    <li>Studi kasus angka pada dasbor kpi integrasi cmms–termografi dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menilai keberhasilan program hanya dari banyaknya jumlah foto anomali yang ditemukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi dasbor kpi integrasi cmms–termografi membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut Buku 24 (Rekayasa Terapan dan Keandalan) agar pelaporan integrasi program termografi dengan cmms konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (Buku 24 (Rekayasa Terapan dan Keandalan)): KPI inti: % kepatuhan jadwal rute, % WO selesai tepat waktu, rasio temuan terkonfirmasi benar (hit rate).</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek dasbor kpi integrasi cmms–termografi.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (ANSI/NETA MTS-2023 Tabel 100.18).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Target kepatuhan jadwal &ge;95% dan penyelesaian WO P1 tepat waktu 100% memastikan disiplin operasional program tetap terjaga.</p>
  <p><em>Latihan:</em> Hitung tingkat kepatuhan rute bila 76 dari 80 aset terjadwal bulan ini selesai dipindai.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16.E khusus menangani aplikasi lapangan dasbor kpi integrasi cmms–termografi sesuai Buku 24 (Rekayasa Terapan dan Keandalan), tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan operasional harian CMMS dengan pelaporan manajemen pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menilai keberhasilan program hanya dari banyaknya jumlah foto anomali yang ditemukan.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka dasbor kpi integrasi cmms–termografi terhadap kondisi beban puncak sebelum eskalasi (Buku 24 (Rekayasa Terapan dan Keandalan)).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 16 (Integrasi Program Termografi dengan CMMS) mengacu pada Buku 24 (Rekayasa Terapan dan Keandalan) sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 17: Manajemen Mutu, Prosedur Operasi Standar, dan Audit Program</h2></summary>

<p><em>Konteks bab:</em> Bab ini memastikan program termografi berjalan konsisten antar inspektor dan antar tahun melalui SOP tertulis, kalibrasi instrumen, dan audit internal berkala.</p>

  <details>
  <summary><h3>A. Penyusunan prosedur operasi standar (SOP) termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada penyusunan prosedur operasi standar (sop) termografi berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional penyusunan prosedur operasi standar (sop) termografi merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Struktur SOP: ruang lingkup, kualifikasi, keselamatan, parameter kamera, kriteria &Delta;<em>T</em>, pelaporan.</li>
    <li>Studi kasus angka pada penyusunan prosedur operasi standar (sop) termografi dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: membiarkan setiap inspektor menetapkan ambang suhu dan format laporan sesuai selera masing-masing.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada penyusunan prosedur operasi standar (sop) termografi mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji manajemen mutu, prosedur operasi standar, dan audit program.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Struktur SOP: ruang lingkup, kualifikasi, keselamatan, parameter kamera, kriteria &Delta;<em>T</em>, pelaporan.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek penyusunan prosedur operasi standar (sop) termografi.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> SOP yang jelas memastikan jika inspektor utama sedang cuti, penggantinya tetap menggunakan metode reflektor dan aturan penamaan file yang persis sama.</p>
  <p><em>Latihan:</em> Sebutkan tiga elemen kunci yang membedakan SOP operasional siap pakai dari sekadar ringkasan teori.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 17.A mengulas penyusunan prosedur operasi standar (sop) termografi sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada kerangka kerja prosedur umum ISO 18434-1:2008.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membiarkan setiap inspektor menetapkan ambang suhu dan format laporan sesuai selera masing-masing.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan penyusunan prosedur operasi standar (sop) termografi agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Pengelolaan kalibrasi kamera dan uji verifikasi berkala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan pengelolaan kalibrasi kamera dan uji verifikasi berkala secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pengelolaan kalibrasi kamera dan uji verifikasi berkala merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Catatan sertifikat kalibrasi tahunan + uji cek mandiri bulanan pada benda referensi stabil.</li>
    <li>Studi kasus angka pada pengelolaan kalibrasi kamera dan uji verifikasi berkala dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: tetap memakai kamera yang pernah terjatuh tanpa melakukan pengecekan ulang akurasi suhu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti pengelolaan kalibrasi kamera dan uji verifikasi berkala dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik manajemen mutu, prosedur operasi standar, dan audit program.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Catatan sertifikat kalibrasi tahunan + uji cek mandiri bulanan pada benda referensi stabil.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek pengelolaan kalibrasi kamera dan uji verifikasi berkala.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Uji cek bulanan sederhana menggunakan permukaan air es (0 &deg;C) atau target hitam suhu stabil membantu mendeteksi penyimpangan dini sebelum jadwal kalibrasi tahunan.</p>
  <p><em>Latihan:</em> Apa tindakan wajib bila kamera menunjukkan penyimpangan pembacaan +5 &deg;C saat uji verifikasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 17.B membatasi diri pada pengelolaan kalibrasi kamera dan uji verifikasi berkala untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keabsahan data pada laporan hukum/asuransi maupun keputusan pemeliharaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari tetap memakai kamera yang pernah terjatuh tanpa melakukan pengecekan ulang akurasi suhu.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis pengelolaan kalibrasi kamera dan uji verifikasi berkala wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>C. Pembinaan kompetensi dan jalur sertifikasi personel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis pembinaan kompetensi dan jalur sertifikasi personel agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional pembinaan kompetensi dan jalur sertifikasi personel merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Rencana pengembangan berjenjang: Kat. I &rarr; Kat. II &rarr; Kat. III sesuai ISO 18436-7:2014.</li>
    <li>Studi kasus angka pada pembinaan kompetensi dan jalur sertifikasi personel dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengandalkan satu orang inspektor saja tanpa rencana suksesi atau cadangan personel tersertifikasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi pembinaan kompetensi dan jalur sertifikasi personel membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan manajemen mutu, prosedur operasi standar, dan audit program konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Rencana pengembangan berjenjang: Kat. I &rarr; Kat. II &rarr; Kat. III sesuai ISO 18436-7:2014.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek pembinaan kompetensi dan jalur sertifikasi personel.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Perusahaan menjadwalkan pendampingan lapangan bagi teknisi Kat. I bersama insinyur Kat. II agar jam pengalaman dan keterampilan analisis meningkat terukur.</p>
  <p><em>Latihan:</em> Mengapa sertifikasi perlu disertai catatan pengalaman lapangan aktif yang terdokumentasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17.C khusus menangani aplikasi lapangan pembinaan kompetensi dan jalur sertifikasi personel sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat kualifikasi pada Bab 1 dengan tata kelola mutu.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengandalkan satu orang inspektor saja tanpa rencana suksesi atau cadangan personel tersertifikasi.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka pembinaan kompetensi dan jalur sertifikasi personel terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>D. Audit internal berkala dan tindakan perbaikan berkelanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data audit internal berkala dan tindakan perbaikan berkelanjutan dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional audit internal berkala dan tindakan perbaikan berkelanjutan merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Checklist audit: akurasi metadata, kesesuaian emisivitas, kepatuhan K3, penutupan WO CMMS.</li>
    <li>Studi kasus angka pada audit internal berkala dan tindakan perbaikan berkelanjutan dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menunggu terjadinya kegagalan fatal peralatan baru mengevaluasi kualitas program inspeksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan audit internal berkala dan tindakan perbaikan berkelanjutan menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Checklist audit: akurasi metadata, kesesuaian emisivitas, kepatuhan K3, penutupan WO CMMS.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek audit internal berkala dan tindakan perbaikan berkelanjutan.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Audit semesteran atas 10 sampel laporan acak dapat menemukan kebiasaan lupa mencatat arus beban pada inspeksi panel.</p>
  <p><em>Latihan:</em> Rancang empat pertanyaan audit cepat untuk menilai mutu pelaksanaan rute termografi pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 17.D hanya mencakup prosedur terapan audit internal berkala dan tindakan perbaikan berkelanjutan (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga standar program sejalan dengan ISO 18434-1:2008.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menunggu terjadinya kegagalan fatal peralatan baru mengevaluasi kualitas program inspeksi.</p>

  <p><strong>Catatan:</strong> Pastikan arsip audit internal berkala dan tindakan perbaikan berkelanjutan mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Manajemen perubahan (MOC) saat menambah aset atau proses baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung manajemen perubahan (moc) saat menambah aset atau proses baru di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional manajemen perubahan (moc) saat menambah aset atau proses baru merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Setiap perubahan kapasitas panel, jenis motor, atau isolasi memicu pembaruan rute &amp; baseline.</li>
    <li>Studi kasus angka pada manajemen perubahan (moc) saat menambah aset atau proses baru dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: membiarkan aset baru beroperasi bertahun-tahun tanpa dimasukkan ke dalam cakupan rute.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang manajemen perubahan (moc) saat menambah aset atau proses baru menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan manajemen mutu, prosedur operasi standar, dan audit program (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Setiap perubahan kapasitas panel, jenis motor, atau isolasi memicu pembaruan rute &amp; baseline.</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek manajemen perubahan (moc) saat menambah aset atau proses baru.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (ISO 18436-7:2014).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ketika lini pengemasan baru dipasang, tim CMMS dan termografi meninjau daftar aset kritis agar rute inspeksi dan baseline diperbarui sebelum serah terima akhir.</p>
  <p><em>Latihan:</em> Mengapa survei termografi penerimaan (<em>commissioning scan</em>) sangat disarankan sebelum masa garansi instalasi berakhir?</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17.E dibatasi pada evaluasi kondisi manajemen perubahan (moc) saat menambah aset atau proses baru berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan siklus baseline pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membiarkan aset baru beroperasi bertahun-tahun tanpa dimasukkan ke dalam cakupan rute.</p>

  <p><strong>Catatan:</strong> Gunakan hasil manajemen perubahan (moc) saat menambah aset atau proses baru untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 17 (Manajemen Mutu, Prosedur Operasi Standar, dan Audit Program) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 18: Evaluasi Ekonomi, Penghematan Energi, dan ROI Program</h2></summary>

<p><em>Konteks bab:</em> Bab ini membantu insinyur keandalan membuktikan nilai finansial program termografi kepada manajemen menggunakan perhitungan biaya henti yang dicegah dan penghematan energi.</p>

  <details>
  <summary><h3>A. Menghitung nilai biaya henti produksi yang dicegah (cost avoidance)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan dan mengoperasikan menghitung nilai biaya henti produksi yang dicegah (cost avoidance) secara sah menurut ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional menghitung nilai biaya henti produksi yang dicegah (cost avoidance) merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Biaya dicegah = (Waktu henti estimasi &times; Nilai produksi/jam) + Biaya perbaikan darurat &minus; Biaya terencana.</li>
    <li>Studi kasus angka pada menghitung nilai biaya henti produksi yang dicegah (cost avoidance) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: membesar-besarkan klaim biaya henti untuk setiap temuan kecil P4 tanpa dasar data produksi nyata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi menghitung nilai biaya henti produksi yang dicegah (cost avoidance) membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan evaluasi ekonomi, penghematan energi, dan roi program konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Biaya dicegah = (Waktu henti estimasi &times; Nilai produksi/jam) + Biaya perbaikan darurat &minus; Biaya terencana.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek menghitung nilai biaya henti produksi yang dicegah (cost avoidance).</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (evaluasi finansial program perawatan prediktif).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Mendeteksi sambungan busbar P1 sebelum meledak mencegah henti lini 12 jam senilai Rp450.000.000 dibanding perbaikan terencana saat akhir pekan senilai Rp15.000.000.</p>
  <p><em>Latihan:</em> Hitung penghematan bersih bila satu deteksi dini bantalan kritis menghindari 8 jam henti bernilai Rp30.000.000/jam dengan biaya penggantian terencana Rp25.000.000 (asumsi biaya darurat Rp80.000.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18.A khusus menangani aplikasi lapangan menghitung nilai biaya henti produksi yang dicegah (cost avoidance) sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Angka estimasi berasal dari data riwayat penutupan WO di CMMS (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membesar-besarkan klaim biaya henti untuk setiap temuan kecil P4 tanpa dasar data produksi nyata.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka menghitung nilai biaya henti produksi yang dicegah (cost avoidance) terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung penghematan energi dari isolasi dan steam trap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis menghitung penghematan energi dari isolasi dan steam trap agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional menghitung penghematan energi dari isolasi dan steam trap merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Penghematan tahunan = <em>Q</em><sub>rugi,cegah</sub> [kW] &times; <em>t</em><sub>operasi</sub> [jam/th] &times; tarif energi [Rp/kWh].</li>
    <li>Studi kasus angka pada menghitung penghematan energi dari isolasi dan steam trap dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menggunakan nilai tarif listrik puncak secara keliru untuk menghitung biaya uap boiler berbahan bakar batubara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan menghitung penghematan energi dari isolasi dan steam trap menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Penghematan tahunan = <em>Q</em><sub>rugi,cegah</sub> [kW] &times; <em>t</em><sub>operasi</sub> [jam/th] &times; tarif energi [Rp/kWh].</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek menghitung penghematan energi dari isolasi dan steam trap.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (evaluasi finansial program perawatan prediktif).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Memperbaiki 4 perangkap uap bocor masing-masing 8,25 kW selama 8.000 jam/tahun pada asumsi biaya uap setara Rp600/kWh menyelamatkan sekitar Rp158.400.000 per tahun.</p>
  <p><em>Latihan:</em> Hitung penghematan tahunan bila perbaikan isolasi refraktori menurunkan rugi panas 40 kW selama 7.500 jam operasi pada biaya energi Rp500/kWh.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 18.B hanya mencakup prosedur terapan menghitung penghematan energi dari isolasi dan steam trap (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai hasil kuantitatif dari Bab 13 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan nilai tarif listrik puncak secara keliru untuk menghitung biaya uap boiler berbahan bakar batubara.</p>

  <p><strong>Catatan:</strong> Pastikan arsip menghitung penghematan energi dari isolasi dan steam trap mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan Return on Investment (ROI) dan masa balik modal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data perhitungan return on investment (roi) dan masa balik modal dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional perhitungan return on investment (roi) dan masa balik modal merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: ROI = [(Manfaat total &minus; Biaya program) / Biaya program] &times; 100%.</li>
    <li>Studi kasus angka pada perhitungan return on investment (roi) dan masa balik modal dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengabaikan biaya pelatihan, kalibrasi, dan jam kerja inspektor saat menghitung total biaya program.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang perhitungan return on investment (roi) dan masa balik modal menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan evaluasi ekonomi, penghematan energi, dan roi program (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): ROI = [(Manfaat total &minus; Biaya program) / Biaya program] &times; 100%.</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek perhitungan return on investment (roi) dan masa balik modal.</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (evaluasi finansial program perawatan prediktif).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dengan manfaat terverifikasi Rp570.000.000 (henti dicegah Rp450.000.000 + energi Rp120.000.000) dan biaya program Rp180.000.000/tahun, diperoleh ROI = 216,7% dengan masa balik modal sekitar 3,8 bulan.</p>
  <p><em>Latihan:</em> Hitung ROI program bila biaya tahunan Rp200.000.000 (alat, pelatihan, jasa) dan total manfaat terverifikasi Rp500.000.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18.C dibatasi pada evaluasi kondisi perhitungan return on investment (roi) dan masa balik modal berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Menyajikan justifikasi bisnis objektif untuk peningkatan kamera atau penambahan tenaga inspektor.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan biaya pelatihan, kalibrasi, dan jam kerja inspektor saat menghitung total biaya program.</p>

  <p><strong>Catatan:</strong> Gunakan hasil perhitungan return on investment (roi) dan masa balik modal untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>D. Keputusan melakukan sendiri (in-house) vs jasa pihak ketiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung keputusan melakukan sendiri (in-house) vs jasa pihak ketiga di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional keputusan melakukan sendiri (in-house) vs jasa pihak ketiga merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Bandingkan biaya tetap tahunan in-house (depresiasi alat + kalibrasi + gaji + pelatihan) vs tarif kontrak per rute.</li>
    <li>Studi kasus angka pada keputusan melakukan sendiri (in-house) vs jasa pihak ketiga dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: membeli kamera mahal tanpa mengalokasikan waktu rutin teknisi untuk menjalankannya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada keputusan melakukan sendiri (in-house) vs jasa pihak ketiga mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji evaluasi ekonomi, penghematan energi, dan roi program.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Bandingkan biaya tetap tahunan in-house (depresiasi alat + kalibrasi + gaji + pelatihan) vs tarif kontrak per rute.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek keputusan melakukan sendiri (in-house) vs jasa pihak ketiga.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (evaluasi finansial program perawatan prediktif).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pabrik kecil dengan hanya 1–2 inspeksi setahun sering lebih ekonomis menggunakan jasa pihak ketiga bersertifikasi; pabrik besar beraset kritis padat unggul dengan tim in-house.</p>
  <p><em>Latihan:</em> Sebutkan dua faktor non-finansial yang perlu dipertimbangkan dalam memilih antara tim internal dan kontraktor.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 18.D mengulas keputusan melakukan sendiri (in-house) vs jasa pihak ketiga sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan analisis kebutuhan jam rute pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membeli kamera mahal tanpa mengalokasikan waktu rutin teknisi untuk menjalankannya.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan keputusan melakukan sendiri (in-house) vs jasa pihak ketiga agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Penyajian laporan nilai tambah tahunan untuk manajemen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk penyajian laporan nilai tambah tahunan untuk manajemen merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional penyajian laporan nilai tambah tahunan untuk manajemen merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Struktur ringkas: grafik tren temuan P1/P2 turun, ketersediaan aset naik, total penghematan tervalidasi.</li>
    <li>Studi kasus angka pada penyajian laporan nilai tambah tahunan untuk manajemen dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menerima anggapan keliru bahwa sedikitnya temuan baru berarti inspektor bekerja kurang teliti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti penyajian laporan nilai tambah tahunan untuk manajemen dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik evaluasi ekonomi, penghematan energi, dan roi program.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Struktur ringkas: grafik tren temuan P1/P2 turun, ketersediaan aset naik, total penghematan tervalidasi.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek penyajian laporan nilai tambah tahunan untuk manajemen.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (evaluasi finansial program perawatan prediktif).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penurunan jumlah temuan P1 dari 18 kejadian di tahun pertama menjadi 4 kejadian di tahun ketiga menjadi bukti nyata membaiknya kualitas perawatan dasar.</p>
  <p><em>Latihan:</em> Jelaskan mengapa menurunnya jumlah temuan kritis P1 justru menandakan keberhasilan program jangka panjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 18.E membatasi diri pada penyajian laporan nilai tambah tahunan untuk manajemen untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan indikator CMMS pada Bab 16 dengan tujuan strategis pabrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menerima anggapan keliru bahwa sedikitnya temuan baru berarti inspektor bekerja kurang teliti.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis penyajian laporan nilai tambah tahunan untuk manajemen wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 18 (Evaluasi Ekonomi, Penghematan Energi, dan ROI Program) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu: Dari Temuan Lapangan hingga Penutupan CMMS</h2></summary>

<p><em>Konteks bab:</em> Bab penutup menyatukan seluruh konsep dalam buku ini melalui skenario ujung ke ujung di pabrik industri agar pembaca dapat meniru alur kerja lengkap secara mandiri.</p>

  <details>
  <summary><h3>A. Kasus 1: Sambungan fasa R panel distribusi induk (P1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini membekali teknisi kemampuan menganalisis kasus 1: sambungan fasa r panel distribusi induk (p1) agar keputusan inspeksi sesuai ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional kasus 1: sambungan fasa r panel distribusi induk (p1) merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Data: <em>T</em><sub>R</sub> = 98 &deg;C, <em>T</em><sub>S</sub> = 46 &deg;C, <em>T</em><sub>amb</sub> = 32 &deg;C, arus 240 A/400 A (<em>n</em> = 2,0).</li>
    <li>Studi kasus angka pada kasus 1: sambungan fasa r panel distribusi induk (p1) dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menunda perbaikan sambungan P1 hingga jadwal shutdown tahunan 6 bulan mendatang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi lambang kasus 1: sambungan fasa r panel distribusi induk (p1) menegaskan batas arti antara parameter fisik permukaan dan kondisi ambien dalam cakupan studi kasus terpadu (ISO 18434-1:2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Data: <em>T</em><sub>R</sub> = 98 &deg;C, <em>T</em><sub>S</sub> = 46 &deg;C, <em>T</em><sub>amb</sub> = 32 &deg;C, arus 240 A/400 A (<em>n</em> = 2,0).</p>
  <ul>
    <li>Tentukan titik pembanding untuk objek kasus 1: sambungan fasa r panel distribusi induk (p1).</li>
    <li>Evaluasi batas desain menggunakan rumus pokok di atas (ANSI/NETA MTS-2023 Tabel 100.18).</li>
    <li>Validasi lewat uji silang sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Terukur <em>&Delta;T</em><sub>komp</sub> = 52 &deg;C dan <em>&Delta;T</em><sub>amb</sub> = 66 &deg;C (Prioritas 1 menurut NETA MTS-2023 Tabel 100.18). Proyeksi beban penuh melampaui 140 &deg;C; WO darurat dibuka dan verifikasi ulang 14 hari pasca-perbaikan mencatat <em>&Delta;T</em><sub>komp</sub> turun menjadi 2 &deg;C.</p>
  <p><em>Latihan:</em> Susun urutan lima langkah respons cepat sejak gambar terekam di kamera hingga tiket CMMS ditutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 19.A dibatasi pada evaluasi kondisi kasus 1: sambungan fasa r panel distribusi induk (p1) berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 4 (K3), Bab 5 (emisivitas), Bab 6 (NETA &amp; beban), Bab 8 (panel), Bab 15–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menunda perbaikan sambungan P1 hingga jadwal shutdown tahunan 6 bulan mendatang.</p>

  <p><strong>Catatan:</strong> Gunakan hasil kasus 1: sambungan fasa r panel distribusi induk (p1) untuk memperbarui jadwal rute dan ambang pantau berikutnya (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>B. Kasus 2: Motor pompa pendingin setelah pelumasan rutin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menguasai bagian ini, pembaca dapat menguji keandalan data kasus 2: motor pompa pendingin setelah pelumasan rutin dengan acuan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional kasus 2: motor pompa pendingin setelah pelumasan rutin merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Data: baseline NDE 50 &deg;C, pasca-pelumasan 73 &deg;C (<em>&Delta;T</em> = +23 &deg;C), ambien tetap 30 &deg;C.</li>
    <li>Studi kasus angka pada kasus 2: motor pompa pendingin setelah pelumasan rutin dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: menghentikan produksi dan membongkar bantalan sehat tanpa mengecek riwayat pelumasan terbaru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap singkatan pada kasus 2: motor pompa pendingin setelah pelumasan rutin mengikuti definisi teknis ISO 18434-1:2008, disertai satuan SI tunggal yang dipakai ulang pada lembar uji studi kasus terpadu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Data: baseline NDE 50 &deg;C, pasca-pelumasan 73 &deg;C (<em>&Delta;T</em> = +23 &deg;C), ambien tetap 30 &deg;C.</p>
  <ul>
    <li>Pilih parameter kamera tepat untuk objek kasus 2: motor pompa pendingin setelah pelumasan rutin.</li>
    <li>Hitung margin teknis menggunakan rumus pokok di atas (ANSI/NETA MTS-2023 Tabel 100.18).</li>
    <li>Dokumentasikan temuan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Analisis riwayat CMMS mengungkap pompa baru diberi gemuk 4 jam sebelumnya; pelepasan sumbat buang dan pemantauan ulang 6 jam kemudian menurunkan suhu ke 53 &deg;C, mengonfirmasi kasus over-greasing.</p>
  <p><em>Latihan:</em> Apa data CMMS tambahan yang langsung mengarah pada dugaan over-greasing dibanding kerusakan bantalan?</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian 19.B mengulas kasus 2: motor pompa pendingin setelah pelumasan rutin sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 10 (motor/bantalan) dan Bab 16 (riwayat WO).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menghentikan produksi dan membongkar bantalan sehat tanpa mengecek riwayat pelumasan terbaru.</p>

  <p><strong>Catatan:</strong> Simpan catatan perubahan kasus 2: motor pompa pendingin setelah pelumasan rutin agar tren degradasi terbaca jelas antar periode (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>C. Kasus 3: Hot spot lokal pada dinding cangkang tanur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus kompetensi berada pada penerapan langsung kasus 3: hot spot lokal pada dinding cangkang tanur di lapangan sesuai kaidah ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional kasus 3: hot spot lokal pada dinding cangkang tanur merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Data: area 0,6 m<sup>2</sup>, <em>T</em><sub>surf</sub> = 245 &deg;C vs normal 90 &deg;C, <em>&varepsilon;</em> = 0,90, ambien 30 &deg;C.</li>
    <li>Studi kasus angka pada kasus 3: hot spot lokal pada dinding cangkang tanur dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengabaikan pemindaian ulang rutin ketika suhu puncak tidak naik padahal luas area hot spot membesar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran inti kasus 3: hot spot lokal pada dinding cangkang tanur dinyatakan dalam SI (&deg;C, K, W, m, &mu;m, atau rasio tak berdimensi) merujuk ISO 18434-1:2008; setiap simbol dibakukan khusus untuk topik studi kasus terpadu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Data: area 0,6 m<sup>2</sup>, <em>T</em><sub>surf</sub> = 245 &deg;C vs normal 90 &deg;C, <em>&varepsilon;</em> = 0,90, ambien 30 &deg;C.</p>
  <ul>
    <li>Identifikasi kondisi operasi untuk objek kasus 3: hot spot lokal pada dinding cangkang tanur.</li>
    <li>Konversi satuan ke SI menggunakan rumus pokok di atas (ANSI/NETA MTS-2023 Tabel 100.18).</li>
    <li>Uji kewajaran hasil sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemindaian ulang bulanan mencatat pertumbuhan area menjadi 0,85 m<sup>2</sup>; tim menandai area luar dengan cat tahan panas dan menyiapkan pendinginan lokal sementara hingga shutdown terencana 4 minggu lagi.</p>
  <p><em>Latihan:</em> Sebutkan informasi kunci yang harus dikirim ke tim pengadaan refraktori berdasarkan termogram ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan 19.C membatasi diri pada kasus 3: hot spot lokal pada dinding cangkang tanur untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 12 (refraktori) dan Bab 18 (perencanaan shutdown).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan pemindaian ulang rutin ketika suhu puncak tidak naik padahal luas area hot spot membesar.</p>

  <p><strong>Catatan:</strong> Rangkuman teknis kasus 3: hot spot lokal pada dinding cangkang tanur wajib diarsipkan beserta metadata ISO 18434-1:2008 pada tiket perawatan.</p>

  </details>

  <details>
  <summary><h3>D. Kasus 4: Survei kebocoran steam trap jalur utilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Targetnya ialah penguasaan perhitungan serta verifikasi teknis untuk kasus 4: survei kebocoran steam trap jalur utilitas merujuk ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional kasus 4: survei kebocoran steam trap jalur utilitas merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Data: 30 unit diperiksa; 4 gagal terbuka (bocor), 2 gagal tertutup (dingin), 24 normal.</li>
    <li>Studi kasus angka pada kasus 4: survei kebocoran steam trap jalur utilitas dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: mengganti seluruh 30 perangkap uap sekaligus tanpa memilah unit yang benar-benar rusak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminologi kasus 4: survei kebocoran steam trap jalur utilitas membedakan nilai terukur, nilai acuan, serta besaran terkoreksi menurut ISO 18434-1:2008 agar pelaporan studi kasus terpadu konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Data: 30 unit diperiksa; 4 gagal terbuka (bocor), 2 gagal tertutup (dingin), 24 normal.</p>
  <ul>
    <li>Rekam data awal lapangan untuk objek kasus 4: survei kebocoran steam trap jalur utilitas.</li>
    <li>Terapkan hubungan matematis menggunakan rumus pokok di atas (ANSI/NETA MTS-2023 Tabel 100.18).</li>
    <li>Bandingkan dengan baseline sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Hasil termografi dikonfirmasi dengan ultrasonik; penggantian 4 perangkap bocor menekan kehilangan energi lebih dari 30 kW dan memperbaiki pengeringan proses.</p>
  <p><em>Latihan:</em> Hitung persentase tingkat kegagalan total (terbuka + tertutup) pada survei 30 steam trap tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 19.D khusus menangani aplikasi lapangan kasus 4: survei kebocoran steam trap jalur utilitas sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 13 (steam trap) dan Bab 18 (penghematan energi).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengganti seluruh 30 perangkap uap sekaligus tanpa memilah unit yang benar-benar rusak.</p>

  <p><strong>Catatan:</strong> Verifikasi kembali angka kasus 4: survei kebocoran steam trap jalur utilitas terhadap kondisi beban puncak sebelum eskalasi (ISO 18434-1:2008).</p>

  </details>

  <details>
  <summary><h3>E. Rencana 90 hari memulai program termografi pabrik baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih membedakan kondisi normal dan menyimpang pada rencana 90 hari memulai program termografi pabrik baru berdasarkan ISO 18434-1:2008.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep operasional rencana 90 hari memulai program termografi pabrik baru merujuk ISO 18434-1:2008.</li>
    <li>Persamaan atau kriteria inti: Hari 1–30: inventaris aset kritis &amp; SOP; Hari 31–60: rute baseline; Hari 61–90: integrasi CMMS &amp; laporan perdana.</li>
    <li>Studi kasus angka pada rencana 90 hari memulai program termografi pabrik baru dan verifikasi hasil.</li>
    <li>Antisipasi kekeliruan: melompat langsung membeli peralatan tanpa menyusun peta aset kritis dan prosedur tindak lanjut CMMS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pada bahasan rencana 90 hari memulai program termografi pabrik baru menjaga pembedaan suhu mutlak (K) dari beda suhu (&Delta;<em>T</em> dalam &deg;C/K) sebagaimana diatur ISO 18434-1:2008.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan hitung (ISO 18434-1:2008): Hari 1–30: inventaris aset kritis &amp; SOP; Hari 31–60: rute baseline; Hari 61–90: integrasi CMMS &amp; laporan perdana.</p>
  <ul>
    <li>Pastikan izin dan keamanan untuk objek rencana 90 hari memulai program termografi pabrik baru.</li>
    <li>Susun perhitungan bertahap menggunakan rumus pokok di atas (ANSI/NETA MTS-2023 Tabel 100.18).</li>
    <li>Catat deviasi signifikan sebelum merumuskan rekomendasi tindakan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dalam 90 hari pertama, pabrik menengah menyelesaikan pemindaian baseline 120 aset Kelas A, menerbitkan SOP resmi, dan mencatat 3 penghematan awal terverifikasi untuk laporan manajemen.</p>
  <p><em>Latihan:</em> Sesuaikan urutan rencana 90 hari tersebut bila pabrik belum memiliki kamera IR sendiri dan baru memulai dengan kontraktor.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus 19.E hanya mencakup prosedur terapan rencana 90 hari memulai program termografi pabrik baru (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup operasional yang menyatukan seluruh isi Buku 35.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompat langsung membeli peralatan tanpa menyusun peta aset kritis dan prosedur tindak lanjut CMMS.</p>

  <p><strong>Catatan:</strong> Pastikan arsip rencana 90 hari memulai program termografi pabrik baru mudah ditelusuri saat audit mutu tahunan (ISO 18434-1:2008).</p>

  </details>

<p><strong>Catatan:</strong> Penuntasan Bab 19 (Studi Kasus Terpadu: Dari Temuan Lapangan hingga Penutupan CMMS) mengacu pada ISO 18434-1:2008 sebagai dasar teknis menuju bab berikutnya.</p>

</details>
