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
<p><strong>Catatan:</strong> Bab pembuka memetakan peran termografi inframerah (IRT) dalam strategi perawatan berbasis kondisi pabrik, membedakan inspeksi kualitatif dan kuantitatif menurut ISO 18434-1:2008, serta menetapkan batas wewenang terhadap disiplin kelistrikan dan instrumen.</p>
  <details>
  <summary><h3>A. Posisi IRT pada kurva P-F dan strategi perawatan berbasis kondisi</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Posisi IRT pada kurva P-F dan strategi perawatan berbasis kondisi pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Posisi IRT pada kurva P-F dan strategi perawatan berbasis kondisi secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah <em>&Delta;t</em><sub>P-F</sub> = <em>t</em><sub>F</sub> &minus; <em>t</em><sub>P</sub>; interval inspeksi <em>t</em><sub>insp</sub> &le; 0,5 &times; <em>&Delta;t</em><sub>P-F</sub> beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Posisi IRT pada kurva P-F dan strategi perawatan berbasis kondisi mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: <em>&Delta;t</em><sub>P-F</sub> = <em>t</em><sub>F</sub> &minus; <em>t</em><sub>P</sub>; interval inspeksi <em>t</em><sub>insp</sub> &le; 0,5 &times; <em>&Delta;t</em><sub>P-F</sub>. Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika selang P-F sambungan busbar dari panas awal hingga kegagalan busur adalah 12 minggu, maka interval inspeksi maksimum adalah 0,5 &times; 12 = 6 minggu (atau bulanan untuk aset kritis). <em>Latihan:</em> Hitung interval inspeksi maksimum bila suatu bantalan motor memiliki estimasi selang P-F termal 28 hari dan faktor pengaman manajemen 0,4.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 1.A hanya mencakup prosedur terapan posisi IRT pada kurva P-F dan strategi perawatan berbasis kondisi (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 16 (integrasi CMMS) dan Buku 24 untuk penjadwalan order kerja preventif.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan selang inspeksi termografi tahunan untuk semua aset tanpa memperhitungkan kekritisan dan laju degradasi.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan termografi kualitatif dan kuantitatif komparatif</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Perbandingan termografi kualitatif dan kuantitatif komparatif mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Perbandingan termografi kualitatif dan kuantitatif komparatif secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan <em>&Delta;T</em><sub>komp</sub> = <em>T</em><sub>target</sub> &minus; <em>T</em><sub>acuan</sub> (pada beban dan emisivitas setara) dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: <em>&Delta;T</em><sub>komp</sub> = <em>T</em><sub>target</sub> &minus; <em>T</em><sub>acuan</sub> (pada beban dan emisivitas setara). Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dua fasa pada sakelar pisau memiliki <em>T</em><sub>target</sub> = 78 &deg;C dan <em>T</em><sub>acuan</sub> = 41 &deg;C pada beban sama; diperoleh <em>&Delta;T</em><sub>komp</sub> = 37 &deg;C sehingga masuk perhatian serius tanpa harus mengestimasi emisivitas absolut secara sempurna. <em>Latihan:</em> Tentukan <em>&Delta;T</em><sub>komp</sub> bila tiga fasa kabel masing-masing terbaca 44 &deg;C, 46 &deg;C, dan 69 &deg;C pada beban seimbang.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 1.B dibatasi pada evaluasi kondisi perbandingan termografi kualitatif dan kuantitatif komparatif berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan mode inspeksi cepat di lapangan pada Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menarik kesimpulan suhu absolut akurat dari citra kualitatif tanpa koreksi emisivitas dan suhu refleksi.</p>
  </details>
  <details>
  <summary><h3>C. Kualifikasi personel inspeksi sesuai ISO 18436-7:2014</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Kualifikasi personel inspeksi sesuai ISO 18436-7:2014 pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Kualifikasi personel inspeksi sesuai ISO 18436-7:2014 (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Syarat jam pelatihan &amp; pengalaman: Kat. I (32 jam, 12 bln); Kat. II (64 jam, 24 bln); Kat. III (96 jam, 48 bln) beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Kualifikasi personel inspeksi sesuai ISO 18436-7:2014 selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Syarat jam pelatihan &amp; pengalaman: Kat. I (32 jam, 12 bln); Kat. II (64 jam, 24 bln); Kat. III (96 jam, 48 bln). Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Seorang teknisi dengan 40 jam pelatihan dan 18 bulan pengalaman kerja termografi memenuhi batas minimum Kategori I, tetapi belum memenuhi syarat jam dan pengalaman Kategori II. <em>Latihan:</em> Evaluasi kelayakan seorang insinyur keandalan yang memiliki 70 jam pelatihan resmi dan 20 bulan pengalaman untuk maju ke uji kompetensi Kategori II.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 1.C mengulas kualifikasi personel inspeksi sesuai ISO 18436-7:2014 sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pembagian tugas pengumpulan data, verifikasi laporan, dan persetujuan program pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menugaskan teknisi tanpa kualifikasi untuk menyusun batas alarm dan memvalidasi program termografi pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Lingkup target mekanik dan listrik dalam program pabrik</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Lingkup target mekanik dan listrik dalam program pabrik mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Lingkup target mekanik dan listrik dalam program pabrik (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Rasio cakupan aset: <em>C</em><sub>aset</sub> = (<em>N</em><sub>terjadwal</sub> / <em>N</em><sub>kritis</sub>) &times; 100% dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Lingkup target mekanik dan listrik dalam program pabrik dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Rasio cakupan aset: <em>C</em><sub>aset</sub> = (<em>N</em><sub>terjadwal</sub> / <em>N</em><sub>kritis</sub>) &times; 100%. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dari 180 panel dan mesin berputar kritis, sebanyak 162 unit telah masuk rute bulanan, sehingga cakupan program mencapai 90,0%. <em>Latihan:</em> Jika pabrik menambah 20 motor pompa baru dan hanya 15 yang dimasukkan ke rute IR, hitung ulang cakupan totalnya.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 1.D membatasi diri pada lingkup target mekanik dan listrik dalam program pabrik untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Memandu pemetaan rute inspeksi untuk target spesifik pada Bab 8 sampai Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencampurkan desain sensor IR internal atau audit termografi bangunan resmi ke dalam program pemeliharaan mesin.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan fisik IRT dan pelengkap NDT lain</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Keterbatasan fisik IRT dan pelengkap NDT lain pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Keterbatasan fisik IRT dan pelengkap NDT lain terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Uji silang multi-teknik: IRT (panas permukaan) + vibrasi (gaya mekanik) + ultrasonik (gesekan/lucutan korona) beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Keterbatasan fisik IRT dan pelengkap NDT lain merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Uji silang multi-teknik: IRT (panas permukaan) + vibrasi (gaya mekanik) + ultrasonik (gesekan/lucutan korona). Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Bantalan bola yang mulai mengalami spalling dini sering terdeteksi lebih dulu oleh ultrasonik dan vibrasi frekuensi tinggi sebelum suhu rumah bantalan naik 5 &deg;C pada kamera IR. <em>Latihan:</em> Susun urutan prioritas konfirmasi NDT ketika ditemukan kenaikan suhu lokal 8 &deg;C pada motor induksi 75 kW.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 1.E khusus menangani aplikasi lapangan keterbatasan fisik IRT dan pelengkap NDT lain sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Berdampingan dengan bahasan pelengkap pada Bab 10 (motor) dan Bab 11 (bantalan).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap tidak adanya anomali termal membuktikan komponen bebas dari cacat mekanik atau listrik laten.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Radiasi Termal dan Spektrum Inframerah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun dasar fisika radiasi elektromagnetik pada rentang spektral 0,75–15 &mu;m agar pembaca memahami mengapa suhu yang terbaca kamera sangat dipengaruhi emisivitas, pantulan, dan transmisi media.</p>
  <details>
  <summary><h3>A. Spektrum elektromagnetik dan jendela atmosfer</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Spektrum elektromagnetik dan jendela atmosfer dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Spektrum elektromagnetik dan jendela atmosfer (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca <em>c</em> = <em>&lambda;</em> &middot; <em>f</em>, dengan <em>c</em> = 2,998 &times; 10<sup>8</sup> m/s; jendela LWIR 8–14 &mu;m dan MWIR 3–5 &mu;m secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&lambda;</em> = panjang gelombang radiasi (&mu;m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: <em>c</em> = <em>&lambda;</em> &middot; <em>f</em>, dengan <em>c</em> = 2,998 &times; 10<sup>8</sup> m/s; jendela LWIR 8–14 &mu;m dan MWIR 3–5 &mu;m. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Radiasi pada panjang gelombang <em>&lambda;</em> = 10 &mu;m (tengah pita LWIR) memiliki frekuensi <em>f</em> = 2,998 &times; 10<sup>8</sup> / (10 &times; 10<sup>&minus;6</sup>) = 2,998 &times; 10<sup>13</sup> Hz (29,98 THz). <em>Latihan:</em> Hitung frekuensi gelombang elektromagnetik pada panjang gelombang 4,0 &mu;m (pita MWIR) dan 12,0 &mu;m (pita LWIR).</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 2.A mengulas spektrum elektromagnetik dan jendela atmosfer sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan pemilihan pita spektral operasi pada Bab 3 dan transmisi gas buang pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengasumsikan kaca biasa transparan terhadap radiasi LWIR 8–14 &mu;m sehingga membidik panel listrik lewat jendela kaca standar.</p>
  </details>
  <details>
  <summary><h3>B. Hukum Stefan-Boltzmann dan daya pancar benda hitam</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Hukum Stefan-Boltzmann dan daya pancar benda hitam sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Hukum Stefan-Boltzmann dan daya pancar benda hitam secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada <em>E</em><sub>b</sub> = <em>&sigma;</em> &middot; <em>T</em><sup>4</sup>, dengan <em>&sigma;</em> = 5,670 &times; 10<sup>&minus;8</sup> W/(m<sup>2</sup>&middot;K<sup>4</sup>) dan <em>T</em> dalam kelvin serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>E</em><sub>b</sub> = daya pancar benda hitam (W/m<sup>2</sup>); <em>&sigma;</em> = konstanta Stefan-Boltzmann (5,670 &times; 10<sup>&minus;8</sup> W/(m<sup>2</sup>&middot;K<sup>4</sup>)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: <em>E</em><sub>b</sub> = <em>&sigma;</em> &middot; <em>T</em><sup>4</sup>, dengan <em>&sigma;</em> = 5,670 &times; 10<sup>&minus;8</sup> W/(m<sup>2</sup>&middot;K<sup>4</sup>) dan <em>T</em> dalam kelvin. Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada suhu 80 &deg;C (353,15 K), benda hitam memancarkan daya total <em>E</em><sub>b</sub> = 5,670 &times; 10<sup>&minus;8</sup> &times; 353,15<sup>4</sup> = 882,0 W/m<sup>2</sup>. <em>Latihan:</em> Bandingkan daya pancar benda hitam pada suhu 40 &deg;C dan 120 &deg;C dalam satuan W/m<sup>2</sup>, lalu hitung rasionya.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 2.B membatasi diri pada hukum stefan-boltzmann dan daya pancar benda hitam untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada perhitungan rugi radiasi isolasi refraktori di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memasukkan suhu dalam derajat Celsius langsung ke pangkat empat tanpa mengonversinya ke kelvin.</p>
  </details>
  <details>
  <summary><h3>C. Hukum pergeseran Wien untuk penentuan pita dominan</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Hukum pergeseran Wien untuk penentuan pita dominan dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Hukum pergeseran Wien untuk penentuan pita dominan secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca <em>&lambda;</em><sub>maks</sub> &middot; <em>T</em> = 2.897,8 &mu;m&middot;K secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&lambda;</em> = panjang gelombang radiasi (&mu;m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: <em>&lambda;</em><sub>maks</sub> &middot; <em>T</em> = 2.897,8 &mu;m&middot;K. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Target pabrik bersuhu 80 &deg;C (353,15 K) memancarkan puncak radiasi pada <em>&lambda;</em><sub>maks</sub> = 2.897,8 / 353,15 = 8,21 &mu;m, tepat berada dalam pita LWIR. <em>Latihan:</em> Tentukan panjang gelombang puncak radiasi untuk permukaan pipa uap 200 &deg;C dan dinding tanur 900 &deg;C.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 2.C khusus menangani aplikasi lapangan hukum pergeseran wien untuk penentuan pita dominan sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kesesuaian kamera LWIR untuk suhu lingkungan pabrik dan kamera MWIR untuk target sangat panas.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengira benda di suhu ruang tidak memancarkan energi inframerah hanya karena tidak berpijar tampak.</p>
  </details>
  <details>
  <summary><h3>D. Keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada <em>&varepsilon;</em> + <em>&rho;</em> + <em>&tau;</em> = 1; untuk benda buram (<em>&tau;</em> = 0) berlaku <em>&rho;</em> = 1 &minus; <em>&varepsilon;</em> serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&varepsilon;</em> = emisivitas permukaan (0&ndash;1, tanpa dimensi); <em>&rho;</em> = reflektivitas permukaan tanpa dimensi; <em>&tau;</em> = transmisivitas media tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: <em>&varepsilon;</em> + <em>&rho;</em> + <em>&tau;</em> = 1; untuk benda buram (<em>&tau;</em> = 0) berlaku <em>&rho;</em> = 1 &minus; <em>&varepsilon;</em>. Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pelat baja tahan karat mengilap buram dengan <em>&varepsilon;</em> = 0,20 memantulkan <em>&rho;</em> = 1 &minus; 0,20 = 0,80 (80%) radiasi dari sekitarnya. <em>Latihan:</em> Sebuah film polimer tipis memiliki <em>&tau;</em> = 0,65 dan <em>&varepsilon;</em> = 0,25. Hitung nilai reflektivitas <em>&rho;</em>.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 2.D hanya mencakup prosedur terapan keseimbangan energi radiasi: emisivitas, reflektivitas, transmisivitas (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti prosedur koreksi emisivitas dan metode reflektor pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan sifat pantul tinggi pada busbar tembaga baru atau aluminium telanjang.</p>
  </details>
  <details>
  <summary><h3>E. Hukum Kirchhoff pada kesetimbangan termal</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Hukum Kirchhoff pada kesetimbangan termal dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Hukum Kirchhoff pada kesetimbangan termal (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca <em>&varepsilon;</em>(<em>&lambda;</em>, <em>T</em>) = <em>&alpha;</em>(<em>&lambda;</em>, <em>T</em>) secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&lambda;</em> = panjang gelombang radiasi (&mu;m); <em>&varepsilon;</em> = emisivitas permukaan (0&ndash;1, tanpa dimensi); <em>&alpha;</em> = koefisien muai linier baja (11,7 &times; 10<sup>&minus;6</sup> /&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: <em>&varepsilon;</em>(<em>&lambda;</em>, <em>T</em>) = <em>&alpha;</em>(<em>&lambda;</em>, <em>T</em>). Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Permukaan dicat hitam doff dengan daya serap inframerah tinggi (<em>&alpha;</em> &approx; 0,95) juga merupakan pemancar inframerah yang baik (<em>&varepsilon;</em> &approx; 0,95). <em>Latihan:</em> Jelaskan mengapa warna cat terang dan gelap di spektrum tampak tidak otomatis menentukan nilai emisivitas pada 8–14 &mu;m.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 2.E dibatasi pada evaluasi kondisi hukum kirchhoff pada kesetimbangan termal berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi dasar pemahaman emisi pada Bab 5 dan teknik pelapisan pita uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menilai tinggi rendahnya emisivitas suatu permukaan logam semata-mata dari warna visualnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Parameter Operasional Kamera Termografi di Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan parameter kamera IR secara operasional—bukan desain sensor internal—agar citra tajam, fokus, dan memiliki resolusi ruang memadai terhadap target.</p>
  <details>
  <summary><h3>A. Resolusi spasial, IFOV, dan rasio jarak-terhadap-titik</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Resolusi spasial, IFOV, dan rasio jarak-terhadap-titik bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Resolusi spasial, IFOV, dan rasio jarak-terhadap-titik (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran IFOV = (HFOV<sub>rad</sub> / <em>N</em><sub>piksel,H</sub>) &times; 1.000 [mrad]; ukuran piksel <em>s</em> = IFOV &times; <em>d</em> [mm] agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IFOV = sudut pandang sesaat per piksel (mrad).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: IFOV = (HFOV<sub>rad</sub> / <em>N</em><sub>piksel,H</sub>) &times; 1.000 [mrad]; ukuran piksel <em>s</em> = IFOV &times; <em>d</em> [mm]. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kamera 320 &times; 240 piksel dengan lensa HFOV 25&deg; (0,4363 rad) memiliki IFOV = 1,36 mrad. Pada jarak 3 m, satu piksel meliputi 4,1 mm; dengan aturan minimum 3&times;3 piksel, objek terkecil yang dapat diukur akurat adalah 12,3 mm. <em>Latihan:</em> Hitung ukuran 1 piksel dan diameter objek minimum (aturan 3&times;3) pada jarak 8 m jika kamera memiliki IFOV 1,10 mrad.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 3.A khusus menangani aplikasi lapangan resolusi spasial, IFOV, dan rasio jarak-terhadap-titik sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan jarak berdiri aman di depan gardu listrik dan pipa uap tinggi pada Bab 8 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengukur suhu baut kecil 6 mm dari jarak 6 m padahal target lebih kecil dari 1 piksel kamera.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas termal (NETD) dan pembedaan anomali tipis</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Sensitivitas termal (NETD) dan pembedaan anomali tipis pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Sensitivitas termal (NETD) dan pembedaan anomali tipis (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme <em>&Delta;T</em><sub>min</sub> terdeteksi praktis &ge; 3 &times; NETD dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NETD = sensitivitas termal kamera (&deg;C atau mK); &Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: <em>&Delta;T</em><sub>min</sub> terdeteksi praktis &ge; 3 &times; NETD. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kamera dengan NETD 0,05 &deg;C (50 mK) dapat membedakan beda suhu sangat kecil sekitar 0,15 &deg;C pada permukaan beremisivitas tinggi yang seragam. <em>Latihan:</em> Jika sebuah kamera inspeksi dasar memiliki NETD 0,10 &deg;C, berapa beda suhu minimum yang layak diandalkan tanpa terjebak derau citra?</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 3.B hanya mencakup prosedur terapan sensitivitas termal (NETD) dan pembedaan anomali tipis (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan pemilihan kelas kamera untuk deteksi kebocoran isolasi halus dan bantalan dini.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menarik kesimpulan kerusakan dari perubahan 0,1 &deg;C pada kamera dengan NETD 0,15 &deg;C.</p>
  </details>
  <details>
  <summary><h3>C. Rentang suhu, rentang level, dan rentang dinamis (span)</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Rentang suhu, rentang level, dan rentang dinamis (span) bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Rentang suhu, rentang level, dan rentang dinamis (span) secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Span = <em>T</em><sub>maks,skala</sub> &minus; <em>T</em><sub>min,skala</sub>; level = 0,5 &times; (<em>T</em><sub>maks</sub> + <em>T</em><sub>min</sub>) agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Rentang suhu, rentang level, dan rentang dinamis (span) meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Span = <em>T</em><sub>maks,skala</sub> &minus; <em>T</em><sub>min,skala</sub>; level = 0,5 &times; (<em>T</em><sub>maks</sub> + <em>T</em><sub>min</sub>). Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Untuk panel berdaya dengan suhu komponen 35–85 &deg;C, mengatur skala manual 30–90 &deg;C (span 60 &deg;C, level 60 &deg;C) memberi kontras jauh lebih tajam dibanding skala otomatis akibat latar belakang langit dingin. <em>Latihan:</em> Tentukan nilai level dan span optimal bila permukaan rumah pompa berada antara 38 &deg;C dan 66 &deg;C.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 3.C dibatasi pada evaluasi kondisi rentang suhu, rentang level, dan rentang dinamis (span) berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan keterbacaan termogram dalam laporan resmi pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memakai skala otomatis (auto-range) ketika objek langit atau lampu halogen masuk ke tepi bidang pandang.</p>
  </details>
  <details>
  <summary><h3>D. Ketajaman fokus optik dan dampaknya pada pembacaan suhu</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Ketajaman fokus optik dan dampaknya pada pembacaan suhu pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Ketajaman fokus optik dan dampaknya pada pembacaan suhu secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Galat akibat defokus: radiasi target tersebar ke piksel tetangga sehingga menurunkan <em>T</em><sub>puncak</sub> terukur dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Ketajaman fokus optik dan dampaknya pada pembacaan suhu selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: Galat akibat defokus: radiasi target tersebar ke piksel tetangga sehingga menurunkan <em>T</em><sub>puncak</sub> terukur. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sambungan kabel kecil yang terlihat kabur dapat menurunkan pembacaan suhu puncak dari 94 &deg;C menjadi 68 &deg;C karena energi termal dirata-ratakan bersama latar belakang dingin. <em>Latihan:</em> Jelaskan mengapa fokus optik wajib disetel sebelum merekam citra dan tidak dapat diperbaiki secara memadai lewat perangkat lunak.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 3.D mengulas ketajaman fokus optik dan dampaknya pada pembacaan suhu sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi item pemeriksaan wajib daftar tilik pengambilan data di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengambil citra dalam kondisi blur lalu hanya mengandalkan penyesuaian palet warna di kantor.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan palet warna dan isoterm untuk interpretasi</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Pemilihan palet warna dan isoterm untuk interpretasi bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Pemilihan palet warna dan isoterm untuk interpretasi (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Palet kontras tinggi (<em>ironbow</em>/<em>rainbow</em>) untuk anomali sempit; <em>grayscale</em> untuk gradien halus agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Pemilihan palet warna dan isoterm untuk interpretasi dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Palet kontras tinggi (<em>ironbow</em>/<em>rainbow</em>) untuk anomali sempit; <em>grayscale</em> untuk gradien halus. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Mode isoterm diaktifkan pada ambang 70 &deg;C untuk menyorot langsung semua terminal panel yang melampaui batas panas awal. <em>Latihan:</em> Pilih palet warna paling efektif untuk mendeteksi retak tipis isolasi refraktori dan berikan alasannya.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 3.E membatasi diri pada pemilihan palet warna dan isoterm untuk interpretasi untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung standar visual pelaporan pada Bab 15 agar tim lapangan cepat mengenali titik kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengubah palet warna antar citra perbandingan sebelum-sesudah sehingga pembaca salah menilai keparahan.</p>
  </details>
  <details>
  <summary><h3>F. Laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Verifikasi kalibrasi tahunan: |<em>T</em><sub>baca</sub> &minus; <em>T</em><sub>benda hitam</sub>| &le; toleransi (umumnya &plusmn;2 &deg;C atau &plusmn;2%) dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: Verifikasi kalibrasi tahunan: |<em>T</em><sub>baca</sub> &minus; <em>T</em><sub>benda hitam</sub>| &le; toleransi (umumnya &plusmn;2 &deg;C atau &plusmn;2%). Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika benda hitam referensi disetel pada 100,0 &deg;C dan kamera membaca 101,8 &deg;C, kamera masih dalam batas toleransi &plusmn;2,0 &deg;C (selisih +1,8 &deg;C). <em>Latihan:</em> Uji apakah kamera dengan spesifikasi &plusmn;2 &deg;C atau &plusmn;2% masih lulus bila membaca 194 &deg;C pada sumber referensi 200 &deg;C.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 3.F khusus menangani aplikasi lapangan laju penyegaran, fokus tetap, dan batas kalibrasi pabrikan sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian dokumentasi mutu dan audit program ISO 18434-1 pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan kalibrasi berkala kamera setelah kamera pernah terjatuh atau terkena getaran berat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Keselamatan Kerja dan Akses Inspeksi di Area Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menegaskan protokol keselamatan listrik, panas, dan mekanik sebelum inspeksi dilakukan. Penjelasan kelistrikan detail tetap berada di bidang 04 KELISTRIKAN; fokus di sini adalah perlindungan inspektor termografi.</p>
  <details>
  <summary><h3>A. Jarak aman busur api listrik dan koordinasi APD</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Jarak aman busur api listrik dan koordinasi APD mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Jarak aman busur api listrik dan koordinasi APD terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Batas jarak aman mengikuti label bahaya busur api (<em>arc flash boundary</em>) dan izin kerja listrik dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Jarak aman busur api listrik dan koordinasi APD meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Batas jarak aman mengikuti label bahaya busur api (<em>arc flash boundary</em>) dan izin kerja listrik. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat membuka pintu panel tegangan rendah 400 V berenergi untuk pemindaian IR, inspektor wajib didampingi personel listrik berwenang dan mengenakan APD sesuai kategori energi insiden panel. <em>Latihan:</em> Sebutkan tiga langkah verifikasi keselamatan sebelum membuka pintu kubikel untuk pemindaian termografi.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 4.A dibatasi pada evaluasi kondisi jarak aman busur api listrik dan koordinasi APD berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Berlaku pada seluruh inspeksi target listrik di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membuka panel listrik berenergi sendirian tanpa izin kerja dan tanpa APD tahan busur.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan jendela inframerah (IR window) pada kubikel tertutup</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Penggunaan jendela inframerah (IR window) pada kubikel tertutup pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Penggunaan jendela inframerah (IR window) pada kubikel tertutup (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah <em>T</em><sub>objek</sub> dikoreksi dengan faktor transmisi jendela <em>&tau;</em><sub>jendela</sub> (umumnya 0,55–0,90) beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&tau;</em> = transmisivitas media tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: <em>T</em><sub>objek</sub> dikoreksi dengan faktor transmisi jendela <em>&tau;</em><sub>jendela</sub> (umumnya 0,55–0,90). Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika jendela IR berbahan CaF<sub>2</sub> atau polimer kristal memiliki transmisivitas 0,80 pada pita LWIR, nilai <em>&tau;</em> = 0,80 wajib dimasukkan ke pengaturan kamera atau perangkat lunak pasca-olah. <em>Latihan:</em> Mengapa penggunaan jendela IR menurunkan risiko paparan busur api sekaligus mempercepat inspeksi rutin?</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 4.B mengulas penggunaan jendela inframerah (IR window) pada kubikel tertutup sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung desain rute inspeksi aman dan cepat pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengukur melalui jendela IR tanpa memasukkan nilai transmisivitas sehingga suhu terbaca terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>C. Keselamatan di dekat mesin berputar dan area panas tinggi</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Keselamatan di dekat mesin berputar dan area panas tinggi mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Keselamatan di dekat mesin berputar dan area panas tinggi (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Hindari kontak fisik dan jarakkan tali kamera dari poros, kopling, sabuk, serta permukaan &gt;60 &deg;C dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Keselamatan di dekat mesin berputar dan area panas tinggi dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Hindari kontak fisik dan jarakkan tali kamera dari poros, kopling, sabuk, serta permukaan &gt;60 &deg;C. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada area kopling terbuka dan pipa uap telanjang 180 &deg;C, kamera diamankan dengan tali leher pelepas cepat (<em>breakaway</em>) agar tidak tersangkut. <em>Latihan:</em> Susun daftar singkat potensi bahaya mekanik dan termal saat memeriksa rumah bantalan kipas sentrifugal.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 4.C membatasi diri pada keselamatan di dekat mesin berputar dan area panas tinggi untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Berlaku untuk inspeksi motor, bantalan, kopling, refraktori, dan perangkap uap pada Bab 10–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari condong terlalu dekat melewati pagar pengaman demi mengejar fokus jarak dekat.</p>
  </details>
  <details>
  <summary><h3>D. Pencahayaan, kebisingan, dan ergonomika rute inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Pencahayaan, kebisingan, dan ergonomika rute inspeksi pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Pencahayaan, kebisingan, dan ergonomika rute inspeksi secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Gunakan lampu senter tambahan untuk identifikasi visual tanpa mengganggu citra IR (LED dingin) beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Pencahayaan, kebisingan, dan ergonomika rute inspeksi merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Gunakan lampu senter tambahan untuk identifikasi visual tanpa mengganggu citra IR (LED dingin). Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat memotret citra tampak di lorong ruang boiler yang redup, senter LED membantu dokumentasi pelat nama mesin tanpa menaikkan radiasi termal latar. <em>Latihan:</em> Mengapa lampu halogen panas yang diarahkan ke target logam dapat mengacaukan hasil pemindaian termografi?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 4.D khusus menangani aplikasi lapangan pencahayaan, kebisingan, dan ergonomika rute inspeksi sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur dokumentasi visual pendamping pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyalakan lampu kerja panas tepat di belakang inspektor saat memindai permukaan logam mengilap.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi izin kerja (PTW) dan komunikasi ruang kontrol</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Dokumentasi izin kerja (PTW) dan komunikasi ruang kontrol mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Dokumentasi izin kerja (PTW) dan komunikasi ruang kontrol secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Checklist pra-inspeksi: PTW aktif, pendamping operasional, beban unit tercatat, jalur evakuasi jelas dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Dokumentasi izin kerja (PTW) dan komunikasi ruang kontrol mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Checklist pra-inspeksi: PTW aktif, pendamping operasional, beban unit tercatat, jalur evakuasi jelas. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sebelum memindai tanur putar atau panel utama, inspektor melapor ke ruang kontrol untuk memastikan beban operasi stabil (&ge;40%–70% nominal) dan tidak ada manuver switching. <em>Latihan:</em> Buat lima butir ringkas untuk pengarahan keselamatan lima menit sebelum inspeksi pabrik.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 4.E hanya mencakup prosedur terapan dokumentasi izin kerja (PTW) dan komunikasi ruang kontrol (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat awal pelaksanaan rute inspeksi pada Bab 7 dan pelaporan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memulai inspeksi saat unit baru saja dinyalakan sehingga suhu belum mencapai kondisi tunak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Emisivitas, Refleksi, dan Koreksi Pengukuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini adalah inti metrologi termografi kuantitatif: mengestimasi emisivitas, mengukur suhu refleksi tampak menurut ISO 18434-1:2008 Lampiran A, dan menghitung suhu sebenarnya.</p>
  <details>
  <summary><h3>A. Pengaruh emisivitas terhadap suhu yang terbaca kamera</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Pengaruh emisivitas terhadap suhu yang terbaca kamera sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Pengaruh emisivitas terhadap suhu yang terbaca kamera (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada <em>W</em><sub>total</sub> = <em>&varepsilon;</em>&middot;<em>W</em>(<em>T</em><sub>obj</sub>) + (1 &minus; <em>&varepsilon;</em>)&middot;<em>W</em>(<em>T</em><sub>refl</sub>) serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&varepsilon;</em> = emisivitas permukaan (0&ndash;1, tanpa dimensi); <em>T</em><sub>refl</sub> = suhu refleksi tampak (&deg;C atau K); <em>T</em><sub>obj</sub> = suhu aktual permukaan objek (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: <em>W</em><sub>total</sub> = <em>&varepsilon;</em>&middot;<em>W</em>(<em>T</em><sub>obj</sub>) + (1 &minus; <em>&varepsilon;</em>)&middot;<em>W</em>(<em>T</em><sub>refl</sub>). Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dua benda bersuhu sama 85 &deg;C — satu dicat hitam doff (<em>&varepsilon;</em> = 0,95) dan satu aluminium bersih (<em>&varepsilon;</em> = 0,10) — akan tampil sangat berbeda bila kamera disetel pada <em>&varepsilon;</em> = 0,95 karena aluminium memantulkan suhu ruang 28 &deg;C. <em>Latihan:</em> Jelaskan mengapa permukaan logam oksida tua cenderung memberi pembacaan lebih stabil daripada logam baru yang mengilap.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 5.A membatasi diri pada pengaruh emisivitas terhadap suhu yang terbaca kamera untuk pemeliharaan pabrik (ISO 18434-1:2008 Lampiran A). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada pembacaan busbar (Bab 8) dan permukaan rumah pompa (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan satu nilai emisivitas bawaan 0,95 untuk semua material tanpa memeriksa jenis permukaannya.</p>
  </details>
  <details>
  <summary><h3>B. Metode reflektor untuk suhu refleksi tampak (ISO 18434-1 Lampiran A)</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Metode reflektor untuk suhu refleksi tampak (ISO 18434-1 Lampiran A) dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Metode reflektor untuk suhu refleksi tampak (ISO 18434-1 Lampiran A) terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Setel kamera pada <em>&varepsilon;</em> = 1,00 dan jarak 0 m; rata-ratakan suhu kertas aluminium kusut yang diletakkan di lokasi target secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&varepsilon;</em> = emisivitas permukaan (0&ndash;1, tanpa dimensi); <em>T</em><sub>refl</sub> = suhu refleksi tampak (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: Setel kamera pada <em>&varepsilon;</em> = 1,00 dan jarak 0 m; rata-ratakan suhu kertas aluminium kusut yang diletakkan di lokasi target. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kertas aluminium dapur yang diremas lalu dibuka kembali diletakkan rata menghadap posisi kamera; rata-rata suhu pada area reflektor terbaca 28,4 &deg;C, itulah nilai <em>T</em><sub>refl</sub>. <em>Latihan:</em> Uraikan langkah demi langkah pelaksanaan metode reflektor dan syarat pencahayaan agar nilai <em>T</em><sub>refl</sub> tidak bias.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 5.B khusus menangani aplikasi lapangan metode reflektor untuk suhu refleksi tampak (ISO 18434-1 lampiran a) sesuai ISO 18434-1:2008 Lampiran A, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat wajib untuk metode pita pembanding emisivitas pada subbab berikut.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan kertas aluminium halus licin (seperti cermin datar) alih-alih kertas aluminium kusut berhamburan.</p>
  </details>
  <details>
  <summary><h3>C. Metode kontak dan pita isolasi referensi untuk menentukan emisivitas</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Metode kontak dan pita isolasi referensi untuk menentukan emisivitas sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Metode kontak dan pita isolasi referensi untuk menentukan emisivitas (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Tempelkan pita listrik hitam doff (<em>&varepsilon;</em> &approx; 0,95); ukur suhu pita, lalu geser ke permukaan asli dan ubah <em>&varepsilon;</em> hingga suhu cocok serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&varepsilon;</em> = emisivitas permukaan (0&ndash;1, tanpa dimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: Tempelkan pita listrik hitam doff (<em>&varepsilon;</em> &approx; 0,95); ukur suhu pita, lalu geser ke permukaan asli dan ubah <em>&varepsilon;</em> hingga suhu cocok. Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika pita referensi terbaca 76,2 &deg;C pada <em>&varepsilon;</em> = 0,95 dan titik logam sebelahnya cocok 76,2 &deg;C saat <em>&varepsilon;</em> diturunkan ke 0,62, maka emisivitas permukaan tersebut adalah 0,62. <em>Latihan:</em> Tentukan syarat minimum suhu target dibandingkan suhu ruang agar penentuan emisivitas dengan pita referensi memiliki ketelitian baik.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 5.C hanya mencakup prosedur terapan metode kontak dan pita isolasi referensi untuk menentukan emisivitas (ISO 18434-1:2008 Lampiran A). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membangun basis data emisivitas aset lokal di pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menempelkan pita referensi pada peralatan listrik berenergi tanpa pemadaman dan izin kerja.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan koreksi suhu sebenarnya akibat pantulan</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Perhitungan koreksi suhu sebenarnya akibat pantulan dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Perhitungan koreksi suhu sebenarnya akibat pantulan (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca <em>T</em><sub>obj</sub> = [ (<em>T</em><sub>app</sub><sup>4</sup> &minus; (1 &minus; <em>&varepsilon;</em>) &middot; <em>T</em><sub>refl</sub><sup>4</sup>) / <em>&varepsilon;</em> ]<sup>1/4</sup> (suhu dalam K) secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&varepsilon;</em> = emisivitas permukaan (0&ndash;1, tanpa dimensi); <em>T</em><sub>refl</sub> = suhu refleksi tampak (&deg;C atau K); <em>T</em><sub>obj</sub> = suhu aktual permukaan objek (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: <em>T</em><sub>obj</sub> = [ (<em>T</em><sub>app</sub><sup>4</sup> &minus; (1 &minus; <em>&varepsilon;</em>) &middot; <em>T</em><sub>refl</sub><sup>4</sup>) / <em>&varepsilon;</em> ]<sup>1/4</sup> (suhu dalam K). Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Bila <em>T</em><sub>app</sub> = 62,0 &deg;C (335,15 K), <em>T</em><sub>refl</sub> = 28,0 &deg;C (301,15 K), dan <em>&varepsilon;</em> = 0,85, maka diperoleh <em>T</em><sub>obj</sub> = 67,0 &deg;C (naik 5,0 &deg;C dari nilai tampak). <em>Latihan:</em> Hitung suhu sebenarnya <em>T</em><sub>obj</sub> bila <em>T</em><sub>app</sub> = 55 &deg;C, <em>T</em><sub>refl</sub> = 25 &deg;C, dan <em>&varepsilon;</em> = 0,70.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 5.D dibatasi pada evaluasi kondisi perhitungan koreksi suhu sebenarnya akibat pantulan berdasarkan ISO 18434-1:2008 Lampiran A; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rumus koreksi standar dalam analisis kuantitatif pada Bab 6 dan laporan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan koreksi suhu refleksi ketika suhu sekitar tinggi (dekat tanur atau boiler).</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan akibat sudut pandang miring dan efek geometri</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Kesalahan akibat sudut pandang miring dan efek geometri sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Kesalahan akibat sudut pandang miring dan efek geometri secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Batas sudut pandang praktis terhadap normal permukaan: &theta; &le; 45&deg; (non-logam), &le; 30&deg; (logam halus) serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Kesalahan akibat sudut pandang miring dan efek geometri selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: Batas sudut pandang praktis terhadap normal permukaan: &theta; &le; 45&deg; (non-logam), &le; 30&deg; (logam halus). Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Mengarahkan kamera pada sudut 75&deg; terhadap permukaan isolator porselen menurunkan emisivitas efektif dan meningkatkan pantulan langit atau plafon panas. <em>Latihan:</em> Jelaskan mengapa inspeksi celah rongga kecil atau ulir baut sering tampak lebih panas daripada permukaan datar di sebelahnya.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 5.E mengulas kesalahan akibat sudut pandang miring dan efek geometri sebatas praktik PdM pabrik (ISO 18434-1:2008 Lampiran A), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Memandu posisi pengambilan foto terbaik pada inspeksi refraktori (Bab 13) dan bushing (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengira efek rongga (<em>cavity effect</em>) pada celah baut sebagai titik panas murni tanpa verifikasi.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh kelembapan, uap, dan debu atmosfer pabrik</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Pengaruh kelembapan, uap, dan debu atmosfer pabrik dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Pengaruh kelembapan, uap, dan debu atmosfer pabrik secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Kurangi jarak ukur <em>d</em> pada lingkungan berkabut, berdebu, atau berapi; kompensasi kelembapan relatif (RH) dan suhu udara secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Pengaruh kelembapan, uap, dan debu atmosfer pabrik dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: Kurangi jarak ukur <em>d</em> pada lingkungan berkabut, berdebu, atau berapi; kompensasi kelembapan relatif (RH) dan suhu udara. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemindaian pipa di dekat menara pendingin ber-RH 90% dari jarak 15 m mengalami atenuasi uap air lebih besar dibanding pada jarak 4 m. <em>Latihan:</em> Sebutkan tiga parameter lingkungan yang harus dimasukkan ke kamera saat inspeksi luar ruang tropis.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 5.F membatasi diri pada pengaruh kelembapan, uap, dan debu atmosfer pabrik untuk pemeliharaan pabrik (ISO 18434-1:2008 Lampiran A). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Berlaku pada pemeriksaan area outdoor seperti gardu dan pipa uap luar gedung.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memindai langsung menembus kepulan uap pekat tanpa memindahkan posisi kamera atau menunggu aliran bergeser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kriteria Delta-T, Koreksi Beban, dan Peringkat Temuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah pembacaan termogram menjadi keputusan tindakan berbasis risiko menggunakan standar ANSI/NETA MTS-2023 Tabel 100.18 dan koreksi beban arus.</p>
  <details>
  <summary><h3>A. Pengertian delta-T komparatif dan delta-T terhadap lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Pengertian delta-T komparatif dan delta-T terhadap lingkungan pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Pengertian delta-T komparatif dan delta-T terhadap lingkungan (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme <em>&Delta;T</em><sub>komp</sub> = <em>T</em><sub>panas</sub> &minus; <em>T</em><sub>serupa</sub>; <em>&Delta;T</em><sub>amb</sub> = <em>T</em><sub>panas</sub> &minus; <em>T</em><sub>amb</sub> dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K); <em>T</em><sub>amb</sub> = suhu udara sekitar (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: <em>&Delta;T</em><sub>komp</sub> = <em>T</em><sub>panas</sub> &minus; <em>T</em><sub>serupa</sub>; <em>&Delta;T</em><sub>amb</sub> = <em>T</em><sub>panas</sub> &minus; <em>T</em><sub>amb</sub>. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika satu terminal fasa R terbaca 82 &deg;C, fasa S terbaca 47 &deg;C, dan suhu ambien 32 &deg;C, maka <em>&Delta;T</em><sub>komp</sub> = 35 &deg;C dan <em>&Delta;T</em><sub>amb</sub> = 50 &deg;C. <em>Latihan:</em> Hitung kedua jenis &Delta;<em>T</em> bila suhu target 58 &deg;C, komponen serupa 46 &deg;C, dan ambien 30 &deg;C.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 6.A hanya mencakup prosedur terapan pengertian delta-t komparatif dan delta-t terhadap lingkungan (ANSI/NETA MTS-2023 Tabel 100.18). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter masukan utama bagi matriks prioritas ANSI/NETA pada subbab berikut.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membandingkan komponen berbeban berat dengan komponen cadangan yang sedang tidak berbeban.</p>
  </details>
  <details>
  <summary><h3>B. Peringkat prioritas temuan menurut ANSI/NETA MTS-2023 Tabel 100.18</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Peringkat prioritas temuan menurut ANSI/NETA MTS-2023 Tabel 100.18 bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Peringkat prioritas temuan menurut ANSI/NETA MTS-2023 Tabel 100.18 (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran P4: 1–3 &deg;C (komp) / 1–10 &deg;C (amb); P3: 4–15 / 11–20; P2: &gt;15 / 21–40; P1: &gt;15 / &gt;40 &deg;C agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: P4: 1–3 &deg;C (komp) / 1–10 &deg;C (amb); P3: 4–15 / 11–20; P2: &gt;15 / 21–40; P1: &gt;15 / &gt;40 &deg;C. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Temuan <em>&Delta;T</em><sub>komp</sub> = 35 &deg;C dan <em>&Delta;T</em><sub>amb</sub> = 50 &deg;C pada subbab A melampaui ambang 40 &deg;C terhadap ambien sehingga diklasifikasikan Prioritas 1 (perbaikan segera). <em>Latihan:</em> Tentukan tingkat prioritas (P1–P4) untuk terminal dengan <em>&Delta;T</em><sub>komp</sub> = 12 &deg;C dan <em>&Delta;T</em><sub>amb</sub> = 18 &deg;C.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 6.B dibatasi pada evaluasi kondisi peringkat prioritas temuan menurut ANSI/NETA mts-2023 tabel 100.18 berdasarkan ANSI/NETA MTS-2023 Tabel 100.18; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung hasil inspeksi listrik ke urgensi order kerja CMMS (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan ambang prioritas listrik NETA secara mentah untuk menilai suhu dinding refraktori atau bantalan.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi beban arus (load correction) pada peralatan listrik</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Koreksi beban arus (load correction) pada peralatan listrik pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Koreksi beban arus (load correction) pada peralatan listrik terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme <em>&Delta;T</em><sub>koreksi</sub> = <em>&Delta;T</em><sub>ukur</sub> &times; (<em>I</em><sub>nominal</sub> / <em>I</em><sub>ukur</sub>)<sup><em>n</em></sup>, dengan <em>n</em> umumnya 1,8–2,0 dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: <em>&Delta;T</em><sub>koreksi</sub> = <em>&Delta;T</em><sub>ukur</sub> &times; (<em>I</em><sub>nominal</sub> / <em>I</em><sub>ukur</sub>)<sup><em>n</em></sup>, dengan <em>n</em> umumnya 1,8–2,0. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Bila <em>&Delta;T</em><sub>ukur</sub> = 12,0 &deg;C pada arus 120 A untuk rangkaian nominal 200 A (<em>n</em> = 2,0), maka proyeksi pada beban penuh adalah <em>&Delta;T</em><sub>koreksi</sub> = 12,0 &times; (200/120)<sup>2</sup> = 33,3 &deg;C. <em>Latihan:</em> Hitung proyeksi &Delta;<em>T</em> pada beban penuh 400 A jika pada beban 250 A terukur &Delta;<em>T</em> = 9,0 &deg;C (gunakan <em>n</em> = 1,8).</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 6.C mengulas koreksi beban arus (load correction) pada peralatan listrik sebatas praktik PdM pabrik (ANSI/NETA MTS-2023 Tabel 100.18), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah lolosnya sambungan longgar kritis yang kebetulan diperiksa pada beban rendah.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan arus terukur sehingga temuan 6 &deg;C pada beban 30% dianggap aman.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kecepatan angin dan pendinginan paksa</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Pengaruh kecepatan angin dan pendinginan paksa bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Pengaruh kecepatan angin dan pendinginan paksa (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Koreksi konveksi angin: kecepatan angin &ge;5 m/s dapat menurunkan <em>&Delta;T</em> terukur hingga 50% atau lebih agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Koreksi konveksi angin: kecepatan angin &ge;5 m/s dapat menurunkan <em>&Delta;T</em> terukur hingga 50% atau lebih. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Di area gardu luar ruang saat angin berhembus 6 m/s, sambungan busbar dengan &Delta;<em>T</em> tampak 10 &deg;C dapat menyembunyikan kenaikan suhu jauh lebih besar pada kondisi angin tenang. <em>Latihan:</em> Sebutkan data cuaca minimum yang wajib dicatat saat memindai komponen listrik luar ruang.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 6.D membatasi diri pada pengaruh kecepatan angin dan pendinginan paksa untuk pemeliharaan pabrik (ANSI/NETA MTS-2023 Tabel 100.18). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pencatatan beban arus pada formulir inspeksi di Bab 7 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membandingkan &Delta;<em>T</em> luar ruang berangin kencang langsung dengan ambang batas dalam ruang tanpa catatan koreksi.</p>
  </details>
  <details>
  <summary><h3>E. Batas suhu maksimum material (MTA) dan batas pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Batas suhu maksimum material (MTA) dan batas pabrikan pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Batas suhu maksimum material (MTA) dan batas pabrikan (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Margin termal: <em>M</em><sub>T</sub> = <em>T</em><sub>maks,material</sub> &minus; <em>T</em><sub>ukur</sub> dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: Margin termal: <em>M</em><sub>T</sub> = <em>T</em><sub>maks,material</sub> &minus; <em>T</em><sub>ukur</sub>. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kabel isolasi PVC memiliki batas kontinu 70 &deg;C; bila suhu konduktor terukur 64 &deg;C, margin termalnya tinggal 6 &deg;C meskipun <em>&Delta;T</em><sub>komp</sub> terhadap fasa lain masih kecil. <em>Latihan:</em> Bandingkan margin termal kabel PVC (70 &deg;C) dan XLPE (90 &deg;C) pada suhu sambungan terukur 68 &deg;C.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 6.E khusus menangani aplikasi lapangan batas suhu maksimum material (MTA) dan batas pabrikan sesuai ANSI/NETA MTS-2023 Tabel 100.18, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Dipergunakan bersama batas kelas isolasi motor listrik pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari hanya melihat selisih &Delta;<em>T</em> tanpa memeriksa apakah suhu absolut telah mendekati batas leleh atau kelas isolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Perancangan Rute dan Program Inspeksi Termografi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membangun rute inspeksi yang efisien, berulang, dan terukur agar waktu lapangan optimal dan data historis antar periode benar-benar sebanding.</p>
  <details>
  <summary><h3>A. Pengelompokan aset dan penentuan frekuensi inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Pengelompokan aset dan penentuan frekuensi inspeksi pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Pengelompokan aset dan penentuan frekuensi inspeksi secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Prioritas rute: Kelas A (bulanan), Kelas B (triwulanan), Kelas C (semesteran/tahunan) beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Pengelompokan aset dan penentuan frekuensi inspeksi selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Prioritas rute: Kelas A (bulanan), Kelas B (triwulanan), Kelas C (semesteran/tahunan). Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Transformator utama, panel distribusi induk (MDP), dan motor penggerak utama masuk Kelas A karena dampaknya besar terhadap produksi. <em>Latihan:</em> Klasifikasikan lima contoh aset pabrik ke Kelas A, B, atau C beserta alasan kekritisannya.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 7.A mengulas pengelompokan aset dan penentuan frekuensi inspeksi sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Tersinkronisasi dengan daftar aset dan jadwal preventif di CMMS (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menetapkan frekuensi inspeksi seragam tahunan tanpa memisahkan aset kritis dan pendukung.</p>
  </details>
  <details>
  <summary><h3>B. Penamaan titik ukur dan standardisasi penomoran aset</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Penamaan titik ukur dan standardisasi penomoran aset mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Penamaan titik ukur dan standardisasi penomoran aset (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Format kode rute: <code>[AREA]-[SISTEM]-[ID_ASET]-[TITIK]</code> (contoh konsisten dengan CMMS) dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Penamaan titik ukur dan standardisasi penomoran aset dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Format kode rute: <code>[AREA]-[SISTEM]-[ID_ASET]-[TITIK]</code> (contoh konsisten dengan CMMS). Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pola kode unik mencegah tertukarnya dua foto panel identik di gedung produksi yang sama saat diunggah ke sistem riwayat. <em>Latihan:</em> Rancang contoh skema penomoran untuk tiga motor pompa paralel pada area utilitas.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 7.B membatasi diri pada penamaan titik ukur dan standardisasi penomoran aset untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan pelacakan tren suhu jangka panjang pada Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpan ratusan citra kamera dengan nama bawaan pabrik (mis. FLIR0124) tanpa catatan lokasi.</p>
  </details>
  <details>
  <summary><h3>C. Penjadwalan rute saat beban puncak operasi tunak</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Penjadwalan rute saat beban puncak operasi tunak pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Penjadwalan rute saat beban puncak operasi tunak (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Syarat tunak: beban &ge;40%–70% nominal berlangsung minimal 30–60 menit sebelum pemindaian beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Penjadwalan rute saat beban puncak operasi tunak merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Syarat tunak: beban &ge;40%–70% nominal berlangsung minimal 30–60 menit sebelum pemindaian. Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pengaturan jadwal inspeksi ruang panel pompa pukul 10.00–12.00 menangkap kondisi beban produksi penuh dibandingkan awal giliran pagi saat peralatan baru aktif. <em>Latihan:</em> Mengapa inspeksi termografi sebaiknya tidak dilakukan segera setelah pemadaman atau pergantian shift?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 7.C khusus menangani aplikasi lapangan penjadwalan rute saat beban puncak operasi tunak sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan koreksi beban arus di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari melakukan pemindaian saat mesin baru berjalan 5 menit lalu menyimpulkan tidak ada titik panas.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi waktu inspeksi dan kebutuhan sumber daya</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Estimasi waktu inspeksi dan kebutuhan sumber daya mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Estimasi waktu inspeksi dan kebutuhan sumber daya terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Total jam rute: <em>t</em><sub>rute</sub> = &Sigma; (<em>t</em><sub>akses</sub> + <em>t</em><sub>ukur</sub> + <em>t</em><sub>catat</sub>) &times; 1,15 (cadangan) dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Estimasi waktu inspeksi dan kebutuhan sumber daya mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Total jam rute: <em>t</em><sub>rute</sub> = &Sigma; (<em>t</em><sub>akses</sub> + <em>t</em><sub>ukur</sub> + <em>t</em><sub>catat</sub>) &times; 1,15 (cadangan). Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika 40 panel memerlukan rata-rata 6 menit per panel ditambah 30 menit pengarahan keselamatan, maka total waktu dengan cadangan 15% adalah (240 + 30) &times; 1,15 = 310,5 menit (&approx;5,2 jam). <em>Latihan:</em> Hitung kebutuhan hari inspeksi (6 jam efektif/hari) untuk 90 aset motor-pompa dengan rata-rata 5 menit per aset dan cadangan 15%.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 7.D hanya mencakup prosedur terapan estimasi waktu inspeksi dan kebutuhan sumber daya (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan biaya tenaga kerja program dan ROI di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyusun rute terlalu padat sehingga inspektor terburu-buru dan melewatkan fokus serta pencatatan beban.</p>
  </details>
  <details>
  <summary><h3>E. Daftar tilik lapangan dan pengambilan foto referensi</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Daftar tilik lapangan dan pengambilan foto referensi pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Daftar tilik lapangan dan pengambilan foto referensi (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Paket data per titik: 1 termogram IR + 1 foto visual + <em>T</em><sub>amb</sub> + arus/beban + <em>&varepsilon;</em> + <em>T</em><sub>refl</sub> beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&varepsilon;</em> = emisivitas permukaan (0&ndash;1, tanpa dimensi); <em>T</em><sub>refl</sub> = suhu refleksi tampak (&deg;C atau K); <em>T</em><sub>amb</sub> = suhu udara sekitar (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Paket data per titik: 1 termogram IR + 1 foto visual + <em>T</em><sub>amb</sub> + arus/beban + <em>&varepsilon;</em> + <em>T</em><sub>refl</sub>. Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pengambilan gambar ganda (IR dan visual) memastikan teknisi perbaikan langsung menemukan baut atau bantalan yang tepat di panel padat. <em>Latihan:</em> Sebutkan empat data kontekstual wajib yang harus direkam setiap kali menemukan anomali Prioritas 2 atau 1.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 7.E dibatasi pada evaluasi kondisi daftar tilik lapangan dan pengambilan foto referensi berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Format baku paket data ini langsung diteruskan ke penyusunan laporan pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari hanya memotret layar anomali tanpa mengambil foto lokasi sehingga tim perbaikan salah titik.</p>
  </details>
  <details>
  <summary><h3>F. Integrasi pengumpulan data dasar (baseline)</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Integrasi pengumpulan data dasar (baseline) mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Integrasi pengumpulan data dasar (baseline) (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan <em>&Delta;T</em><sub>tren</sub> = <em>T</em><sub>sekarang</sub> &minus; <em>T</em><sub>baseline</sub> (dikoreksi ke beban yang sama) dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: <em>&Delta;T</em><sub>tren</sub> = <em>T</em><sub>sekarang</sub> &minus; <em>T</em><sub>baseline</sub> (dikoreksi ke beban yang sama). Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor baru yang telah beroperasi normal 2 minggu direkam sebagai baseline; kenaikan 10 &deg;C terhadap baseline setahun kemudian menjadi peringatan dini. <em>Latihan:</em> Kapan sebuah aset perlu diambil ulang citra baseline-nya?</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 7.F mengulas integrasi pengumpulan data dasar (baseline) sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan analisis tren untuk seluruh komponen mekanik dan listrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan foto saat peralatan baru diperiksa dalam kondisi tanpa beban sebagai baseline operasi penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Target Inspeksi: Koneksi Listrik Longgar dan Panel Distribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pola panas khas pada sambungan listrik, sakelar, busbar, dan terminasi kabel dari sudut pandang inspeksi termografi pabrik, tanpa mendalami teori sistem tenaga listrik detail (bidang 04 KELISTRIKAN).</p>
  <details>
  <summary><h3>A. Mekanisme panas Joule akibat resistansi kontak</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Mekanisme panas Joule akibat resistansi kontak dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Mekanisme panas Joule akibat resistansi kontak secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca <em>P</em> = <em>I</em><sup>2</sup> &middot; <em>R</em><sub>kontak</sub> [W] secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Mekanisme panas Joule akibat resistansi kontak merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: <em>P</em> = <em>I</em><sup>2</sup> &middot; <em>R</em><sub>kontak</sub> [W]. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Sambungan kendor dengan resistansi kontak 2,5 m&Omega; yang dialiri arus 250 A menghasilkan panas lokal <em>P</em> = 250<sup>2</sup> &times; 0,0025 = 156,2 W, cukup untuk memanaskan baut dan mengeringkan isolasi kabel. <em>Latihan:</em> Hitung daya panas lokal pada koneksi arus 400 A jika resistansi kontaknya naik menjadi 1,5 m&Omega;.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 8.A khusus menangani aplikasi lapangan mekanisme panas joule akibat resistansi kontak sesuai ANSI/NETA MTS-2023 Tabel 100.18, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari alasan koreksi beban kuadratik pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap kenaikan arus kecil tidak berpengaruh besar terhadap panas sambungan padahal rugi naik kuadratik.</p>
  </details>
  <details>
  <summary><h3>B. Pola termal koneksi longgar vs ketidakseimbangan beban</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Pola termal koneksi longgar vs ketidakseimbangan beban sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Pola termal koneksi longgar vs ketidakseimbangan beban secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Koneksi longgar: panas tajam terlokalisasi di baut/lug dan melandai sepanjang kabel; beban tidak seimbang: panas merata sepanjang satu fasa serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Pola termal koneksi longgar vs ketidakseimbangan beban mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: Koneksi longgar: panas tajam terlokalisasi di baut/lug dan melandai sepanjang kabel; beban tidak seimbang: panas merata sepanjang satu fasa. Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika seluruh panjang kabel fasa T dari pemutus hingga motor lebih hangat 8 &deg;C dibanding R dan S tanpa puncak tajam di terminal, kemungkinan besar penyebabnya adalah ketidakseimbangan beban, bukan baut longgar. <em>Latihan:</em> Bagaimana membedakan pola panas akibat baut longgar dari pola panas akibat penampang kabel terlalu kecil?</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 8.B hanya mencakup prosedur terapan pola termal koneksi longgar vs ketidakseimbangan beban (ANSI/NETA MTS-2023 Tabel 100.18). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah tindakan perbaikan keliru berupa pengencangan baut berlebih pada masalah beban.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari melaporkan setiap fasa hangat sebagai koneksi longgar tanpa memeriksa gradien panas sepanjang konduktor.</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi pemutus sirkuit (MCB/MCCB/ACB) dan sekring</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Inspeksi pemutus sirkuit (MCB/MCCB/ACB) dan sekring dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Inspeksi pemutus sirkuit (MCB/MCCB/ACB) dan sekring (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Perbandingan suhu antar kutub R-S-T pada sisi masuk (line) dan sisi keluar (load) secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Inspeksi pemutus sirkuit (MCB/MCCB/ACB) dan sekring meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: Perbandingan suhu antar kutub R-S-T pada sisi masuk (line) dan sisi keluar (load). Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Titik panas pada sisi dalam rumah MCCB di salah satu kutub mengindikasikan kontak internal aus atau teroksidasi yang tidak akan sembuh hanya dengan mengencangkan baut terminal luar. <em>Latihan:</em> Apa perbedaan tindak lanjut bila panas berada di baut luar sekring dibandingkan di tengah tabung sekring?</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 8.C dibatasi pada evaluasi kondisi inspeksi pemutus sirkuit (MCB/MCCB/ACB) dan sekring berdasarkan ANSI/NETA MTS-2023 Tabel 100.18; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Prioritas temuan diklasifikasikan menggunakan ANSI/NETA MTS-2023 Tabel 100.18 pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membuka paksa atau mencongkel penutup isolasi MCCB saat masih berenergi.</p>
  </details>
  <details>
  <summary><h3>D. Busbar, pisau pemutus, dan pantulan pada logam telanjang</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Busbar, pisau pemutus, dan pantulan pada logam telanjang sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Busbar, pisau pemutus, dan pantulan pada logam telanjang (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Gunakan sudut terbaik dan catat <em>T</em><sub>refl</sub> karena tembaga/aluminium telanjang memiliki <em>&varepsilon;</em> rendah (0,10–0,35) serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&varepsilon;</em> = emisivitas permukaan (0&ndash;1, tanpa dimensi); <em>T</em><sub>refl</sub> = suhu refleksi tampak (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: Gunakan sudut terbaik dan catat <em>T</em><sub>refl</sub> karena tembaga/aluminium telanjang memiliki <em>&varepsilon;</em> rendah (0,10–0,35). Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pita atau noda panas pada sambungan busbar berlapis perak atau aluminium sering tampak dingin palsu bila tidak dibandingkan pada sudut dan permukaan sejenis. <em>Latihan:</em> Jelaskan cara menghindari kesalahan diagnosis titik panas palsu akibat pantulan lampu plafon pada busbar mengilap.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 8.D mengulas busbar, pisau pemutus, dan pantulan pada logam telanjang sebatas praktik PdM pabrik (ANSI/NETA MTS-2023 Tabel 100.18), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung koreksi reflektor ISO 18434-1 Lampiran A dari Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mempercayai angka suhu mutlak pada busbar telanjang mengilap ketika emisivitas kamera disetel 0,95.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan transformator distribusi dan bushing</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Pemantauan transformator distribusi dan bushing dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Pemantauan transformator distribusi dan bushing terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Bandingkan suhu antar bushing HV/LV, tangki radiator atas-bawah, dan sirip pendingin secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Pemantauan transformator distribusi dan bushing dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: Bandingkan suhu antar bushing HV/LV, tangki radiator atas-bawah, dan sirip pendingin. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Salah satu sirip radiator transformator yang tampak jauh lebih dingin dari sirip sebelahnya dapat mengindikasikan penyumbatan aliran oli pendingin atau kantong udara. <em>Latihan:</em> Tentukan makna pola panas bila sisi bushing fasa tengah lebih panas 18 &deg;C daripada dua fasa samping.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 8.E membatasi diri pada pemantauan transformator distribusi dan bushing untuk pemeliharaan pabrik (ANSI/NETA MTS-2023 Tabel 100.18). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan temuan termal transformator dengan uji kualitas oli (DGA) pada program PdM.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan perbedaan suhu sirip radiator karena fokus hanya mencari titik panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Target Inspeksi: Motor Listrik dan Sistem Penggerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan pemindaian termografi pada selubung motor induksi, kotak terminal, sistem pendinginan, dan pola beban berlebih tanpa masuk ke perancangan belitan motor.</p>
  <details>
  <summary><h3>A. Profil termal normal motor induksi dan batas kelas isolasi</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Profil termal normal motor induksi dan batas kelas isolasi bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Profil termal normal motor induksi dan batas kelas isolasi (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Batas kenaikan suhu pabrikan: Kelas B (130 &deg;C), Kelas F (155 &deg;C), Kelas H (180 &deg;C); suhu rangka luar lebih rendah 15–30 &deg;C dari belitan agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Profil termal normal motor induksi dan batas kelas isolasi meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Batas kenaikan suhu pabrikan: Kelas B (130 &deg;C), Kelas F (155 &deg;C), Kelas H (180 &deg;C); suhu rangka luar lebih rendah 15–30 &deg;C dari belitan. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor kelas isolasi F dengan suhu rangka 112 &deg;C perlu diwaspadai serius karena suhu titik panas belitan di dalam dapat mendekati batas 155 &deg;C. <em>Latihan:</em> Perkirakan apakah suhu rangka 88 &deg;C pada motor kelas B tergolong aman atau perlu investigasi lebih lanjut.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 9.A dibatasi pada evaluasi kondisi profil termal normal motor induksi dan batas kelas isolasi berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan bersama batas margin termal material pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpulkan belitan aman hanya karena suhu luar rumah motor masih di bawah batas kelas isolasi.</p>
  </details>
  <details>
  <summary><h3>B. Anomali aliran udara pendingin dan sirip kotor</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Anomali aliran udara pendingin dan sirip kotor pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Anomali aliran udara pendingin dan sirip kotor secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Perbedaan suhu sisi kipas vs sisi penggerak: &Delta;<em>T</em> meningkat tajam bila kisi masuk tersumbat dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: Perbedaan suhu sisi kipas vs sisi penggerak: &Delta;<em>T</em> meningkat tajam bila kisi masuk tersumbat. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pembersihan kerak debu semen tebal 8 mm pada sirip motor 45 kW menurunkan suhu permukaan stator sebesar 14 &deg;C dalam 2 jam operasi. <em>Latihan:</em> Sebutkan ciri visual termogram ketika penutup kipas belakang motor tersumbat serat atau kertas.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 9.B mengulas anomali aliran udara pendingin dan sirip kotor sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Tindakan korektif sederhana dijadwalkan melalui order kerja pembersihan rutin CMMS (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengganti motor terlebih dahulu sebelum memeriksa kebersihan sirip dan arah putaran kipas.</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan kotak terminal motor</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Pemeriksaan kotak terminal motor bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Pemeriksaan kotak terminal motor secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Bandingkan suhu sambungan tiga fasa dan terminal pengardean di dalam kotak terminal yang tertutup rapat agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Pemeriksaan kotak terminal motor dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Bandingkan suhu sambungan tiga fasa dan terminal pengardean di dalam kotak terminal yang tertutup rapat. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Suhu puncak terlokalisasi di salah satu sambungan lug motor 90 kW mengindikasikan baut kendur atau crimp kabel memburuk. <em>Latihan:</em> Mengapa kotak terminal sebaiknya tetap dibuka oleh personel listrik berwenang hanya bila diizinkan PTW?</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 9.C membatasi diri pada pemeriksaan kotak terminal motor untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti protokol keselamatan Bab 4 dan pola koneksi Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memindai bagian luar kotak terminal logam saja lalu mengasumsikan sambungan di dalamnya pasti dingin.</p>
  </details>
  <details>
  <summary><h3>D. Beban berlebih, ketidakseimbangan tegangan, dan panas rotor</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Beban berlebih, ketidakseimbangan tegangan, dan panas rotor pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Beban berlebih, ketidakseimbangan tegangan, dan panas rotor (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Kenaikan suhu merata seluruh stator tanpa anomali lokal spesifik mengarah ke beban berlebih atau suhu ambien tinggi dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Beban berlebih, ketidakseimbangan tegangan, dan panas rotor merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: Kenaikan suhu merata seluruh stator tanpa anomali lokal spesifik mengarah ke beban berlebih atau suhu ambien tinggi. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Tiga motor pompa identik berjalan paralel; satu unit memiliki suhu stator merata 18 &deg;C lebih tinggi sehingga arus operasinya wajib diverifikasi. <em>Latihan:</em> Bagaimana membedakan masalah ventilasi tersumbat dari masalah kelebihan beban listrik menggunakan termogram?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 9.D khusus menangani aplikasi lapangan beban berlebih, ketidakseimbangan tegangan, dan panas rotor sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Berkoordinasi dengan pengukuran arus dan kualitas daya (bidang 04 KELISTRIKAN).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menurunkan alarm suhu tanpa mencari tahu alasan beban mekanik pompa naik.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan motor dengan penggerak frekuensi variabel (VFD)</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Pemantauan motor dengan penggerak frekuensi variabel (VFD) bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Pemantauan motor dengan penggerak frekuensi variabel (VFD) (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Kecepatan rendah menurunkan aliran kipas pendingin internal sehingga suhu stator dapat naik meski arus normal agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Pemantauan motor dengan penggerak frekuensi variabel (VFD) mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Kecepatan rendah menurunkan aliran kipas pendingin internal sehingga suhu stator dapat naik meski arus normal. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Motor tanpa kipas bantu independen yang dijalankan terus pada 25 Hz perlu dipantau lebih sering karena pendinginan berkurang drastis. <em>Latihan:</em> Mengapa motor yang dikendalikan VFD sering memerlukan jadwal inspeksi termografi lebih rapat pada beban putaran rendah?</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 9.E hanya mencakup prosedur terapan pemantauan motor dengan penggerak frekuensi variabel (VFD) (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kriteria jadwal rute pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan batas suhu motor berkecepatan tetap dengan motor VFD yang dioperasikan jauh di bawah frekuensi nominal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Target Inspeksi: Bantalan (Bearing) dan Sistem Pelumasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembacaan suhu rumah bantalan untuk mendeteksi pelumasan kurang, pelumasan berlebih, pemasangan terlalu kencang, dan keausan dini.</p>
  <details>
  <summary><h3>A. Profil suhu normal rumah bantalan dan perbandingan sisi DE/NDE</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Profil suhu normal rumah bantalan dan perbandingan sisi DE/NDE mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Profil suhu normal rumah bantalan dan perbandingan sisi DE/NDE (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan <em>&Delta;T</em><sub>DE&minus;NDE</sub> &le; 10 &deg;C umum untuk bantalan identik berbeban sama; waspadai kenaikan &gt;5–10 &deg;C di atas baseline dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: <em>&Delta;T</em><sub>DE&minus;NDE</sub> &le; 10 &deg;C umum untuk bantalan identik berbeban sama; waspadai kenaikan &gt;5–10 &deg;C di atas baseline. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Bantalan sisi penggerak (DE) motor 110 kW biasanya lebih hangat 3–6 &deg;C dari sisi non-penggerak (NDE) karena beban radial sabuk atau kopling. <em>Latihan:</em> Jika baseline bantalan DE adalah 54 &deg;C dan pembacaan bulan ini 68 &deg;C pada ambien sama, berapa kenaikan trennya?</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 10.A membatasi diri pada profil suhu normal rumah bantalan dan perbandingan sisi DE/NDE untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data suhu bantalan dengan analisis vibrasi pada program PdM terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengukur suhu poros baja mengilap alih-alih permukaan luar rumah bantalan yang dicat.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi pelumasan kurang vs pelumasan berlebih (over-greasing)</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Deteksi pelumasan kurang vs pelumasan berlebih (over-greasing) pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Deteksi pelumasan kurang vs pelumasan berlebih (over-greasing) (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Lonjakan suhu cepat 10–25 &deg;C segera setelah pemompaan gemuk menandakan over-greasing (adukan fluida) beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Deteksi pelumasan kurang vs pelumasan berlebih (over-greasing) merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Lonjakan suhu cepat 10–25 &deg;C segera setelah pemompaan gemuk menandakan over-greasing (adukan fluida). Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Setelah tim pelumasan menambahkan gemuk terlalu banyak, suhu rumah bantalan naik dari 52 &deg;C menjadi 74 &deg;C selama 3 jam sebelum turun perlahan saat kelebihan gemuk keluar. <em>Latihan:</em> Bagaimana cara mengonfirmasi secara sederhana apakah kenaikan suhu bantalan berasal dari over-greasing atau kekurangan gemuk?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 10.B khusus menangani aplikasi lapangan deteksi pelumasan kurang vs pelumasan berlebih (over-greasing) sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Memandu instruksi kerja tim pelumasan pada tiket CMMS (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari terus memompa gemuk tambahan ke bantalan yang sudah panas akibat over-greasing.</p>
  </details>
  <details>
  <summary><h3>C. Bantalan gelinding vs bantalan luncur (journal bearing)</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Bantalan gelinding vs bantalan luncur (journal bearing) mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Bantalan gelinding vs bantalan luncur (journal bearing) secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Bantalan luncur mentransfer panas ke pelumas; pantau suhu rumah bantalan sekaligus suhu saluran oli keluar dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Bantalan gelinding vs bantalan luncur (journal bearing) mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Bantalan luncur mentransfer panas ke pelumas; pantau suhu rumah bantalan sekaligus suhu saluran oli keluar. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kenaikan 8 &deg;C pada pipa oli balik bantalan turbin sering terdeteksi sebelum suhu rumah besi cor luarnya meningkat tajam. <em>Latihan:</em> Sebutkan titik ukur termografi paling informatif pada rumah bantalan luncur berukuran besar.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 10.C hanya mencakup prosedur terapan bantalan gelinding vs bantalan luncur (journal bearing) (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap pemantauan temperatur RTD terpasang dan analisis oli pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menunggu suhu luar blok bantalan besar melampaui 90 &deg;C baru melaporkan potensi masalah.</p>
  </details>
  <details>
  <summary><h3>D. Kesesuaian batas suhu gemuk dan oli pelumas</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Kesesuaian batas suhu gemuk dan oli pelumas pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Kesesuaian batas suhu gemuk dan oli pelumas secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Batas oksidasi termal gemuk mineral umum &approx;80–100 &deg;C; tiap kenaikan 10–15 &deg;C memangkas umur pelumas kira-kira setengahnya beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Kesesuaian batas suhu gemuk dan oli pelumas meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Batas oksidasi termal gemuk mineral umum &approx;80–100 &deg;C; tiap kenaikan 10–15 &deg;C memangkas umur pelumas kira-kira setengahnya. Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika umur pelumas 4.000 jam pada 70 &deg;C, kenaikan suhu operasi menjadi 90 &deg;C dapat memangkas umur pakai gemuk ke kisaran ~1.000 jam. <em>Latihan:</em> Jelaskan dampak operasi bantalan panas jangka panjang terhadap viskositas pelumas dan risiko kegagalan mendadak.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 10.D dibatasi pada evaluasi kondisi kesesuaian batas suhu gemuk dan oli pelumas berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Batas suhu pelumas dicatat sebagai catatan teknis pada laporan temuan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan rekomendasi batas suhu atas pabrikan gemuk saat menetapkan ambang alarm.</p>
  </details>
  <details>
  <summary><h3>E. Pemanasan konduksi dari poros atau peralatan tetangga</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Pemanasan konduksi dari poros atau peralatan tetangga mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Pemanasan konduksi dari poros atau peralatan tetangga (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Periksa gradien termal sepanjang poros dan rumah mesin untuk memisahkan sumber panas asli dari panas rambatan dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Pemanasan konduksi dari poros atau peralatan tetangga selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Periksa gradien termal sepanjang poros dan rumah mesin untuk memisahkan sumber panas asli dari panas rambatan. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada pompa air panas 95 &deg;C, bantalan terdekat sisi pompa tampak hangat 78 &deg;C karena konduksi panas sepanjang poros, bukan karena bantalan rusak. <em>Latihan:</em> Bagaimana membedakan panas konduksi dari pompa fluida panas versus panas gesekan internal bantalan?</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 10.E mengulas pemanasan konduksi dari poros atau peralatan tetangga sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Membutuhkan perbandingan suhu terhadap baseline dan pemeriksaan sisi seberang.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membongkar bantalan sehat yang hanya menghangat akibat konduksi dari impeller fluida panas.</p>
  </details>
  <details>
  <summary><h3>F. Penggunaan termografi bersama vibrasi dan ultrasonik</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Penggunaan termografi bersama vibrasi dan ultrasonik pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Penggunaan termografi bersama vibrasi dan ultrasonik (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Skema tri-teknik: ultrasonik (dini) &rarr; vibrasi (menengah) &rarr; termografi (lanjut/konfirmasi) beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Penggunaan termografi bersama vibrasi dan ultrasonik dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Skema tri-teknik: ultrasonik (dini) &rarr; vibrasi (menengah) &rarr; termografi (lanjut/konfirmasi). Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ketika bantalan naik 7 &deg;C dan amplitudo vibrasi frekuensi bantalan meningkat bersamaan, tingkat keyakinan diagnosis mencapai tahap tinggi untuk penjadwalan penggantian. <em>Latihan:</em> Mengapa termografi paling tepat berperan sebagai pendeteksi anomali lanjut atau pemicu cepat bagi bantalan yang sulit dipasang sensor vibrasi?</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 10.F membatasi diri pada penggunaan termografi bersama vibrasi dan ultrasonik untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pendekatan multi-teknik yang diperkenalkan di Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan termografi sebagai satu-satunya alat uji untuk bantalan kritis putaran sangat tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Target Inspeksi: Kopling, Sabuk, dan Transmisi Mekanik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas inspeksi komponen penerus daya—kopling fleksibel, sabuk-V, dan kotak roda gigi—untuk menemukan ketidaksejajaran poros dan selip mekanik.</p>
  <details>
  <summary><h3>A. Pola panas pada kopling fleksibel akibat ketidaksejajaran</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Pola panas pada kopling fleksibel akibat ketidaksejajaran sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Pola panas pada kopling fleksibel akibat ketidaksejajaran terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada <em>&Delta;T</em> elemen elastomer kopling terhadap rumah bantalan sebelahnya menandakan gesekan lentur berlebih serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: <em>&Delta;T</em> elemen elastomer kopling terhadap rumah bantalan sebelahnya menandakan gesekan lentur berlebih. Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Elastomer kopling bintang yang terbaca 64 &deg;C (22 &deg;C lebih panas dari suhu lingkungan kopling normal) mengisyaratkan ketidaksejajaran sudut atau paralel poros. <em>Latihan:</em> Mengapa inspeksi termografi kopling berputar wajib memotret dalam kondisi aman di balik pelindung atau segera setelah berhenti?</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 11.A hanya mencakup prosedur terapan pola panas pada kopling fleksibel akibat ketidaksejajaran (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Temuan kopling panas selalu diteruskan ke perintah penjajaran poros (<em>laser alignment</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari melepas pelindung kopling saat mesin beroperasi penuh hanya untuk mendapatkan foto termal jarak dekat.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi selip dan ketegangan tidak merata pada sabuk-V</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Deteksi selip dan ketegangan tidak merata pada sabuk-V dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Deteksi selip dan ketegangan tidak merata pada sabuk-V (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Panas gesekan terfokus pada alur puli dan satu atau beberapa sabuk yang bekerja terlalu keras secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Deteksi selip dan ketegangan tidak merata pada sabuk-V meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: Panas gesekan terfokus pada alur puli dan satu atau beberapa sabuk yang bekerja terlalu keras. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada penggerak 4 sabuk-V, dua sabuk bagian dalam tampak 15 &deg;C lebih panas daripada dua sabuk luar karena keausan alur puli atau ketegangan tidak sama. <em>Latihan:</em> Apa perbedaan penyebab bila seluruh permukaan sabuk panas merata dibandingkan hanya satu sabuk saja yang panas?</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 11.B dibatasi pada evaluasi kondisi deteksi selip dan ketegangan tidak merata pada sabuk-v berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan inspeksi bantalan motor sisi penggerak pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mencoba mengencangkan semua sabuk secara paksa tanpa memeriksa kondisi keausan alur puli.</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan suhu kotak roda gigi (gearbox)</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Pemeriksaan suhu kotak roda gigi (gearbox) sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Pemeriksaan suhu kotak roda gigi (gearbox) (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Peta suhu rumah gearbox: zona roda gigi atas, zona bantalan poros, dan area perapat oli (seal) serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Pemeriksaan suhu kotak roda gigi (gearbox) selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: Peta suhu rumah gearbox: zona roda gigi atas, zona bantalan poros, dan area perapat oli (seal). Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Titik panas lokal di area perapat poros keluar gearbox sering menjadi petunjuk awal keausan bibir seal atau kurangnya pelumasan. <em>Latihan:</em> Jelaskan manfaat membandingkan suhu dasar bak oli gearbox dengan suhu rumah bantalan masukan.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 11.C mengulas pemeriksaan suhu kotak roda gigi (gearbox) sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemantauan level oli dan analisis partikel aus (ferografi).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengukur suhu tutup lubang intip yang terbuat dari plastik mengilap tanpa koreksi emisivitas.</p>
  </details>
  <details>
  <summary><h3>D. Pemanasan pada rantai, sproket, dan rem mekanik</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Pemanasan pada rantai, sproket, dan rem mekanik dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Pemanasan pada rantai, sproket, dan rem mekanik secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Bandingkan suhu sepanjang rantai dan kedua sisi cakram rem saat posisi lepas secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Pemanasan pada rantai, sproket, dan rem mekanik dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: Bandingkan suhu sepanjang rantai dan kedua sisi cakram rem saat posisi lepas. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Cakram rem crane yang terbaca 95 &deg;C saat seharusnya dalam kondisi terbuka penuh menunjukkan kaliper macet sebagian yang membuang energi. <em>Latihan:</em> Tentukan bahaya keselamatan bila rem mekanik yang menyeret tidak segera ditindaklanjuti.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 11.D membatasi diri pada pemanasan pada rantai, sproket, dan rem mekanik untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keandalan sistem pengangkat dan konveyor pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memeriksa suhu rem hanya dari jarak jauh tanpa mempertimbangkan pantulan permukaan logam rem yang halus.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi hasil perbaikan setelah penjajaran ulang</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Verifikasi hasil perbaikan setelah penjajaran ulang sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Verifikasi hasil perbaikan setelah penjajaran ulang secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Indikator keberhasilan: penurunan <em>&Delta;T</em> kopling &ge;50% terhadap nilai sebelum perbaikan pada beban sama serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: Indikator keberhasilan: penurunan <em>&Delta;T</em> kopling &ge;50% terhadap nilai sebelum perbaikan pada beban sama. Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Setelah dilakukan laser alignment dari deviasi 0,35 mm menjadi 0,04 mm, suhu elemen kopling turun dari 66 &deg;C menjadi 42 &deg;C (penurunan &Delta;<em>T</em> 24 &deg;C). <em>Latihan:</em> Jika sebelum perbaikan kopling bersuhu 70 &deg;C pada ambien 30 &deg;C, berapa suhu maksimum target setelah perbaikan untuk penurunan &Delta;<em>T</em> 60%?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 11.E khusus menangani aplikasi lapangan verifikasi hasil perbaikan setelah penjajaran ulang sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus tindak lanjut pada sistem CMMS (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menutup order kerja perbaikan tanpa melakukan pemindaian ulang verifikasi pasca-perbaikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Target Inspeksi: Refraktori, Tanur, dan Isolasi Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan termografi untuk memetakan degradasi lapisan refraktori, hot spot pada cangkang tanur/boiler, dan kehilangan panas industri.</p>
  <details>
  <summary><h3>A. Pemetaan hot spot pada cangkang tanur dan kiln</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Pemetaan hot spot pada cangkang tanur dan kiln pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Pemetaan hot spot pada cangkang tanur dan kiln (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme <em>q</em><sub>rugi</sub> = <em>&varepsilon;&sigma;</em>(<em>T</em><sub>s</sub><sup>4</sup> &minus; <em>T</em><sub>amb</sub><sup>4</sup>) + <em>h</em><sub>k</sub>(<em>T</em><sub>s</sub> &minus; <em>T</em><sub>amb</sub>) dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&varepsilon;</em> = emisivitas permukaan (0&ndash;1, tanpa dimensi); <em>T</em><sub>amb</sub> = suhu udara sekitar (&deg;C); <em>q</em><sub>rugi</sub> = fluks rugi panas permukaan (W/m<sup>2</sup>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: <em>q</em><sub>rugi</sub> = <em>&varepsilon;&sigma;</em>(<em>T</em><sub>s</sub><sup>4</sup> &minus; <em>T</em><sub>amb</sub><sup>4</sup>) + <em>h</em><sub>k</sub>(<em>T</em><sub>s</sub> &minus; <em>T</em><sub>amb</sub>). Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Cangkang baja tanur seluas 12 m<sup>2</sup> dengan <em>&varepsilon;</em> = 0,90 dan <em>h</em><sub>k</sub> = 10 W/(m<sup>2</sup>&middot;K) pada suhu ambien 30 &deg;C membuang panas 12,1 kW saat permukaan 85 &deg;C, namun melonjak menjadi 67,8 kW saat suhu mencapai 240 &deg;C akibat rontoknya refraktori. <em>Latihan:</em> Hitung fluks rugi panas radiasi saja per m<sup>2</sup> pada suhu permukaan 200 &deg;C (473,15 K), ambien 30 &deg;C (303,15 K), dan emisivitas 0,90.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 12.A mengulas pemetaan hot spot pada cangkang tanur dan kiln sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar prioritas perbaikan penambalan refraktori pada jadwal pemadaman pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan kontribusi konveksi udara bebas saat menghitung total kerugian panas permukaan panas.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi pola panas penipisan bata vs keretakan sambungan</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Interpretasi pola panas penipisan bata vs keretakan sambungan bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Interpretasi pola panas penipisan bata vs keretakan sambungan terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Penipisan luas: bercak gradasi halus melingkar; retak/bata lepas: garis atau persegi panjang tajam berbatas tegas agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Interpretasi pola panas penipisan bata vs keretakan sambungan dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Penipisan luas: bercak gradasi halus melingkar; retak/bata lepas: garis atau persegi panjang tajam berbatas tegas. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Anomali berbentuk kotak 30 cm &times; 20 cm dengan suhu 260 &deg;C di dinding boiler mengindikasikan satu bata isolasi telah lepas atau pecah. <em>Latihan:</em> Gambarkan perbedaan bentuk termogram antara penipisan merata refraktori dan kebocoran gas panas melalui celah ekspansi.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 12.B membatasi diri pada interpretasi pola panas penipisan bata vs keretakan sambungan untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu tim refraktori menyiapkan jumlah bata dan material cor yang tepat sebelum shutdown.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memperlakukan setiap noda cat terkelupas (perubahan emisivitas) sebagai hot spot penipisan refraktori.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh cat oksida, kerak, dan pantulan matahari luar ruang</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Pengaruh cat oksida, kerak, dan pantulan matahari luar ruang pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Pengaruh cat oksida, kerak, dan pantulan matahari luar ruang (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Lakukan pemindaian tanur atau tangki luar ruang pada pagi hari atau berawan untuk meniadakan panas surya dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Pengaruh cat oksida, kerak, dan pantulan matahari luar ruang merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: Lakukan pemindaian tanur atau tangki luar ruang pada pagi hari atau berawan untuk meniadakan panas surya. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Cangkang tangki penyimpanan yang terkena sinar matahari langsung dapat menunjukkan selisih palsu 15–20 &deg;C antara sisi timur dan barat. <em>Latihan:</em> Sebutkan tiga alasan mengapa perbedaan emisivitas antara baja berkarat dan baja bercat baru sangat mengganggu inspeksi refraktori.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 12.C khusus menangani aplikasi lapangan pengaruh cat oksida, kerak, dan pantulan matahari luar ruang sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan koreksi sudut dan emisivitas pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memindai cerobong luar ruang tepat tengah hari lalu melaporkan sisi menghadap matahari sebagai rusak.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi kerusakan isolasi pipa uap dan bejana proses</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Deteksi kerusakan isolasi pipa uap dan bejana proses bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Deteksi kerusakan isolasi pipa uap dan bejana proses (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Rugi panas pipa isolasi rusak dibandingkan baseline pipa utuh pada segmen berdiameter sama agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Deteksi kerusakan isolasi pipa uap dan bejana proses mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Rugi panas pipa isolasi rusak dibandingkan baseline pipa utuh pada segmen berdiameter sama. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kehilangan 1 m isolasi wol mineral pada pipa uap berdiameter 150 mm bersuhu 180 &deg;C memicu lonjakan suhu permukaan luar dari 45 &deg;C ke 165 &deg;C. <em>Latihan:</em> Susun urutan prioritas perbaikan tiga segmen isolasi pipa yang hilang berdasarkan suhu dan panjang bukaan.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 12.D hanya mencakup prosedur terapan deteksi kerusakan isolasi pipa uap dan bejana proses (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Berkontribusi langsung pada penghematan energi dan ROI program pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyimpulkan pipa aman hanya karena lapisan jaket aluminium luar terlihat masih utuh dari bawah.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan tren pertumbuhan area hot spot</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Pemantauan tren pertumbuhan area hot spot pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Pemantauan tren pertumbuhan area hot spot secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Laju perluasan area: <em>v</em><sub>A</sub> = (<em>A</em><sub>2</sub> &minus; <em>A</em><sub>1</sub>) / <em>&Delta;t</em> [m<sup>2</sup>/bulan] dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Pemantauan tren pertumbuhan area hot spot meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: Laju perluasan area: <em>v</em><sub>A</sub> = (<em>A</em><sub>2</sub> &minus; <em>A</em><sub>1</sub>) / <em>&Delta;t</em> [m<sup>2</sup>/bulan]. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Jika area hot spot di atas 220 &deg;C bertambah dari 0,4 m<sup>2</sup> menjadi 1,0 m<sup>2</sup> dalam 2 bulan, laju perluasannya adalah 0,3 m<sup>2</sup>/bulan sehingga perlu penjadwalan shutdown dipercepat. <em>Latihan:</em> Hitung estimasi luas area hot spot 3 bulan ke depan bila tren pertumbuhan linier 0,25 m<sup>2</sup>/bulan dari luas saat ini 0,8 m<sup>2</sup>.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 12.E dibatasi pada evaluasi kondisi pemantauan tren pertumbuhan area hot spot berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Membutuhkan penempatan titik referensi fisik atau peta koordinat pada dinding tanur.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari hanya mencatat suhu puncak satu piksel tanpa mencatat luas total area yang memanas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Target Inspeksi: Perangkap Uap (Steam Trap) dan Sistem Uap</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu deteksi kegagalan perangkap uap—gagal terbuka (bocor) maupun gagal tertutup (tersumbat)—dengan kombinasi termografi dan evaluasi aliran kondensat.</p>
  <details>
  <summary><h3>A. Prinsip operasi dan pola suhu masuk-keluar steam trap</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Prinsip operasi dan pola suhu masuk-keluar steam trap pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Prinsip operasi dan pola suhu masuk-keluar steam trap (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Normal: <em>T</em><sub>in</sub> &approx; <em>T</em><sub>uap jenuh</sub>, <em>T</em><sub>out</sub> sedikit lebih rendah karena penurunan tekanan dan subcooling beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Prinsip operasi dan pola suhu masuk-keluar steam trap merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Normal: <em>T</em><sub>in</sub> &approx; <em>T</em><sub>uap jenuh</sub>, <em>T</em><sub>out</sub> sedikit lebih rendah karena penurunan tekanan dan subcooling. Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada uap jenuh 8 bar(g) (~175 &deg;C), perangkap uap normal memiliki sisi masuk mendekati 175 &deg;C dan sisi keluar lebih rendah; bila sisi keluar hampir menyamai sisi masuk secara konstan, patut dicurigai gagal terbuka (<em>blow-through</em>). <em>Latihan:</em> Bila uap masuk bersuhu 180 &deg;C dan sisi keluar terbaca 42 &deg;C mendekati suhu ruang, kondisi kegagalan apa yang paling mungkin terjadi?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 13.A khusus menangani aplikasi lapangan prinsip operasi dan pola suhu masuk-keluar steam trap sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan termografi dengan metode ultrasonik untuk memastikan diagnosis perangkap uap.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menentukan status steam trap hanya dari suhu sisi masuk tanpa mengukur suhu sisi keluar.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap)</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap) mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap) (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Gagal terbuka: <em>T</em><sub>out</sub> &approx; <em>T</em><sub>in</sub> (panas terus); gagal tertutup: <em>T</em><sub>out</sub> &approx; <em>T</em><sub>amb</sub> (dingin) dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>T</em><sub>amb</sub> = suhu udara sekitar (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Gagal terbuka: <em>T</em><sub>out</sub> &approx; <em>T</em><sub>in</sub> (panas terus); gagal tertutup: <em>T</em><sub>out</sub> &approx; <em>T</em><sub>amb</sub> (dingin). Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Perangkap termodinamika yang terus mengalirkan uap panas membuat pipa kondensat hilir mendidih dan menimbulkan panas berlebih pada tangki pengumpul. <em>Latihan:</em> Sebutkan risiko proses dan keselamatan akibat steam trap yang gagal tertutup pada jalur utama header uap.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 13.B hanya mencakup prosedur terapan diagnosis gagal terbuka (blow-through) vs gagal tertutup (cold trap) (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Dampaknya langsung dihitung ke kehilangan biaya energi pada subbab berikut.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap perangkap uap yang dingin berarti sedang bekerja efisien menghemat panas.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi rugi energi dan biaya akibat kebocoran steam trap</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Estimasi rugi energi dan biaya akibat kebocoran steam trap pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Estimasi rugi energi dan biaya akibat kebocoran steam trap terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah <em>Q</em><sub>rugi</sub> = (<em>&dot;m</em><sub>uap</sub> &middot; <em>h</em><sub>fg</sub>) / 3.600 [kW] beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Q</em><sub>rugi</sub> = laju rugi energi termal (kW); <em>h</em><sub>fg</sub> = entalpi penguapan uap jenuh (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: <em>Q</em><sub>rugi</sub> = (<em>&dot;m</em><sub>uap</sub> &middot; <em>h</em><sub>fg</sub>) / 3.600 [kW]. Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kebocoran uap jenuh 8 bar(g) sebesar 14,5 kg/jam (<em>h</em><sub>fg</sub> = 2.048 kJ/kg) membuang daya termal <em>Q</em><sub>rugi</sub> = (14,5 &times; 2.048) / 3.600 = 8,25 kW; selama 8.000 jam/tahun ini setara ~66.000 kWh energi hilang. <em>Latihan:</em> Hitung daya termal terbuang dalam kW bila laju kebocoran uap adalah 22 kg/jam dengan entalpi penguapan 2.015 kJ/kg.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 13.C dibatasi pada evaluasi kondisi estimasi rugi energi dan biaya akibat kebocoran steam trap berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi argumen finansial utama penganggaran program PdM pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari melaporkan kebocoran steam trap sebagai masalah minor karena tidak langsung menghentikan mesin produksi.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh tekanan balik (back pressure) dan flash steam</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Pengaruh tekanan balik (back pressure) dan flash steam mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Pengaruh tekanan balik (back pressure) dan flash steam (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Uap kilas (<em>flash steam</em>) terbentuk alami saat kondensat tekanan tinggi keluar ke tekanan lebih rendah dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Pengaruh tekanan balik (back pressure) dan flash steam selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Uap kilas (<em>flash steam</em>) terbentuk alami saat kondensat tekanan tinggi keluar ke tekanan lebih rendah. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Suhu pipa kondensat keluar dapat tetap tinggi meski perangkap uap baik bila beberapa perangkap bocor lain mengalir ke jalur pembuangan tertutup yang sama. <em>Latihan:</em> Mengapa konfirmasi menggunakan detektor ultrasonik sangat membantu membedakan flash steam normal dari blow-through?</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 13.D mengulas pengaruh tekanan balik (back pressure) dan flash steam sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menekankan pendekatan tri-teknik PdM pada sistem pipa uap.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menghakimi semua perangkap uap di satu header tertutup sebagai bocor hanya karena pipa buangnya panas.</p>
  </details>
  <details>
  <summary><h3>E. Catatan emisivitas pipa uap dan persiapan permukaan</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Catatan emisivitas pipa uap dan persiapan permukaan pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Catatan emisivitas pipa uap dan persiapan permukaan (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Cat hitam doff kecil atau pita suhu tinggi pada titik ukur pipa baja tahan karat/galvanis yang mengilap beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Catatan emisivitas pipa uap dan persiapan permukaan dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Cat hitam doff kecil atau pita suhu tinggi pada titik ukur pipa baja tahan karat/galvanis yang mengilap. Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pipa kondensat stainless steel baru sering memiliki emisivitas &lt;0,25 sehingga menempelkan strip referensi memberi angka jauh lebih stabil untuk perbandingan masuk-keluar. <em>Latihan:</em> Pilih posisi terbaik pada pipa masuk dan keluar untuk memperoleh pembacaan yang tidak terganggu bodi valve panas.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 13.E membatasi diri pada catatan emisivitas pipa uap dan persiapan permukaan untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prinsip emisivitas dari Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membidik bodi katup baja mengilap dengan setting emisivitas 0,95 lalu membaca suhu seolah tepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Target Inspeksi Tambahan: Penukar Panas, Tangki, dan Katup</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas penerapan termografi ke peralatan proses umum pabrik seperti penukar panas, level tangki, dan katup pengaman yang sering mengalami kebocoran dalam.</p>
  <details>
  <summary><h3>A. Evaluasi kebocoran internal pada katup (passing valve)</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Evaluasi kebocoran internal pada katup (passing valve) dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Evaluasi kebocoran internal pada katup (passing valve) secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Periksa selisih suhu pipa hulu dan hilir katup saat posisi tertutup penuh secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Evaluasi kebocoran internal pada katup (passing valve) meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: Periksa selisih suhu pipa hulu dan hilir katup saat posisi tertutup penuh. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Katup isolasi air panas yang seharusnya tertutup penuh namun memiliki suhu pipa 2 m di hilirnya sebesar 78 &deg;C menandakan dudukan katup (<em>seat</em>) bocor. <em>Latihan:</em> Sebutkan tiga jenis katup pabrik yang paling efisien dipantau dengan termografi untuk menemukan kebocoran dalam.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 14.A dibatasi pada evaluasi kondisi evaluasi kebocoran internal pada katup (passing valve) berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Berlaku pada katup bypass steam trap (Bab 13) dan katup pelepas tekanan.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan konduksi panas logam sepanjang 10–20 cm pertama di dekat bodi katup yang panas.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan level fluida pada tangki penyimpanan</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Penentuan level fluida pada tangki penyimpanan sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Penentuan level fluida pada tangki penyimpanan (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Batas antarmuka cair-uap tampak sebagai garis kontras termal horizontal pada dinding tangki serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Penentuan level fluida pada tangki penyimpanan selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: Batas antarmuka cair-uap tampak sebagai garis kontras termal horizontal pada dinding tangki. Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Saat sore hari atau pengisian fluida hangat, perbedaan kapasitas panas antara fase cair dan uap menciptakan garis suhu tegas pada dinding tangki minyak atau bahan kimia. <em>Latihan:</em> Kapan waktu harian terbaik untuk memeriksa level tangki luar ruang menggunakan termografi?</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 14.B mengulas penentuan level fluida pada tangki penyimpanan sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Bermanfaat sebagai pemeriksaan cepat ketika indikator level mekanik macet.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengira tangki dengan lapisan isolasi tebal masih mudah menampakkan garis level cairan dari luar.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi penyumbatan pipa dan saluran penukar panas</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Deteksi penyumbatan pipa dan saluran penukar panas dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Deteksi penyumbatan pipa dan saluran penukar panas (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Gradien suhu tidak merata antar lintasan tabung atau penyimpangan mendadak pada pipa vertikal secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Deteksi penyumbatan pipa dan saluran penukar panas dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: Gradien suhu tidak merata antar lintasan tabung atau penyimpangan mendadak pada pipa vertikal. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pada penukar panas cangkang-dan-tabung, zona dingin tak simetris pada pelat penutup ujung mengindikasikan kerak (<em>fouling</em>) yang menyumbat sejumlah tabung. <em>Latihan:</em> Jelaskan bagaimana termografi dapat membantu menjadwalkan pembersihan kimia (<em>chemical cleaning</em>) penukar panas.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 14.C membatasi diri pada deteksi penyumbatan pipa dan saluran penukar panas untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi data beda tekanan (&Delta;<em>P</em>) dan penurunan perpindahan panas.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menarik kesimpulan sumbatan pada tangki baja mengilap tanpa memperhitungkan pantulan latar.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan kotak konveyor, pengering, dan ruang proses</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Pemeriksaan kotak konveyor, pengering, dan ruang proses sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Pemeriksaan kotak konveyor, pengering, dan ruang proses terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Bandingkan keseragaman suhu sepanjang rol pengering dan dinding oven serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Pemeriksaan kotak konveyor, pengering, dan ruang proses merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: Bandingkan keseragaman suhu sepanjang rol pengering dan dinding oven. Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penurunan suhu 18 &deg;C di satu sisi rol pengering kertas menunjukkan distribusi uap tidak merata atau perangkap uap sifon gagal. <em>Latihan:</em> Bagaimana pemetaan termal membantu meningkatkan konsistensi mutu produk pada mesin pengering?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 14.D khusus menangani aplikasi lapangan pemeriksaan kotak konveyor, pengering, dan ruang proses sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemeliharaan prediktif dengan pengendalian kualitas manufaktur.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari memindai bagian dalam oven dengan lensa terbuka tanpa filter atau perlindungan panas.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi kebocoran udara tekan atau gas panas melalui isolasi</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Deteksi kebocoran udara tekan atau gas panas melalui isolasi dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Deteksi kebocoran udara tekan atau gas panas melalui isolasi (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Perubahan pola suhu permukaan dinding/sambungan akibat jet fluida panas/dingin secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Deteksi kebocoran udara tekan atau gas panas melalui isolasi mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: Perubahan pola suhu permukaan dinding/sambungan akibat jet fluida panas/dingin. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Kebocoran kecil gas panas pada saluran buang meninggalkan jejak lidah panas (<em>thermal plume</em>) pada isolasi logam luar. <em>Latihan:</em> Mengapa kebocoran udara tekan suhu ruang sulit terlihat dengan IR kecuali terjadi ekspansi dingin kuat?</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 14.E hanya mencakup prosedur terapan deteksi kebocoran udara tekan atau gas panas melalui isolasi (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan perlunya kamera ultrasonik untuk survei kebocoran udara tekan.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengandalkan kamera IR sebagai alat utama deteksi kebocoran udara tekan bersuhu ambien.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pelaporan Temuan Termografi yang Dapat Ditindaklanjuti</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan struktur laporan temuan baku sesuai ISO 18434-1:2008 agar setiap anomali langsung dapat dieksekusi oleh tim listrik dan mekanik tanpa ambiguitas.</p>
  <details>
  <summary><h3>A. Anatomi satu lembar laporan anomali standar</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Anatomi satu lembar laporan anomali standar bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Anatomi satu lembar laporan anomali standar secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Isi wajib: ID aset, lokasi, tanggal, termogram IR, foto tampak, &Delta;<em>T</em>, beban, <em>&varepsilon;</em>, prioritas, rekomendasi agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&varepsilon;</em> = emisivitas permukaan (0&ndash;1, tanpa dimensi); &Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Isi wajib: ID aset, lokasi, tanggal, termogram IR, foto tampak, &Delta;<em>T</em>, beban, <em>&varepsilon;</em>, prioritas, rekomendasi. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Satu lembar anomali ringkas mempermudah teknisi lapangan membawa lembar kerja ke panel target dan langsung memperbaiki baut fasa T yang ditandai panah. <em>Latihan:</em> Sebutkan tiga elemen metadata kamera yang wajib dicantumkan di samping gambar termogram.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 15.A membatasi diri pada anatomi satu lembar laporan anomali standar untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Format ini menjadi lampiran langsung pada tiket order kerja CMMS (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengirimkan berkas PDF 40 halaman berisi citra acak tanpa ringkasan prioritas di halaman depan.</p>
  </details>
  <details>
  <summary><h3>B. Penulisan rekomendasi tindakan yang spesifik dan terukur</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Penulisan rekomendasi tindakan yang spesifik dan terukur pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Penulisan rekomendasi tindakan yang spesifik dan terukur secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Pola kalimat: [Tindakan] + [Komponen tepat] + [Batas waktu sesuai prioritas] + [Verifikasi ulang] dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Penulisan rekomendasi tindakan yang spesifik dan terukur merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: Pola kalimat: [Tindakan] + [Komponen tepat] + [Batas waktu sesuai prioritas] + [Verifikasi ulang]. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Contoh baik: 'Buka isolasi, bersihkan oksida, kencangkan ulang baut lug fasa S pada MCCB-04 sesuai torsi pabrikan dalam 7 hari, lalu verifikasi IR pasca-perbaikan.' <em>Latihan:</em> Ubah rekomendasi kabur 'Periksa panel segera karena panas' menjadi kalimat tindakan spesifik dan terukur.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 15.B khusus menangani aplikasi lapangan penulisan rekomendasi tindakan yang spesifik dan terukur sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah bolak-balik komunikasi antara tim inspeksi dan tim eksekusi perbaikan.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menuliskan diagnosis pasti (mis. 'ganti MCB baru') padahal pemeriksaan dalam panel belum dilakukan.</p>
  </details>
  <details>
  <summary><h3>C. Penanganan temuan non-anomali dan ringkasan eksekutif</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Penanganan temuan non-anomali dan ringkasan eksekutif bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Penanganan temuan non-anomali dan ringkasan eksekutif (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Metrik ringkas: total aset dipindai, % selesai rute, jumlah P1/P2/P3/P4, temuan baru vs berulang agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Penanganan temuan non-anomali dan ringkasan eksekutif mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Metrik ringkas: total aset dipindai, % selesai rute, jumlah P1/P2/P3/P4, temuan baru vs berulang. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ringkasan satu halaman bagi manajer pabrik langsung menampilkan 2 temuan P1, 5 temuan P2, dan potensi biaya henti yang berhasil dicegah. <em>Latihan:</em> Buat kerangka tiga poin utama untuk bagian ringkasan eksekutif laporan termografi bulanan.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 15.C hanya mencakup prosedur terapan penanganan temuan non-anomali dan ringkasan eksekutif (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung tinjauan kinerja program pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menyembunyikan daftar aset yang terlewat atau sedang mati saat rute inspeksi dilakukan.</p>
  </details>
  <details>
  <summary><h3>D. Pengarsipan citra radiometrik asli (file sumber)</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Pengarsipan citra radiometrik asli (file sumber) pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Pengarsipan citra radiometrik asli (file sumber) (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Simpan file radiometrik mentah (bukan hanya tangkapan layar JPEG) untuk audit dan olah ulang dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Pengarsipan citra radiometrik asli (file sumber) meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: Simpan file radiometrik mentah (bukan hanya tangkapan layar JPEG) untuk audit dan olah ulang. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dengan file radiometrik asli, parameter emisivitas atau skala suhu dapat disesuaikan kembali di komputer saat data tambahan lapangan ditemukan. <em>Latihan:</em> Mengapa tangkapan layar PNG/JPEG tidak memadai sebagai arsip tunggal bukti inspeksi termografi?</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 15.D dibatasi pada evaluasi kondisi pengarsipan citra radiometrik asli (file sumber) berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin integritas jejak audit sesuai ISO 18434-1:2008.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menghapus file mentah kamera setiap akhir bulan hanya karena keterbatasan ruang kartu memori.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi mutu dan tanda tangan persetujuan laporan</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Verifikasi mutu dan tanda tangan persetujuan laporan bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Verifikasi mutu dan tanda tangan persetujuan laporan terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Tinjauan sejawat (<em>peer review</em>) oleh personel berkualifikasi lebih tinggi (Kat. II/III) untuk temuan P1 agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Verifikasi mutu dan tanda tangan persetujuan laporan selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Tinjauan sejawat (<em>peer review</em>) oleh personel berkualifikasi lebih tinggi (Kat. II/III) untuk temuan P1. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Setiap temuan Prioritas 1 yang menuntut penghentian darurat jalur produksi ditinjau kembali fokus, emisivitas, dan beban arusnya oleh insinyur Kategori II sebelum dieksekusi. <em>Latihan:</em> Sebutkan tiga pengecekan cepat yang wajib dilakukan peninjau sebelum mengesahkan laporan P1.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 15.E mengulas verifikasi mutu dan tanda tangan persetujuan laporan sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada matriks tanggung jawab personel ISO 18436-7:2014 pada Bab 1 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengirim peringatan penghentian pabrik secara sepihak sebelum memverifikasi kemungkinan pantulan termal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Integrasi Program Termografi dengan CMMS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan alur kerja integrasi temuan termografi ke dalam Computerized Maintenance Management System (CMMS) agar tidak ada anomali yang berhenti sekadar menjadi laporan PDF. Konsep dasar CMMS merujuk pada Buku 24 (Rekayasa Terapan dan Keandalan).</p>
  <details>
  <summary><h3>A. Pemetaan hierarki aset dan kode rute CMMS</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Pemetaan hierarki aset dan kode rute CMMS mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Pemetaan hierarki aset dan kode rute CMMS (Buku 24; ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Kesesuaian 1:1 antara ID titik rute kamera dan ID aset pada struktur CMMS dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Pemetaan hierarki aset dan kode rute CMMS mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Kesesuaian 1:1 antara ID titik rute kamera dan ID aset pada struktur CMMS. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ketika inspektor menemukan titik panas pada MCCB-04, kode aset yang sama digunakan untuk membuka riwayat perbaikan sebelumnya di CMMS. <em>Latihan:</em> Jelaskan masalah yang muncul jika penamaan panel di laporan termografi berbeda dengan penamaan di CMMS.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 16.A hanya mencakup prosedur terapan pemetaan hierarki aset dan kode rute CMMS (Buku 24 (Rekayasa Terapan dan Keandalan)). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan pengelolaan data aset merujuk pada Buku 24 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membuat sistem penomoran terpisah khusus tim termografi yang tidak dikenali tim perencana.</p>
  </details>
  <details>
  <summary><h3>B. Alur konversi temuan menjadi notifikasi dan order kerja (WO)</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Alur konversi temuan menjadi notifikasi dan order kerja (WO) pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Alur konversi temuan menjadi notifikasi dan order kerja (WO) secara konsisten (Buku 24; ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Temuan P1/P2 &rarr; Notifikasi/WO otomatis dengan lampiran laporan 1 halaman dan batas SLA beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Alur konversi temuan menjadi notifikasi dan order kerja (WO) meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Temuan P1/P2 &rarr; Notifikasi/WO otomatis dengan lampiran laporan 1 halaman dan batas SLA. Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> SLA contoh: P1 ditangani &le;24 jam, P2 &le;14 hari, P3 dijadwalkan pada pemadaman terencana berikutnya, P4 dipantau pada rute berikutnya. <em>Latihan:</em> Susun alur status tiket di CMMS sejak anomali ditemukan hingga diverifikasi lulus pasca-perbaikan.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 16.B dibatasi pada evaluasi kondisi alur konversi temuan menjadi notifikasi dan order kerja (WO) berdasarkan Buku 24 (Rekayasa Terapan dan Keandalan); topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga agar setiap temuan pada Bab 15 memiliki penanggung jawab dan tenggat jelas.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menumpuk seluruh temuan P2 dan P3 di folder email tanpa dimasukkan ke jadwal kerja CMMS.</p>
  </details>
  <details>
  <summary><h3>C. Umpan balik pasca-perbaikan (close-out) dan analisis akar masalah</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Umpan balik pasca-perbaikan (close-out) dan analisis akar masalah mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Umpan balik pasca-perbaikan (close-out) dan analisis akar masalah secara sah dan terukur (Buku 24; ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Wajib isi kode kerusakan aktual (mis. baut kendor, oksidasi, isolator retak) saat menutup WO dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Umpan balik pasca-perbaikan (close-out) dan analisis akar masalah selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Wajib isi kode kerusakan aktual (mis. baut kendor, oksidasi, isolator retak) saat menutup WO. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Data umpan balik selama 12 bulan mengungkap bahwa 60% titik panas listrik di area pengemasan berasal dari getaran mesin yang melonggarkan baut non-spring washer. <em>Latihan:</em> Mengapa pencatatan akar masalah saat penutupan WO jauh lebih bernilai daripada sekadar menulis 'sudah dikencangkan'?</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 16.C mengulas umpan balik pasca-perbaikan (close-out) dan analisis akar masalah sebatas praktik PdM pabrik (Buku 24 (Rekayasa Terapan dan Keandalan)), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung analisis keandalan jangka panjang (Buku 24) dan evaluasi ROI (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menutup tiket CMMS hanya dengan status 'selesai' tanpa melampirkan bukti foto perbaikan atau termogram ulang.</p>
  </details>
  <details>
  <summary><h3>D. Penjadwalan pemindaian ulang verifikasi (re-inspection)</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Penjadwalan pemindaian ulang verifikasi (re-inspection) pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Penjadwalan pemindaian ulang verifikasi (re-inspection) (Buku 24; ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah WO perbaikan P1/P2 otomatis memicu tugas verifikasi IR 7–30 hari setelah perbaikan beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: WO perbaikan P1/P2 otomatis memicu tugas verifikasi IR 7–30 hari setelah perbaikan. Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Setelah lug kabel diganti, pemeriksaan ulang memastikan <em>&Delta;T</em> telah turun ke bawah 3 &deg;C pada beban normal. <em>Latihan:</em> Mengapa verifikasi ulang tidak boleh dilakukan pada saat beban motor masih 0%?</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 16.D membatasi diri pada penjadwalan pemindaian ulang verifikasi (re-inspection) untuk pemeliharaan pabrik (Buku 24 (Rekayasa Terapan dan Keandalan)). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus penjaminan mutu mekanik/listrik pada Bab 8 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menganggap perbaikan berhasil permanen tanpa pembuktian ulang suhu saat beban kembali penuh.</p>
  </details>
  <details>
  <summary><h3>E. Dasbor KPI integrasi CMMS–Termografi</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Dasbor KPI integrasi CMMS–Termografi mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Dasbor KPI integrasi CMMS–Termografi (Buku 24; ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan KPI inti: % kepatuhan jadwal rute, % WO selesai tepat waktu, rasio temuan terkonfirmasi benar (hit rate) dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Dasbor KPI integrasi CMMS–Termografi merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: KPI inti: % kepatuhan jadwal rute, % WO selesai tepat waktu, rasio temuan terkonfirmasi benar (hit rate). Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Target kepatuhan jadwal &ge;95% dan penyelesaian WO P1 tepat waktu 100% memastikan disiplin operasional program tetap terjaga. <em>Latihan:</em> Hitung tingkat kepatuhan rute bila 76 dari 80 aset terjadwal bulan ini selesai dipindai.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 16.E khusus menangani aplikasi lapangan dasbor KPI integrasi CMMS–termografi sesuai Buku 24 (Rekayasa Terapan dan Keandalan), tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan operasional harian CMMS dengan pelaporan manajemen pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menilai keberhasilan program hanya dari banyaknya jumlah foto anomali yang ditemukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Manajemen Mutu, Prosedur Operasi Standar, dan Audit Program</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan program termografi berjalan konsisten antar inspektor dan antar tahun melalui SOP tertulis, kalibrasi instrumen, dan audit internal berkala.</p>
  <details>
  <summary><h3>A. Penyusunan prosedur operasi standar (SOP) termografi</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Penyusunan prosedur operasi standar (SOP) termografi sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Penyusunan prosedur operasi standar (SOP) termografi (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Struktur SOP: ruang lingkup, kualifikasi, keselamatan, parameter kamera, kriteria &Delta;<em>T</em>, pelaporan serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: Struktur SOP: ruang lingkup, kualifikasi, keselamatan, parameter kamera, kriteria &Delta;<em>T</em>, pelaporan. Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> SOP yang jelas memastikan jika inspektor utama sedang cuti, penggantinya tetap menggunakan metode reflektor dan aturan penamaan file yang persis sama. <em>Latihan:</em> Sebutkan tiga elemen kunci yang membedakan SOP operasional siap pakai dari sekadar ringkasan teori.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 17.A mengulas penyusunan prosedur operasi standar (SOP) termografi sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada kerangka kerja prosedur umum ISO 18434-1:2008.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membiarkan setiap inspektor menetapkan ambang suhu dan format laporan sesuai selera masing-masing.</p>
  </details>
  <details>
  <summary><h3>B. Pengelolaan kalibrasi kamera dan uji verifikasi berkala</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Pengelolaan kalibrasi kamera dan uji verifikasi berkala dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Pengelolaan kalibrasi kamera dan uji verifikasi berkala (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Catatan sertifikat kalibrasi tahunan + uji cek mandiri bulanan pada benda referensi stabil secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Pengelolaan kalibrasi kamera dan uji verifikasi berkala dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: Catatan sertifikat kalibrasi tahunan + uji cek mandiri bulanan pada benda referensi stabil. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Uji cek bulanan sederhana menggunakan permukaan air es (0 &deg;C) atau target hitam suhu stabil membantu mendeteksi penyimpangan dini sebelum jadwal kalibrasi tahunan. <em>Latihan:</em> Apa tindakan wajib bila kamera menunjukkan penyimpangan pembacaan +5 &deg;C saat uji verifikasi?</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 17.B membatasi diri pada pengelolaan kalibrasi kamera dan uji verifikasi berkala untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keabsahan data pada laporan hukum/asuransi maupun keputusan pemeliharaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari tetap memakai kamera yang pernah terjatuh tanpa melakukan pengecekan ulang akurasi suhu.</p>
  </details>
  <details>
  <summary><h3>C. Pembinaan kompetensi dan jalur sertifikasi personel</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Pembinaan kompetensi dan jalur sertifikasi personel sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Pembinaan kompetensi dan jalur sertifikasi personel secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Rencana pengembangan berjenjang: Kat. I &rarr; Kat. II &rarr; Kat. III sesuai ISO 18436-7:2014 serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Pembinaan kompetensi dan jalur sertifikasi personel merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: Rencana pengembangan berjenjang: Kat. I &rarr; Kat. II &rarr; Kat. III sesuai ISO 18436-7:2014. Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Perusahaan menjadwalkan pendampingan lapangan bagi teknisi Kat. I bersama insinyur Kat. II agar jam pengalaman dan keterampilan analisis meningkat terukur. <em>Latihan:</em> Mengapa sertifikasi perlu disertai catatan pengalaman lapangan aktif yang terdokumentasi?</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 17.C khusus menangani aplikasi lapangan pembinaan kompetensi dan jalur sertifikasi personel sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat kualifikasi pada Bab 1 dengan tata kelola mutu.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengandalkan satu orang inspektor saja tanpa rencana suksesi atau cadangan personel tersertifikasi.</p>
  </details>
  <details>
  <summary><h3>D. Audit internal berkala dan tindakan perbaikan berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Simpan arsip Audit internal berkala dan tindakan perbaikan berkelanjutan dalam direktori riwayat peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Audit internal berkala dan tindakan perbaikan berkelanjutan secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Isi subbab menekankan cara membaca Checklist audit: akurasi metadata, kesesuaian emisivitas, kepatuhan K3, penutupan WO CMMS secara cermat di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Audit internal berkala dan tindakan perbaikan berkelanjutan mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci: Checklist audit: akurasi metadata, kesesuaian emisivitas, kepatuhan K3, penutupan WO CMMS. Pastikan beban stabil sebelum mencatat angka lalu cocokkan terhadap batas kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Audit semesteran atas 10 sampel laporan acak dapat menemukan kebiasaan lupa mencatat arus beban pada inspeksi panel. <em>Latihan:</em> Rancang empat pertanyaan audit cepat untuk menilai mutu pelaksanaan rute termografi pabrik.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 17.D hanya mencakup prosedur terapan audit internal berkala dan tindakan perbaikan berkelanjutan (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga standar program sejalan dengan ISO 18434-1:2008.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menunggu terjadinya kegagalan fatal peralatan baru mengevaluasi kualitas program inspeksi.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen perubahan (MOC) saat menambah aset atau proses baru</h3></summary>
  <p><strong>Catatan:</strong> Validasi kelengkapan data Manajemen perubahan (MOC) saat menambah aset atau proses baru sebelum penutupan laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan data valid dan keputusan praktis untuk Manajemen perubahan (MOC) saat menambah aset atau proses baru (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Fokus materi tertuju pada Setiap perubahan kapasitas panel, jenis motor, atau isolasi memicu pembaruan rute &amp; baseline serta implikasi langsungnya bagi operasi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atribut pencatatan Manajemen perubahan (MOC) saat menambah aset atau proses baru meliputi tanggal, lokasi fisik, dan status kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur: Setiap perubahan kapasitas panel, jenis motor, atau isolasi memicu pembaruan rute &amp; baseline. Uji ulang bila ditemukan deviasi besar sebelum menerbitkan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Ketika lini pengemasan baru dipasang, tim CMMS dan termografi meninjau daftar aset kritis agar rute inspeksi dan baseline diperbarui sebelum serah terima akhir. <em>Latihan:</em> Mengapa survei termografi penerimaan (<em>commissioning scan</em>) sangat disarankan sebelum masa garansi instalasi berakhir?</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 17.E dibatasi pada evaluasi kondisi manajemen perubahan (MOC) saat menambah aset atau proses baru berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan siklus baseline pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membiarkan aset baru beroperasi bertahun-tahun tanpa dimasukkan ke dalam cakupan rute.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Evaluasi Ekonomi, Penghematan Energi, dan ROI Program</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu insinyur keandalan membuktikan nilai finansial program termografi kepada manajemen menggunakan perhitungan biaya henti yang dicegah dan penghematan energi.</p>
  <details>
  <summary><h3>A. Menghitung nilai biaya henti produksi yang dicegah (cost avoidance)</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Menghitung nilai biaya henti produksi yang dicegah (cost avoidance) pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Menghitung nilai biaya henti produksi yang dicegah (cost avoidance) terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Biaya dicegah = (Waktu henti estimasi &times; Nilai produksi/jam) + Biaya perbaikan darurat &minus; Biaya terencana dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Menghitung nilai biaya henti produksi yang dicegah (cost avoidance) merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: Biaya dicegah = (Waktu henti estimasi &times; Nilai produksi/jam) + Biaya perbaikan darurat &minus; Biaya terencana. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Mendeteksi sambungan busbar P1 sebelum meledak mencegah henti lini 12 jam senilai Rp450.000.000 dibanding perbaikan terencana saat akhir pekan senilai Rp15.000.000. <em>Latihan:</em> Hitung penghematan bersih bila satu deteksi dini bantalan kritis menghindari 8 jam henti bernilai Rp30.000.000/jam dengan biaya penggantian terencana Rp25.000.000 (asumsi biaya darurat Rp80.000.000).</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 18.A khusus menangani aplikasi lapangan menghitung nilai biaya henti produksi yang dicegah (cost avoidance) sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Angka estimasi berasal dari data riwayat penutupan WO di CMMS (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membesar-besarkan klaim biaya henti untuk setiap temuan kecil P4 tanpa dasar data produksi nyata.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung penghematan energi dari isolasi dan steam trap</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Menghitung penghematan energi dari isolasi dan steam trap bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Menghitung penghematan energi dari isolasi dan steam trap (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Penghematan tahunan = <em>Q</em><sub>rugi,cegah</sub> [kW] &times; <em>t</em><sub>operasi</sub> [jam/th] &times; tarif energi [Rp/kWh] agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Menghitung penghematan energi dari isolasi dan steam trap mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Penghematan tahunan = <em>Q</em><sub>rugi,cegah</sub> [kW] &times; <em>t</em><sub>operasi</sub> [jam/th] &times; tarif energi [Rp/kWh]. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Memperbaiki 4 perangkap uap bocor masing-masing 8,25 kW selama 8.000 jam/tahun pada asumsi biaya uap setara Rp600/kWh menyelamatkan sekitar Rp158.400.000 per tahun. <em>Latihan:</em> Hitung penghematan tahunan bila perbaikan isolasi refraktori menurunkan rugi panas 40 kW selama 7.500 jam operasi pada biaya energi Rp500/kWh.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 18.B hanya mencakup prosedur terapan menghitung penghematan energi dari isolasi dan steam trap (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai hasil kuantitatif dari Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menggunakan nilai tarif listrik puncak secara keliru untuk menghitung biaya uap boiler berbahan bakar batubara.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Return on Investment (ROI) dan masa balik modal</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Perhitungan Return on Investment (ROI) dan masa balik modal pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Perhitungan Return on Investment (ROI) dan masa balik modal (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme ROI = [(Manfaat total &minus; Biaya program) / Biaya program] &times; 100% dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ROI = Return on Investment (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: ROI = [(Manfaat total &minus; Biaya program) / Biaya program] &times; 100%. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dengan manfaat terverifikasi Rp570.000.000 (henti dicegah Rp450.000.000 + energi Rp120.000.000) dan biaya program Rp180.000.000/tahun, diperoleh ROI = 216,7% dengan masa balik modal sekitar 3,8 bulan. <em>Latihan:</em> Hitung ROI program bila biaya tahunan Rp200.000.000 (alat, pelatihan, jasa) dan total manfaat terverifikasi Rp500.000.000.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 18.C dibatasi pada evaluasi kondisi perhitungan return on investment (ROI) dan masa balik modal berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan justifikasi bisnis objektif untuk peningkatan kamera atau penambahan tenaga inspektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan biaya pelatihan, kalibrasi, dan jam kerja inspektor saat menghitung total biaya program.</p>
  </details>
  <details>
  <summary><h3>D. Keputusan melakukan sendiri (in-house) vs jasa pihak ketiga</h3></summary>
  <p><strong>Catatan:</strong> Catat hasil Keputusan melakukan sendiri (in-house) vs jasa pihak ketiga bersama tanggal dan kode aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Keputusan melakukan sendiri (in-house) vs jasa pihak ketiga secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Topik ini meninjau peran Bandingkan biaya tetap tahunan in-house (depresiasi alat + kalibrasi + gaji + pelatihan) vs tarif kontrak per rute agar tindakan perawatan tetap tepat sasaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan komponen Keputusan melakukan sendiri (in-house) vs jasa pihak ketiga selaras dengan hierarki kode aset pada sistem kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria: Bandingkan biaya tetap tahunan in-house (depresiasi alat + kalibrasi + gaji + pelatihan) vs tarif kontrak per rute. Gunakan nilai pembanding yang setara agar keputusan tetap objektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pabrik kecil dengan hanya 1–2 inspeksi setahun sering lebih ekonomis menggunakan jasa pihak ketiga bersertifikasi; pabrik besar beraset kritis padat unggul dengan tim in-house. <em>Latihan:</em> Sebutkan dua faktor non-finansial yang perlu dipertimbangkan dalam memilih antara tim internal dan kontraktor.</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 18.D mengulas keputusan melakukan sendiri (in-house) vs jasa pihak ketiga sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan analisis kebutuhan jam rute pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari membeli kamera mahal tanpa mengalokasikan waktu rutin teknisi untuk menjalankannya.</p>
  </details>
  <details>
  <summary><h3>E. Penyajian laporan nilai tambah tahunan untuk manajemen</h3></summary>
  <p><strong>Catatan:</strong> Tinjau kembali angka Penyajian laporan nilai tambah tahunan untuk manajemen pada pemeriksaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengoperasikan Penyajian laporan nilai tambah tahunan untuk manajemen secara sah dan terukur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Pembahasan menyoroti mekanisme Struktur ringkas: grafik tren temuan P1/P2 turun, ketersediaan aset naik, total penghematan tervalidasi dan syarat validitas datanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format identitas Penyajian laporan nilai tambah tahunan untuk manajemen dijaga seragam lintas regu shift agar mudah dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter: Struktur ringkas: grafik tren temuan P1/P2 turun, ketersediaan aset naik, total penghematan tervalidasi. Kumpulkan data lapangan seragam lalu evaluasi selisih terhadap kondisi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Penurunan jumlah temuan P1 dari 18 kejadian di tahun pertama menjadi 4 kejadian di tahun ketiga menjadi bukti nyata membaiknya kualitas perawatan dasar. <em>Latihan:</em> Jelaskan mengapa menurunnya jumlah temuan kritis P1 justru menandakan keberhasilan program jangka panjang.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 18.E membatasi diri pada penyajian laporan nilai tambah tahunan untuk manajemen untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan indikator CMMS pada Bab 16 dengan tujuan strategis pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menerima anggapan keliru bahwa sedikitnya temuan baru berarti inspektor bekerja kurang teliti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu: Dari Temuan Lapangan hingga Penutupan CMMS</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh konsep dalam buku ini melalui skenario ujung ke ujung di pabrik industri agar pembaca dapat meniru alur kerja lengkap secara mandiri.</p>
  <details>
  <summary><h3>A. Kasus 1: Sambungan fasa R panel distribusi induk (P1)</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Kasus 1: Sambungan fasa R panel distribusi induk (P1) pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan pembacaan dan interpretasi Kasus 1: Sambungan fasa R panel distribusi induk (P1) (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Data: <em>T</em><sub>R</sub> = 98 &deg;C, <em>T</em><sub>S</sub> = 46 &deg;C, <em>T</em><sub>amb</sub> = 32 &deg;C, arus 240 A/400 A (<em>n</em> = 2,0) beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K); <em>T</em><sub>amb</sub> = suhu udara sekitar (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Data: <em>T</em><sub>R</sub> = 98 &deg;C, <em>T</em><sub>S</sub> = 46 &deg;C, <em>T</em><sub>amb</sub> = 32 &deg;C, arus 240 A/400 A (<em>n</em> = 2,0). Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Terukur <em>&Delta;T</em><sub>komp</sub> = 52 &deg;C dan <em>&Delta;T</em><sub>amb</sub> = 66 &deg;C (Prioritas 1 menurut NETA MTS-2023 Tabel 100.18). Proyeksi beban penuh melampaui 140 &deg;C; WO darurat dibuka dan verifikasi ulang 14 hari pasca-perbaikan mencatat <em>&Delta;T</em><sub>komp</sub> turun menjadi 2 &deg;C. <em>Latihan:</em> Susun urutan lima langkah respons cepat sejak gambar terekam di kamera hingga tiket CMMS ditutup.</p>
  <h4>Batas cakupan</h4>
  <p>Cakupan 19.A dibatasi pada evaluasi kondisi kasus 1: sambungan fasa r panel distribusi induk (p1) berdasarkan ISO 18434-1:2008; topik desain perangkat keras kamera tetap berada di rumpun Sensor dan Aktuator.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 4 (K3), Bab 5 (emisivitas), Bab 6 (NETA &amp; beban), Bab 8 (panel), Bab 15–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menunda perbaikan sambungan P1 hingga jadwal shutdown tahunan 6 bulan mendatang.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Motor pompa pendingin setelah pelumasan rutin</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Kasus 2: Motor pompa pendingin setelah pelumasan rutin mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kesesuaian kondisi aktual Kasus 2: Motor pompa pendingin setelah pelumasan rutin terhadap batas kerja (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Data: baseline NDE 50 &deg;C, pasca-pelumasan 73 &deg;C (<em>&Delta;T</em> = +23 &deg;C), ambien tetap 30 &deg;C dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&Delta;<em>T</em> = selisih suhu target terhadap pembanding atau ambien (&deg;C atau K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Data: baseline NDE 50 &deg;C, pasca-pelumasan 73 &deg;C (<em>&Delta;T</em> = +23 &deg;C), ambien tetap 30 &deg;C. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Analisis riwayat CMMS mengungkap pompa baru diberi gemuk 4 jam sebelumnya; pelepasan sumbat buang dan pemantauan ulang 6 jam kemudian menurunkan suhu ke 53 &deg;C, mengonfirmasi kasus over-greasing. <em>Latihan:</em> Apa data CMMS tambahan yang langsung mengarah pada dugaan over-greasing dibanding kerusakan bantalan?</p>
  <h4>Batas cakupan</h4>
  <p>Bagian 19.B mengulas kasus 2: motor pompa pendingin setelah pelumasan rutin sebatas praktik PdM pabrik (ISO 18434-1:2008), mengecualikan sertifikasi bangunan resmi serta konstruksi komponen listrik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 10 (motor/bantalan) dan Bab 16 (riwayat WO).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari menghentikan produksi dan membongkar bantalan sehat tanpa mengecek riwayat pelumasan terbaru.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Hot spot lokal pada dinding cangkang tanur</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Kasus 3: Hot spot lokal pada dinding cangkang tanur pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyimpangan operasional pada Kasus 3: Hot spot lokal pada dinding cangkang tanur (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Data: area 0,6 m<sup>2</sup>, <em>T</em><sub>surf</sub> = 245 &deg;C vs normal 90 &deg;C, <em>&varepsilon;</em> = 0,90, ambien 30 &deg;C beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>&varepsilon;</em> = emisivitas permukaan (0&ndash;1, tanpa dimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Data: area 0,6 m<sup>2</sup>, <em>T</em><sub>surf</sub> = 245 &deg;C vs normal 90 &deg;C, <em>&varepsilon;</em> = 0,90, ambien 30 &deg;C. Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Pemindaian ulang bulanan mencatat pertumbuhan area menjadi 0,85 m<sup>2</sup>; tim menandai area luar dengan cat tahan panas dan menyiapkan pendinginan lokal sementara hingga shutdown terencana 4 minggu lagi. <em>Latihan:</em> Sebutkan informasi kunci yang harus dikirim ke tim pengadaan refraktori berdasarkan termogram ini.</p>
  <h4>Batas cakupan</h4>
  <p>Bahasan 19.C membatasi diri pada kasus 3: hot spot lokal pada dinding cangkang tanur untuk pemeliharaan pabrik (ISO 18434-1:2008). Di luar bahasan: perancangan sensor kamera dan rekayasa daya listrik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 12 (refraktori) dan Bab 18 (perencanaan shutdown).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengabaikan pemindaian ulang rutin ketika suhu puncak tidak naik padahal luas area hot spot membesar.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Survei kebocoran steam trap jalur utilitas</h3></summary>
  <p><strong>Catatan:</strong> Pastikan bukti Kasus 4: Survei kebocoran steam trap jalur utilitas mudah ditelusuri tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai dasar teknis serta evaluasi lapangan Kasus 4: Survei kebocoran steam trap jalur utilitas (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Bagian ini merinci hubungan Data: 30 unit diperiksa; 4 gagal terbuka (bocor), 2 gagal tertutup (dingin), 24 normal dalam mendeteksi anomali sejak dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Singkatan pada Kasus 4: Survei kebocoran steam trap jalur utilitas merujuk daftar istilah umum pemeliharaan prediktif industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dasar hitung: Data: 30 unit diperiksa; 4 gagal terbuka (bocor), 2 gagal tertutup (dingin), 24 normal. Dokumentasikan nilai masukan, hasil antara, dan status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Hasil termografi dikonfirmasi dengan ultrasonik; penggantian 4 perangkap bocor menekan kehilangan energi lebih dari 30 kW dan memperbaiki pengeringan proses. <em>Latihan:</em> Hitung persentase tingkat kegagalan total (terbuka + tertutup) pada survei 30 steam trap tersebut.</p>
  <h4>Batas cakupan</h4>
  <p>Lingkup 19.D khusus menangani aplikasi lapangan kasus 4: survei kebocoran steam trap jalur utilitas sesuai ISO 18434-1:2008, tidak menyentuh desain optik sensor maupun audit termografi gedung resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 13 (steam trap) dan Bab 18 (penghematan energi).</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari mengganti seluruh 30 perangkap uap sekaligus tanpa memilah unit yang benar-benar rusak.</p>
  </details>
  <details>
  <summary><h3>E. Rencana 90 hari memulai program termografi pabrik baru</h3></summary>
  <p><strong>Catatan:</strong> Lampirkan ringkasan Rencana 90 hari memulai program termografi pabrik baru pada tiket kerja terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah verifikasi pada Rencana 90 hari memulai program termografi pabrik baru secara konsisten (ISO 18434-1:2008).</p>
  <h4>Poin bahasan</h4>
  <p>Uraian membedah Hari 1–30: inventaris aset kritis &amp; SOP; Hari 31–60: rute baseline; Hari 61–90: integrasi CMMS &amp; laporan perdana beserta kaitannya terhadap keandalan harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah Rencana 90 hari memulai program termografi pabrik baru mengikuti penamaan baku di unit perawatan pabrik tanpa satuan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Acuan: Hari 1–30: inventaris aset kritis &amp; SOP; Hari 31–60: rute baseline; Hari 61–90: integrasi CMMS &amp; laporan perdana. Susun substitusi nilai dalam satuan SI dan periksa kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><em>Contoh:</em> Dalam 90 hari pertama, pabrik menengah menyelesaikan pemindaian baseline 120 aset Kelas A, menerbitkan SOP resmi, dan mencatat 3 penghematan awal terverifikasi untuk laporan manajemen. <em>Latihan:</em> Sesuaikan urutan rencana 90 hari tersebut bila pabrik belum memiliki kamera IR sendiri dan baru memulai dengan kontraktor.</p>
  <h4>Batas cakupan</h4>
  <p>Fokus 19.E hanya mencakup prosedur terapan rencana 90 hari memulai program termografi pabrik baru (ISO 18434-1:2008). Teori rangkaian tenaga rinci (bidang 04 KELISTRIKAN) tidak dibahas ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup operasional yang menyatukan seluruh isi Buku 35.</p>
  <h4>Kesalahan umum</h4>
  <p>Hindari melompat langsung membeli peralatan tanpa menyusun peta aset kritis dan prosedur tindak lanjut CMMS.</p>
  </details>
</details>
