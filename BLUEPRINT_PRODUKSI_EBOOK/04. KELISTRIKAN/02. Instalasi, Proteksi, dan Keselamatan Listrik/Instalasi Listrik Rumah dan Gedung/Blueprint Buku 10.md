<h1>MCB dan Miniature Circuit Breaker: Pemilihan dan Koordinasi</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> MCB type B/C/D; breaking capacity; koordinasi selektif dengan kabel; arus nominal In; karakteristik trip. TIDAK membahas MCCB (dibahas di Buku 14, rumpun Instalasi Listrik Rumah dan Gedung)</p>

<p><strong>Ringkasan Struktur:</strong> 19 bab, 100 subbab (variasi jumlah subbab per bab: 5–6 subbab). Setiap subbab memuat 8 label Brief berurutan lengkap dengan penanda <em>Sumber:</em> pada <em>Poin bahasan</em>, contoh terhitung berangka nyata, serta latihan spesifik unik.</p>

<h2>Daftar Sumber Utama</h2>
<ul>
  <li><strong>SNI IEC 60898-1:2009 / IEC 60898-1</strong> — Lengkapan listrik: Pemutus sirkit untuk proteksi arus lebih pada instalasi rumah tangga dan sejenisnya (Bagian 1: operasi AC; kurva B/C/D, Icn, Ics, kelas pembatasan energi).</li>
  <li><strong>Permen ESDM No. 2 Tahun 2018</strong> — Pemberlakuan Wajib Standar Nasional Indonesia di Bidang Ketenagalistrikan (termasuk SNI IEC 60898-1:2009 untuk MCB). URL: <a href="https://jdih.esdm.go.id/dokumen/download?id=Permen+ESDM+Nomor+2+Tahun+2018.pdf">https://jdih.esdm.go.id/dokumen/download?id=Permen+ESDM+Nomor+2+Tahun+2018.pdf</a></li>
  <li><strong>SNI 0225:2011 (PUIL 2011)</strong> — Persyaratan Umum Instalasi Listrik 2011 (proteksi arus lebih, koordinasi Ib ≤ In ≤ Iz, I2 ≤ 1,45·Iz, persamaan adiabatik I²t ≤ k²S², pemutusan otomatis &amp; Zs). URL: <a href="https://atlas.awh.co.id/awhp003/sgt/29/uploads/media_upload_1660019527c1d8baa9667b2a68d878ed2ae19d9027.pdf">https://atlas.awh.co.id/awhp003/sgt/29/uploads/media_upload_1660019527c1d8baa9667b2a68d878ed2ae19d9027.pdf</a></li>
  <li><strong>Panduan Keselamatan dan Pemasangan Instalasi Listrik Voltase Rendah (Ditjen Gatrik ESDM)</strong>. URL: <a href="https://gatrik.esdm.go.id/gatrik/gatrik-api//storage/migrasi/download_index/files/c0cdc-buku-puil-keselamatan-dan-pemasangan-instalasi-listrik-voltase-rendah.pdf">https://gatrik.esdm.go.id/gatrik/gatrik-api//storage/migrasi/download_index/files/c0cdc-buku-puil-keselamatan-dan-pemasangan-instalasi-listrik-voltase-rendah.pdf</a></li>
  <li><strong>IEC 60947-2</strong> — Pembanding konteks industri (Icu/Ics, batas ruang lingkup terhadap MCB; tanpa membahas konstruksi MCCB yang dialokasikan ke Buku 14).</li>
</ul>

<details>
<summary><h2>Bab 1: Peran MCB dan Kerangka Regulasi Proteksi Arus Lebih</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan fungsi MCB pada instalasi tegangan rendah rumah dan gedung, kewajiban SNI produk, serta batas antara standar domestik dan industri.</p>
  <details>
  <summary><h3>A. Fungsi ganda MCB terhadap beban lebih dan hubung singkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan mekanisme pengamanan termal untuk beban lebih kontinu dan pengamanan magnetik untuk arus hubung singkat. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mekanisme pengamanan termal untuk beban lebih kontinu dan pengamanan magnetik untuk arus hubung singkat.</p>
  <h4>Poin bahasan</h4>
  <p>MCB melindungi kabel dari panas berlebih akibat arus di atas KHA sekaligus memutus arus gangguan tinggi dalam milidetik sebelum isolasi meleleh. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban lebih (overload), hubung singkat (short circuit), In (arus nominal, A), I_k (arus hubung singkat, A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan proteksi: 1) identifikasi sumber arus lebih (beban lebih vs gangguan fasa-netral/fasa-bumi); 2) pastikan MCB memutus jalur fasa aktif; 3) verifikasi kesesuaian In terhadap KHA kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sirkit pemanas 2.300 W (10 A) ditarik bersamaan dengan beban tambahan hingga 14 A pada MCB C10 (1,4×In) akan memicu trip termal dalam hitungan menit, sedangkan hubung singkat 1.500 A memicu trip magnetik &lt;10 ms. Latihan 1.A: Sebuah sirkit lampu berpelindung MCB C6 mengalami arus 9 A akibat beban tambahan selama beberapa menit; tentukan mekanisme pelepas mana (termal atau magnetik) yang bekerja dan alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fungsi proteksi MCB AC tegangan rendah; tidak membahas MCCB industri (Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual untuk seluruh pembahasan kurva dan koordinasi di Bab 2–19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap MCB berfungsi mencegah sengatan listrik kejut bumi langsung seperti RCD/RCCB.</p>
  </details>
  <details>
  <summary><h3>B. Kewajiban SNI IEC 60898-1 berdasarkan Permen ESDM No. 2 Tahun 2018</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi ketentuan wajib sertifikasi SNI untuk MCB rumah tangga dan sejenisnya di Indonesia. Acuan utama: Permen ESDM No. 2 Tahun 2018 &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi ketentuan wajib sertifikasi SNI untuk MCB rumah tangga dan sejenisnya di Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Permen ESDM No. 2 Tahun 2018 memberlakukan SNI IEC 60898-1:2009 secara wajib bagi MCB operasi arus bolak-balik yang beredar di pasar nasional. Sumber: Permen ESDM No. 2 Tahun 2018 &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SNI IEC 60898-1:2009, SPPT SNI, Tanda SNI, tegangan pengenal Ue (230/400 V~), frekuensi 50 Hz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi legalitas produk: 1) periksa embos tanda SNI pada bodi; 2) cocokkan nomor sertifikat terhadap katalog pabrikan; 3) pastikan rating Ue dan frekuensi sesuai jaringan PLN 50 Hz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengadaan 24 unit MCB untuk PHB rumah tinggal wajib mencantumkan tanda SNI IEC 60898-1:2009 dan rating 230/400 V~ 50 Hz sebelum dapat dipasang dan lolos SLO. Latihan 1.B: Tiga buah kotak MCB dari merek berbeda tiba di proyek: satu bertanda SNI IEC 60898-1, satu hanya bertanda CE tanpa SNI, dan satu tanpa label standar; tentukan unit mana yang wajib ditolak beserta dasar regulasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada regulasi produk MCB AC tegangan rendah di Indonesia.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan kepatuhan produk pada Buku 09 untuk aksesori instalasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang MCB impor tanpa tanda SNI hanya karena harga lebih murah dan mencantumkan angka 6000.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan ruang lingkup IEC 60898-1 dan IEC 60947-2</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan aplikasi domestik yang dioperasikan orang awam dan aplikasi industri yang ditangani personel terlatih. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; IEC 60947-2 (pembanding industri; tanpa pembahasan MCCB).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan aplikasi domestik yang dioperasikan orang awam dan aplikasi industri yang ditangani personel terlatih.</p>
  <h4>Poin bahasan</h4>
  <p>IEC 60898-1 menetapkan kurva B/C/D dan Icn untuk instalasi domestik hingga 125 A; IEC 60947-2 menetapkan Icu/Ics dan kurva K/Z untuk lingkungan industri tanpa menggantikan fungsi buku MCCB. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; IEC 60947-2 (pembanding industri; tanpa pembahasan MCCB).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Icn (kapasitas pemutusan domestik), Icu (kapasitas pemutusan ultimit industri), Ics (kapasitas pemutusan layanan), orang awam vs personel terlatih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Seleksi standar: 1) tentukan klasifikasi pengguna panel (domestik vs industri); 2) periksa kebutuhan Ics/Icu jika panel berada dekat trafo distribusi; 3) pastikan datasheet resmi bila produk berlabel ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB C16 6 kA IEC 60898-1 cocok untuk PHB rumah daya 2.200 VA dengan arus hubung singkat prospektif 1,5 kA, sedangkan panel kontrol pabrik di dekat trafo membutuhkan verifikasi Icu berdasarkan IEC 60947-2. Latihan 1.C: Bandingkan kecukupan data nameplate MCB berlabel 'C20 6000 IEC 60898-1' dengan MCB berlabel 'C20 Icu=10kA IEC 60947-2' saat dipilih untuk papan hubung bagi rumah tinggal biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan standar pada level MCB; pembahasan konstruksi dan trip unit MCCB berada di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pembacaan kode nameplate pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan angka Icn 6 kA pada IEC 60898-1 secara langsung dengan Icu 6 kA pada IEC 60947-2 tanpa memeriksa kondisi pengujian.</p>
  </details>
  <details>
  <summary><h3>D. Posisi MCB dalam sistem pembagian daya PLN ke instalasi pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan hubungan antara MCB pembatas di kWh meter PLN dan MCB pengaman grup di PHB pelanggan. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan antara MCB pembatas di kWh meter PLN dan MCB pengaman grup di PHB pelanggan.</p>
  <h4>Poin bahasan</h4>
  <p>MCB pada kWh meter berperan sebagai pembatas daya kontrak PLN (mis. 4 A, 6 A, 10 A, 16 A), sedangkan MCB di dalam PHB membagi sirkit akhir dan melokalisasi gangguan. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya kontrak (VA), I_PLN (arus pembatas kWh meter), PHB (Papan Hubung Bagi), sirkit akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung arus pembatas kontrak: I_PLN = S / U_n (1 fasa: 220/230 V), lalu pastikan seluruh grup dalam PHB terkelola di bawah batas daya total kontrak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelanggan 1 fasa daya 2.200 VA memiliki MCB pembatas PLN CL10 (10 A × 220 V = 2.200 VA), sementara di PHB dalam rumah dibagi menjadi 1 grup lampu C6 dan 2 grup stopkontak C10. Latihan 1.D: Hitung rating arus nominal MCB pembatas PLN yang umumnya dipasang pada pelanggan 1 fasa 1.300 VA dan 3.500 VA pada tegangan nominal 220 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas instalasi 1 fasa dan 3 fasa tegangan rendah; tidak membahas proteksi jaringan tegangan menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan gambar diagram satu garis Buku 08 dengan pemilihan perangkat di buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang MCB utama di PHB jauh lebih besar dari MCB kWh meter dengan harapan daya rumah otomatis bertambah.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan MCB terhadap proteksi tegangan kejut dan surja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan jenis gangguan yang tidak dapat ditangani oleh MCB murni tanpa perangkat pendamping. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan jenis gangguan yang tidak dapat ditangani oleh MCB murni tanpa perangkat pendamping.</p>
  <h4>Poin bahasan</h4>
  <p>MCB tidak mendeteksi arus bocor bumi kecil (30 mA), tegangan lebih transien petir, maupun busur seri lemah berarus di bawah kurva trip termalnya. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus bocor IΔn (mA), SPD (Surge Protective Device), RCCB/RCBO, AFDD (Arc Fault Detection Device).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit proteksi berlapis: 1) tetapkan MCB untuk arus lebih; 2) tambahkan RCD/RCCB 30 mA untuk proteksi sentuh tidak langsung/tambahan; 3) pertimbangkan SPD di PHB utama untuk risiko petir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kebocoran 45 mA pada casing mesin cuci tidak akan memutus MCB C16 (karena hanya 0,28% dari In), namun membahayakan manusia sehingga wajib diproteksi RCD 30 mA. Latihan 1.E: Seorang penghuni mengalami sengatan ringan dari bodi kulkas sementara MCB C16 tidak trip; jelaskan mengapa MCB tidak bereaksi dan perangkat tambahan apa yang wajib dipasang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan internal RCD atau SPD secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem proteksi menyeluruh dengan Buku 11 (pentanahan/RCD).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap MCB 6 A sudah cukup aman untuk stopkontak kamar mandi tanpa RCD 30 mA.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan buku terhadap MCCB dan pemutus daya besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menegaskan batas arus dan konstruksi yang memisahkan MCB dengan MCCB agar tidak terjadi salah aplikasi. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; IEC 60947-2 (pembanding industri; tanpa pembahasan MCCB).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan batas arus dan konstruksi yang memisahkan MCB dengan MCCB agar tidak terjadi salah aplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>MCB umumnya memiliki rangka terintegrasi tetap hingga 125 A dengan kurva B/C/D tetap, sedangkan MCCB memiliki rangka cetak lebih besar, setting trip yang dapat disetel, dan Icu tinggi. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; IEC 60947-2 (pembanding industri; tanpa pembahasan MCCB).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MCB (Miniature Circuit Breaker), MCCB (Molded Case Circuit Breaker), In tetap vs dapat disetel (Ir, Im).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan batas pilihan: 1) cek kebutuhan arus kontinu &gt;100–125 A; 2) cek kebutuhan setelan tunda waktu (short-time delay); 3) alihkan ke referensi MCCB bila melampaui kapasitas MCB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk beban cabang rumah 32 A dengan Isc 3 kA digunakan MCB C32 6 kA; untuk panel induk gedung dengan beban 250 A dan Isc 25 kA wajib menggunakan MCCB (dibahas terpisah di Buku 14). Latihan 1.F: Identifikasi apakah beban feeder pompa utama 160 A dengan arus hubung singkat 18 kA tepat dilindungi MCB IEC 60898-1 atau harus dialihkan ke MCCB.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menetapkan batas pemilihan; detail MCCB dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi pembagian materi antar-buku dalam rumpun Instalasi Listrik Rumah dan Gedung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun paralel dua buah MCB 63 A untuk menggantikan kebutuhan pemutus 125 A tanpa analisis pembagian arus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Anatomi Internal dan Pembacaan Nameplate MCB</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen aktif di dalam MCB dan tata cara membaca setiap kode cetak pada panel depan perangkat secara tepat.</p>
  <details>
  <summary><h3>A. Pelepas termal bimetal untuk proteksi beban lebih</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan prinsip kerja pelengkungan bimetal akibat arus lebih yang berlangsung lama. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja pelengkungan bimetal akibat arus lebih yang berlangsung lama.</p>
  <h4>Poin bahasan</h4>
  <p>Dua logam berbeda koefisien muai termal melengkung saat dipanaskan rugi I²R pada beban lebih kontinu, lalu mendorong mekanisme latch agar kontak membuka. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bimetal, koefisien muai termal, rugi daya Joule P = I²R, suhu referensi kalibrasi 30 °C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis respons termal: 1) ukur arus kerja terhadap In; 2) perhitungkan suhu ruang sekitar panel; 3) amati bahwa waktu trip memendek secara invers terhadap kuadrat rasio arus lebih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada arus 1,45×In, bimetal MCB 16 A menerima daya panas (1,45)² = 2,10 kali panas nominal sehingga wajib membuka kontak dalam waktu kurang dari 1 jam. Latihan 2.A: Hitung perbandingan daya panas internal pada bimetal MCB 20 A saat dialiri arus 26 A (1,3×In) dibandingkan saat dialiri arus nominal 20 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan prinsip kerja mekanis; tidak membahas desain metalurgi paduan logam bimetal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman kurva waktu-arus invers pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bimetal bereaksi seketika saat arus sesaat menyentuh 1,2×In dalam 1 detik.</p>
  </details>
  <details>
  <summary><h3>B. Pelepas magnetik solenoida untuk proteksi hubung singkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan kerja kumparan solenoida dan plunger dalam memutus arus gangguan tinggi secara cepat. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kerja kumparan solenoida dan plunger dalam memutus arus gangguan tinggi secara cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Arus gangguan melampaui ambang kurva B/C/D membangkitkan medan magnet kuat pada solenoida yang mendorong pin plunger memukul tuas mekanis dalam kurang dari 10 ms. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Solenoida, plunger, ambang trip magnetik (Im), waktu pemutusan sesaat (kurang dari 0,1 s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi trip magnetik: 1) bandingkan Isc minimum di ujung sirkit dengan batas atas pita magnetik; 2) pastikan gangguan terdeteksi seketika; 3) periksa bebas macetnya mekanisme trip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB B16 memiliki pita magnetik 3–5×In (48–80 A); arus gangguan hubung singkat 120 A pasti melampaui 80 A sehingga solenoida melepaskan kontak seketika. Latihan 2.B: Tentukan arus gangguan minimum yang menjamin MCB C25 selalu trip secara magnetik seketika berdasarkan batas atas pita kurva C (10×In).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada operasi AC 50/60 Hz; perbedaan ambang DC dibahas terpisah pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pemilihan kurva B, C, dan D pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan arus trip magnetik antara frekuensi 50 Hz dan tegangan DC tanpa faktor koreksi.</p>
  </details>
  <details>
  <summary><h3>C. Ruang pemadam busur api (arc chute) dan mekanisme kontak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguraikan peran lempeng deion (splitter plates) dalam memecah dan mendinginkan busur api saat kontak membuka. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan peran lempeng deion (splitter plates) dalam memecah dan mendinginkan busur api saat kontak membuka.</p>
  <h4>Poin bahasan</h4>
  <p>Saat kontak membuka di bawah arus besar, busur listrik didorong gaya magnetik masuk ke deretan pelat logam arc chute untuk dipecah, didinginkan, dan dipadamkan. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arc chute, pelat splitter, tegangan busur, waktu pemadaman, free-trip mechanism.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan keselamatan kontak: 1) pastikan MCB memiliki fitur trip-free (tetap putus walau tuas ditahan); 2) periksa tidak adanya bekas gosong/jelaga pada ventilasi pembuangan gas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat memutus gangguan 4.500 A pada tegangan 230 V, pelat arc chute menaikkan tegangan busur total melampaui puncak tegangan sumber sehingga busur padam pada perlintasan nol arus berikutnya. Latihan 2.C: Seorang pengguna menahan tuas MCB di posisi ON memakai selotip agar tidak sering trip; jelaskan bagaimana mekanisme trip-free bekerja melindungi instalasi pada kondisi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan fisika plasma busur api tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan batas kapasitas pemutusan Icn pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menahan tuas MCB di posisi ON dapat menghentikan trip internal saat terjadi hubung singkat.</p>
  </details>
  <details>
  <summary><h3>D. Kode nameplate utama: kurva, In, Ue, frekuensi, dan standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca dan menafsirkan secara akurat setiap baris kode standar pada bagian muka MCB. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca dan menafsirkan secara akurat setiap baris kode standar pada bagian muka MCB.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan pembacaan kode: huruf kurva + arus nominal (mis. C16), tegangan kerja (230/400 V~), frekuensi (50 Hz), kapasitas pemutusan (6000), kelas energi (3), dan standar (IEC 60898-1). Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva (B/C/D), In (A), Ue (V~), Icn (angka dalam ampere tanpa huruf kA, mis. 6000), kelas pembatasan energi (3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit nameplate: 1) baca huruf &amp; angka kecil (kurva + In) terlebih dulu, jangan tertukar dengan angka besar Icn; 2) cek simbol ~ untuk AC; 3) verifikasi kesesuaian tanda SNI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penandaan 'C16 / 230-400V~ / 6000 / 3 / IEC 60898-1' berarti MCB kurva C arus nominal 16 A, AC 230/400 V, Icn 6 kA, kelas pembatasan energi 3, standar domestik IEC 60898-1. Latihan 2.D: Uraikan secara lengkap arti teknis dari nameplate MCB berikut: 'B10 / 230V~ / 4500 / 3 / SNI IEC 60898-1'.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguraikan penandaan IEC 60898-1 standar AC.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan wajib sebelum melakukan verifikasi pembelian di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca angka besar '6000' atau '4500' sebagai spesifikasi daya watt atau arus beban nominal.</p>
  </details>
  <details>
  <summary><h3>E. Makna kelas pembatasan energi (Energy Limiting Class 1, 2, 3)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan angka kotak di bawah Icn yang menyatakan seberapa ketat MCB membatasi energi let-through (I²t). Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan angka kotak di bawah Icn yang menyatakan seberapa ketat MCB membatasi energi let-through (I²t).</p>
  <h4>Poin bahasan</h4>
  <p>Kelas 3 memiliki batas I²t let-through paling rendah sehingga memberikan perlindungan termal terbaik bagi isolasi kabel terhadap hubung singkat berenergi tinggi. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi let-through I²t (A²s), Energy Limiting Class (angka 3 dalam kotak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kelas energi: 1) cari angka dalam kotak di bawah simbol 6000/10000; 2) prioritaskan Kelas 3 untuk sirkit kabel kecil 1,5–2,5 mm² di dekat sumber Isc besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB Kelas 3 dengan Icn 6.000 A membatasi energi gangguan melewati kabel jauh di bawah batas ketahanan termal kabel tembaga PVC 1,5 mm² (k²S² = 115² × 1,5² = 29.756 A²s). Latihan 2.E: Bandingkan risiko kerusakan isolasi kabel 1,5 mm² pada sirkit dengan hubung singkat 4 kA antara MCB Kelas 3 dan MCB tanpa pembatasan energi yang memadai.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka nilai I²t spesifik diambil dari datasheet pabrikan sesuai seri produk.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori pembatasan energi dengan koordinasi adiabatik kabel pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira angka '3' dalam kotak di bawah 6000 menyatakan jumlah kutub (3 pole) perangkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Karakteristik Kurva Waktu-Arus (Time-Current Curve)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembacaan grafik log-log waktu terhadap kelipatan arus nominal beserta lima titik uji resmi IEC 60898-1.</p>
  <details>
  <summary><h3>A. Membaca sumbu log-log pada kurva karakteristik MCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menafsirkan sumbu horizontal (kelipatan I/In) dan sumbu vertikal (waktu trip t dalam detik) secara tepat. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan sumbu horizontal (kelipatan I/In) dan sumbu vertikal (waktu trip t dalam detik) secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Sumbu logaritmik memungkinkan tampilan rentang arus sangat lebar (1×In hingga 100×In) dan waktu dari 0,001 detik hingga lebih dari 10.000 detik dalam satu grafik. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I/In (rasio arus terhadap nominal), t (detik), batas kurva dingin (cold) dan panas (hot).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembacaan grafik: 1) hitung rasio I/In; 2) tarik garis vertikal dari rasio tersebut hingga memotong batas bawah dan atas pita; 3) baca rentang waktu trip minimum dan maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MCB C16, arus gangguan 48 A menghasilkan rasio I/In = 48/16 = 3,0 sehingga titik potong berada di area termal dengan waktu trip sekitar 10–40 detik. Latihan 3.A: Tentukan rasio I/In untuk MCB C20 apabila arus beban aktual mencapai 50 A, lalu jelaskan wilayah kurva (termal atau magnetik) tempat titik kerja itu berada.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan kurva referensi suhu ambien 30 °C.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak untuk analisis selektivitas dan koordinasi kabel di Bab 7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca sumbu logaritmik secara linear sehingga salah menaksir waktu trip hingga puluhan detik.</p>
  </details>
  <details>
  <summary><h3>B. Makna batas tidak trip (I1 = 1,13×In) dan pasti trip (I2 = 1,45×In)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan dua titik uji termal paling menentukan pada standar IEC 60898-1. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dua titik uji termal paling menentukan pada standar IEC 60898-1.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk MCB In ≤ 63 A, arus konvensional tidak trip I1 = 1,13×In tidak boleh memutus selama ≥1 jam; arus pasti trip I2 = 1,45×In wajib memutus dalam kurang dari 1 jam. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I1 = 1,13·In (conventional non-tripping current), I2 = 1,45·In (conventional tripping current), t = 1 jam (2 jam untuk In &gt; 63 A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan ambang termal: 1) kalikan In dengan 1,13 untuk batas arus aman sementara; 2) kalikan In dengan 1,45 untuk batas arus trip pasti; 3) bandingkan dengan batas I2 ≤ 1,45·Iz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB C16 tidak boleh trip pada arus 1,13 × 16 = 18,08 A selama 1 jam, dan wajib trip pada arus 1,45 × 16 = 23,20 A dalam waktu kurang dari 1 jam. Latihan 3.B: Hitung nilai arus konvensional tidak trip (I1) dan arus konvensional pasti trip (I2) untuk sebuah MCB C32 menurut IEC 60898-1.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai waktu 1 jam berlaku untuk In ≤ 63 A; untuk In &gt; 63 A standar menetapkan 2 jam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penyederhanaan aturan PUIL Ib ≤ In ≤ Iz pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira MCB 16 A akan langsung trip tepat pada arus 16,1 A.</p>
  </details>
  <details>
  <summary><h3>C. Titik uji arus sedang (2,55×In) dan batas waktu pemutusan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami verifikasi transisi termal menuju magnetik pada kelipatan 2,55×In. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami verifikasi transisi termal menuju magnetik pada kelipatan 2,55×In.</p>
  <h4>Poin bahasan</h4>
  <p>Pada arus 2,55×In, IEC 60898-1 mewajibkan MCB In ≤ 32 A trip dalam rentang 1–60 detik (atau 1–120 detik untuk In &gt; 32 A). Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_test = 2,55·In, t_min = 1 s, t_max = 60 s (In ≤ 32 A) atau 120 s (In &gt; 32 A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji fungsi beban berat: 1) hitung 2,55×In; 2) periksa kurva pabrikan memastikan waktu trip jatuh di antara 1 s dan batas atas standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MCB B10 (≤32 A), arus 2,55 × 10 = 25,5 A wajib diputus dalam rentang 1 detik hingga 60 detik pada suhu kalibrasi 30 °C. Latihan 3.C: Hitung nilai arus uji 2,55×In untuk MCB C40 dan tentukan rentang waktu trip yang disyaratkan oleh IEC 60898-1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk pengujian suhu referensi 30 °C sesuai standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pita termal atas dengan transisi menuju kurva magnetik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan waktu trip pada 2,55×In selalu sama antara MCB 16 A dan MCB 40 A.</p>
  </details>
  <details>
  <summary><h3>D. Pita toleransi kurva: perbedaan kondisi dingin dan panas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan mengapa grafik MCB berbentuk pita lebar, bukan satu garis tunggal. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa grafik MCB berbentuk pita lebar, bukan satu garis tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi dingin (berangkat dari suhu ruang) membutuhkan waktu trip lebih lama daripada kondisi panas (setelah membawa arus beban penuh selama &gt;1 jam). Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cold curve (batas atas pita), hot curve (batas bawah pita), pre-loading termal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi skenario beban: 1) gunakan kurva dingin untuk mengecek beban start; 2) gunakan kurva panas untuk mengecek tripping berulang setelah beban lama berjalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah MCB C16 yang sudah membawa arus 14 A selama 2 jam akan trip lebih cepat saat menerima lonjakan 28 A dibandingkan MCB C16 yang baru dinyalakan dari dingin. Latihan 3.D: Mengapa analisis koordinasi selektif antara dua MCB seri harus memeriksa batas atas kurva hilir terhadap batas bawah kurva hulu?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas perilaku termal bimetal dalam rentang standar.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci utama pemetaan tumpang tindih kurva selektivitas pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu garis tengah perkiraan saat menilai koordinasi selektivitas dua MCB.</p>
  </details>
  <details>
  <summary><h3>E. Perilaku waktu trip pada beban berulang (duty cycle)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan efek akumulasi panas bimetal saat MCB di-reset ulang segera setelah trip beban lebih. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan efek akumulasi panas bimetal saat MCB di-reset ulang segera setelah trip beban lebih.</p>
  <h4>Poin bahasan</h4>
  <p>Reset berulang tanpa waktu pendinginan membuat bimetal mulai dari suhu tinggi sehingga trip berikutnya terjadi pada waktu yang makin singkat atau arus lebih kecil. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cooling time (waktu pendinginan bimetal), thermal memory, reset interval.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur reset aman: 1) putuskan atau kurangi beban penyebab; 2) beri jeda pendinginan beberapa menit setelah trip termal; 3) jangan memaksa reset jika tuas langsung memantul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kompresor pendingin yang gagal start menarik arus 3×In berulang kali menyebabkan MCB trip tiap 15 detik pertama, lalu turun menjadi 6 detik bila langsung dinaikkan tanpa jeda. Latihan 3.E: Jelaskan mengapa menyalakan kembali MCB beban lebih hanya 10 detik setelah trip sering menyebabkan perangkat langsung turun kembali walaupun tidak ada hubung singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup relai proteksi termal elektronik khusus motor.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung prosedur pemecahan masalah trip berulang pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan MCB rusak ketika langsung trip lagi sesaat setelah dinaikkan tanpa memeriksa suhu bodi.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi standar batas atas 80% beban kontinu pada praktik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan margin beban kontinu 80% untuk mencegah nuisance tripping akibat panas panel. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan margin beban kontinu 80% untuk mencegah nuisance tripping akibat panas panel.</p>
  <h4>Poin bahasan</h4>
  <p>Walaupun IEC 60898-1 menguji tidak trip pada 1,13×In, praktik perancangan membatasi beban kontinu ≥3 jam pada sekitar 80% In agar tetap ada margin terhadap suhu panel. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban kontinu, faktor margin 0,80, nuisance tripping.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek margin beban kontinu: I_kontinu ≤ 0,80 × In, atau pilih In ≥ I_kontinu / 0,80 (selalu cek In ≤ Iz).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk beban pengisian EV atau pemanas yang bekerja 4 jam terus-menerus sebesar 14 A, diperlukan minimal In ≥ 14 / 0,80 = 17,5 A sehingga dipilih MCB 20 A dengan kabel yang sesuai (Iz ≥ 20 A). Latihan 3.F: Hitung rating arus nominal MCB minimum untuk beban kontinu 4 jam sebesar 11 A menggunakan aturan margin 80%.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan 80% merupakan praktik margin desain; verifikasi akhir tetap mengacu pada derating suhu pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Diperdalam bersama kurva derating suhu dan grouping pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan ukuran MCB menjadi 20 A demi margin 80% tanpa menaikkan penampang kabel yang hanya ber-KHA 16 A.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pemilihan Kurva Trip Magnetik B, C, dan D</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara teknis pita pemutusan magnetik kurva B, C, dan D serta kecocokannya terhadap arus mula (inrush) berbagai jenis beban.</p>
  <details>
  <summary><h3>A. MCB Kurva B (3–5×In): karakteristik dan aplikasi beban resistif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan penggunaan MCB kurva B untuk beban tanpa lonjakan arus start tinggi dan jalur kabel panjang. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan penggunaan MCB kurva B untuk beban tanpa lonjakan arus start tinggi dan jalur kabel panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Kurva B tidak trip magnetik pada 3×In dan wajib trip pada 5×In (dalam kurang dari 0,1 s), ideal untuk pemanas, penerangan pijar/resistif, dan sirkit berimpedansi lingkar besar. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva B: 3·In &lt; Im ≤ 5·In, t kurang dari 0,1 s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kelayakan kurva B: 1) pastikan arus inrush beban di bawah 3×In; 2) periksa arus hubung singkat minimum di ujung kabel ≥ 5×In.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB B10 memiliki pita magnetik 30–50 A; beban pemanas air 1.800 W (7,8 A) tanpa inrush tinggi sangat cocok memakai B10 karena trip cepat bila terjadi gangguan 60 A di ujung jalur. Latihan 4.A: Hitung rentang arus tidak trip magnetik (3×In) dan wajib trip magnetik (5×In) untuk sebuah MCB B16.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak disarankan untuk motor berdaya start tinggi atau trafo kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan proteksi jalur panjang pada analisis impedansi Zs di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kurva B pada sirkit pompa air ber-inrush 6×In sehingga sering trip saat penyalaan.</p>
  </details>
  <details>
  <summary><h3>B. MCB Kurva C (5–10×In): standar serbaguna rumah dan gedung</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan alasan kurva C menjadi pilihan default pada sirkit stopkontak umum, AC, dan lampu LED berdriver. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alasan kurva C menjadi pilihan default pada sirkit stopkontak umum, AC, dan lampu LED berdriver.</p>
  <h4>Poin bahasan</h4>
  <p>Kurva C menahan lonjakan arus mula hingga 5×In dan wajib trip seketika pada 10×In, sehingga seimbang antara ketahanan start dan keamanan pemutusan gangguan. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva C: 5·In &lt; Im ≤ 10·In, t kurang dari 0,1 s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kurva C: 1) estimasi puncak inrush driver LED atau kompresor AC; 2) pastikan puncak di bawah 5×In; 3) verifikasi Isc ujung jalur ≥ 10×In.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB C16 memiliki pita 80–160 A; kompresor AC split 1 PK dengan arus kerja 4 A dan lonjakan start 22 A berada jauh di bawah 80 A sehingga tidak mengalami nuisance tripping. Latihan 4.B: Tentukan batas arus gangguan minimum di ujung kabel agar MCB C20 selalu trip secara magnetik (kurang dari 0,1 s) sesuai batas atas pita kurva C.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk beban motor berat atau trafo besar, evaluasi kurva D.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan sirkit rumah tinggal dan gedung di Buku 08 dan 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti MCB B16 ke C16 pada kabel sangat panjang tanpa mengecek ulang kecukupan arus gangguan 160 A.</p>
  </details>
  <details>
  <summary><h3>C. MCB Kurva D (10–20×In): beban sangat induktif dan trafo</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan batas pemakaian kurva D untuk peralatan dengan arus inrush ekstrem seperti motor besar, trafo kontrol, dan mesin las. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas pemakaian kurva D untuk peralatan dengan arus inrush ekstrem seperti motor besar, trafo kontrol, dan mesin las.</p>
  <h4>Poin bahasan</h4>
  <p>Kurva D menahan arus sesaat hingga 10×In dan wajib trip pada 20×In (beberapa katalog pabrik mencantumkan 10–14×In atau 10–20×In menurut spesifikasi seri). Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva D: 10·In &lt; Im ≤ 20·In (IEC 60898-1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kurva D: 1) verifikasi lonjakan start beban melampaui 10×In namun singkat (kurang dari 20 ms); 2) wajib verifikasi Zs sangat kecil agar Isc ujung ≥ 20×In.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB D16 membutuhkan minimal 20 × 16 = 320 A arus gangguan di ujung kabel agar trip magnetik terjamin; jika hanya tercapai 220 A, waktu trip mundur ke area termal. Latihan 4.C: Hitung arus hubung singkat minimum yang diperlukan untuk menjamin trip magnetik seketika pada MCB D10 (batas atas 20×In).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak untuk sirkit stopkontak umum rumah tinggal karena mengurangi sensitivitas proteksi.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan batas impedansi lingkar bumi Zs maksimum di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang MCB kurva D sembarangan sebagai solusi cepat ketika MCB kurva C sering trip karena beban lebih.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi inrush current lampu LED driver dan kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung dampak akumulasi arus kejut kapasitor input driver LED terhadap pemilihan kurva B vs C. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dampak akumulasi arus kejut kapasitor input driver LED terhadap pemilihan kurva B vs C.</p>
  <h4>Poin bahasan</h4>
  <p>Driver LED elektronik memiliki arus inrush puncak sangat singkat (beberapa milidetik) namun bisa mencapai 20–50 kali arus tunak sehingga memicu trip magnetik bila banyak lampu dinyalakan serentak. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus inrush I_peak, durasi pulsa t_p (ms), batas jumlah driver per MCB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi grup LED: 1) kalikan arus puncak satu driver dengan faktor penyalaan serentak; 2) cek tabel maksimum driver per MCB dari pabrikan; 3) pecah grup atau pilih kurva C bila melampaui B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua belas lampu LED panel berarus tunak total 1,8 A tetap dapat menimbulkan pulsa puncak gabungan 60 A selama 1 ms saat dinyalakan serentak sehingga lebih stabil di MCB C10 daripada B6. Latihan 4.D: Jika satu driver LED memiliki puncak inrush 4 A selama 1 ms dan dipasang 15 unit pada satu sakelar, hitung puncak gabungan teoritisnya dan tentukan apakah lebih aman memakai B6 (maks 30 A) atau C10 (maks 50–100 A).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemilihan MCB; perancangan driver LED berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis sakelar dan inrush pada Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menjumlahkan arus tunak LED (mis. 0,1 A × 20 = 2 A) tanpa mengecek arus inrush dari datasheet.</p>
  </details>
  <details>
  <summary><h3>E. Dampak penggantian kurva B ke C atau C ke D terhadap keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membuktikan bahwa menaikkan huruf kurva menggandakan syarat arus gangguan minimum yang diperlukan untuk memutus seketika. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa menaikkan huruf kurva menggandakan syarat arus gangguan minimum yang diperlukan untuk memutus seketika.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran B→C menaikkan syarat arus gangguan minimum 2× lipat (5×In menjadi 10×In), dan C→D menaikkannya 2× lagi (10×In menjadi 20×In). Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zs_max = U0 / (k × In), dengan k = 5 (B), 10 (C), atau 20 (D).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit penggantian kurva: 1) catat U0 (230 V); 2) hitung Zs maksimum baru; 3) ukur atau hitung impedansi lingkar eksisting; 4) tolak penggantian bila Zs aktual melebihi Zs_max.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sistem 230 V dengan In = 16 A, penggantian dari B16 (Zs_max ≈ 2,88 Ω) ke C16 menurunkan batas toleransi impedansi lingkar menjadi hanya 1,44 Ω. Latihan 4.E: Hitung Zs maksimum yang masih aman untuk MCB B16, C16, dan D16 pada tegangan fasa-netral U0 = 230 V (mengabaikan faktor koreksi tegangan).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis detail faktor koreksi tegangan C_min dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 langsung dengan perhitungan Zs di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap huruf B, C, dan D hanya menyatakan perbedaan merek atau kualitas mekanis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kapasitas Pemutusan Arus Hubung Singkat (Breaking Capacity)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan arus hubung singkat prospektif (Isc) di panel dan kecocokan rating Icn dan Ics MCB.</p>
  <details>
  <summary><h3>A. Perbedaan Icn dan Ics pada pengujian IEC 60898-1</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan kemampuan pemutusan satu kali kondisi ekstrem (Icn) dan kemampuan pemutusan layak pakai kembali (Ics). Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kemampuan pemutusan satu kali kondisi ekstrem (Icn) dan kemampuan pemutusan layak pakai kembali (Ics).</p>
  <h4>Poin bahasan</h4>
  <p>Pada pengujian Icn (O-t-CO), MCB wajib memutus gangguan dengan aman meski tidak dijamin dapat dipakai lagi; pada Ics, MCB harus tetap berfungsi normal sesudahnya. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Icn (kA), Ics (persentase dari Icn: 25%, 50%, 75%, atau 100%), siklus uji O-t-CO.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi keandalan: 1) periksa nilai Icn di muka MCB; 2) buka datasheet untuk mengetahui nilai Ics; 3) pilih rasio Ics tinggi untuk sirkit kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB berlabel 6000 (Icn = 6 kA) dari seri ekonomi mungkin memiliki Ics = 50% (3 kA), sedangkan seri profesional dapat memiliki Ics = 100% (6 kA). Latihan 5.A: Jika sebuah MCB memiliki Icn = 10 kA dan Ics = 75% dari Icn, hitung arus hubung singkat layanan maksimum (kA) yang masih menjamin perangkat tetap layak pakai setelah trip.</p>
  <h4>Batas Cakupan</h4>
  <p>Istilah Icu khusus IEC 60947-2 digunakan hanya sebagai pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembacaan nameplate pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira MCB yang telah memutus gangguan tepat di batas Icn selalu aman langsung dinaikkan dan dipakai bertahun-tahun.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi arus hubung singkat prospektif (Isc) di PHB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung secara sederhana arus hubung singkat maksimum di dekat sumber trafo maupun di ujung kabel feeder. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung secara sederhana arus hubung singkat maksimum di dekat sumber trafo maupun di ujung kabel feeder.</p>
  <h4>Poin bahasan</h4>
  <p>Isc = U0 / Z_total; semakin dekat jarak PHB ke trafo distribusi dan semakin besar daya trafo, semakin besar pula Isc yang harus diputus MCB. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Isc atau Ik (A atau kA), U0 (230 V), Z_total (Ω) = Z_trafo + Z_kabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah estimasi: 1) tentukan impedansi sumber/trafo; 2) tambahkan resistansi &amp; reaktansi kabel feeder; 3) hitung Isc = U0 / Z_total; 4) pilih Icn ≥ Isc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika impedansi total hingga PHB lantai 1 sebesar 0,06 Ω pada sistem 230 V, maka Isc prospektifnya 230 / 0,06 = 3.833 A (3,83 kA) sehingga minimal wajib memakai MCB 4,5 kA atau 6 kA. Latihan 5.B: Hitung arus hubung singkat prospektif (dalam kA) di sebuah sub-panel 230 V apabila impedansi total lingkar dari trafo sampai busbar sub-panel adalah 0,04 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode sederhana fasa-netral; perhitungan hubung singkat 3 fasa lengkap menggunakan faktor √3.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan pilihan 4,5 kA, 6 kA, atau 10 kA pada Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih MCB 4,5 kA secara asal untuk panel utama gedung yang berada hanya 10 m dari trafo 630 kVA.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan tingkat standar: 4,5 kA, 6 kA, dan 10 kA</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menempatkan setiap tingkat Icn sesuai jarak lokasi panel dan jenis bangunan. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan setiap tingkat Icn sesuai jarak lokasi panel dan jenis bangunan.</p>
  <h4>Poin bahasan</h4>
  <p>Tingkat 4,5 kA umum di perumahan akhir jaringan PLN; 6 kA menjadi standar aman rumah tinggal modern dan ruko; 10 kA dipilih untuk panel sub-distribusi gedung komersial. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>4500 A (4,5 kA), 6000 A (6 kA), 10000 A (10 kA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan lokasi: 1) perumahan jauh dari gardu → minimal 4,5 kA (disarankan 6 kA); 2) ruko/perkantoran dekat trafo → 6–10 kA; 3) verifikasi kembali dengan nilai Isc aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sebuah rumah tinggal 50 m dari trafo PLN dengan estimasi Isc 4,8 kA, MCB 4,5 kA tidak memadai sehingga wajib dinaikkan ke 6 kA. Latihan 5.C: Tentukan pilihan Icn standar (4,5 kA, 6 kA, atau 10 kA) untuk sub-panel yang memiliki arus hubung singkat prospektif terukur sebesar 5,6 kA dan 8,2 kA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemutus dengan Icu ≥ 15 kA (wilayah MCCB di Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan proteksi cadangan (cascading) di Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan MCB 4,5 kA di semua panel tanpa mempertimbangkan kedekatan dengan trafo distribusi.</p>
  </details>
  <details>
  <summary><h3>D. Risiko kegagalan pemutusan (explosive failure) akibat Icn kurang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan konsekuensi termal dan mekanis bila Isc aktual melampaui kapasitas pemutusan MCB. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsekuensi termal dan mekanis bila Isc aktual melampaui kapasitas pemutusan MCB.</p>
  <h4>Poin bahasan</h4>
  <p>Jika arus gangguan melampaui Icn, busur api tidak padam di dalam arc chute sehingga menimbulkan tekanan gas panas, ledakan casing, kontak las permanen, dan kebakaran panel. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Welded contacts, arc flash, tekanan termal internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mitigasi risiko: 1) ukur/hitung Isc sebelum memesan MCB; 2) tambahkan margin keamanan; 3) terapkan skema back-up protection (cascading) yang diuji pabrikan bila Isc melebihi Icn.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemasangan MCB 4,5 kA pada busbar dengan Isc 9 kA membuat energi busur mencapai (9/4,5)² = 4 kali batas desain sehingga berisiko memecahkan selubung termoplastik panel. Latihan 5.D: Hitung rasio kenaikan energi busur listrik (sebanding dengan I²) apabila sebuah MCB berating 4,5 kA dipaksa memutus arus hubung singkat sebesar 9 kA.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan konsep kegagalan dan mitigasi pemilihan rating.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari alasan perlunya cascading yang terverifikasi pada Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap MCB akan sekadar trip lebih lambat bila arus gangguan melebihi Icn.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi cadangan (back-up / cascading) antar-pemutus seri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan cara memanfaatkan pemutus hulu berkapasitas tinggi untuk melindungi MCB hilir berkapasitas lebih rendah. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara memanfaatkan pemutus hulu berkapasitas tinggi untuk melindungi MCB hilir berkapasitas lebih rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Cascading memanfaatkan efek pembatasan arus (current limiting) perangkat hulu saat gangguan besar terjadi agar arus puncak yang mencapai MCB hilir tetap di bawah Icn-nya. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Back-up protection, cascading, tabel kombinasi pabrikan, pembatasan energi puncak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat sah cascading: 1) kedua perangkat wajib dari pabrikan/kombinasi yang teruji; 2) rujuk tabel resmi cascading pabrikan; 3) pahami bahwa cascading mengorbankan selektivitas saat gangguan ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila tabel pabrikan memverifikasi kombinasi hulu-hilir menaikkan kapasitas MCB 6 kA hingga 10 kA, kombinasi tersebut boleh dipakai selama konsekuensi keduanya ikut trip saat gangguan &gt;6 kA diterima. Latihan 5.E: Jelaskan perbedaan mendasar antara koordinasi selektivitas penuh dan skema cascading ketika terjadi hubung singkat besar di sirkit hilir.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas prinsip kerja cascading pada level MCB; kombinasi dengan MCCB hulu merujuk tabel pabrikan dan Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan pertukaran (trade-off) selektivitas di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan dua merek MCB berbeda yang dipasang seri otomatis menghasilkan rating cascading yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Arus Nominal In dan Faktor Derating Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemilihan nilai arus nominal standar In serta perhitungan koreksi (derating) akibat suhu ruang panel dan penumpukan MCB rapat.</p>
  <details>
  <summary><h3>A. Deret nilai arus nominal standar In (1 A hingga 125 A)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal nilai arus nominal baku yang tersedia di pasaran sesuai IEC 60898-1. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal nilai arus nominal baku yang tersedia di pasaran sesuai IEC 60898-1.</p>
  <h4>Poin bahasan</h4>
  <p>Deret umum meliputi 1, 2, 4, 6, 10, 13, 16, 20, 25, 32, 40, 50, 63, 80, 100, dan 125 A (seri rumah tangga umumnya 6–63 A). Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret standar In, pembulatan ke atas terhadap Ib tetapi tidak melampaui Iz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembulatan: 1) hitung Ib; 2) pilih nilai standar In terdekat yang ≥ Ib; 3) pastikan In ≤ Iz kabel setelah derating.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sirkit berarus beban desain Ib = 14,5 A dibulatkan ke deret standar berikutnya yaitu In = 16 A (bukan 15 A karena bukan deret baku IEC 60898-1), dengan syarat kabel memiliki Iz ≥ 16 A. Latihan 6.A: Tentukan nilai arus nominal standar MCB IEC 60898-1 yang paling tepat untuk beban desain 8,2 A dan 21,5 A (asumsi KHA kabel mencukupi).</p>
  <h4>Batas Cakupan</h4>
  <p>Ketersediaan stok lokal seperti 13 A atau 50 A dapat bervariasi antar-merek.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung untuk perhitungan koordinasi kabel pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan ukuran tidak standar seperti MCB 12 A atau 18 A dalam dokumen BOQ.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh suhu ambien di atas 30 °C terhadap trip termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung penurunan kapasitas efektif MCB ketika suhu udara dalam boks panel melebihi suhu kalibrasi 30 °C. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penurunan kapasitas efektif MCB ketika suhu udara dalam boks panel melebihi suhu kalibrasi 30 °C.</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan suhu ruang panel mengurangi delta suhu yang diperlukan bimetal untuk melengkung, sehingga MCB trip pada arus lebih rendah (umumnya turun ~4% per kenaikan 10 K). Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_ref = 30 °C, T_amb (suhu dalam panel), k_T (faktor koreksi suhu), I_eff = In × k_T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus aproksimasi &amp; verifikasi tabel: 1) ukur/taksir suhu dalam panel; 2) cari faktor k_T dari tabel pabrikan; 3) hitung arus efektif I_eff = In × k_T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel tertutup di plafon bersuhu 50 °C (+20 K di atas 30 °C), penurunan ~8% (k_T ≈ 0,92) membuat MCB 20 A memiliki arus efektif hanya 20 × 0,92 = 18,4 A. Latihan 6.B: Sebuah MCB 16 A dipasang di dalam boks panel luar ruang yang bersuhu 45 °C (faktor suhu k_T = 0,94); hitung kapasitas arus efektifnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Selalu gunakan tabel resmi pabrikan untuk akurasi final karena k_T sedikit berbeda antar-seri.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung perancangan ventilasi panel dan derating grup pada Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan suhu luar ruangan 28 °C untuk menghitung panel tertutup yang terjemur matahari hingga 50 °C.</p>
  </details>
  <details>
  <summary><h3>C. Faktor pengelompokan (grouping factor) saat MCB dipasang rapat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung penurunan arus izin akibat disipasi panas bersama antar-MCB yang berdempetan di rel DIN. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penurunan arus izin akibat disipasi panas bersama antar-MCB yang berdempetan di rel DIN.</p>
  <h4>Poin bahasan</h4>
  <p>Sembilan MCB berbeban penuh yang menempel tanpa celah saling memanaskan sisi bodi sehingga pabrikan menerapkan faktor reduksi pengelompokan sekitar 0,75–0,85. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>k_g (grouping factor), N (jumlah kutub berbeban penuh bersebelahan), spacer pendingin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi grup: 1) hitung jumlah MCB berbeban tinggi yang berderet rapat; 2) terapkan k_g sesuai tabel pabrikan; 3) sisipkan modul spacer 9 mm di antara grup berat bila suhu terlalu tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 6 buah MCB C20 berbeban penuh dipasang rapat dengan faktor pengelompokan k_g = 0,85, maka kapasitas efektif tiap unit turun menjadi 20 × 0,85 = 17 A. Latihan 6.C: Hitung kapasitas arus efektif total gabungan faktor suhu (k_T = 0,92) dan faktor pengelompokan (k_g = 0,85) untuk sebuah MCB C16.</p>
  <h4>Batas Cakupan</h4>
  <p>Beban intermiten atau jarang menyala serentak memiliki efek pemanasan lebih ringan dibanding beban penuh kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Terintegrasi dengan pemeriksaan arus beban kontinu Bab 3.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang 12 MCB beban AC secara rapat di kotak plastik kedap tanpa ventilasi maupun spacer.</p>
  </details>
  <details>
  <summary><h3>D. Disipasi daya internal MCB dan pemanasan ruang panel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung total panas (watt) yang dihasilkan seluruh MCB di dalam PHB untuk mencegah panas berlebih. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung total panas (watt) yang dihasilkan seluruh MCB di dalam PHB untuk mencegah panas berlebih.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kutub MCB memiliki resistansi internal (kontak + bimetal + solenoida) sehingga menghasilkan rugi daya P = I²R yang terakumulasi di dalam kotak tertutup. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_loss (W per kutub pada In), ΣP_total (W), kenaikan suhu panel ΔT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi panas PHB: 1) ambil rugi daya per kutub dari datasheet; 2) kalikan jumlah kutub aktif dan (I_kerja / In)²; 3) jumlahkan untuk menentukan kebutuhan ukuran boks atau ventilasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Enam unit MCB C16 (rugi daya ~2,4 W/kutub pada 16 A) yang masing-masing bekerja pada arus 12 A menghasilkan panas 6 × 2,4 × (12/16)² = 8,1 W di dalam boks. Latihan 6.D: Sebuah panel berisi 4 MCB 3P C32 dengan rugi daya 3,5 W per kutub pada arus nominal; hitung total disipasi panas (watt) bila seluruhnya bekerja pada arus 24 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan perpindahan panas CFD lanjutan untuk panel tegangan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan beban rugi daya dengan kebutuhan suhu kerja Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan panas internal MCB saat memasang banyak perangkat elektronik di boks panel sempit.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh ketinggian instalasi (altitude) di atas 2.000 mdpl</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi koreksi pendinginan udara dan kekuatan dielektrik untuk instalasi di dataran tinggi. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi koreksi pendinginan udara dan kekuatan dielektrik untuk instalasi di dataran tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Udara tipis di atas 2.000 mdpl memiliki kerapatan lebih rendah sehingga menurunkan kemampuan pendinginan konveksi dan mengurangi tegangan tahan dielektrik udara. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Altitude (m), faktor koreksi arus dan tegangan isolasi di atas 2.000 m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengecekan lokasi khusus: 1) konfirmasi elevasi bangunan; 2) di bawah 2.000 m tidak ada koreksi; 3) di atas 2.000 m terapkan faktor derating dari lembar data pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk panel pemancar telekomunikasi di ketinggian 3.000 mdpl, nilai arus nominal maupun tegangan operasional MCB wajib dikoreksi sesuai tabel ketinggian pabrikan. Latihan 6.E: Sebutkan 2 besaran teknis MCB yang mengalami penurunan performa ketika dipasang pada ketinggian lebih dari 2.000 meter di atas permukaan laut.</p>
  <h4>Batas Cakupan</h4>
  <p>Instalasi rumah dan gedung di bawah 2.000 mdpl di Indonesia umumnya tidak memerlukan derating altitude.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar faktor koreksi lingkungan di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai rating penuh katalog laut/dataran rendah pada proyek pegunungan ekstrem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Koordinasi Selektif MCB dengan Kabel (Beban Lebih &amp; Adiabatik)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas inti rekayasa proteksi kabel: memenuhi dua pertidaksamaan PUIL untuk beban lebih dan ketahanan termal I²t saat hubung singkat.</p>
  <details>
  <summary><h3>A. Pertidaksamaan dasar PUIL: Ib ≤ In ≤ Iz</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan rating MCB berada di antara arus beban desain dan kuat hantar arus kabel setelah derating. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan rating MCB berada di antara arus beban desain dan kuat hantar arus kabel setelah derating.</p>
  <h4>Poin bahasan</h4>
  <p>Kabel harus cukup besar membawa arus beban tanpa panas berlebih, dan MCB tidak boleh lebih besar dari KHA kabel agar isolasi terlindungi. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ib (arus beban desain, A), In (rating nominal MCB, A), Iz (KHA efektif kabel setelah koreksi, A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: 1) hitung Ib dari beban total; 2) tentukan Iz kabel dari tabel PUIL × faktor suhu/grouping; 3) pilih In sehingga Ib ≤ In ≤ Iz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk beban dapur Ib = 13 A dengan kabel NYM 3×2,5 mm² di pipa (Iz ≈ 19,5 A), MCB C16 memenuhi 13 A ≤ 16 A ≤ 19,5 A sehingga aman. Latihan 7.A: Sebuah sirkit berarus beban Ib = 18 A menggunakan kabel NYM 3×2,5 mm² (Iz = 19,5 A); periksa apakah MCB C20 memenuhi syarat Ib ≤ In ≤ Iz atau harus menaikkan penampang kabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sirkit akhir tegangan rendah; KHA kabel tanah/udara terbuka mengikuti tabel PUIL terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat wajib sebelum memeriksa syarat kedua I2 ≤ 1,45·Iz.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih MCB C25 untuk kabel 2,5 mm² (Iz ≈ 19,5 A) karena menganggap lebih besar lebih kuat.</p>
  </details>
  <details>
  <summary><h3>B. Syarat kedua beban lebih: I2 ≤ 1,45 × Iz</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membuktikan mengapa untuk MCB IEC 60898-1 syarat kedua otomatis terpenuhi apabila In ≤ Iz. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa untuk MCB IEC 60898-1 syarat kedua otomatis terpenuhi apabila In ≤ Iz.</p>
  <h4>Poin bahasan</h4>
  <p>Karena standar IEC 60898-1 menetapkan I2 = 1,45 × In, maka I2 ≤ 1,45 × Iz menyederhana langsung menjadi In ≤ Iz (berbeda dari sekering lama). Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I2 = 1,45·In (MCB IEC 60898-1), 1,45·Iz (batas beban lebih pendek kabel PVC).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi matematis: 1) masukkan I2 = 1,45·In; 2) bagi kedua sisi dengan 1,45; 3) simpulkan kecukupan langsung dari In ≤ Iz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MCB C16, I2 = 1,45 × 16 = 23,2 A; dengan kabel ber-Iz = 19,5 A, batas 1,45 × 19,5 = 28,28 A sehingga 23,2 A ≤ 28,28 A terpenuhi. Latihan 7.B: Hitung nilai I2 pada MCB C20 dan batas 1,45×Iz pada kabel ber-Iz = 21 A, lalu buktikan apakah syarat kedua PUIL terpenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan hanya sah untuk MCB IEC 60898-1 (I2 = 1,45·In); sekering atau relai tertentu memakai faktor berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan teknis MCB dibandingkan pengaman lebur kuno.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai I2 = 1,6×In milik sekering gG untuk menghitung MCB IEC 60898-1.</p>
  </details>
  <details>
  <summary><h3>C. Penerapan standar cepat: 1,5 mm² lampu dan 2,5 mm² stopkontak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengkaji dasar teknis pasangan baku MCB C6/C10 untuk kabel 1,5 mm² dan MCB C16 untuk kabel 2,5 mm². Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkaji dasar teknis pasangan baku MCB C6/C10 untuk kabel 1,5 mm² dan MCB C16 untuk kabel 2,5 mm².</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan baku tersebut menyederhanakan inspeksi rumah tinggal sekaligus menjaga margin aman terhadap suhu dalam konduit dan sambungan terminal. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NYM/NYA 1,5 mm² (C6/C10), NYM/NYA 2,5 mm² (C16), NYM 4 mm² (C20/C25).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit cepat instalasi: 1) periksa penampang kabel pada terminal keluar MCB; 2) cocokkan dengan batas aman standar; 3) catat deviasi jika ditemukan kabel 1,5 mm² pada MCB 16 A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada grup lampu dengan kabel NYM 1,5 mm² (Iz di konduit ≈ 14–15 A), pemasangan MCB C10 atau C6 memberikan margin besar; pemasangan C16 melanggar syarat In ≤ Iz. Latihan 7.C: Dalam sebuah PHB ditemukan kabel NYA 1,5 mm² terpasang pada MCB C16 untuk sirkit lampu; jelaskan potensi bahaya isolasi meleleh saat beban mencapai 15,5 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila jalur sangat panjang (&gt;30 m) atau suhu ekstrem, wajib tetap hitung jatuh tegangan dan derating.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan standar pemasangan aksesori pada Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan kabel lampu 1,5 mm² dan kabel stopkontak 2,5 mm² di bawah satu MCB C16.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan termal hubung singkat (persamaan adiabatik I²t ≤ k²S²)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjamin kabel tidak terbakar selama waktu pemutusan hubung singkat dengan membandingkan energi let-through MCB terhadap ketahanan kabel. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin kabel tidak terbakar selama waktu pemutusan hubung singkat dengan membandingkan energi let-through MCB terhadap ketahanan kabel.</p>
  <h4>Poin bahasan</h4>
  <p>Energi panas yang lolos selama gangguan (I²t) harus lebih kecil atau sama dengan kapasitas tahan termal konduktor (k²S²); untuk tembaga isolasi PVC, k = 115. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I²t (A²s), k = 115 (Cu/PVC), k = 143 (Cu/XLPE), S (luas penampang kabel, mm²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi adiabatik: 1) hitung k²S² kabel; 2) baca I²t let-through maksimum MCB pada kurva pabrikan untuk Isc aktual; 3) pastikan I²t_MCB ≤ k²S².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel tembaga PVC 1,5 mm² tahan hingga 115² × 1,5² = 29.756 A²s; MCB C10 kelas energi 3 membatasi I²t jauh di bawah 15.000 A²s pada 4 kA sehingga kabel aman. Latihan 7.D: Hitung batas energi termal maksimum k²S² untuk kabel tembaga isolasi PVC berukuran 2,5 mm² (k = 115).</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan adiabatik berlaku untuk waktu pemutusan gangguan ≤ 5 detik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep kelas pembatasan energi 3 yang diperkenalkan pada Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa beban lebih Ib ≤ In ≤ Iz tanpa pernah mengecek I²t kabel kecil di dekat panel utama.</p>
  </details>
  <details>
  <summary><h3>E. Penampang minimum kabel PE dan proteksi gangguan tanah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan kabel penghantar proteksi (PE) mampu mengalirkan arus gangguan hingga MCB trip tanpa putus. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan kabel penghantar proteksi (PE) mampu mengalirkan arus gangguan hingga MCB trip tanpa putus.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk kabel fasa S ≤ 16 mm², PUIL umumnya mensyaratkan luas penampang PE sama dengan luas penampang fasa (S_PE = S_L) agar tahan terhadap energi gangguan. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_L (penampang fasa, mm²), S_PE (penampang pembumian, mm²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi PE: 1) periksa luas kabel fasa; 2) pastikan S_PE = S_L untuk sirkit akhir ≤ 16 mm²; 3) periksa kontinuitas koneksi ke busbar PE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sirkit stopkontak memakai fasa NYM 2,5 mm² wajib memiliki konduktor PE 2,5 mm², sehingga saat terjadi gangguan fasa-bodi, energi I²t MCB C16 tidak melelehkan kabel arde. Latihan 7.E: Tentukan penampang minimum konduktor PE apabila sebuah sirkit feeder sub-panel menggunakan kabel fasa tembaga 10 mm².</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk S_L &gt; 16 mm², aturan pengurangan penampang PE mengikuti tabel khusus PUIL.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan impedansi lingkar bumi Zs pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kabel serabut tipis 0,75 mm² sebagai jalur arde pada sirkit stopkontak MCB C16.</p>
  </details>
  <details>
  <summary><h3>F. Penempatan titik perubahan penampang kabel (stepping down)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan aturan lokasi MCB ketika penampang kabel diperkecil dari feeder utama ke sirkit cabang. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan aturan lokasi MCB ketika penampang kabel diperkecil dari feeder utama ke sirkit cabang.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kali penampang kabel dikecilkan sehingga KHA turun di bawah rating MCB hulu, MCB baru sesuai kabel kecil wajib dipasang tepat di titik percabangan. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan jarak maksimum 3 m tanpa proteksi khusus dengan syarat mekanis ketat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit percabangan: 1) cek perubahan ukuran kabel di T-doos atau busbar; 2) pasang MCB sesuai penampang lebih kecil tepat di titik percabangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika feeder utama 6 mm² (MCB 32 A) bercabang ke sirkit lampu 1,5 mm², wajib dipasang MCB 6 A atau 10 A di sub-panel titik cabang tersebut. Latihan 7.F: Jelaskan mengapa menyambung kabel 1,5 mm² langsung dari terminal keluar MCB 32 A untuk mengambil daya lampu koridor melanggar koordinasi proteksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian jarak pendek ≤3 m mengikuti syarat proteksi mekanis ketat PUIL.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan keamanan proteksi pada percabangan panel lantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencuri arus dari keluaran MCB utama 32 A dengan kabel kecil menuju lampu ruang panel tanpa MCB tersendiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Koordinasi Selektivitas (Diskriminasi) Antar-MCB Seri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi agar saat terjadi gangguan di sirkit akhir, hanya MCB terdekat yang trip tanpa memadamkan MCB utama di hulu.</p>
  <details>
  <summary><h3>A. Konsep selektivitas penuh vs selektivitas parsial</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan kondisi di mana diskriminasi terjaga pada semua arus gangguan dibanding hanya hingga batas arus Is. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kondisi di mana diskriminasi terjaga pada semua arus gangguan dibanding hanya hingga batas arus Is.</p>
  <h4>Poin bahasan</h4>
  <p>Pada dua MCB seri (MCB hulu dan MCB hilir), selektivitas penuh jarang tercapai untuk arus hubung singkat tinggi kecuali menggunakan tabel khusus pabrikan atau perangkat hulu bertunda waktu. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selektivitas penuh, selektivitas parsial, batas arus selektivitas Is (kA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi selektivitas: 1) bandingkan kurva I-t hulu dan hilir; 2) tentukan nilai arus potong persinggungan kurva; 3) rujuk tabel selektivitas resmi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB utama C32 dan MCB cabang C16 seri sering kali hanya selektif terhadap beban lebih (hingga ~250 A), tetapi keduanya dapat trip bersama bila hubung singkat mencapai 1.500 A. Latihan 8.A: Jelaskan arti praktis dari batas selektivitas parsial Is = 0,4 kA antara sebuah MCB hulu C32 dan MCB hilir C10.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk selektivitas hubung singkat tinggi pada gedung besar, biasanya dipakai pemutus tunda waktu di hulu (MCCB di Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi trade-off cascading pada Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perbedaan rating 32 A dan 10 A selalu menjamin MCB 32 A tidak pernah ikut trip saat hubung singkat.</p>
  </details>
  <details>
  <summary><h3>B. Selektivitas beban lebih dengan perbandingan rasio rating In</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan rasio minimum antar-rating MCB untuk menghindari tumpang tindih pita termal. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan rasio minimum antar-rating MCB untuk menghindari tumpang tindih pita termal.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan praktis selektivitas beban lebih antar-MCB seri umumnya memerlukan rasio In_hulu / In_hilir ≥ 1,6 hingga 2,0 (verifikasi kurva panas-dingin pabrikan). Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio R = In_hulu / In_hilir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek termal: 1) bagi rating MCB hulu dengan MCB hilir; 2) pastikan R ≥ 1,6; 3) verifikasi batas bawah kurva panas hulu tetap di atas batas atas kurva dingin hilir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan MCB hulu C25 dengan cabang C10 memiliki rasio 25/10 = 2,5 (sangat selektif pada beban lebih), sedangkan C20 dengan C16 (rasio 1,25) rawan trip bersama. Latihan 8.B: Hitung rasio In_hulu / In_hilir untuk pasangan C32–C20 dan C32–C16, lalu tentukan pasangan mana yang lebih baik untuk selektivitas beban lebih.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio 1,6–2,0 hanya berlaku untuk area beban lebih termal, bukan hubung singkat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat dasar penyusunan panel bertingkat rumah 2 lantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang MCB utama C20 tepat di atas MCB cabang C16 lalu berharap tidak pernah padam total saat beban lebih.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa selektivitas hubung singkat sulit dicapai antar-MCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami fenomena fisik kedua solenoida bergerak bersamaan dalam kurang dari 10 ms pada gangguan besar. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami fenomena fisik kedua solenoida bergerak bersamaan dalam kurang dari 10 ms pada gangguan besar.</p>
  <h4>Poin bahasan</h4>
  <p>Karena kedua MCB bekerja sesaat tanpa tunda waktu (instantaneous), arus hubung singkat yang melampaui ambang magnetik hulu akan menggerakkan keduanya hampir serentak. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu reaksi mekanis (kurang dari 10 ms), ambang magnetik hulu (Im_hulu), energi let-through.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis gangguan tinggi: 1) bandingkan Isc di titik gangguan terhadap Im_hulu; 2) jika Isc &gt; Im_hulu, kedua MCB masuk wilayah trip magnetik bersamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada arus gangguan 800 A, MCB hilir C10 (Im = 100 A) dan MCB hulu C32 (Im = 320 A) keduanya melihat arus jauh di atas ambang magnetik sehingga sangat mungkin trip bersama. Latihan 8.C: Sebuah sirkit cabang berpelindung MCB C10 terhubung ke MCB utama C25 (Im = 250 A); tentukan batas arus gangguan maksimum yang masih mungkin hanya memutus C10 sebelum C25 ikut terpicu magnetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan selektivitas arus/waktu elektronik khusus masuk cakupan Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan fisik nyata kepada pemilik bangunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjanjikan kepada klien bahwa mengganti MCB utama ke C40 akan mengeliminasi 100% kemungkinan trip bersamaan saat hubung singkat besar.</p>
  </details>
  <details>
  <summary><h3>D. Memanfaatkan kombinasi kurva berbeda (mis. B di hilir, C di hulu)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan cara memperlebar jarak ambang magnetik dengan memilih kurva lebih sensitif pada cabang akhir. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara memperlebar jarak ambang magnetik dengan memilih kurva lebih sensitif pada cabang akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Menempatkan kurva B (3–5×In) di sirkit akhir dan kurva C (5–10×In) di hulu memberikan jeda pita magnetik lebih lebar dibandingkan C-C. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang trip hilir B vs hulu C, jendela selektivitas magnetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perancangan jendela: 1) cek Isc di ujung beban ≥ 5×In_hilir; 2) pastikan ambang bawah magnetik hulu &gt; ambang atas magnetik hilir (5×In_hulu &gt; 5×In_hilir).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan hilir B10 (maks 50 A) dan hulu C25 (min 125 A) menciptakan jendela arus gangguan 50–125 A di mana hanya MCB B10 yang trip secara magnetik. Latihan 8.D: Hitung jendela arus gangguan magnetik selektif (batas atas hilir sampai batas bawah hulu) untuk kombinasi MCB hilir B16 dan MCB hulu C32.</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan beban hilir tetap cocok terhadap kurva B tanpa nuisance tripping.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Bab 4 (kurva B/C) dengan disiplin koordinasi panel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kurva D di hilir dan kurva B di hulu (terbalik) sehingga hulu selalu trip lebih dulu.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi MCB di PHB rumah dengan MCB pembatas PLN</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan trik realistis untuk meminimalkan padam total di kWh meter PLN saat terjadi gangguan di dalam rumah. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan trik realistis untuk meminimalkan padam total di kWh meter PLN saat terjadi gangguan di dalam rumah.</p>
  <h4>Poin bahasan</h4>
  <p>MCB PLN sering bertipe kurva CL/khusus dengan rating pas sesuai daya kontrak; pemecahan beban ke grup kecil (mis. C6/C10) di PHB memaksimalkan peluang trip terlokalisasi di dalam rumah. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MCB PLN (CL), grup lampu C6, grup stopkontak C10/C16.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi PHB rumah: 1) jangan membebani 1 grup melebihi 80% batas kontrak PLN; 2) pakai kurva B6/B10 atau C6 untuk sirkit lampu; 3) distribusikan beban berat merata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada daya 2.200 VA (MCB PLN 10 A), membagi sirkit lampu ke B6 dan dua sirkit stopkontak ke C10 membantu gangguan kecil lampu hanya memutus B6 tanpa harus membuka kotak kWh meter. Latihan 8.E: Rancang pembagian 3 grup MCB di dalam PHB rumah 1.300 VA (pembatas PLN 6 A) agar risiko trip sampai ke kWh meter PLN tetap minimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Dilarang mengganti atau memodifikasi MCB milik PLN yang tersegel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kesinambungan dengan Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang MCB utama PHB 32 A pada rumah berdaya 1.300 VA (6 A) sehingga tidak pernah memberi fungsi selektivitas apa pun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Impedansi Lingkar Gangguan Bumi (Zs) dan Pemutusan Otomatis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan impedansi lingkar gangguan tanah maksimum (Zs_max) agar waktu pemutusan otomatis PUIL tercapai saat terjadi gangguan bodi.</p>
  <details>
  <summary><h3>A. Syarat waktu pemutusan otomatis PUIL (0,4 s untuk sirkit akhir)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan batas waktu pemutusan maksimum pada sistem TN 230 V untuk sirkit akhir ≤ 32 A. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan batas waktu pemutusan maksimum pada sistem TN 230 V untuk sirkit akhir ≤ 32 A.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk sistem TN tegangan fasa-bumi U0 = 230 V, sirkit akhir ≤ 32 A wajib diputus dalam ≤ 0,4 detik saat gangguan tanah; sirkit distribusi ≤ 5 detik. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U0 = 230 V, t_max = 0,4 s (sirkit akhir TN ≤ 32 A), Ia (arus yang memicu trip dalam 0,4 s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan proteksi sentuh tidak langsung: 1) pastikan sistem pembumian (TN/TT); 2) pada TN, cek Zs ≤ U0/Ia; 3) pada TT, gunakan RCD 30/100 mA karena Zs tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MCB IEC 60898-1, batas trip &lt;0,1 s terpenuhi saat Ia = 5×In (B), 10×In (C), atau 20×In (D), sehingga syarat ≤0,4 s pada sistem TN otomatis aman. Latihan 9.A: Tentukan waktu pemutusan maksimum yang disyaratkan PUIL untuk sirkit akhir stopkontak 16 A pada sistem TN 230 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus utama pada sistem TN; proteksi utama sistem TT dijelaskan sebagai perbandingan (memakai RCD).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan keselamatan terhadap sentuh tidak langsung pada Buku 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan MCB C16 saja untuk memutus gangguan tanah pada sistem TT dengan tahanan bumi 5 Ω.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Zs maksimum untuk kurva B, C, dan D dengan Cmin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung impedansi lingkar gangguan maksimum menggunakan faktor tegangan minimum Cmin = 0,95. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung impedansi lingkar gangguan maksimum menggunakan faktor tegangan minimum Cmin = 0,95.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus praktis IEC/PUIL: Zs_max = (U0 × Cmin) / Ia, dengan Cmin = 0,95 memperhitungkan penurunan tegangan jaringan saat gangguan. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zs_max (Ω), U0 (230 V), Cmin = 0,95, Ia = 5·In (B), 10·In (C), 20·In (D).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: 1) kalikan 230 × 0,95 = 218,5 V; 2) bagi dengan nilai Ia sesuai huruf kurva dan In; 3) bandingkan dengan hasil ukur Zs lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk MCB C16 (Ia = 160 A) pada sistem 230 V, Zs_max = (230 × 0,95) / 160 = 1,37 Ω (dan untuk B16 = 2,73 Ω). Latihan 9.B: Hitung nilai Zs_max (Ω) dengan Cmin = 0,95 untuk MCB B10, C20, dan D10 pada sistem 230 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Sebagian standar juga menerapkan faktor suhu konduktor (0,8×Zs_max untuk pengujian pada suhu ruang).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara kuantitatif Bab 4.E dengan alat ukur loop impedance tester.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan Cmin dan menganggap tegangan gangguan selalu tepat 230 V penuh.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Zs total dari sumber hingga titik terjauh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjumlahkan impedansi eksternal (Ze) dengan resistansi jalur fasa dan PE (R1 + R2). Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjumlahkan impedansi eksternal (Ze) dengan resistansi jalur fasa dan PE (R1 + R2).</p>
  <h4>Poin bahasan</h4>
  <p>Zs = Ze + (R1 + R2); semakin jauh titik stopkontak dari PHB atau semakin kecil kabel PE, semakin tinggi nilai Zs. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ze (impedansi lingkar eksternal di PHB), R1 (resistansi fasa), R2 (resistansi PE).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek desain kabel: 1) ukur/perkirakan Ze di PHB; 2) hitung R1+R2 dari panjang kabel × ρ/S; 3) pastikan Zs ≤ 0,8 × Zs_max (koreksi suhu kerja panas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Ze = 0,35 Ω dan kabel NYM 2,5 mm² sepanjang 30 m memiliki R1+R2 ≈ 0,43 Ω (pada 20 °C), maka Zs ≈ 0,78 Ω, masih sangat aman di bawah batas C16 (1,37 Ω). Latihan 9.C: Apabila Ze = 0,45 Ω dan hasil ukur (R1+R2) jalur lampu 1,5 mm² adalah 0,85 Ω, hitung Zs totalnya dan evaluasi terhadap MCB C10 (Zs_max = 2,19 Ω).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kabel besar (&gt;25 mm²), komponen reaktansi induktif X wajib ikut diperhitungkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan batas panjang kabel maksimum sebelum beralih ke kurva B atau RCD.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung resistansi kabel fasa R1 tanpa menambahkan resistansi balik konduktor PE R2.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan panjang kabel maksimum berdasarkan syarat Zs</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung panjang maksimum kabel sebelum impedansi lingkar membuat MCB gagal trip dalam &lt;0,4 s. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang maksimum kabel sebelum impedansi lingkar membuat MCB gagal trip dalam &lt;0,4 s.</p>
  <h4>Poin bahasan</h4>
  <p>Bila panjang kabel terlalu jauh, arus hubung singkat di ujung turun di bawah batas atas magnetik (mis. 10×In untuk C) sehingga MCB hanya trip lambat lewat termal. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_max (m), ΔZ_tersedia = Zs_max - Ze.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari L_max: 1) hitung ΔZ_tersedia; 2) bagi dengan resistansi total per meter (r1+r2); 3) bandingkan hasil dengan syarat jatuh tegangan (pilih yang paling kecil).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kabel 2,5 mm² (r1+r2 ≈ 0,0142 Ω/m pada 20 °C) dan ΔZ = 1,0 Ω untuk MCB C16, panjang maksimum secara teori ~70 m (atau ~56 m dengan faktor suhu 0,8). Latihan 9.D: Bandingkan batas panjang maksimum berdasarkan jatuh tegangan 4% dengan batas Zs untuk MCB C20 pada kabel 2,5 mm² bila Ze = 0,4 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan kabel tunggal tembaga PVC pada kondisi instalasi standar.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan verifikasi jatuh tegangan dan keselamatan pemutusan gangguan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih panjang kabel hanya berdasarkan jatuh tegangan tanpa mengecek apakah MCB masih dapat trip magnetik di ujung.</p>
  </details>
  <details>
  <summary><h3>E. Peran RCD sebagai proteksi cadangan bila Zs melampaui batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan RCBO atau kombinasi MCB+RCD 30 mA ketika impedansi lingkar bumi tidak cukup rendah. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan RCBO atau kombinasi MCB+RCD 30 mA ketika impedansi lingkar bumi tidak cukup rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Pada sistem TT atau jalur luar ruang yang panjang, Zs sering &gt; 2 Ω sehingga MCB tidak bisa trip cepat pada gangguan tanah; RCD 30 mA memutus dalam kurang dari 300 ms bahkan pada tahanan bumi tinggi. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RCD 30 mA, tahanan bumi Ra ≤ 50 V / 0,03 A = 1.667 Ω.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengambilan keputusan: 1) jika Zs &gt; Zs_max, evaluasi ubah ke kurva B atau perbesar kabel; 2) jika tetap tidak memenuhi (atau sistem TT), wajib pasang RCD 30 mA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rumah tinggal bersistem TT dengan tahanan bumi Ra = 5 Ω, arus gangguan bumi hanya 230 / 5 = 46 A (tidak memutus magnetik MCB C16 = 160 A), tetapi langsung memutus RCD 30 mA. Latihan 9.E: Hitung arus gangguan tanah pada sistem TT dengan tahanan bumi Ra = 4 Ω (tegangan 230 V) dan buktikan apakah MCB C16 dapat trip magnetik tanpanya.</p>
  <h4>Batas Cakupan</h4>
  <p>RCD tidak menggantikan MCB untuk gangguan fasa-netral (hubung singkat antar-penghantar aktif).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju integrasi RCBO/RCCB pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan penanaman batang arde sedalam 1,5 m otomatis menjamin MCB selalu trip bila terjadi bocor ke bodi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Konfigurasi Kutub (1P, 1P+N, 2P, 3P, 3P+N, dan 4P)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan jumlah kutub MCB sesuai sistem fasa, kebutuhan isolasi netral, serta larangan pemutusan netral terpisah.</p>
  <details>
  <summary><h3>A. MCB 1P dan pemutusan penghantar fasa pada sistem 1 fasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan penggunaan MCB 1 kutub pada sirkit akhir rumah tinggal standar sistem TN. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan penggunaan MCB 1 kutub pada sirkit akhir rumah tinggal standar sistem TN.</p>
  <h4>Poin bahasan</h4>
  <p>MCB 1P hanya memutus dan melindungi penghantar fasa (L), sementara netral (N) langsung terhubung ke busbar netral di PHB. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>1P (1 pole, lebar 1 modul = 17,5–18 mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penggunaan tepat: 1) pastikan sistem netral stabil (TN); 2) pasang terminal masuk pada fasa aktif; 3) verifikasi netral tidak ikut diputus oleh sakelar tunggal terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah PHB rumah 1 fasa dilengkapi 1 buah MCB 1P C6 (lampu) dan 2 buah MCB 1P C10/C16 (stopkontak) yang seluruh netralnya bermuara di busbar biru. Latihan 10.A: Hitung lebar total rel DIN (dalam mm, asumsi 1 modul = 18 mm) yang diperlukan untuk menempatkan 6 unit MCB 1P bersebelahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak untuk aplikasi isolasi menyeluruh area basah atau sirkuit yang membutuhkan pemutusan N bersama.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konfigurasi dasar PHB rumah tinggal pada Buku 08.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang MCB 1P pada kabel netral sehingga bodi lampu tetap bertegangan fase saat MCB diturunkan.</p>
  </details>
  <details>
  <summary><h3>B. MCB 1P+N (DPN) vs 2P murni untuk isolasi ganda fasa-netral</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan MCB 1P+N (proteksi hanya pada fasa, N ikut diputus mekanis) dengan MCB 2P (kedua kutub memiliki proteksi termal-magnetik). Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan MCB 1P+N (proteksi hanya pada fasa, N ikut diputus mekanis) dengan MCB 2P (kedua kutub memiliki proteksi termal-magnetik).</p>
  <h4>Poin bahasan</h4>
  <p>MCB 1P+N hemat tempat (sering 1 modul) namun tidak boleh salah balik fasa-netral, sedangkan 2P (2 modul) melindungi kedua kutub dan aman untuk tegangan IT atau balik fasa. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>1P+N (1 kutub terproteksi + 1 kutub netral), 2P (2 kutub terproteksi penuh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan seleksi: 1) pastikan penandaan N pada terminal 1P+N; 2) gunakan 2P bila sumber tidak jelas polaritas fasa-netralnya (mis. genset portable atau sistem 2 fasa).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemanas air kamar mandi yang mensyaratkan isolasi dua kutub (L dan N), MCB 2P atau 1P+N memastikan saat perbaikan tidak ada tegangan residu pada jalur netral. Latihan 10.B: Jelaskan bahaya fatal apabila teknisi secara tidak sengaja menukar kabel fasa (L) ke terminal berlabel 'N' pada sebuah MCB tipe 1P+N.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas instalasi AC tegangan rendah; MCB DC 2P dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan isolasi pemanas air kamar mandi pada Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh MCB berlebar 1 modul adalah 1P biasa atau menganggap 1P+N sama persis proteksinya dengan 2P.</p>
  </details>
  <details>
  <summary><h3>C. MCB 3P untuk beban 3 fasa simetris (motor dan pemanas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan keharusan pemutusan serentak ketiga fasa menggunakan satu tuas penghubung mekanis (common trip). Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan keharusan pemutusan serentak ketiga fasa menggunakan satu tuas penghubung mekanis (common trip).</p>
  <h4>Poin bahasan</h4>
  <p>Jika satu fasa mengalami gangguan, MCB 3P memutus ketiga fasa serentak untuk mencegah motor bekerja pada 2 fasa (single-phasing) yang cepat membakar lilitan. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>3P (3 modul, 400 V~ antar-fasa), common trip bar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan 3 fasa: 1) dilarang menggunakan 3 unit MCB 1P terpisah untuk 1 motor 3 fasa; 2) pastikan ketiga kutub terikat tuas tunggal; 3) cek arus nominal sama di semua fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Motor pompa air 3 fasa 400 V 7,5 kW (Ib ≈ 14 A) dilindungi 1 buah MCB 3P D20 (bukan 3 buah 1P D20) agar gangguan fasa R langsung memutus fasa S dan T. Latihan 10.C: Jelaskan kerusakan apa yang terjadi pada motor induksi 3 fasa apabila seorang teknisi mengganti MCB 3P rusak dengan 3 buah MCB 1P yang tidak terhubung mekanis.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk proteksi beban lebih motor presisi, MCB tetap dilengkapi TOR/MPB di hilir.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pembahasan motor industri di Buku 06.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikat tuas 3 unit MCB 1P secara manual memakai kawat tembaga sebagai pengganti MCB 3P pabrikan.</p>
  </details>
  <details>
  <summary><h3>D. MCB 3P+N dan 4P pada panel distribusi 3 fasa dengan netral</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih antara 3P+N dan 4P saat arus harmonisa atau ketidakseimbangan beban membuat netral berpotensi berarus tinggi. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara 3P+N dan 4P saat arus harmonisa atau ketidakseimbangan beban membuat netral berpotensi berarus tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>MCB 4P melindungi pula penghantar netral terhadap beban lebih (mis. harmonisa ke-3 dari beban LED/komputer besar), sedangkan 3P+N memutus netral bersamaan tanpa sensor termal di kutub N. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>3P+N (4 modul, N switched), 4P (4 modul, N protected &amp; switched), harmonisa orde ke-3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan: 1) untuk beban perkantoran padat komputer/LED, evaluasi proteksi netral (4P); 2) dilarang memasang MCB 1P tersendiri pada jalur netral sistem 3 fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gedung perkantoran dengan beban lampu LED dan server tak seimbang, arus balik netral dapat mendekati arus fasa sehingga MCB 4P melindungi konduktor N agar tidak memanas. Latihan 10.D: Mengapa memutus jalur netral saja pada sistem 3 fasa 4 kawat (tanpa memutus R, S, dan T bersamaan) sangat berbahaya bagi peralatan 1 fasa 230 V di hilir?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas MCB 4P hingga 125 A; transfer switch/MCCB 4P berada di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung koordinasi panel 3 fasa gedung bertingkat pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pengaman tunggal terpisah di kabel netral panel 3 fasa yang dapat memicu lonjakan tegangan 380–400 V ke beban 230 V.</p>
  </details>
  <details>
  <summary><h3>E. Pembagian beban 1 fasa dari sumber 3 fasa (penyeimbangan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyeimbangkan grup MCB 1P pada fasa R, S, dan T agar arus netral minimal dan tidak memicu trip timpang. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyeimbangkan grup MCB 1P pada fasa R, S, dan T agar arus netral minimal dan tidak memicu trip timpang.</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi beban merata di antara R, S, dan T menurunkan rugi I²R pada penghantar netral serta mencegah satu fasa mencapai batas kapasitas lebih dulu. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fasa R/L1, S/L2, T/L3, arus ketidakseimbangan, sisir busbar (comb busbar) 3 fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyeimbangan: 1) daftar daya tiap grup MCB 1P; 2) alokasikan beban besar (AC, pemanas) secara bergantian di L1, L2, L3; 3) hitung arus per fasa dan arus netral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga unit AC 2 kW (8,7 A) pada suplai 3 fasa dipasang masing-masing 1 unit pada fasa R, S, dan T (bukan semua di fasa R) sehingga arus netral teoretis menjadi 0 A. Latihan 10.E: Sebuah ruko 3 fasa memiliki 6 unit AC masing-masing 1.800 W (7,8 A); susun alokasi ke fasa R, S, dan T serta hitung arus maksimum pada masing-masing fasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas penyeimbangan beban linear sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan tata letak rel DIN pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh beban berat dapur dan AC pada fasa R hanya karena terminal paling dekat dengan kabel masuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tata Letak PHB, Rel DIN, Busbar, dan Pengawatan Panel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik pemasangan fisik MCB di atas rel DIN 35 mm, pemakaian comb busbar, torsi pengencangan baut terminal, dan pelabelan.</p>
  <details>
  <summary><h3>A. Dimensi modul DIN 35 mm dan perhitungan ruang cadangan (spare)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung kapasitas total baris rel DIN termasuk ruang cadangan minimal 20–25% untuk pengembangan beban. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kapasitas total baris rel DIN termasuk ruang cadangan minimal 20–25% untuk pengembangan beban.</p>
  <h4>Poin bahasan</h4>
  <p>Satu modul MCB standar IEC memiliki lebar sekitar 17,5–18 mm; boks PHB harus menyediakan ruang kosong (blind plate) agar panel tidak sesak dan panas tidak menumpuk. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rel DIN 35 mm × 7,5 mm, lebar 1P = 18 mm, kapasitas boks (8, 12, 18, 24 modul), spare 20–25%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan ukuran boks: 1) jumlahkan lebar seluruh MCB/RCD/SPD; 2) tambahkan cadangan 20–25% modul; 3) bulatkan ke ukuran boks standar berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel rumah membutuhkan 1 MCB utama 2P (2), 1 RCCB 2P (2), dan 6 MCB grup 1P (6) = 10 modul; ditambah cadangan 25% = 12,5 → dipilih boks 18 modul (atau 2 baris 12 modul). Latihan 11.A: Hitung jumlah modul total yang dibutuhkan dan ukuran boks PHB standar (8/12/18/24 modul) untuk 1 MCB utama 2P, 1 RCCB 2P, 1 SPD 2P, dan 8 MCB cabang 1P dengan cadangan minimal 20%.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada panel plastik/logam distribusi akhir rumah dan gedung kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan disipasi panas panel di Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih boks 8 modul pas-pasan tanpa ruang kosong sehingga saat pemilik menambah 1 AC tidak ada tempat lagi.</p>
  </details>
  <details>
  <summary><h3>B. Arah pemasangan vertikal dan konsistensi sisi Line/Load</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan tuas MCB naik untuk ON dan turun untuk OFF serta keseragaman jalur masuk suplai. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tuas MCB naik untuk ON dan turun untuk OFF serta keseragaman jalur masuk suplai.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi ON wajib ke atas dan OFF ke bawah (arah konsisten). Kecuali dinyatakan terbalik oleh datasheet pabrikan, suplai masuk umumnya dari sisi atas atau melalui comb busbar bawah. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Line (sumber/masuk), Load (beban/keluar), posisi ON (I) atas, OFF (O) bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan orientasi: 1) verifikasi tanda 'Line/Load' atau diagram pada bodi; 2) pastikan seluruh tuas sejajar; 3) beri penanda jelas pada boks untuk suplai dua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PHB standar Indonesia, kabel feeder masuk menuju MCB utama di sisi kiri, lalu keluar menuju comb busbar yang menyuplai deretan MCB cabang secara seragam. Latihan 11.B: Sebuah panel berisi 1 MCB yang dipasang terbalik sehingga posisi ON justru menghadap ke bawah; jelaskan bahaya operasional saat keadaan darurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Beberapa MCB DC berpolaritas wajib mengikuti tanda +/− tanpa toleransi pembalikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga standar ergonomi keselamatan bersama Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang MCB dalam posisi mendatar tanpa memeriksa faktor derating posisi pabrikan.</p>
  </details>
  <details>
  <summary><h3>C. Pemakaian sisir busbar (comb busbar) dibanding kabel jumper</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengutamakan busbar sisir tembaga berisolasi untuk distribusi paralel antar-MCB dibanding lilitan kabel jumper manual. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengutamakan busbar sisir tembaga berisolasi untuk distribusi paralel antar-MCB dibanding lilitan kabel jumper manual.</p>
  <h4>Poin bahasan</h4>
  <p>Comb busbar menjamin luas penampang seragam, resistansi kontak lebih rendah, pemasangan lebih rapi, dan mengurangi titik kendur akibat penumpukan dua kabel di satu terminal. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Comb busbar 1P/3P, kapasitas arus 63 A / 80 A / 100 A, penutup ujung (end cap).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pasang comb busbar: 1) potong sesuai jumlah kutub; 2) wajib pasang end cap isolasi di kedua ujung terbuka; 3) kencangkan tiap baut ke nilai torsi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penghubung 8 MCB cabang 1 fasa menggunakan comb busbar 63 A menghilangkan 7 pasang kabel jumper manual dan memangkas risiko panas kontak di terminal bawah. Latihan 11.C: Mengapa ujung tembaga yang terbuka setelah memotong comb busbar wajib ditutup dengan end cap plastik khusus sebelum panel dinyalakan?</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk beban &gt;63–80 A di panel utama, gunakan terminal blok distribusi atau busbar batang.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan pengurangan titik panas terminal di Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 2–3 urat kabel berbeda ukuran ke dalam satu lubang terminal MCB tanpa ferrule atau busbar.</p>
  </details>
  <details>
  <summary><h3>D. Torsi pengencangan baut terminal (Nm) dan pemakaian ferrule</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah baut longgar penyebab hotspot maupun baut patah akibat pengencangan berlebih. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah baut longgar penyebab hotspot maupun baut patah akibat pengencangan berlebih.</p>
  <h4>Poin bahasan</h4>
  <p>MCB IEC 60898-1 umumnya mensyaratkan torsi 2,0–2,5 Nm (cek angka cetak di samping bodi). Kabel serabut wajib dipasangi ferrule sebelum masuk ke penjepit sangkar. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Torsi pengencangan (Nm), obeng torsi terisolasi 1.000 V, ferrule (skun jarum).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengencangan: 1) kupas isolasi sepanjang ±10–12 mm sesuai strip gauge; 2) pasang ferrule pada kabel serabut; 3) kencangkan dengan obeng torsi sesuai angka pabrikan; 4) lakukan uji tarik ringan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terminal MCB yang hanya dikencangkan 0,6 Nm (terlalu longgar) dapat memiliki resistansi kontak 20 mΩ yang memicu panas 20² × 0,02 = 8 W pada beban 20 A. Latihan 11.D: Hitung daya panas lokal (watt) pada satu terminal baut MCB yang longgar dengan resistansi kontak 30 mΩ saat dialiri arus AC 15 A kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka torsi pasti harus selalu dibaca dari bodi atau datasheet produk yang dipasang.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi risiko kegagalan termal pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencangkan baut terminal sekuat tenaga tanpa obeng torsi hingga drat selip dan tembaga kabel pipih patah.</p>
  </details>
  <details>
  <summary><h3>E. Pelabelan sirkit akhir dan pemasangan diagram di pintu PHB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun identifikasi tahan lama untuk setiap MCB agar pemutusan saat darurat berlangsung cepat tanpa salah grup. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun identifikasi tahan lama untuk setiap MCB agar pemutusan saat darurat berlangsung cepat tanpa salah grup.</p>
  <h4>Poin bahasan</h4>
  <p>Label wajib menyebut nomor grup, area/beban spesifik, rating arus/kurva, dan penampang kabel, serta dilengkapi diagram satu garis mini di sisi dalam pintu PHB. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Label permanen, stiker tahan panas, diagram satu garis (SLD) pintu panel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Standar label: 1) cetak jelas (hindari spidol pudar); 2) selaraskan penomoran dengan buku manual rumah; 3) perbarui label setiap kali ada perubahan grup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh label standar: 'MCB 1 — C6 / 1,5 mm² — Lampu Lantai 1'; 'MCB 2 — C16 / 2,5 mm² — Stopkontak Dapur &amp; Kulkas'; 'MCB 3 — C16 / 2,5 mm² — AC Kamar Utama'. Latihan 11.E: Buat format label lengkap untuk 4 grup MCB di panel rumah tipe 45 (1 lampu, 1 stopkontak umum, 1 dapur, 1 AC) sesuai standar kejelasan informasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem tagging industri besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan diagram Buku 08 dengan inspeksi lapangan Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis label ambigu seperti 'Cadangan', 'Campur', atau membiarkan label kosong bertahun-tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Integrasi MCB dengan Perangkat Proteksi Pendamping</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas koordinasi MCB dengan RCCB, RCBO, SPD, dan kontaktor di dalam satu panel tegangan rendah.</p>
  <details>
  <summary><h3>A. Koordinasi MCB dengan RCCB (arus nominal RCCB ≥ Σ/MCB hulu)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjamin RCCB tidak mengalami beban lebih termal karena RCCB murni tidak memiliki pengaman arus lebih internal. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin RCCB tidak mengalami beban lebih termal karena RCCB murni tidak memiliki pengaman arus lebih internal.</p>
  <h4>Poin bahasan</h4>
  <p>RCCB hanya mendeteksi arus bocor tanah; oleh sebab itu rating arus nominal RCCB (In) wajib ≥ rating MCB utama di hulunya (atau ≥ jumlah arus grup jika tidak ada pembatas hulu). Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RCCB (Residual Current Circuit Breaker), In_RCCB ≥ In_MCB_hulu, IΔn = 30 mA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi koordinasi RCCB: 1) periksa apakah ada MCB pembatas di hulu RCCB; 2) pastikan In_RCCB ≥ In_MCB_hulu; 3) cek kapasitas tahan hubung singkat bersama MCB hulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah RCCB 2P 40 A / 30 mA yang melindungi 3 grup MCB (C10 + C16 + C16 = 42 A) tetap aman bila dilindungi MCB utama C25 atau C32 di hulunya. Latihan 12.A: Sebuah panel memiliki MCB utama C40 di hulu RCCB yang melayani 4 grup cabang (C10, C16, C16, C20); tentukan rating arus nominal RCCB minimum (25 A, 40 A, atau 63 A) yang aman.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan detail konstruksi RCCB dibahas pada buku proteksi arus bocor terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah proteksi sentuh tidak langsung yang dicatat di Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang RCCB 25 A di belakang MCB utama C40 dengan harapan arus beban selalu kecil.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan RCBO (kombinasi MCB + RCD) per sirkit kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan RCBO untuk memisahkan gangguan bocor tanah per sirkit agar tidak memadamkan seluruh rumah. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan RCBO untuk memisahkan gangguan bocor tanah per sirkit agar tidak memadamkan seluruh rumah.</p>
  <h4>Poin bahasan</h4>
  <p>Satu unit RCBO menggabungkan fungsi MCB (kurva B/C) dan RCD (30 mA) sehingga kebocoran air pada lampu teras tidak memadamkan kulkas dan komputer di dalam rumah. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RCBO (Residual Current Breaker with Overcurrent protection), 1P+N 30 mA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penerapan selektif RCBO: 1) alokasikan RCBO pada sirkit kamar mandi, dapur, dan luar ruang; 2) pastikan jalur netral tidak bercampur antar-RCBO.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memakai RCBO C16 / 30 mA khusus untuk stopkontak luar taman menjamin saat hujan merembes ke stopkontak luar, hanya RCBO taman yang turun sementara lampu rumah tetap menyala. Latihan 12.B: Bandingkan dampak pemadaman listrik pada rumah ber-kulkas antara memakai 1 unit RCCB induk 30 mA untuk semua grup dibanding memakai RCBO terpisah untuk grup luar ruang dan kamar mandi.</p>
  <h4>Batas Cakupan</h4>
  <p>Kabel netral keluaran RCBO dilarang digabung ke busbar netral umum.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan ketersediaan daya bersama konsep selektivitas Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan kabel netral keluaran RCBO dengan busbar netral grup lain sehingga RCBO langsung trip saat dinyalakan.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi cadangan MCB untuk SPD (Surge Protective Device)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan MCB khusus sebagai pemutus cadangan (backup disconnector) bagi SPD saat SPD mengalami kegagalan hubung singkat di akhir masa pakainya. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan MCB khusus sebagai pemutus cadangan (backup disconnector) bagi SPD saat SPD mengalami kegagalan hubung singkat di akhir masa pakainya.</p>
  <h4>Poin bahasan</h4>
  <p>MCB proteksi SPD harus cukup tinggi menahan arus surja uji tanpa trip, namun tetap dapat memutus arus hubung singkat kontinu bila varistor SPD rusak. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SPD Tipe 2, backup MCB/fuse sesuai rekomendasi pabrikan SPD, panjang kabel total ≤ 0,5 m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pasang SPD: 1) pasang MCB backup di seri SPD sesuai datasheet (mis. C20/C32); 2) jaga panjang total kabel penghubung ≤ 0,5 m agar tegangan sisa tetap rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk SPD Tipe 2 Imax 40 kA pada rumah 1 fasa, datasheet pabrikan umumnya merekomendasikan pemutus backup MCB C20 atau C32 agar varistor yang gagal langsung terisolasi. Latihan 12.C: Mengapa panjang total kabel penghubung dari busbar ke MCB backup SPD hingga busbar PE wajib dijaga seminimal mungkin (umumnya ≤ 0,5 m)?</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada integrasi MCB dengan SPD; desain penangkal petir eksternal di luar lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar perangkat pelindung PHB modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung SPD langsung tanpa pemutus cadangan sesuai rekomendasi pabrikan.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi MCB dengan kontaktor dan timer penerangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan jalur proteksi kumparan kendali (MCB kecil 2–6 A) dan jalur beban daya utama di kontaktor. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan jalur proteksi kumparan kendali (MCB kecil 2–6 A) dan jalur beban daya utama di kontaktor.</p>
  <h4>Poin bahasan</h4>
  <p>Kumparan kontaktor atau timer hanya menarik arus sangat kecil sehingga idealnya diberi MCB kontrol terpisah agar gangguan pada kabel sakelar tidak memadamkan jalur daya utama. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontaktor AC1/AC3, MCB kontrol (C2/C6), MCB daya utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan rangkaian: 1) pisahkan MCB suplai daya beban utama; 2) pasang MCB kecil untuk melindungi jalur timer/sensor cahaya/koil kontaktor; 3) sesuaikan kapasitas kontak kontaktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lampu sorot halaman total 2.400 W (10,4 A) diproteksi MCB daya C16 lewat kontaktor 25 A, sedangkan timer astronomis dan koil kontaktor diproteksi MCB kontrol B2 atau C6. Latihan 12.D: Seorang teknisi mengendalikan 4 lampu jalan berdaya total 1.200 W melalui kontaktor; tentukan mana fungsi MCB daya dan mana fungsi MCB kontrol pada rangkaian tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman PLC atau smart relay.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan instalasi kendali otomatis sederhana pada gedung.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kabel kecil 0,75 mm² dari MCB daya C25 langsung menuju kumparan timer tanpa pengaman kontrol.</p>
  </details>
  <details>
  <summary><h3>E. Pengawasan aksesori tambahan: kontak bantu (OF) dan shunt trip</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan aksesori modular samping MCB untuk pemantauan jarak jauh atau pemutusan darurat. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan aksesori modular samping MCB untuk pemantauan jarak jauh atau pemutusan darurat.</p>
  <h4>Poin bahasan</h4>
  <p>Kontak bantu (OF/auxiliary contact) memberi sinyal status ON/OFF ke lampu indikator atau alarm; shunt trip (MX) memungkinkan MCB dimatikan dari tombol darurat jarak jauh. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>OF (auxiliary contact), SD (alarm/trip contact), MX (shunt trip coil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan aksesori: 1) pastikan kompatibilitas seri &amp; merek MCB; 2) pasangkan pin penggerak di sisi samping sebelum dipasang ke rel DIN; 3) uji sinyal saat simulasi trip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel dapur restoran, shunt trip 230 V terhubung ke tombol darurat merah sehingga staf dapat langsung memutus MCB utama daya dapur dari pintu keluar saat terjadi bahaya. Latihan 12.E: Jelaskan perbedaan fungsi operasional antara aksesori alarm contact (SD) yang hanya berpindah saat terjadi trip gangguan dengan auxiliary contact (OF) yang mengikuti gerakan tuas ON/OFF manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketersediaan modul aksesori tergantung kelas seri MCB dari pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menambah fitur keselamatan dan pemantauan pada panel gedung.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira aksesori shunt trip dapat memutus arus lebih secara otomatis tanpa adanya sensor gangguan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Contoh Studi Kasus Pemilihan MCB untuk Rumah Tinggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan penerapan terpadu seluruh perhitungan Bab 1–12 pada tiga profil daya rumah tinggal modern di Indonesia.</p>
  <details>
  <summary><h3>A. Studi kasus rumah tipe 36 daya 1.300 VA (1 fasa)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun konfigurasi lengkap MCB, kabel, dan RCD untuk rumah mungil berdaya kontrak 1.300 VA. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun konfigurasi lengkap MCB, kabel, dan RCD untuk rumah mungil berdaya kontrak 1.300 VA.</p>
  <h4>Poin bahasan</h4>
  <p>Daya 1.300 VA pada 220 V menghasilkan arus pembatas PLN ~6 A sehingga seluruh beban harus dibagi efisien agar tidak sering memutus kWh meter. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya 1.300 VA, pembatas PLN 6 A, 1 grup lampu + 2 grup stopkontak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasi panel: 1) RCCB 2P 25 A / 30 mA sebagai proteksi bocor; 2) MCB C6 (lampu, NYM 1,5 mm²); 3) MCB C6 atau C10 (stopkontak kamar/ruang tamu, NYM 2,5 mm²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seluruh lampu LED berdaya total 90 W (0,39 A), TV 100 W (0,43 A), dan kulkas 150 W (0,65 A), total arus 1,47 A menyisakan ruang aman ~4,5 A sebelum mendekati batas PLN. Latihan 13.A: Pada rumah 1.300 VA tersebut, jika pemilik menyalakan setrika 1.000 W (4,35 A) bersamaan dengan kulkas 150 W dan lampu 90 W, hitung arus totalnya dan evaluasi terhadap batas MCB PLN 6 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai pembatas PLN aktual bergantung pada kebijakan meter tersegel setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Buku 08, 09, dan 10 pada skala hunian kecil.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang 5 buah MCB C20 pada rumah 1.300 VA yang tidak relevan dengan batas daya kontrak.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus rumah tipe 54 daya 2.200 VA (1 fasa)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengalokasikan grup AC, dapur, stopkontak umum, dan lampu secara seimbang pada daya 2.200 VA. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengalokasikan grup AC, dapur, stopkontak umum, dan lampu secara seimbang pada daya 2.200 VA.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kontrak 2.200 VA (pembatas PLN 10 A), beban besar seperti AC 0,5 PK dan mesin cuci membutuhkan sirkit terpisah namun manajemen pemakaian tetap diperlukan. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya 2.200 VA, pembatas PLN 10 A, boks 12 modul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasi PHB: 1) RCD 2P 25 A/30 mA; 2) C6 lampu Lt.1; 3) C10 stopkontak umum; 4) C10 dapur; 5) C10 AC kamar utama (seluruh stopkontak/AC memakai NYM 2,5 mm²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu unit AC 0,5 PK (400 W = 1,74 A), kulkas (180 W = 0,78 A), dan pompa air (350 W = 1,52 A) menarik total 4,04 A sehingga masih menyisakan ruang aman hampir 6 A. Latihan 13.B: Hitung arus total pada rumah 2.200 VA apabila AC (400 W), pemanas nasi (400 W), dan ketel listrik (1.500 W) dinyalakan serentak pada 230 V, lalu tentukan apakah MCB PLN 10 A akan trip.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan alat &gt;2 kW secara bersamaan menuntut kenaikan daya ke 3.500 VA atau lebih.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh praktis pemisahan sirkit Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan semua stopkontak rumah dan dapur ke satu MCB C16 tanpa pembagian ruang.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus rumah 2 lantai daya 5.500 VA (1 fasa)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang pembagian PHB lantai 1 dan lantai 2 beserta proteksi RCBO area basah pada daya 5.500 VA. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pembagian PHB lantai 1 dan lantai 2 beserta proteksi RCBO area basah pada daya 5.500 VA.</p>
  <h4>Poin bahasan</h4>
  <p>Daya 5.500 VA (25 A) memungkinkan pemisahan tegas beban besar (water heater, oven, 3 AC) serta pemasangan sub-panel di lantai 2. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya 5.500 VA, pembatas PLN 25 A, sub-panel lantai 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arsitektur proteksi: 1) MCB utama 2P C25; 2) RCCB 2P 40 A/30 mA (atau RCBO terpisah); 3) grup lampu C6/C10 per lantai; 4) grup terdedikasi C16 untuk AC, oven, dan pemanas air.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kabel feeder naik ke sub-panel lantai 2 sepanjang 18 m dengan beban maksimum 16 A, digunakan NYM 3×4 mm² (Iz ≈ 26 A) berpelindung MCB C20 atau C25. Latihan 13.C: Hitung rasio beban kontinu maksimum terhadap MCB utama C25 pada rumah 5.500 VA jika tiga unit AC 1 PK masing-masing menarik 3,8 A dan kulkas/lampu menarik 4,5 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan kabel feeder wajib disertai verifikasi jatuh tegangan &lt;2% di segmen sub-panel.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain PHB bertingkat dengan selektivitas beban lebih Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh MCB lantai 1 dan lantai 2 pada kabel jumper acak di balik tangga.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan MCB terdedikasi untuk pemanas air dan AC inverter</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencocokkan kurva C, arus nominal, dan RCBO untuk peralatan rumah berdaya besar dan berbeban elektronik. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencocokkan kurva C, arus nominal, dan RCBO untuk peralatan rumah berdaya besar dan berbeban elektronik.</p>
  <h4>Poin bahasan</h4>
  <p>AC inverter modern memiliki arus start lembut namun memiliki arus harmonisa/bocor kecil; water heater membutuhkan proteksi arus bocor 30 mA yang sangat andal. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>AC inverter, water heater instan/tangki, RCBO C16 / 30 mA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Spesifikasi standar: 1) hitung Ib dari label daya maksimum (bukan daya rata-rata); 2) pakai NYM 3×2,5 mm²; 3) gunakan RCBO C16/30 mA untuk water heater.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemanas air 2.400 W (10,43 A) dilindungi RCBO C16/30 mA dengan kabel NYM 3×2,5 mm² sehingga aman terhadap beban lebih maupun arus bocor kamar mandi. Latihan 13.D: Hitung arus nominal beban sebuah water heater 3.300 W pada 230 V, lalu tentukan rating RCBO dan ukuran kabel NYM minimum yang memenuhi Ib ≤ In ≤ Iz.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk water heater &gt;3,5 kW (15,2 A), pertimbangkan kabel 4 mm² dan MCB C20.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan bab instalasi kamar mandi Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan MCB C16 tanpa perlindungan RCD 30 mA pada sirkit water heater listrik.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi akhir tabel beban dan jatuh tegangan studi kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguji kelengkapan 4 parameter (Ib ≤ In ≤ Iz, Isc ≤ Icn, Zs ≤ Zs_max, ΔU ≤ batas) sebelum menyetujui gambar kerja. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kelengkapan 4 parameter (Ib ≤ In ≤ Iz, Isc ≤ Icn, Zs ≤ Zs_max, ΔU ≤ batas) sebelum menyetujui gambar kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan MCB tidak sah bila hanya memeriksa arus nominal; seluruh empat gerbang keselamatan wajib lulus bersamaan. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lembar periksa 4 gerbang, ΔU ≤ 4% (sirkit akhir).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit final: 1) cek Ib ≤ In ≤ Iz; 2) cek Isc ≤ Icn; 3) cek Zs ≤ Zs_max; 4) cek jatuh tegangan ΔU di titik terjauh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur AC berjarak 25 m dengan beban 6 A pada kabel 2,5 mm² memiliki ΔU = 2 × 25 × 6 × 0,0178 / 2,5 = 2,14 V (0,93%), lulus bersama ketiga gerbang lainnya. Latihan 13.E: Evaluasi kelayakan sebuah sirkit pompa taman berjarak 45 m berarus 10 A memakai kabel 2,5 mm² (ρ = 0,0178 Ω·mm²/m) dengan menghitung jatuh tegangan ΔU terhadap batas 4% dari 230 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan jatuh tegangan mengabaikan reaktansi karena penampang kabel kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup aplikasi hunian sebelum masuk ke aplikasi gedung komersial di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Meluluskan desain hanya karena ukuran MCB terlihat sama dengan rumah tetangga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Aplikasi MCB pada Ruko, Kantor, dan Gedung Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemilihan MCB untuk panel distribusi 3 fasa berkapasitas hingga 125 A di lingkungan komersial kecil tanpa masuk ke MCCB.</p>
  <details>
  <summary><h3>A. Panel sub-distribusi 3 fasa (SDP) berbasis MCB 3P/4P</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun panel sub-distribusi lantai ruko atau kantor dengan MCB masuk hingga 63–100 A. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun panel sub-distribusi lantai ruko atau kantor dengan MCB masuk hingga 63–100 A.</p>
  <h4>Poin bahasan</h4>
  <p>Pada gedung bertingkat kecil, panel cabang per lantai sering memakai MCB 3P atau 4P (Icn 6–10 kA) untuk memberi makan deretan MCB 1P ruang kantor. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SDP (Sub Distribution Panel), MCB 3P/4P 63 A 10 kA, Isc lokasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perencanaan SDP: 1) hitung beban total 3 fasa; 2) verifikasi Isc di busbar SDP ≤ 10 kA; 3) seimbangkan beban 1 fasa per lantai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kantor seluas 150 m² dengan daya terpasang 18 kW (3 fasa, cos φ = 0,85) menarik arus per fasa 18.000 / (√3 × 400 × 0,85) = 30,57 A sehingga cocok memakai MCB utama 4P C40 10 kA. Latihan 14.A: Hitung arus nominal per fasa untuk beban 3 fasa seimbang sebesar 24 kW pada tegangan 400 V dengan faktor daya cos φ = 0,85, lalu tentukan rating MCB 3P/4P standar terdekat.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika beban panel utama melampaui 100–125 A atau Isc &gt; 10 kA, alihkan ke MCCB (Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani instalasi rumah (Bab 13) dengan instalasi gedung komersial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai MCB 4,5 kA di sub-panel ruko yang terletak hanya beberapa meter dari trafo distribusi.</p>
  </details>
  <details>
  <summary><h3>B. Sirkit komputer dan peralatan kantor berbeban non-linear</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menangani dampak harmonisa dan arus bocor filter EMI terhadap pemilihan grup MCB dan RCD. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangani dampak harmonisa dan arus bocor filter EMI terhadap pemilihan grup MCB dan RCD.</p>
  <h4>Poin bahasan</h4>
  <p>Puluhan PSU komputer dan printer menghasilkan arus harmonisa ke-3 pada netral serta arus bocor kapasitif kecil (1–3 mA per PC) yang dapat memicu nuisance trip RCD bila digabung terlalu banyak. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Harmonisa orde ke-3, arus bocor kumulatif EMI, batas 4–6 PC per RCBO 30 mA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengelompokan kantor: 1) batasi jumlah titik komputer per MCB (umumnya 4–6 titik); 2) pisahkan grup printer laser ber-inrush tinggi; 3) hindari menggabung &gt;10 PC di satu RCD 30 mA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang staf berisi 18 unit komputer (bocor rata-rata 2 mA/unit = 36 mA total) akan terus memutus satu RCD 30 mA sehingga wajib dibagi minimal ke 3 jalur RCBO 30 mA. Latihan 14.B: Jika 15 unit workstation masing-masing memiliki arus bocor filter EMI 1,8 mA, hitung total arus bocornya dan jelaskan mengapa tidak boleh ditempatkan pada satu RCCB 30 mA.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan filter harmonisa aktif berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan kerja bersama disiplin RCD pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang 20 komputer kerja pada satu MCB C20 dan satu RCCB 30 mA lalu menyalahkan kualitas alat saat sering mati.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi sirkit pencahayaan komersial skala besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengatur pembagian sakelar dan MCB kurva C pada puluhan lampu LED panel atau downlight kantor. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur pembagian sakelar dan MCB kurva C pada puluhan lampu LED panel atau downlight kantor.</p>
  <h4>Poin bahasan</h4>
  <p>Menyalakan 30 lampu LED sekaligus dari satu MCB menimbulkan puncak inrush besar dan membuat pemeliharaan sulit bila satu driver rusak memutus seluruh lantai. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zonasi lampu, puncak inrush driver, kurva C10/C16.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembagian zona: 1) kelompokkan maksimal 8–12 lampu per jalur MCB; 2) gunakan MCB kurva C untuk tahan inrush; 3) pisahkan jalur lampu darurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang pamer dengan 24 lampu sorot LED 30 W (total 720 W = 3,13 A) dibagi menjadi 3 grup MCB C10 (masing-masing 8 lampu) agar tetap terang bila 1 grup dalam perbaikan. Latihan 14.C: Sebuah ruang seminar memakai 32 panel LED 40 W (230 V); hitung arus tunak totalnya dan usulkan pembagian grup MCB C10 yang rasional.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerangan darurat berbaterai memiliki ketentuan sirkit khusus terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas prinsip inrush LED dari Bab 4.D ke skala gedung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh lampu satu lantai kantor di bawah satu MCB C20 agar hemat ruang panel.</p>
  </details>
  <details>
  <summary><h3>D. Sirkit motor kecil 1 fasa dan 3 fasa (pompa booster, exhaust)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan kurva D atau C untuk proteksi hubung singkat pompa/exhaust dan keharusan relai termal motor terpisah. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kurva D atau C untuk proteksi hubung singkat pompa/exhaust dan keharusan relai termal motor terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>MCB melindungi kabel dari hubung singkat dan beban lebih kasar, namun tidak menggantikan thermal overload relay (TOR) presisi yang dapat disetel sesuai arus FLC motor. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FLC (Full Load Current), kurva C/D, thermal overload relay (TOR).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Koordinasi motor kecil: 1) cek arus start (6–8×FLC); 2) pilih MCB kurva D atau C berating sesuai tabel; 3) tambahkan kontaktor + TOR untuk proteksi motor kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pompa booster 3 fasa 2,2 kW (FLC ≈ 4,8 A, arus start ≈ 32 A) diproteksi hubung singkat dengan MCB 3P D10 dan dilengkapi kontaktor + TOR disetel di 4,8 A. Latihan 14.D: Mengapa MCB 3P C16 saja tidak cukup untuk melindungi motor pompa berarus beban penuh 4,8 A dari kerusakan lilitan akibat beban macet ringan sebesar 6,5 A?</p>
  <h4>Batas Cakupan</h4>
  <p>Starter motor besar dan koordinasi Tipe 1/Tipe 2 dibahas di buku kendali motor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas disiplin antara proteksi kabel MCB dan proteksi motor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan MCB C16 tanpa TOR sehingga motor terbakar sebelum MCB sempat merasakan panas.</p>
  </details>
  <details>
  <summary><h3>E. Pengamanan sirkuit mesin kasir, server kecil, dan UPS</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari trip tidak diinginkan pada perangkat TI kritis akibat arus pengisian awal UPS. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari trip tidak diinginkan pada perangkat TI kritis akibat arus pengisian awal UPS.</p>
  <h4>Poin bahasan</h4>
  <p>UPS berkapasitas 3–6 kVA memiliki arus masuk awal (charging inrush) tinggi sehingga memerlukan kurva C atau D khusus dan jalur kabel terdedikasi. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>UPS online/line-interactive, kurva C/D, sirkuit terdedikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: 1) gunakan arus input maksimum UPS (termasuk charging baterai); 2) pakai sirkit tersendiri tanpa beban pemanas/AC; 3) verifikasi Icn sesuai lokasi panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah UPS 3 kVA (2.700 W) dengan efisiensi 90% dan PF 0,98 menarik arus input puncak ~13,3 A saat mengisi baterai sehingga ideal memakai MCB C16/C20 dengan kabel 2,5–4 mm². Latihan 14.E: Hitung arus input maksimum sebuah UPS 5 kVA (4.500 W) pada 230 V dengan efisiensi 90% dan PF = 0,95, lalu tentukan rating MCB terdedikasi yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur redundansi UPS N+1 pusat data.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar aplikasi spesifik komersial ringan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung UPS server ruang kantor ke grup stopkontak dapur atau dispenser air.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi kepatuhan dan batas alih ke MCCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan daftar periksa objektif kapan perancang gedung harus berhenti memakai MCB dan beralih ke MCCB. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; IEC 60947-2 (pembanding industri; tanpa pembahasan MCCB).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan daftar periksa objektif kapan perancang gedung harus berhenti memakai MCB dan beralih ke MCCB.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga indikator alih ke MCCB: arus nominal &gt;100–125 A, Isc prospektif &gt;10 kA (atau di atas Ics seri MCB), dan kebutuhan penyetelan tunda waktu selektivitas. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; IEC 60947-2 (pembanding industri; tanpa pembahasan MCCB).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>In &gt; 125 A, Isc &gt; 10 kA, selective time delay.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keputusan alih: 1) evaluasi ketiga indikator; 2) jika satu saja terpenuhi, dokumentasikan peralihan spesifikasi ke MCCB (Buku 14).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruko 4 lantai dengan daya terpasang 66 kVA (arus ~95 A) tetapi hanya 15 m dari trafo gardu (Isc = 14 kA) wajib memakai MCCB sebagai pemutus utama masuk meski arus &lt;100 A. Latihan 14.F: Evaluasi sebuah proyek gedung kecil dengan beban 80 A per fasa dan arus hubung singkat prospektif 16 kA di panel utama: apakah masih boleh memakai MCB 10 kA?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan unit MCCB dibahas tuntas di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan awal dokumen di penutup aplikasi gedung.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan MCB 100 A 6 kA sebagai pemutus utama di dekat gardu distribusi gedung hanya karena harganya lebih rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Verifikasi Keaslian, Pengadaan, dan Spesifikasi BOQ</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu pembaca menyusun spesifikasi pembelian MCB yang akurat, memverifikasi keaslian produk SNI, serta menolak barang palsu.</p>
  <details>
  <summary><h3>A. Format penulisan spesifikasi teknis MCB pada dokumen BOQ/RAB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menulis baris spesifikasi yang lengkap sehingga penyedia tidak bisa mengganti dengan kelas mutu lebih rendah. Acuan utama: Permen ESDM No. 2 Tahun 2018 &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis baris spesifikasi yang lengkap sehingga penyedia tidak bisa mengganti dengan kelas mutu lebih rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap baris BOQ wajib memuat: tipe/kurva, In, jumlah kutub, Icn, tegangan, kelas pembatasan energi, dan standar wajib SNI IEC 60898-1. Sumber: Permen ESDM No. 2 Tahun 2018 &amp; SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BOQ (Bill of Quantities), spesifikasi minimum mengikat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Template spesifikasi: '[Jumlah] unit MCB [1P/2P/3P/4P], Kurva [B/C/D], In=[X] A, Icn=[4,5/6/10] kA, Kelas energi 3, 230/400 V~ 50 Hz, bertanda SNI IEC 60898-1'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menulis 'MCB 16 A' saja membuka celah pengadaan barang 4,5 kA tanpa SNI; menulis lengkap 'MCB 1P C16 6 kA Kelas 3 230/400 V~ SNI IEC 60898-1' mengunci kualitas aman. Latihan 15.A: Perbaiki baris spesifikasi BOQ yang terlalu singkat berikut agar mengikat secara teknis: 'MCB 3 Phase 32 Ampere = 2 buah'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan preferensi merek tunggal untuk pengadaan kompetitif.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan keterampilan membaca nameplate pada Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan syarat Icn dan tanda SNI pada daftar pembelian demi mengejar harga satuan terendah.</p>
  </details>
  <details>
  <summary><h3>B. Ciri fisik identifikasi MCB asli vs barang palsu/tiruan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa kualitas cetak, bobot, pegas mekanis tuas, dan terminal kuningan saat penerimaan barang. Acuan utama: Permen ESDM No. 2 Tahun 2018 &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kualitas cetak, bobot, pegas mekanis tuas, dan terminal kuningan saat penerimaan barang.</p>
  <h4>Poin bahasan</h4>
  <p>MCB tiruan berbahaya karena sering memakai kontak tipis tanpa arc chute lengkap, plastik mudah terbakar, dan bimetal tidak terkalibrasi sehingga gagal trip saat hubung singkat. Sumber: Permen ESDM No. 2 Tahun 2018 &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bobot unit, cetakan laser/embos tajam, bunyi klik mekanis tegas, plastik flame-retardant.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Inspeksi penerimaan: 1) cocokkan kode seri &amp; QR code pabrikan; 2) timbang sampel bandingkan dengan datasheet; 3) rasakan kekokohan gerak tuas ON/OFF; 4) beli dari distributor resmi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua sampel MCB C16 dari merek sama: unit asli berbobot 115 g dengan cetakan tajam dan klik tegas, sedangkan tiruan berbobot 78 g dengan cat mudah tergores dan tuas goyang. Latihan 15.B: Sebutkan 4 tanda fisik yang dapat langsung diperiksa di lokasi proyek tanpa membongkar perangkat untuk mewaspadai potensi MCB palsu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian pemutusan nyata tetap hanya dapat dilakukan di laboratorium uji tersertifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kepatuhan regulasi SNI di Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli MCB eceran tanpa kemasan pabrik dari sumber tidak jelas hanya karena selisih harga 30%.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen cadangan suku cadang (spare unit) per panel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan unit cadangan dengan rating dan kurva yang sama agar penggantian darurat tidak asal substitusi. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan unit cadangan dengan rating dan kurva yang sama agar penggantian darurat tidak asal substitusi.</p>
  <h4>Poin bahasan</h4>
  <p>Menyimpan 1–2 unit cadangan untuk rating yang paling banyak dipakai (mis. C6, C10, C16) mencegah teknisi memaksa memasang C25 di jalur 1,5 mm² saat terjadi kerusakan mendadak. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stok spare minimum, kesamaan seri untuk kompatibilitas comb busbar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan stok: 1) hitung rating MCB terbanyak; 2) siapkan 10% (minimal 1 unit per rating utama); 3) simpan di tempat kering berlabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gedung kantor dengan 12 unit C10, 14 unit C16, dan 2 unit 3P C32 idealnya menyimpan cadangan 2 unit C10, 2 unit C16, dan 1 unit 3P C32 dari merek/seri yang sama. Latihan 15.C: Susun rekomendasi jumlah stok cadangan minimum untuk sebuah ruko yang memakai 10 unit MCB C6, 15 unit C16, dan 3 unit C20.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk panel rumah tinggal tunggal, cukup 1–2 unit cadangan di dekat PHB.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kelancaran pemeliharaan pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan hanya satu merek acak berating besar (C32) sebagai pengganti darurat semua ukuran.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi biaya siklus hidup (TCO) vs harga beli awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan selisih kecil harga beli MCB berkualitas dengan besarnya risiko kerusakan peralatan dan kebakaran. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan selisih kecil harga beli MCB berkualitas dengan besarnya risiko kerusakan peralatan dan kebakaran.</p>
  <h4>Poin bahasan</h4>
  <p>Selisih harga satuan MCB SNI 6 kA bermutu dibanding barang non-standar sering kali jauh di bawah 1% total biaya instalasi namun menentukan keselamatan aset puluhan tahun. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TCO (Total Cost of Ownership), biaya kegagalan/downtime, umur mekanis/elektrikal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis sederhana: 1) bandingkan total selisih harga semua MCB di panel; 2) bagi dengan umur pakai 15–20 tahun; 3) bandingkan dengan potensi kerugian satu kali kebakaran panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selisih Rp30.000/unit pada 12 unit MCB (total Rp360.000) hanya setara Rp1.500/bulan selama 20 tahun, sangat kecil dibanding nilai peralatan elektronik rumah puluhan juta. Latihan 15.D: Hitung selisih biaya total dan biaya per tahun selama 15 tahun apabila 16 unit MCB bermutu berharga Rp65.000/unit dibandingkan barang tanpa SNI berharga Rp30.000/unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ilustratif tidak memasukkan inflasi atau biaya klaim asuransi.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi argumen kuat saat presentasi teknis kepada pemilik proyek.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong kualitas komponen proteksi utama untuk menghemat beberapa ratus ribu rupiah pada anggaran proyek.</p>
  </details>
  <details>
  <summary><h3>E. Penyimpanan dan pengiriman sebelum pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melindungi MCB dari kelembapan, debu semen, benturan mekanis, dan suhu ekstrem selama masa konstruksi. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melindungi MCB dari kelembapan, debu semen, benturan mekanis, dan suhu ekstrem selama masa konstruksi.</p>
  <h4>Poin bahasan</h4>
  <p>Debu plester dan uap air yang masuk lewat celah ventilasi arc chute dapat menghambat gerak plunger magnetik serta menimbulkan korosi kontak sebelum panel dinyalakan. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi simpan kering (&lt;80% RH), kemasan asli tertutup, hindari tumpukan berat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur simpan: 1) biarkan di dalam kardus sampai hari pemasangan; 2) simpan di atas palet jauh dari genangan; 3) tutup panel dengan plastik pelindung saat pekerjaan acian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah proyek ruko yang memasang MCB terlalu dini tanpa penutup panel saat pengecatan dan plester mengalami 3 unit gagal uji isolasi akibat debu lembap. Latihan 15.E: Sebutkan 3 tindakan perlindungan sederhana agar MCB yang sudah terpasang di rel DIN tidak rusak selama tahap pekerjaan plesteran dan pengecatan dinding.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penanganan logistik proyek kecil dan menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kondisi prima sebelum komisioning pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka seluruh segel kardus MCB sejak awal proyek dan menumpuknya di lantai proyek berdebu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Perbandingan MCB AC dan MCB DC serta Batas Penggunaannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mencegah kesalahan fatal pemasangan MCB AC pada instalasi arus searah (panel surya/baterai) dengan menjelaskan perbedaan pemadaman busur api.</p>
  <details>
  <summary><h3>A. Mengapa busur api DC jauh lebih sulit dipadamkan dibanding AC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan ketiadaan titik zero-crossing pada arus searah sehingga arc chute harus bekerja lebih keras. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ketiadaan titik zero-crossing pada arus searah sehingga arc chute harus bekerja lebih keras.</p>
  <h4>Poin bahasan</h4>
  <p>Arus AC melewati nilai 0 A sebanyak 100 kali per detik (50 Hz) yang membantu memadamkan busur api; arus DC mengalir kontinu tanpa nol sehingga busur bertahan terus. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zero-crossing, busur DC kontinu, ruang pemadam magnet permanen pada MCB DC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip dasar: 1) periksa jenis sumber daya (AC vs DC); 2) dilarang menggunakan MCB AC biasa untuk tegangan DC tinggi seperti string PLTS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah MCB AC 230 V yang dipaksa memutus string panel surya 300 V DC pada arus 10 A dapat mempertahankan busur api terus-menerus hingga bodi meleleh dan terbakar. Latihan 16.A: Jelaskan fenomena fisis utama pada gelombang arus AC 50 Hz yang membantu pemadaman busur api tetapi tidak ada pada arus searah (DC).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem PLTS secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas wawasan keselamatan dari mekanisme arc chute pada Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tulisan '230/400 V~' pada MCB AC aman digunakan untuk sistem baterai/PV 230 V DC.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas polaritas (+ dan −) pada MCB DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mematuhi tanda arah arus (+ dan −) pada MCB DC bermagnet permanen. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mematuhi tanda arah arus (+ dan −) pada MCB DC bermagnet permanen.</p>
  <h4>Poin bahasan</h4>
  <p>Banyak MCB DC memakai magnet permanen di dekat ruang pemadam untuk meniup busur ke arc chute; pembalikan polaritas justru meniup busur ke arah berlawanan (merusak bodi). Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Polaritas (+/−), blow-out magnet, MCB DC terpolarisasi vs non-terpolarisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemasangan aman: 1) periksa simbol +/− tercetak di bodi; 2) pastikan arah arus dari sumber ke beban sesuai panah/tanda; 3) gunakan tipe non-terpolarisasi pada arus dua arah (baterai).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sistem pengisian dan pengosongan baterai (dua arah), pemakaian MCB DC terpolarisasi berisiko gagal padam saat arus berbalik arah. Latihan 16.B: Apa risiko keselamatan utama ketika sebuah MCB DC berpolaritas dipasang terbalik terminal + dan − pada string panel surya?</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi tanda polaritas selalu mengikuti lembar instalasi pabrikan masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas catatan orientasi terminal pada Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang MCB DC tanpa memperhatikan simbol + dan − layaknya MCB AC biasa.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi ambang trip magnetik jika MCB berating ganda dipakai di DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengetahui kenaikan ambang trip magnetik akibat tidak adanya faktor puncak √2 pada arus DC. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui kenaikan ambang trip magnetik akibat tidak adanya faktor puncak √2 pada arus DC.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika sebuah MCB berating ganda AC/DC dioperasikan pada DC (tegangan rendah ≤ 48–60 V/kutub sesuai datasheet), ambang trip magnetik efektifnya biasanya naik sekitar 1,4× (√2). Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pengali magnetik DC ≈ 1,41 (tergantung pabrikan), tegangan DC maksimum per kutub.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengecekan datasheet: 1) pastikan pabrikan mengizinkan operasi DC; 2) cek batas tegangan DC per kutub; 3) kalikan ambang trip magnetik AC dengan faktor datasheet (umumnya 1,4–1,5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB kurva C berating ganda dengan batas magnetik AC 5–10×In akan memiliki batas trip magnetik DC sekitar 7–14×In apabila dioperasikan pada sistem DC 48 V. Latihan 16.C: Jika sebuah MCB C10 berating ganda AC/DC memiliki pita magnetik AC 50–100 A dan faktor koreksi DC pabrikan 1,4, hitung pita trip magnetiknya pada operasi DC.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk model yang secara eksplisit teruji AC/DC di datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori kurva magnetik Bab 4 dengan sumber DC tegangan rendah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sembarang MCB AC pada aki 48 V tanpa memeriksa persetujuan pabrikan di datasheet.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan tegangan dan koneksi seri kutub untuk sistem PLTS</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung rating tegangan DC string PV pada suhu terdingin agar tidak melampaui batas MCB DC. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rating tegangan DC string PV pada suhu terdingin agar tidak melampaui batas MCB DC.</p>
  <h4>Poin bahasan</h4>
  <p>Tegangan rangkaian terbuka (Voc) panel surya meningkat saat suhu udara dingin; rating tegangan MCB DC wajib dipilih ≥ Voc_max total string. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Voc (open-circuit voltage), U_MCB_DC ≥ Voc_max, koneksi seri kutub.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek string PV: 1) hitung Voc_max seluruh modul seri pada suhu terendah lokasi; 2) pilih MCB DC 2P (500 V/600 V DC) atau 4P (1.000 V DC) yang ≥ Voc_max.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: String berisi 10 panel surya Voc = 42 V (total 420 V pada 25 °C) dapat naik ke ~460 V di pagi dingin sehingga wajib memakai minimal MCB DC 500 V (atau 600 V) DC. Latihan 16.D: Sebuah string terdiri dari 8 panel surya dengan Voc masing-masing 49 V pada suhu 25 °C dan kenaikan tegangan dingin 10%; hitung Voc_max string dan tentukan rating tegangan MCB DC minimum (500 V atau 600 V).</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi string PV tingkat lanjut dibahas di buku energi surya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keamanan instalasi hybrid rumah tinggal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih MCB DC 250 V untuk string panel surya 380 V DC karena melihat tegangan kerja nominal MPPT lebih rendah.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan batas Icn pada sistem baterai vs jaringan PLN</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung arus hubung singkat tinggi dari bank baterai lithium/lead-acid yang dapat mencapai ribuan ampere. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung arus hubung singkat tinggi dari bank baterai lithium/lead-acid yang dapat mencapai ribuan ampere.</p>
  <h4>Poin bahasan</h4>
  <p>Baterai beresistansi dalam rendah (mΩ) dapat menyalurkan arus hubung singkat sangat besar saat terjadi korsleting di dekat terminal. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_internal baterai (mΩ), Isc_bat = U_bat / R_total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi proteksi baterai: 1) cek arus hubung singkat dari datasheet baterai; 2) pilih MCB DC atau sekering DC kelas tinggi (≥10 kA) sesuai Isc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bank baterai 48 V dengan resistansi dalam total 8 mΩ dapat menghasilkan arus gangguan teoretis hingga 48 / 0,008 = 6.000 A (6 kA). Latihan 16.E: Hitung arus hubung singkat teoretis sebuah paket baterai 51,2 V yang memiliki resistansi dalam total 10 mΩ.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan nilai resistansi baterai ideal; kabel dan terminal turut sedikit mengurangi Isc.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi prinsip breaking capacity Bab 5 untuk sisi arus searah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai MCB DC mini 3 kA pada bank baterai berarus hubung singkat 8 kA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengujian, Komisioning, dan Pemeliharaan Berkala MCB</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur inspeksi fisik, pengujian kelistrikan saat serah terima, pemeriksaan termografi, dan jadwal perawatan rutin.</p>
  <details>
  <summary><h3>A. Checklist inspeksi visual sebelum penyalaan perdana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan tidak ada kesalahan mekanis, label hilang, atau baut longgar sebelum MCB dinaikkan. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak ada kesalahan mekanis, label hilang, atau baut longgar sebelum MCB dinaikkan.</p>
  <h4>Poin bahasan</h4>
  <p>Inspeksi visual dilakukan dalam kondisi tanpa tegangan (dead test): verifikasi kesesuaian In/kurva terhadap gambar, kekencangan baut, penutupan end cap busbar, dan kebersihan panel. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dead test, LOTO (Lockout/Tagout), checklist serah terima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan periksa: 1) cek rating &amp; SNI tiap unit; 2) cek torsi baut &amp; uji tarik kabel; 3) cek warna kabel &amp; label grup; 4) pastikan pintu dan sekat pelindung terpasang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada serah terima PHB 12 modul, ditemukan 1 buah baut terminal belum dikencangkan penuh dan 1 ujung comb busbar terbuka tanpa end cap sehingga diperbaiki sebelum daya dimasukkan. Latihan 17.A: Susun 5 butir pemeriksaan visual wajib dalam kondisi mati sebelum sebuah PHB baru boleh disambungkan ke tegangan 230/400 V PLN.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan visual wajib dilakukan oleh teknisi berkompeten dengan APD sesuai.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak sebelum uji tahanan isolasi dan tegangan hidup.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menaikkan semua MCB setelah selesai merakit tanpa pengecekan ulang terminal dan end cap.</p>
  </details>
  <details>
  <summary><h3>B. Uji tahanan isolasi (megger) pada sirkit terlindung MCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur ketahanan isolasi antara L–N, L–PE, dan N–PE pada tegangan uji 500 V DC sebelum penyalaan. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur ketahanan isolasi antara L–N, L–PE, dan N–PE pada tegangan uji 500 V DC sebelum penyalaan.</p>
  <h4>Poin bahasan</h4>
  <p>PUIL mensyaratkan tahanan isolasi minimum ≥ 1,0 MΩ pada sistem 230/400 V (dengan seluruh beban sensitif elektronik dan SPD dilepas sementara). Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Insulation tester 500 V DC, batas lulus ≥ 1,0 MΩ (instalasi baru umumnya &gt; 50 MΩ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: 1) matikan suplai dan cabut seluruh lampu LED/AC/UPS; 2) ukur tiap jalur L–N, L–PE, N–PE; 3) catat hasil; 4) pastikan MCB OFF saat menguji segmen hilir terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur stopkontak ruang tamu yang baru ditarik terbaca 120 MΩ (L–N), 140 MΩ (L–PE), dan 95 MΩ (N–PE) pada 500 V DC sehingga lulus sangat aman. Latihan 17.B: Jika hasil uji isolasi satu grup MCB terbaca 0,4 MΩ antara L dan PE, tentukan status kelulusannya terhadap batas 1,0 MΩ PUIL dan tindakan korektif awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Perangkat elektronik seperti SPD/LED wajib diputus saat pengujian 500 V DC agar tidak rusak.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan protokol uji isolasi Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan bohlam LED dan adaptor TV tercolok saat menjalankan pengujian megger 500 V DC.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian mekanis tuas dan verifikasi fungsi trip-free</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan tuas MCB bergerak mulus tanpa macet setelah bertahun-tahun berada pada posisi ON. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tuas MCB bergerak mulus tanpa macet setelah bertahun-tahun berada pada posisi ON.</p>
  <h4>Poin bahasan</h4>
  <p>Operasi ON-OFF berkala (mis. tiap 6–12 bulan pada jadwal pemeliharaan terencana) membantu mencegah kontak lengket serta melatih kelancaran mekanisme pegas. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji mekanis, jadwal pemeliharaan 6–12 bulan, pemutusan beban terencana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: 1) beri tahu pengguna ruangan; 2) matikan beban berat terlebih dulu; 3) turunkan dan naikkan tuas MCB secara tegas; 4) pastikan tidak ada bunyi percikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gedung kantor kecil, seluruh MCB grup dinyalakan/dimatikan terencana saat libur akhir pekan setahun sekali dan unit yang tuasnya terasa seret langsung dijadwalkan penggantian. Latihan 17.C: Jelaskan mengapa menurunkan tuas MCB secara perlahan (setengah jalan) saat masih ada beban besar dapat mempercepat keausan kontak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak untuk menguji hubung singkat nyata secara manual di lokasi pelanggan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perawatan tombol uji (T) pada RCCB/RCBO.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan MCB diam di posisi ON selama 15 tahun tanpa pernah diperiksa atau diuji mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Pemindaian suhu inframerah (thermography) pada terminal MCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mendeteksi sambungan baut kendur atau beban timpang lebih dini melalui perbedaan suhu permukaan. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi sambungan baut kendur atau beban timpang lebih dini melalui perbedaan suhu permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemindaian dilakukan saat panel berbeban normal (≥50% beban puncak); kenaikan suhu &gt;10–15 °C di satu terminal dibanding terminal tetangga menandakan titik panas (hotspot). Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kamera termal IR, ΔT (°C), emisivitas permukaan plastik/tembaga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasi praktis: 1) ΔT &lt; 10 °C → normal; 2) ΔT 10–20 °C → jadwalkan pengencangan ulang; 3) ΔT &gt; 20 °C → indikasi bahaya, segera tindak lanjuti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemindaian PHB ruko, MCB C16 no. 3 terbaca 62 °C di terminal atas sementara tetangganya 36 °C (ΔT = 26 °C); pemeriksaan mati menemukan baut terminal kurang kencang 1 putaran. Latihan 17.D: Sebuah kamera termal mencatat suhu terminal atas MCB fasa R sebesar 58 °C, fasa S sebesar 38 °C, dan fasa T sebesar 39 °C pada beban setara; hitung ΔT fasa R dan tentukan tingkat urgensinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Kamera termal wajib dioperasikan pada jarak aman sesuai kategori tegangan panel.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan kontrol torsi baut pada Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendeteksi panas dengan menempelkan punggung jari langsung ke terminal bertegangan.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria penggantian MCB akibat penuaan atau pasca gangguan besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan kapan MCB wajib diganti baru meskipun tuasnya masih dapat dinaikkan kembali. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan MCB wajib diganti baru meskipun tuasnya masih dapat dinaikkan kembali.</p>
  <h4>Poin bahasan</h4>
  <p>MCB wajib diganti jika: pernah memutus hubung singkat mendekati Icn, casing retak/hangus, tuas longgar/gagal mengunci, atau sering trip jauh di bawah arus nominalnya. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>End of service life, penggantian identik rating/kurva, pelaporan riwayat panel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keputusan ganti: 1) catat kejadian trip gangguan besar; 2) periksa bekas jelaga hitam atau bau hangus plastik; 3) ganti dengan unit baru setara dan buang unit rusak agar tidak terpasang lagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah MCB C10 yang dua kali mengalami trip akibat korsleting hebat dan meninggalkan noda hitam di dekat lubang arc chute wajib langsung diganti meski masih menyala. Latihan 17.E: Sebutkan 3 tanda kerusakan fisik atau riwayat operasi yang mengharuskan sebuah MCB diganti baru walaupun secara mekanis tuasnya masih bisa dinaikkan ke posisi ON.</p>
  <h4>Batas Cakupan</h4>
  <p>Unit MCB yang sudah rusak dilarang dibongkar untuk diperbaiki sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keberlanjutan keselamatan jangka panjang instalasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus memakai kembali MCB yang sudah berbau gosong hanya karena masih menghantarkan listrik.</p>
  </details>
  <details>
  <summary><h3>F. Dokumentasi hasil uji dan kartu riwayat panel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyimpan catatan ukur (arus beban, Zs, isolasi, torsi) sebagai rujukan audit dan perawatan berikutnya. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpan catatan ukur (arus beban, Zs, isolasi, torsi) sebagai rujukan audit dan perawatan berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Rekam jejak yang rapi memudahkan teknisi baru membandingkan apakah kenaikan arus atau penurunan isolasi terjadi bertahap seiring waktu. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Logbook panel, data dasar (baseline), tanggal pengujian berkala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi minimum logbook: 1) tanggal dan nama penguji; 2) hasil ukur isolasi dan arus puncak per fasa; 3) daftar temuan dan tindakan penggantian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Catatan panel gedung menunjukkan arus fasa R meningkat dari 18 A (2024) menjadi 29 A (2026) sehingga manajer gedung dapat segera menyeimbangkan beban sebelum MCB C32 trip. Latihan 17.F: Rancang 5 kolom tabel logbook pemeliharaan tahunan PHB agar perubahan kondisi beban dan suhu terminal mudah dipantau.</p>
  <h4>Batas Cakupan</h4>
  <p>Format buku catatan dapat berupa lembar cetak di dalam pintu panel atau arsip digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh aktivitas uji Bab 17 ke dalam satu rekaman terukur.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan perbaikan dan penggantian MCB tanpa mencatat riwayat perubahan ukuran atau label.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Diagnosis dan Pemecahan Masalah Trip MCB</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metode sistematis untuk melokalisasi penyebab trip MCB—beban lebih, hubung singkat, panas panel, atau kerusakan internal—secara aman.</p>
  <details>
  <summary><h3>A. Membedakan gejala trip beban lebih vs trip hubung singkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi jenis gangguan dari jeda waktu trip dan perilaku tuas saat diuji. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi jenis gangguan dari jeda waktu trip dan perilaku tuas saat diuji.</p>
  <h4>Poin bahasan</h4>
  <p>Trip beban lebih terjadi setelah beberapa menit hingga jam dan tuas bisa naik sesaat setelah dingin; trip hubung singkat terjadi seketika (kurang dari 0,1 s) sering disertai bunyi letupan kecil. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Trip tertunda (termal), trip seketika (magnetik), clamp meter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis: 1) catat kapan dan setelah alat apa dinyalakan MCB turun; 2) ukur arus beban menggunakan tang ampere; 3) periksa fisik stopkontak/kabel bila trip seketika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB C16 yang selalu turun setelah setrika dan penanak nasi menyala 10 menit menandakan beban lebih termal (~18–20 A), bukan korsleting. Latihan 18.A: Seorang penghuni melaporkan MCB kamar tidur selalu turun tepat 0,1 detik setelah colokan lampu meja ditancapkan; simpulkan jenis tripnya (termal atau magnetik) dan langkah pemeriksaan pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib matikan suplai sebelum membongkar aksesori atau memeriksa kabel.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan pemahaman kurva waktu-arus pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti MCB ke ukuran lebih besar saat terjadi trip seketika tanpa mencari titik hubung singkat.</p>
  </details>
  <details>
  <summary><h3>B. Menangani MCB yang langsung trip tanpa beban tersambung</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melokalisasi gangguan di dalam jalur kabel konduit, kotak sambung lembap, atau MCB rusak internal. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melokalisasi gangguan di dalam jalur kabel konduit, kotak sambung lembap, atau MCB rusak internal.</p>
  <h4>Poin bahasan</h4>
  <p>Jika semua steker sudah dicabut namun MCB tetap langsung trip seketika saat dinaikkan, kemungkinan besar terdapat hubung singkat di kabel permanen atau mekanisme MCB macet. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Isolasi beban, uji lepas kabel keluar MCB, uji tahanan isolasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aman: 1) cabut semua beban; 2) matikan suplai &amp; lepas kabel keluar (Load) dari terminal MCB; 3) uji naikkan MCB tanpa kabel (cek rusak internal vs kabel); 4) ukur megger jalur kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat kabel keluar dilepas, MCB dapat bertahan ON normal; pengukuran megger menunjukkan L–N hanya 0,02 Ω sehingga gangguan dipastikan berada di kabel dalam dinding. Latihan 18.B: Jelaskan cara membedakan apakah penyebab trip tanpa beban berasal dari kerusakan mekanis internal MCB atau dari kabel instalasi yang terjepit paku di dinding.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran kontinuitas/megger wajib dilakukan pada kondisi kabel tanpa tegangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik isolasi bertahap yang aman.</p>
  <h4>Kesalahan umum</h4>
  <p>Berulang kali memaksa menaikkan tuas MCB saat terjadi hubung singkat aktif di kabel (berisiko merusak arc chute).</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis trip acak akibat panas panel atau baut longgar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menelusuri trip termal palsu yang terjadi walaupun tang ampere membaca arus masih di bawah In. Acuan utama: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelusuri trip termal palsu yang terjadi walaupun tang ampere membaca arus masih di bawah In.</p>
  <h4>Poin bahasan</h4>
  <p>Panas dari terminal longgar merambat langsung ke elemen bimetal internal MCB sehingga membuat MCB trip pada arus hanya 70–85% In. Sumber: Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>False thermal trip, perambatan panas terminal, pengecekan suhu IR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek lapangan: 1) ukur arus kerja dengan tang ampere; 2) bila I &lt; In tetapi bodi MCB sangat panas, matikan daya dan periksa tanda gosong/kendor di baut terminal; 3) bersihkan oksidasi dan kencangkan ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCB C20 yang terus turun pada arus hanya 15 A ditemukan memiliki baut terminal atas kendur dan isolasi kabel hitam berubah warna kecokelatan. Latihan 18.C: Mengapa tang ampere yang menunjukkan arus 13 A pada MCB C16 belum tentu membuktikan bahwa MCB tersebut cacat pabrik bila terminal atasnya terasa sangat panas?</p>
  <h4>Batas Cakupan</h4>
  <p>Jika plastik terminal sudah meleleh atau rapuh, unit MCB wajib diganti baru.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan kontrol torsi Bab 11.D dan termografi Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memvonis MCB rusak dan menggantinya tanpa memotong ujung kabel yang sudah menghitam dan getas.</p>
  </details>
  <details>
  <summary><h3>D. Menangani nuisance tripping pada beban inrush dan AC/pompa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan trip akibat arus mula sesaat yang sah dari kerusakan gulungan motor. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan trip akibat arus mula sesaat yang sah dari kerusakan gulungan motor.</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum mempertimbangkan perubahan dari kurva B ke C, pastikan arus beban tunak normal dan tidak ada masalah kapasitor start atau bantalan macet pada motor/kompresor. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus start I_start, arus tunak I_run, verifikasi kapasitor motor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur verifikasi: 1) ukur I_start puncak dan I_run; 2) periksa kondisi fisik motor/kompresor; 3) evaluasi apakah kurva B salah pakai untuk beban induktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pompa air 350 W yang membuat MCB B6 turun sesaat ketika start ternyata aman setelah dipindah ke jalur MCB C10 yang sebelumnya juga diperiksa bebas gangguan mekanis. Latihan 18.D: Sebelum mengganti MCB B10 ke C10 pada sebuah sirkit pompa, sebutkan 2 pemeriksaan penting yang wajib dilakukan (satu di sisi motor, satu di sisi nilai Zs kabel).</p>
  <h4>Batas Cakupan</h4>
  <p>Perubahan ke kurva C atau D wajib disertai cek ulang batas Zs_max (Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keseimbangan keandalan start dan keamanan pemutusan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti semua MCB yang sering trip menjadi kurva D tanpa melakukan pengukuran apa pun.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur penguncian aman (LOTO) saat perbaikan sirkit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga keselamatan teknisi dari penyalaan ulang tak sengaja ketika memperbaiki titik gangguan. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga keselamatan teknisi dari penyalaan ulang tak sengaja ketika memperbaiki titik gangguan.</p>
  <h4>Poin bahasan</h4>
  <p>Mematikan MCB grup saja belum cukup bila orang lain di rumah/gedung dapat menaikkannya kembali saat teknisi masih memegang kabel telanjang. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LOTO (Lockout/Tagout), gembok tuas MCB (padlock attachment), tag peringatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah LOTO: 1) matikan MCB target; 2) pasang kunci pengaman/tag peringatan bertulis nama teknisi dan jam; 3) verifikasi nol tegangan dengan multimeter sebelum menyentuh kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama penggantian stopkontak dapur yang rusak, memasang pengunci plastik dan kartu 'JANGAN DINAIKKAN — ADA PERBAIKAN' pada MCB C16 mencegah celaka saat penghuni lain pulang. Latihan 18.E: Tuliskan 3 informasi wajib yang harus tertera pada label peringatan saat MCB grup dimatikan untuk perbaikan instalasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Setelah perbaikan selesai, lakukan uji visual sebelum melepas kunci LOTO.</p>
  <h4>Keterkaitan</h4>
  <p>Menegakkan budaya K3 kelistrikan yang berlaku di seluruh seri buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan ucapan lisan 'tolong jangan dinyalakan' tanpa penguncian atau label fisik pada panel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Perancangan dan Lembar Kunci Pemilihan MCB</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh aturan emas pemilihan dan koordinasi MCB ke dalam satu alur kerja lima langkah siap pakai untuk lapangan.</p>
  <details>
  <summary><h3>A. Alur kerja 5 langkah standar pemilihan dan verifikasi MCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyatukan seluruh tahapan buku menjadi prosedur berurutan yang konsisten dan mudah diikuti. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan seluruh tahapan buku menjadi prosedur berurutan yang konsisten dan mudah diikuti.</p>
  <h4>Poin bahasan</h4>
  <p>Lima langkah inti: 1) tetapkan Isc lokasi &amp; pilih Icn; 2) hitung Ib &amp; KHA kabel (Iz), lalu pilih In; 3) pilih kurva B/C/D sesuai inrush; 4) terapkan derating suhu/grouping; 5) cek kutub, Zs_max, dan perangkat pendamping. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur 5 langkah, matriks verifikasi terpadu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eksekusi ringkas: jalankan langkah 1 sampai 5 tanpa melompati satu pun, lalu catat hasil akhir di lembar spesifikasi panel dan BOQ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sirkit AC 1 PK di rumah tipe 54 (Isc = 2 kA, Ib = 4 A, kabel 2,5 mm² Iz = 19,5 A, suhu 35 °C): 1) Icn 6 kA; 2) In = 10 atau 16 A; 3) kurva C; 4) derating aman; 5) 1P, Zs &lt; 1,37 Ω, lulus. Latihan 19.A: Terapkan alur kerja 5 langkah tersebut secara ringkas untuk menentukan MCB satu sirkit oven listrik 2.400 W (230 V) di rumah tinggal berjarak 20 m dari PHB (Isc = 3 kA).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus pemutus MCB ≤ 125 A; kebutuhan di atas itu dialihkan ke alur MCCB (Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum inti seluruh Bab 1 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke langkah memilih angka In tanpa mengecek arus hubung singkat dan kabel.</p>
  </details>
  <details>
  <summary><h3>B. Tabel kunci cepat Ib, In, kabel, kurva, dan Icn</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan acuan verifikasi cepat untuk sirkit akhir paling umum di rumah tinggal dan ruko. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan acuan verifikasi cepat untuk sirkit akhir paling umum di rumah tinggal dan ruko.</p>
  <h4>Poin bahasan</h4>
  <p>Acuan ringkas menghubungkan jenis sirkit (lampu, stopkontak, AC, water heater, kompor) dengan penampang kabel, kurva, dan batas pengaman standar. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks referensi cepat tegangan rendah 230 V 1 fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara pakai: gunakan tabel untuk pemeriksaan awal di lapangan, namun wajib verifikasi ulang bila jarak kabel panjang (&gt;25 m) atau suhu ruang ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lampu LED: NYM 1,5 mm² + C6/B6; Stopkontak umum: NYM 2,5 mm² + C10/C16; Water heater 2,4 kW: NYM 2,5 mm² + RCBO C16/30 mA. Latihan 19.B: Periksa satu baris konfigurasi berikut menggunakan tabel kunci cepat dan nyatakan lulus atau tidak lulus: 'Stopkontak dapur beban 2.200 W memakai kabel NYM 1,5 mm² dan MCB C20'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perhitungan khusus untuk instalasi industri atau kabel berinsulasi khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lembar rujukan praktis bersama panduan lapangan Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan nilai tabel cepat secara kaku tanpa memperhatikan derating ketika kabel ditarik 60 m di atap seng panas.</p>
  </details>
  <details>
  <summary><h3>C. Sepuluh kesalahan fatal paling sering pada pemilihan MCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengumpulkan pola kesalahan lapangan paling berbahaya beserta koreksi standarnya agar tidak terulang. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Permen ESDM No. 2 Tahun 2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengumpulkan pola kesalahan lapangan paling berbahaya beserta koreksi standarnya agar tidak terulang.</p>
  <h4>Poin bahasan</h4>
  <p>Kesalahan utama meliputi: menaikkan In melebihi KHA kabel, memakai MCB palsu tanpa SNI, mengabaikan Icn dekat trafo, memakai MCB AC untuk PLTS DC, serta mencampur netral antar-RCBO. Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Permen ESDM No. 2 Tahun 2018.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar larangan kritis (red flags).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit cepat: periksa setiap panel baru terhadap 10 red flags sebelum tanda tangan berita acara serah terima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu saja red flag aktif (mis. kabel 1,5 mm² di bawah MCB C25) cukup untuk menahan status layak operasi hingga diperbaiki. Latihan 19.C: Dari dua temuan lapangan berikut, tentukan mana yang paling mendesak diperbaiki: (a) stiker label MCB sedikit miring, atau (b) MCB C32 terpasang pada kabel NYM 2,5 mm².</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup aspek keselamatan jiwa dan keandalan instalasi dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Meneguhkan disiplin verifikasi sebelum penutupan proyek.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pelanggaran koordinasi kabel sepele selama listrik tetap menyala di hari pertama.</p>
  </details>
  <details>
  <summary><h3>D. Glosarium ringkas notasi dan parameter teknis MCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyamakan persepsi simbol dan istilah kunci di antara perancang, teknisi lapangan, dan auditor. Acuan utama: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyamakan persepsi simbol dan istilah kunci di antara perancang, teknisi lapangan, dan auditor.</p>
  <h4>Poin bahasan</h4>
  <p>Merangkum arti simbol Ib, In, Iz, I1, I2, Im, Icn, Ics, Icu, I²t, Zs, Ze, Cmin, k_T, dan k_g beserta satuannya dalam sistem SI. Sumber: SNI IEC 60898-1:2009 (IEC 60898-1) &amp; SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baku IEC 60898-1 dan PUIL 2011.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penerapan konsisten: selalu sertakan satuan (A, kA, V, Ω, s, mm², A²s, Nm) di setiap dokumen perhitungan teknis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh konsistensi penulisan: 'MCB C16 memiliki In = 16 A, I2 = 23,2 A, pita magnetik 80–160 A, Icn = 6 kA, dan Zs_max = 1,37 Ω pada U0 = 230 V'. Latihan 19.D: Tuliskan perbedaan definisi singkat antara Icn (IEC 60898-1), Ics (persentase Icn), dan Iz (KHA efektif kabel).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat istilah yang benar-benar dipakai di dalam buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pembaca lintas latar belakang menelusuri kembali bab terkait.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan penulisan huruf besar-kecil seperti menulis 'mA' menjadi 'MA' atau 'kA' menjadi 'KA'.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan menuju buku lanjutan rumpun Instalasi Listrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan hubungan kompetensi dari buku MCB ini menuju buku proteksi arus bocor, pentanahan, panel induk, dan MCCB. Acuan utama: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan kompetensi dari buku MCB ini menuju buku proteksi arus bocor, pentanahan, panel induk, dan MCCB.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah menguasai pemilihan dan koordinasi MCB ≤ 125 A, pembaca siap melangkah ke proteksi arus bocor (RCD/ELCB), pentanahan, serta pemutus daya berkapasitas besar MCCB (Buku 14). Sumber: SNI 0225:2011 (PUIL 2011, Bagian 4 &amp; 5) &amp; Panduan Ditjen Gatrik ESDM (Instalasi Listrik Voltase Rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta jalan belajar rumpun Instalasi Listrik Rumah dan Gedung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tindak lanjut kompetensi: 1) audit PHB di lokasi nyata menggunakan checklist Bab 17; 2) lanjutkan ke buku RCD/pentanahan (Buku 11) dan MCCB (Buku 14) sesuai kebutuhan beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang teknisi yang menguasai Buku 08 (denah/SLD), Buku 09 (aksesori), dan Buku 10 (MCB) sudah memiliki kompetensi utuh untuk merancang dan memverifikasi instalasi rumah tinggal modern. Latihan 19.E: Buat rencana belajar 1 paragraf yang menghubungkan materi buku MCB ini dengan satu kebutuhan nyata panel listrik di lingkungan Anda (rumah, ruko, atau kantor kecil).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaparkan isi teknis MCCB atau sistem SCADA industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup buku sekaligus transisi menuju Buku 11 dalam antrean Master Tracker.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan proses belajar pada pemahaman angka ampere saja tanpa menghubungkannya ke sistem pentanahan dan proteksi arus bocor.</p>
  </details>
</details>

