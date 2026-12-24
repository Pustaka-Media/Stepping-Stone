<h1>Pembangkit Uap: Konfigurasi PLTU dan Operasinya</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> konfigurasi PLTU subkritikal hingga ultra-superkritikal, siklus Rankine reheat dan regeneratif, sistem batubara dan boiler pipa air, turbin uap, kondensor, sistem air umpan, pengendalian emisi ESP/FGD/SCR, DCS dan prosedur start-up/shutdown, neraca energi serta fleksibilitas co-firing biomassa. Motor bakar ICE berada di <em>Blueprint Buku 24</em> dan siklus gabungan GTCC berada di <em>Blueprint Buku 26</em>.</p>

<details>
<summary><h2>Bab 1: Peran PLTU dalam Sistem Ketenagalistrikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas peran PLTU dalam sistem ketenagalistrikan dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Fungsi beban dasar (base-load) jaringan</h3></summary>
  <p><strong>Catatan:</strong> PLTU memasok daya kontinu ketika kebutuhan sistem relatif stabil (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran PLTU dalam pemenuhan beban dasar dan kecukupan daya.</p>
  <h4>Poin bahasan</h4><p>Operasi berkelanjutan menimbang keekonomian bahan bakar, ketersediaan unit, dan batas ramp.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban dasar ialah bagian kebutuhan daya yang bertahan sepanjang sebagian besar periode operasi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi listrik E = integral P dt, sedangkan faktor kapasitas = energi aktual dibagi energi maksimum selama periode.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit 500 MW beroperasi 8000 jam menghasilkan 4 000 000 MWh; Latihan: hitung energi unit 300 MW selama 7000 jam.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup pembangkit uap; motor bakar dibahas di Buku 24 dan GTCC di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Kebutuhan jaringan menentukan ukuran unit, cadangan operasi, dan strategi fleksibilitas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan faktor kapasitas dengan efisiensi termal.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi PLTU subkritikal, superkritikal, dan ultra-superkritikal</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi tekanan membantu membandingkan rancangan siklus dan kebutuhan material (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kelas subkritikal, superkritikal, dan ultra-superkritikal berdasarkan kondisi air.</p>
  <h4>Poin bahasan</h4><p>Titik kritis air sekitar 22,06 MPa dan 647,1 K menjadi acuan klasifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Subkritikal beroperasi di bawah tekanan kritis, sedangkan kelas lainnya memakai tekanan di atasnya dengan tingkat kondisi uap berbeda (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keadaan kritis ditentukan oleh pasangan tekanan dan suhu kritis air; efisiensi siklus dihitung sebagai kerja netto dibagi kalor masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Boiler 16 MPa bersifat subkritikal; Latihan: klasifikasikan boiler 25 MPa dan jelaskan pembanding tekanan kritisnya.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi tidak menetapkan desain turbin tertentu atau membahas siklus turbin gas.</p>
  <h4>Keterkaitan</h4><p>Tekanan kelas boiler memengaruhi pemilihan komponen, efisiensi, dan biaya pembangkit.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap tekanan saja menentukan seluruh tingkat efisiensi unit.</p>
  </details>
  <details>
  <summary><h3>C. Peta blok sistem utama PLTU</h3></summary>
  <p><strong>Catatan:</strong> Peta blok menunjukkan aliran energi dan fluida kerja antarsistem (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi hubungan boiler, turbin, kondensor, pompa, generator, dan sistem pendukung.</p>
  <h4>Poin bahasan</h4><p>Lintasan utama meliputi pemanasan air, ekspansi uap, kondensasi, pemompaan, dan konversi daya listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem utama PLTU adalah rangkaian peralatan yang mengubah energi bahan bakar menjadi listrik melalui siklus uap (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca energi tunak menyatakan kalor masuk dikurangi kalor keluar sama dengan kerja netto, dengan perubahan energi kinetik diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalor masuk 900 MW dan kalor keluar 540 MW memberi kerja siklus 360 MW; Latihan: tentukan kerja bila kalor masuk 750 MW dan keluar 450 MW.</p>
  <h4>Batas Cakupan</h4><p>Uraian berfokus pada blok pembangkit uap, bukan rincian sistem motor bakar atau turbin gas.</p>
  <h4>Keterkaitan</h4><p>Peta blok menjadi dasar penelusuran kehilangan energi pada subbab kinerja.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengabaikan daya bantu saat menafsirkan keluaran generator.</p>
  </details>
  <details>
  <summary><h3>D. Indikator kinerja heat rate dan efisiensi netto</h3></summary>
  <p><strong>Catatan:</strong> Heat rate menghubungkan masukan energi bahan bakar dengan listrik netto (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan indikator kinerja termal pembangkit.</p>
  <h4>Poin bahasan</h4><p>Efisiensi netto memakai keluaran setelah konsumsi daya bantu, sedangkan heat rate menyatakan energi masukan per energi listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Heat rate netto adalah kalor bahan bakar yang diperlukan untuk menghasilkan satu satuan energi listrik netto (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi netto = 3600 dibagi heat rate dalam kJ/kWh; heat rate = laju kalor masuk dibagi daya netto.</p>
  <h4>Contoh &amp; latihan</h4><p>Heat rate 9000 kJ/kWh setara efisiensi netto 40 persen; Latihan: hitung efisiensi untuk 10 000 kJ/kWh.</p>
  <h4>Batas Cakupan</h4><p>Indikator ini tidak menggantikan analisis emisi atau evaluasi keekonomian bahan bakar.</p>
  <h4>Keterkaitan</h4><p>Kinerja netto mengaitkan peta blok dengan konsumsi bahan bakar dan operasi unit.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai daya bruto sebagai penyebut efisiensi netto.</p>
  </details>
  <details>
  <summary><h3>E. Tantangan fleksibilitas terhadap EBT</h3></summary>
  <p><strong>Catatan:</strong> Variabilitas energi terbarukan meningkatkan kebutuhan respons operasi pembangkit konvensional (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kompromi antara fleksibilitas PLTU, efisiensi, dan batas peralatan.</p>
  <h4>Poin bahasan</h4><p>Ramp, waktu penyalaan, beban minimum, dan siklus termal membatasi kemampuan mengikuti perubahan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Fleksibilitas adalah kemampuan unit mengubah keluaran daya secara aman sesuai kebutuhan sistem (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju ramp = perubahan daya dibagi selang waktu, biasanya dinyatakan dalam MW per menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Perubahan 40 MW selama 20 menit memberi ramp 2 MW per menit; Latihan: hitung ramp untuk perubahan 30 MW selama 15 menit.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada PLTU dan tidak mengulas kendali turbin gas siklus gabungan.</p>
  <h4>Keterkaitan</h4><p>Kebutuhan fleksibilitas memengaruhi strategi beban dasar dan indikator kinerja netto.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menaikkan ramp tanpa mempertimbangkan tegangan termal komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Siklus Rankine Ideal dan Aktual</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas siklus rankine ideal dan aktual dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Diagram T-s dan h-s siklus Rankine</h3></summary>
  <p><strong>Catatan:</strong> Diagram sifat termodinamika memvisualisasikan lintasan ideal dan aktual siklus uap (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca keadaan fluida kerja dan menghitung kerja serta kalor siklus.</p>
  <h4>Poin bahasan</h4><p>Siklus ideal mencakup pemompaan isentropik, pemanasan tekanan tetap, ekspansi isentropik, dan kondensasi tekanan tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram T-s memetakan suhu terhadap entropi, sedangkan diagram h-s memetakan entalpi terhadap entropi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerja turbin = h3 dikurangi h4; kerja pompa = h2 dikurangi h1; efisiensi termal = kerja netto dibagi kalor masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kerja turbin 1200 kJ/kg dan pompa 12 kJ/kg, kerja netto 1188 kJ/kg; Latihan: hitung kerja netto untuk 1000 dan 10 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Analisis membahas siklus uap air dan tidak mencakup siklus daya motor bakar atau turbin gas.</p>
  <h4>Keterkaitan</h4><p>Pembacaan diagram menjadi landasan untuk menilai pengaruh tekanan dan suhu siklus.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap ekspansi aktual turbin tetap isentropik.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh tekanan boiler terhadap efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Tekanan boiler mengubah keadaan pemanasan dan kerja ekspansi siklus Rankine (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perubahan efisiensi ideal ketika tekanan boiler dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Tekanan lebih tinggi dapat meningkatkan efisiensi, tetapi juga mengubah kadar air keluaran turbin.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan boiler adalah tekanan fluida kerja pada proses penambahan kalor utama (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi Rankine = [(h3 dikurangi h4) dikurangi (h2 dikurangi h1)] dibagi (h3 dikurangi h2).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kalor masuk 2800 kJ/kg dan kerja netto 1100 kJ/kg, efisiensi 39,3 persen; Latihan: hitung efisiensi untuk 3000 dan 1200 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan mengisolasi tekanan dengan parameter lain tetap dan tidak merancang boiler.</p>
  <h4>Keterkaitan</h4><p>Hasil analisis tekanan perlu dibaca bersama batas kelembapan turbin.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyimpulkan tekanan lebih tinggi selalu menguntungkan tanpa memeriksa keluaran turbin.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh suhu uap superheat</h3></summary>
  <p><strong>Catatan:</strong> Superheat menaikkan entalpi masuk turbin dan mengubah kondisi ekspansi (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh suhu masuk turbin terhadap kerja dan efisiensi siklus.</p>
  <h4>Poin bahasan</h4><p>Suhu superheat yang meningkat umumnya menambah kerja spesifik dan dapat mengurangi kelembapan akhir ekspansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Uap superheat adalah uap yang suhunya melampaui suhu jenuh pada tekanan yang sama (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalor boiler per massa = h3 dikurangi h2; perubahan kerja turbin = perubahan h3 dikurangi perubahan h4.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan h3 sebesar 100 kJ/kg dengan h4 tetap menaikkan kerja turbin 100 kJ/kg; Latihan: hitung perubahan kerja bila kenaikannya 80 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak menentukan batas metalurgi atau rancangan pemanas superheat.</p>
  <h4>Keterkaitan</h4><p>Suhu superheat berinteraksi dengan tekanan boiler dan kelembapan uap keluar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah membandingkan suhu tanpa menjaga tekanan serta keadaan masuk lainnya tetap.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh tekanan kondensor vakum</h3></summary>
  <p><strong>Catatan:</strong> Tekanan kondensor memengaruhi tekanan balik turbin dan kerja ekspansi (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak perubahan tekanan kondensor terhadap keluaran siklus.</p>
  <h4>Poin bahasan</h4><p>Tekanan kondensor lebih rendah umumnya memperbesar penurunan entalpi turbin, tetapi dapat meningkatkan kelembapan keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Vakum kondensor berarti tekanan absolut kondensor berada di bawah tekanan atmosfer (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerja turbin spesifik = h masuk dikurangi h keluar; tekanan absolut = tekanan atmosfer dikurangi besar vakum ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada atmosfer 101,3 kPa dan vakum ukur 90,0 kPa, tekanan absolut 11,3 kPa; Latihan: hitung tekanan absolut untuk vakum ukur 85,0 kPa.</p>
  <h4>Batas Cakupan</h4><p>Analisis tidak mencakup desain menara pendingin atau sistem ekstraksi udara kondensor.</p>
  <h4>Keterkaitan</h4><p>Tekanan kondensor menentukan keadaan keluaran turbin pada diagram sifat uap.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memasukkan tekanan ukur vakum sebagai tekanan absolut.</p>
  </details>
  <details>
  <summary><h3>E. Kerugian irreversibilitas pompa dan turbin</h3></summary>
  <p><strong>Catatan:</strong> Efisiensi isentropik mengukur penyimpangan peralatan aktual dari proses adiabatik ideal (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerja aktual pompa dan turbin dengan memperhitungkan irreversibilitas.</p>
  <h4>Poin bahasan</h4><p>Gesekan, kebocoran, dan aliran tidak seragam menurunkan kinerja dibandingkan proses isentropik.</p>
  <h4>Definisi &amp; notasi</h4><p>Irreversibilitas adalah kehilangan kemampuan menghasilkan kerja akibat proses nyata yang tidak dapat dibalik (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi turbin = (h masuk dikurangi h keluar aktual) dibagi (h masuk dikurangi h keluar isentropik); efisiensi pompa = kerja isentropik dibagi kerja aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin dengan penurunan entalpi ideal 800 kJ/kg dan aktual 680 kJ/kg memiliki efisiensi 85 persen; Latihan: hitung efisiensi untuk 900 dan 765 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Model membahas efisiensi komponen siklus uap tanpa analisis getaran atau kendali mekanis.</p>
  <h4>Keterkaitan</h4><p>Efisiensi komponen aktual memperbarui perhitungan siklus dan heat rate netto.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai definisi rasio kerja turbin yang sama untuk pompa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Peningkatan Efisiensi: Reheat dan Regenerasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas peningkatan efisiensi: reheat dan regenerasi dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Siklus pemanasan ulang (reheat) bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Pemanasan ulang mengurangi kelembapan akhir turbin dan meningkatkan kerja siklus Rankine (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pengaruh tekanan dan suhu pemanasan ulang terhadap kerja bersih serta efisiensi.</p>
  <h4>Poin bahasan</h4><p>Hitung ekspansi bertahap, pemanasan ulang pada tekanan menengah, lalu ekspansi menuju kondensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemanasan ulang adalah pemanasan uap di antara dua tingkat ekspansi turbin (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerja turbin spesifik ialah w_t = (h_1 − h_2) + (h_3 − h_4), sedangkan panas masuk q_in = (h_1 − h_0) + (h_3 − h_2).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika h_1=3500, h_2=2900, h_3=3500, h_4=2400, dan h_0=200 kJ/kg, w_t=1700 kJ/kg; Latihan: hitung q_in.</p>
  <h4>Batas Cakupan</h4><p>Membahas siklus uap PLTU, bukan pembakaran motor bakar ICE Buku 24 atau siklus GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Hasil ekspansi menentukan mutu uap masuk kondensor dan melengkapi analisis efisiensi regeneratif.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kerja pompa atau memakai entalpi keluaran yang tidak sesuai tekanan aktual.</p>
  </details>
  <details>
  <summary><h3>B. Pemanas air umpan terbuka (deaerator)</h3></summary>
  <p><strong>Catatan:</strong> Deaerator mencampur uap ekstraksi dengan air umpan sekaligus membantu mengeluarkan gas terlarut (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan fraksi uap ekstraksi dari neraca massa dan energi pencampuran.</p>
  <h4>Poin bahasan</h4><p>Asumsikan pencampuran adiabatik, keadaan keluaran cair jenuh, serta tekanan ruang pencampur seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemanas terbuka adalah bejana tempat uap dan air umpan bercampur langsung (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu kilogram air umpan, y = (h_out − h_in)/(h_bleed − h_out), dari neraca energi adiabatik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika h_in=500, h_bleed=2800, dan h_out=700 kJ/kg, y=0,0952 (9,52%); Latihan: hitung y saat h_in=550 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Analisis mengabaikan kehilangan panas dan gas nonkondensabel selain fungsi pemisahan deaerator.</p>
  <h4>Keterkaitan</h4><p>Fraksi ekstraksi deaerator menjadi salah satu masukan neraca pemanas tertutup dan siklus regeneratif.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan aliran keluar cairan atau mencampur entalpi pada tekanan yang berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Pemanas air umpan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Pemanas tertutup memindahkan panas melalui permukaan tanpa mencampurkan kedua aliran (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pemanasan air umpan dan kebutuhan uap ekstraksi berdasarkan neraca energi.</p>
  <h4>Poin bahasan</h4><p>Tentukan keadaan masuk dan keluar kedua aliran serta nyatakan kehilangan panas bila signifikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemanas tertutup adalah penukar kalor antara uap ekstraksi dan air umpan yang terpisah (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca ideal memberi y(h_b − h_d) = h_fw,out − h_fw,in, dengan h_d entalpi drainase.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk h_b=3000, h_d=700, dan kenaikan entalpi air 100 kJ/kg, y=0,0435; Latihan: hitung y untuk kenaikan 120 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain mekanis tabung, korosi, atau kendali katup drainase secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Kenaikan entalpi air umpan menentukan beban ekstraksi uap dan efisiensi siklus.</p>
  <h4>Kesalahan umum</h4><p>Menganggap drainase selalu cair jenuh tanpa memeriksa tekanan serta kondisi keluaran pemanas.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan jumlah ekstraksi uap optimal</h3></summary>
  <p><strong>Catatan:</strong> Jumlah ekstraksi dipilih dengan menimbang kenaikan efisiensi, kerja turbin yang hilang, dan biaya peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi jumlah pemanas yang layak melalui perbandingan kinerja siklus dan kendala operasi.</p>
  <h4>Poin bahasan</h4><p>Susun neraca massa-energi tiap pemanas lalu bandingkan efisiensi marginal dengan biaya tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekstraksi optimal adalah susunan titik pengambilan uap yang memenuhi sasaran teknis dan ekonomi (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fraksi ekstraksi bertingkat diperoleh dari neraca tiap pemanas; efisiensi marginal = (η_n − η_n−1)/(C_n − C_n−1).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika η naik dari 0,400 menjadi 0,408 dan biaya naik Rp2 miliar, kenaikan efisiensi 0,008; Latihan: bandingkan alternatif berbiaya Rp3 miliar.</p>
  <h4>Batas Cakupan</h4><p>Optimasi dibatasi pada regenerasi siklus uap, bukan optimasi pembakaran atau konfigurasi GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Fraksi hasil optimasi digunakan dalam perhitungan efisiensi termal dan kebutuhan uap turbin.</p>
  <h4>Kesalahan umum</h4><p>Memilih pemanas terbanyak tanpa memperhitungkan biaya, rugi tekanan, dan fleksibilitas beban.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan efisiensi termal siklus regeneratif</h3></summary>
  <p><strong>Catatan:</strong> Efisiensi regeneratif dihitung dari kerja bersih dibagi panas eksternal yang masuk ke siklus (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun neraca energi siklus dengan aliran ekstraksi dan pemanasan umpan.</p>
  <h4>Poin bahasan</h4><p>Gunakan tabel keadaan, fraksi aliran tiap ruas turbin, kerja pompa, dan panas boiler.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi termal adalah perbandingan kerja bersih siklus terhadap panas eksternal total (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>η_th = (w_t − w_p)/q_in; kerja turbin total dijumlahkan per ruas dengan laju massa aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk w_t=1200, w_p=10, dan q_in=2800 kJ/kg, η_th=0,425; Latihan: hitung η_th bila w_t=1150 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan keadaan tunak mengabaikan rugi mekanis generator dan konsumsi daya bantu kecuali dinyatakan.</p>
  <h4>Keterkaitan</h4><p>Nilai efisiensi menjadi dasar perbandingan heat rate dan evaluasi konfigurasi pemanas.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan laju massa penuh pada seluruh ruas turbin setelah sebagian uap diekstraksi.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan heat rate subkritikal vs USC</h3></summary>
  <p><strong>Catatan:</strong> Tekanan dan suhu uap lebih tinggi dapat meningkatkan efisiensi, tetapi hasil bergantung pada desain dan kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kinerja termal pembangkit subkritikal dan ultra-superkritis secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Bandingkan heat rate bersih pada batas sistem, mutu batubara, beban, dan kondisi lingkungan yang setara.</p>
  <h4>Definisi &amp; notasi</h4><p>Heat rate adalah energi bahan bakar masukan per satuan energi listrik keluaran (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>HR = 3600/η_net dalam kJ/kWh, dengan η_net dinyatakan sebagai pecahan tanpa dimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika η_net subkritikal 0,38, HR=9474 kJ/kWh; Latihan: hitung HR USC pada η_net=0,42.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan tidak menetapkan angka universal dan tidak mencakup siklus gabungan GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Heat rate menghubungkan efisiensi siklus uap dengan konsumsi bahan bakar yang dibahas pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan heat rate bruto dengan heat rate bersih atau memakai basis nilai kalor berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sistem Penanganan Bahan Bakar Batubara</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sistem penanganan bahan bakar batubara dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Karakteristik nilai kalor HHV/LHV dan kadar abu</h3></summary>
  <p><strong>Catatan:</strong> Nilai kalor dan abu memengaruhi kebutuhan bahan bakar, perpindahan panas, serta penanganan residu (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan HHV dan LHV serta menghitung konsekuensi kadar abu batubara.</p>
  <h4>Poin bahasan</h4><p>Nyatakan basis analisis, kadar air, hidrogen, abu, dan apakah panas kondensasi uap air dihitung.</p>
  <h4>Definisi &amp; notasi</h4><p>HHV memasukkan panas kondensasi produk air, sedangkan LHV tidak memasukkannya (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Massa abu = massa batubara × fraksi abu; selisih HHV-LHV bergantung pada air hasil pembakaran dan kadar air.</p>
  <h4>Contoh &amp; latihan</h4><p>Batubara 1000 kg dengan abu 12 persen menghasilkan 120 kg abu; Latihan: hitung abu untuk 750 kg pada 8 persen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis laboratorium rinci atau kimia emisi selain pengaruh komposisi terhadap pembakaran.</p>
  <h4>Keterkaitan</h4><p>Nilai kalor menjadi dasar laju pasokan batubara menuju pulverizer dan burner.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan HHV dan LHV tanpa menyamakan basis kadar air serta kondisi sampel.</p>
  </details>
  <details>
  <summary><h3>B. Pengangkutan, penimbunan, dan penghancuran</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian penanganan menjaga aliran batubara dari penerimaan hingga ukuran umpan penggilingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapasitas aliran dan kebutuhan reduksi ukuran sebelum pulverizer.</p>
  <h4>Poin bahasan</h4><p>Tinjau konveyor, pengumpan, timbunan, penghancur, pengendalian debu, serta kapasitas tiap tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghancuran awal memperkecil bongkah batubara sebelum penggilingan halus (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju massa ṁ = ρ_b A v, dengan ρ_b massa jenis curah, A luas penampang, dan v kecepatan aliran.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ρ_b=800 kg/m³, A=0,20 m², dan v=1,5 m/s, ṁ=240 kg/s; Latihan: hitung ṁ pada v=1,2 m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain struktur konveyor, perhitungan geoteknik timbunan, atau spesifikasi vendor.</p>
  <h4>Keterkaitan</h4><p>Ukuran hasil penghancur menentukan beban dan kestabilan operasi pulverizer.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kapasitas puncak, segregasi ukuran, dan penumpukan material pada titik transfer.</p>
  </details>
  <details>
  <summary><h3>C. Pulverizer dan pengeringan udara primer</h3></summary>
  <p><strong>Catatan:</strong> Pulverizer menggiling batubara sekaligus menggunakan udara primer untuk pengeringan dan pengangkutan serbuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir kebutuhan panas pengeringan dan aliran udara primer secara konseptual.</p>
  <h4>Poin bahasan</h4><p>Periksa kelembapan batubara, suhu udara, kapasitas penggilingan, serta batas keselamatan peralatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Udara primer adalah aliran udara yang membawa batubara halus dari pulverizer menuju burner (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panas pengeringan pendekatan Q = m_w[c_p(T_out − T_in) + h_fg], untuk penguapan massa air m_w.</p>
  <h4>Contoh &amp; latihan</h4><p>Menguapkan 1 kg air pada pendekatan h_fg=2257 kJ/kg memerlukan 2257 kJ; Latihan: hitung untuk 2,5 kg air.</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan setelan operasi pabrik tertentu atau petunjuk modifikasi perangkat keselamatan pulverizer.</p>
  <h4>Keterkaitan</h4><p>Kehalusan dan kelembapan serbuk memengaruhi distribusi bahan bakar ke burner.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh panas udara tersedia untuk penguapan tanpa memperhitungkan rugi panas dan pemanasan padatan.</p>
  </details>
  <details>
  <summary><h3>D. Distribusi batubara halus ke burner</h3></summary>
  <p><strong>Catatan:</strong> Distribusi serbuk yang merata membantu kestabilan nyala dan pembagian beban panas antarbuner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pembagian laju batubara ke burner berdasarkan fraksi aliran.</p>
  <h4>Poin bahasan</h4><p>Evaluasi keseimbangan jalur, tekanan, konsentrasi serbuk, dan keseragaman pengumpanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi burner adalah pembagian aliran batubara halus dari pulverizer ke beberapa titik pembakaran (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju ke burner i ialah ṁ_i = x_i ṁ_total, dengan jumlah seluruh fraksi x_i sama dengan satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran total 20 kg/s dengan fraksi 0,25 memberi 5 kg/s ke satu burner; Latihan: hitung aliran untuk fraksi 0,18.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain burner, strategi penyalaan, atau penyetelan pembakaran spesifik unit.</p>
  <h4>Keterkaitan</h4><p>Distribusi serbuk melanjutkan fungsi pulverizer dan memengaruhi pelepasan panas boiler.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembagian sama rata tanpa memeriksa hambatan jalur dan kondisi pengumpan.</p>
  </details>
  <details>
  <summary><h3>E. Mitigasi risiko swabakar (self-combustion)</h3></summary>
  <p><strong>Catatan:</strong> Pemanasan sendiri dapat berkembang pada timbunan akibat oksidasi, kondisi lembap, dan pelepasan panas yang terhambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali indikator risiko dan menerapkan prinsip pencegahan serta respons sesuai prosedur keselamatan.</p>
  <h4>Poin bahasan</h4><p>Terapkan pemantauan suhu, rotasi stok, pengendalian debu, inspeksi, dan pelaporan kenaikan suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Swabakar adalah penyalaan akibat panas oksidasi yang terakumulasi tanpa sumber api luar langsung (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca panas timbunan: laju akumulasi = laju pembentukan panas oksidasi − laju pelepasan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika panas terbentuk 12 kW dan dilepas 9 kW, akumulasi 3 kW; Latihan: hitung akumulasi saat pelepasan 14 kW.</p>
  <h4>Batas Cakupan</h4><p>Tindakan darurat mengikuti prosedur fasilitas dan petugas berwenang, bukan panduan pemadaman mandiri.</p>
  <h4>Keterkaitan</h4><p>Pengelolaan timbunan melengkapi sistem penerimaan dan menjaga pasokan bahan bakar yang aman.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan titik panas atau mengganggu timbunan tanpa penilaian risiko dan izin keselamatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Boiler Pipa Air dan Permukaan Pemanas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas boiler pipa air dan permukaan pemanas dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Ruang bakar dan waterwall evaporator</h3></summary>
  <p><strong>Catatan:</strong> Bahas perpindahan panas radiasi, sirkulasi air, dan pembentukan campuran uap-air pada dinding ruang bakar (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyerapan panas ruang bakar dan penguapan air pada waterwall.</p>
  <h4>Poin bahasan</h4><p>Tinjau fluks panas radiasi, kenaikan entalpi, sirkulasi alami, dan risiko dryout lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Waterwall ialah panel pipa berisi air yang menyerap panas ruang bakar dan menghasilkan campuran uap-air (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan q = σεA(T_g^4 − T_w^4) dan ṁ(h_out − h_in) = Q_abs untuk menghubungkan radiasi dengan penguapan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A = 10 m², ε = 0,8, T_g = 1500 K, T_w = 600 K, radiasi bersih sekitar 2,24 MW; Latihan: hitung daya jika luas 12 m².</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada boiler stasioner, tidak mengambil alih motor bakar ICE Buku 24 atau siklus GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Hubungkan beban waterwall dengan pemisahan uap-air di steam drum dan pengaturan udara pembakaran.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap seluruh fluks radiasi terserap tanpa memperhitungkan emisivitas dan rugi panas.</p>
  </details>
  <details>
  <summary><h3>B. Steam drum dan pemisahan uap-air</h3></summary>
  <p><strong>Catatan:</strong> Uraikan pemisahan gravitasi, siklon, pengeringan uap, serta kendali level drum (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai mutu uap keluar dan kestabilan inventori air dalam drum.</p>
  <h4>Poin bahasan</h4><p>Bahas carryover, separator, demister, level swell, dan pengukuran tiga unsur.</p>
  <h4>Definisi &amp; notasi</h4><p>Steam drum ialah bejana yang memisahkan uap dari campuran keluaran evaporator dan menampung air sirkulasi (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kualitas uap x = (h − h_f)/h_fg; neraca massa drum: dm/dt = ṁ_masuk − ṁ_keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada h = 1800 kJ/kg, h_f = 800 kJ/kg, h_fg = 2000 kJ/kg, x = 0,50; Latihan: hitung x untuk h = 1900 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Bahas drum boiler subkritikal, bukan rancangan separator proses kimia atau mesin pembakaran internal.</p>
  <h4>Keterkaitan</h4><p>Keluaran drum memasok uap jenuh ke superheater dan menerima campuran dari waterwall evaporator.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan level drum sesaat dengan massa air karena swell dan shrink mengubah pembacaan.</p>
  </details>
  <details>
  <summary><h3>C. Superheater primer dan sekunder</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan pemanasan lanjut bertahap, distribusi temperatur logam, dan pengendalian temperatur uap utama (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan entalpi uap serta mengenali batas temperatur material tabung.</p>
  <h4>Poin bahasan</h4><p>Bandingkan lintasan primer dan sekunder, attemperator, fluks panas, serta pemantauan temperatur keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Superheater memanaskan uap di atas temperatur jenuhnya pada tekanan operasi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca sisi uap Q = ṁ_s(h_2 − h_1); pendekatan cairan superpanas memakai Δh ≈ c_pΔT.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ṁ_s = 20 kg/s, c_p = 2,3 kJ/(kg·K), dan ΔT = 100 K, Q ≈ 4,6 MW; Latihan: hitung Q untuk 25 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya permukaan pemanas uap boiler; tidak mencakup pembakaran ICE Buku 24 atau turbin gas GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Temperatur superheater dipengaruhi kondisi pembakaran dan menentukan masukan uap ke turbin.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengabaikan temperatur kulit tabung saat temperatur rata-rata uap masih memenuhi sasaran.</p>
  </details>
  <details>
  <summary><h3>D. Reheater, economizer, dan air preheater</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan pemulihan panas gas buang untuk pemanasan ulang uap, air umpan, dan udara pembakaran (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan pemanfaatan panas dan dampaknya terhadap efisiensi boiler.</p>
  <h4>Poin bahasan</h4><p>Tinjau pinch, approach, kebocoran silang, korosi, dan penurunan tekanan tiap permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Reheater memanaskan kembali uap ekspansi antara, economizer memanaskan air umpan, dan air preheater memanaskan udara masuk (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap penukar, Q = ṁc_pΔT; efektivitas ε = Q_aktual/Q_maksimum berdasarkan batas kapasitas panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Air 5 kg/s dengan c_p = 4,18 kJ/(kg·K) naik 40 K menyerap 836 kW; Latihan: hitung daya untuk kenaikan 35 K.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sisi boiler dan pemulihan panas gas buang, bukan siklus gabungan GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Gas buang memasok permukaan secara berurutan, sementara reheater menerima uap dari turbin tekanan tinggi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menilai efisiensi hanya dari kenaikan temperatur tanpa memeriksa kehilangan tekanan dan kebocoran.</p>
  </details>
  <details>
  <summary><h3>E. Boiler once-through pada tekanan superkritikal</h3></summary>
  <p><strong>Catatan:</strong> Terangkan aliran sekali lintas, transisi sifat fluida dekat titik kritis, dan kendali beban (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan boiler once-through dari boiler drum melalui neraca aliran dan pengaturan temperatur.</p>
  <h4>Poin bahasan</h4><p>Bahas pompa air umpan, pemisah saat start, zona pemanasan, serta kendali rasio bahan bakar-air.</p>
  <h4>Definisi &amp; notasi</h4><p>Boiler once-through mengalirkan air melalui rangkaian pemanas tanpa sirkulasi berulang melalui steam drum (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca energi stasioner: Q̇ − Ẇ + Σṁh_masuk − Σṁh_keluar = 0; kerja pompa ideal w_p ≈ vΔp.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan v = 0,001 m³/kg dan Δp = 20 MPa, w_p ≈ 20 kJ/kg; Latihan: hitung kerja untuk kenaikan tekanan 25 MPa.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada boiler uap superkritikal, tidak merinci turbin gas GTCC Buku 26 atau motor ICE Buku 24.</p>
  <h4>Keterkaitan</h4><p>Pengendalian temperatur keluaran bergantung pada aliran air, pembakaran, dan permukaan superheater.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menerapkan konsep kualitas uap jenuh secara langsung pada fluida superkritis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sistem Udara Pembakaran dan Gas Buang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sistem udara pembakaran dan gas buang dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Forced draft fan (FD) dan induced draft fan (ID)</h3></summary>
  <p><strong>Catatan:</strong> Bahas fungsi kipas FD dan ID, karakteristik sistem, serta daya listrik penggerak (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan daya kipas dari debit, kenaikan tekanan, dan efisiensi.</p>
  <h4>Poin bahasan</h4><p>Tinjau kurva kipas, tahanan saluran, kontrol sudu, dan margin operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>FD memasok udara pembakaran, sedangkan ID menarik gas buang dan menjaga tekanan ruang bakar (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya poros kipas P = V̇Δp/η; hukum kesebangunan memberi V̇ ∝ N dan Δp ∝ N².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V̇ = 50 m³/s, Δp = 3000 Pa, η = 0,75, P = 200 kW; Latihan: hitung daya pada 60 m³/s.</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya sistem kipas boiler, tidak mencakup kompresor turbin gas dalam GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>FD memasok udara ke pembakar, sedangkan ID menarik gas melewati permukaan pemanas dan alat kendali emisi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai tekanan statis saja tanpa memperhitungkan efisiensi kipas dan kehilangan saluran.</p>
  </details>
  <details>
  <summary><h3>B. Primary air fan (PA) untuk pulverizer</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan fungsi udara primer untuk pengeringan, pengangkutan serbuk, dan kestabilan pembakar batubara (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kebutuhan udara primer berdasarkan pengangkutan serbuk dan kondisi pengeringan.</p>
  <h4>Poin bahasan</h4><p>Tinjau temperatur udara, rasio udara-batubara, kecepatan saluran, serta risiko pengendapan.</p>
  <h4>Definisi &amp; notasi</h4><p>PA fan memasok udara yang membawa serbuk batubara dari pulverizer menuju pembakar (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio massa udara primer R_pa = ṁ_pa/ṁ_b; daya kipas P = V̇Δp/η.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ṁ_pa = 12 kg/s dan ṁ_b = 3 kg/s, R_pa = 4 kg/kg; Latihan: hitung rasio jika udara 15 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Bahas hanya pengangkutan bahan bakar padat pada boiler; tidak mengulas sistem asupan motor ICE Buku 24.</p>
  <h4>Keterkaitan</h4><p>Debit PA memengaruhi pengeringan pulverizer dan distribusi bahan bakar ke zona pembakaran.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menaikkan udara primer tanpa mengevaluasi kecepatan angkut dan kestabilan nyala.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian excess air dan oksigen sisa</h3></summary>
  <p><strong>Catatan:</strong> Ulas stoikiometri pembakaran, pengukuran oksigen gas buang, dan koreksi udara untuk efisiensi (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kebutuhan udara teoritis dengan udara aktual dan oksigen sisa.</p>
  <h4>Poin bahasan</h4><p>Bahas analisis bahan bakar, rasio udara lebih, sensor oksigen, dan kompromi emisi karbon monoksida.</p>
  <h4>Definisi &amp; notasi</h4><p>Excess air ialah udara pembakaran aktual yang melampaui kebutuhan stoikiometrik (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persen udara lebih = 100(λ − 1), dengan λ = udara aktual/udara stoikiometrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika λ = 1,20, udara lebih = 20 persen; Latihan: hitung udara lebih untuk λ = 1,15.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pembakaran boiler, bukan pengendalian campuran motor bakar ICE Buku 24.</p>
  <h4>Keterkaitan</h4><p>Oksigen sisa membantu penyetelan FD dan PA, tetapi perlu dibaca bersama karbon monoksida.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap oksigen sisa tinggi selalu menjamin pembakaran sempurna dan efisien.</p>
  </details>
  <details>
  <summary><h3>D. Keseimbangan draft negatif ruang bakar</h3></summary>
  <p><strong>Catatan:</strong> Jabarkan keseimbangan tekanan sisi udara dan gas buang untuk mencegah kebocoran keluar (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pengaturan tekanan ruang bakar relatif terhadap tekanan ambien.</p>
  <h4>Poin bahasan</h4><p>Tinjau sensor tekanan, respons damper ID, gangguan beban, dan perlindungan tekanan lebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Draft negatif ialah tekanan ruang bakar yang sedikit lebih rendah daripada tekanan atmosfer sekitarnya (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Draft relatif Δp = p_ruang − p_atmosfer; kondisi negatif mensyaratkan Δp kurang dari nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika p_ruang = 99,7 kPa dan p_atmosfer = 100,0 kPa, Δp = −0,3 kPa; Latihan: hitung draft saat tekanan ruang 99,5 kPa.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kendali draft boiler, bukan sistem ventilasi gedung atau mesin pembakaran internal.</p>
  <h4>Keterkaitan</h4><p>ID fan mengatur tekanan ruang, sedangkan FD dan PA menentukan aliran masuk.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengejar draft terlalu negatif sehingga udara palsu masuk dan menurunkan efisiensi.</p>
  </details>
  <details>
  <summary><h3>E. Pembersihan slag dengan sootblower</h3></summary>
  <p><strong>Catatan:</strong> Terangkan pelepasan deposit dengan uap atau udara bertekanan dan pengaruhnya terhadap perpindahan panas (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tujuan pembersihan serta mengidentifikasi risiko erosi dan kejutan termal.</p>
  <h4>Poin bahasan</h4><p>Bahas urutan pembersihan, tekanan media, lokasi deposit, dan pemantauan beda tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sootblower ialah perangkat yang mengarahkan semburan media untuk melepaskan jelaga atau deposit dari permukaan pemanas (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju panas Q̇ = UAΔT_lm; deposit menurunkan U sehingga pembersihan dapat memulihkan perpindahan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika U naik dari 40 menjadi 50 W/(m²·K), A = 100 m², dan ΔT_lm = 200 K, Q̇ bertambah 200 kW; Latihan: hitung kenaikan untuk ΔU = 8 W/(m²·K).</p>
  <h4>Batas Cakupan</h4><p>Bahas pembersihan permukaan boiler, tidak mencakup perawatan turbin atau sistem pembakaran ICE Buku 24.</p>
  <h4>Keterkaitan</h4><p>Efektivitas pembersihan memengaruhi temperatur gas buang, beda tekanan, dan efisiensi permukaan pemanas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengoperasikan sootblower berlebihan sehingga tabung mengalami erosi atau kejutan termal.</p>
  </details>
  <details>
  <summary><h3>F. Pencegahan korosi titik embun asam</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan kondensasi asam sulfat pada permukaan dingin dan pengendalian temperatur gas buang (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi yang memicu korosi titik embun pada sisi gas buang.</p>
  <h4>Poin bahasan</h4><p>Tinjau kandungan sulfur, kelembapan, temperatur permukaan, bahan bakar, dan strategi pemanasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Korosi titik embun asam terjadi saat uap asam mengembun pada permukaan yang cukup dingin (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin temperatur ΔT_m = T_permukaan − T_titik_embun_asam; margin positif membantu menghindari kondensasi lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T_permukaan = 150 °C dan titik embun asam = 130 °C, ΔT_m = 20 K; Latihan: hitung margin untuk permukaan 145 °C.</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada korosi sisi gas buang boiler, bukan korosi mesin ICE Buku 24 atau GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Temperatur gas buang dipengaruhi air preheater, kandungan sulfur, dan pengaturan udara pembakaran.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai temperatur gas rata-rata sebagai pengganti temperatur minimum permukaan logam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Turbin Uap dan Sudu Ekspansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas turbin uap dan sudu ekspansi dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Turbin tekanan tinggi, menengah, dan rendah (HP/IP/LP)</h3></summary>
  <p><strong>Catatan:</strong> Pembagian silinder mengikuti ekspansi uap dan kebutuhan pemanasan ulang, dengan rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pembagian ekspansi uap pada turbin HP, IP, dan LP dalam siklus PLTU.</p>
  <h4>Poin bahasan</h4><p>Uap mengembang dari tekanan tinggi menuju tekanan kondensor, sementara pemanasan ulang dapat dilakukan antara silinder HP dan IP.</p>
  <h4>Definisi &amp; notasi</h4><p>Silinder HP, IP, dan LP adalah bagian turbin yang menerima uap pada rentang tekanan berbeda (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerja spesifik turbin ideal adalah w = h masuk − h keluar; efisiensi isentropik turbin adalah (h masuk − h keluar aktual) dibagi (h masuk − h keluar isentropik).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika h masuk 3.400 kJ/kg, h keluar aktual 2.600 kJ/kg, dan h keluar isentropik 2.500 kJ/kg, efisiensinya 88,9 persen; Latihan: hitung kerja spesifiknya.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada ekspansi uap turbin PLTU dan tidak mengambil alih motor bakar ICE Buku 24 atau GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Perhitungan keadaan keluar turbin menjadi masukan untuk analisis kondensor pada Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menyamakan tekanan antar silinder tanpa memperhitungkan rugi aliran dan pemanasan ulang.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip impuls vs reaksi pada tingkat sudu</h3></summary>
  <p><strong>Catatan:</strong> Tingkat impuls dan reaksi dibedakan melalui lokasi penurunan tekanan, dengan rujukan (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konversi energi pada sudu tetap dan sudu bergerak.</p>
  <h4>Poin bahasan</h4><p>Pada tingkat impuls, penurunan tekanan utama terjadi di nosel; pada tingkat reaksi, tekanan juga turun sepanjang sudu bergerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat reaksi adalah bagian penurunan entalpi statik tingkat yang terjadi pada rotor (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Derajat reaksi R = penurunan entalpi rotor dibagi penurunan entalpi tingkat; kerja Euler per massa adalah w = U kali perubahan komponen kecepatan tangensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika penurunan entalpi rotor 24 kJ/kg dan tingkat 60 kJ/kg, R = 0,40; Latihan: hitung R untuk penurunan rotor 18 kJ/kg dan tingkat 45 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Analisis dibatasi pada tingkat sudu turbin uap dan tidak membahas kompresor atau turbin gas GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Pemilihan karakteristik tingkat memengaruhi distribusi ekspansi antara silinder HP, IP, dan LP pada Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menganggap tingkat reaksi tidak mengalami penurunan tekanan pada rotor.</p>
  </details>
  <details>
  <summary><h3>C. Pengaturan aliran dengan katup governor</h3></summary>
  <p><strong>Catatan:</strong> Katup governor mengatur masukan uap sesuai beban dan kendali kecepatan, dengan rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan pembukaan katup, laju alir uap, dan daya turbin.</p>
  <h4>Poin bahasan</h4><p>Pengaturan dapat memakai throttling atau urutan pembukaan katup, dengan perubahan tekanan dan laju alir mengikuti karakteristik sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup governor adalah katup kendali yang memodulasi aliran uap menuju turbin untuk memenuhi permintaan beban (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya turbin ideal diperkirakan P = laju alir massa kali penurunan entalpi; proses throttling ideal memenuhi h sebelum = h sesudah.</p>
  <h4>Contoh &amp; latihan</h4><p>Laju alir 120 kg/s dengan penurunan entalpi 800 kJ/kg menghasilkan 96 MW ideal; Latihan: hitung daya untuk 95 kg/s dan 720 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup kendali aliran uap turbin PLTU, bukan kendali bahan bakar motor bakar ICE Buku 24.</p>
  <h4>Keterkaitan</h4><p>Perintah governor berkaitan dengan proteksi overspeed dan katup stop utama pada Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menganggap throttling menghasilkan kerja poros, padahal throttling ideal bersifat isentalpik.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi overspeed dan katup stop utama</h3></summary>
  <p><strong>Catatan:</strong> Proteksi overspeed mengisolasi uap saat kecepatan melampaui batas rancangan, dengan rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan fungsi proteksi kecepatan lebih dan katup stop utama.</p>
  <h4>Poin bahasan</h4><p>Sensor kecepatan memicu trip, lalu katup stop menutup cepat untuk menghentikan masukan energi uap.</p>
  <h4>Definisi &amp; notasi</h4><p>Overspeed adalah kondisi putaran turbin melampaui ambang trip yang ditetapkan produsen dan standar operasi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan relatif terhadap nominal dihitung sebagai n relatif = n aktual dibagi n nominal kali 100 persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Putaran aktual 3.300 rpm terhadap nominal 3.000 rpm setara 110 persen; Latihan: hitung persentase untuk 3.240 rpm dan nominal 3.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Uraian terbatas pada prinsip proteksi turbin uap dan tidak menetapkan setelan trip untuk unit tertentu.</p>
  <h4>Keterkaitan</h4><p>Katup stop bekerja bersama governor Bab 7C, tetapi memiliki fungsi isolasi keselamatan yang berbeda.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menganggap katup governor saja cukup sebagai perangkat isolasi darurat.</p>
  </details>
  <details>
  <summary><h3>E. Risiko erosi tetesan air di tingkat akhir LP</h3></summary>
  <p><strong>Catatan:</strong> Kelembapan uap pada keluaran LP dapat merusak sudu melalui tumbukan tetesan, dengan rujukan (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pembentukan kelembapan dan dampaknya pada sudu akhir turbin LP.</p>
  <h4>Poin bahasan</h4><p>Ekspansi hingga tekanan kondensor dapat membawa uap ke wilayah dua fase, sehingga tetesan air mempercepat erosi.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi kering adalah rasio massa uap terhadap massa total campuran uap dan cairan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk campuran jenuh, h = hf + x kali hfg, sehingga fraksi kering x = (h − hf) dibagi hfg.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika h = 2.300 kJ/kg, hf = 500 kJ/kg, dan hfg = 2.200 kJ/kg, x = 0,818; Latihan: hitung x untuk h 2.250 kJ/kg dengan data jenuh yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada kelembapan dan erosi sudu LP, bukan analisis metalurgi rinci atau desain sudu.</p>
  <h4>Keterkaitan</h4><p>Kondisi keluaran LP menentukan beban termal dan tekanan masuk kondensor pada Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menafsirkan fraksi kering sebagai persentase massa cairan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kondensor, Sistem Vakum, dan Pendinginan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kondensor, sistem vakum, dan pendinginan dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Fungsi kondensor permukaan (surface condenser)</h3></summary>
  <p><strong>Catatan:</strong> Kondensor permukaan memisahkan uap buang dari air pendingin melalui permukaan perpindahan panas, dengan rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondensasi uap buang dan pembentukan tekanan balik turbin.</p>
  <h4>Poin bahasan</h4><p>Uap mengembun di sisi cangkang, sedangkan air pendingin mengalir di dalam pipa tanpa bercampur langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondensor permukaan adalah penukar kalor yang mengembunkan uap melalui dinding pemisah (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju perpindahan kalor adalah Q = laju alir massa uap kali (h masuk − h keluar), dengan asumsi perubahan energi kinetik diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran uap 50 kg/s dengan penurunan entalpi 2.200 kJ/kg melepaskan 110 MW; Latihan: hitung Q untuk 42 kg/s dan 2.100 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kondensor PLTU dan tidak mencakup kondensor sistem pendingin motor bakar ICE Buku 24.</p>
  <h4>Keterkaitan</h4><p>Tekanan kondensor dipengaruhi kemampuan pembuangan udara Bab 8B dan kinerja pendinginan Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menganggap tekanan kondensor hanya ditentukan oleh suhu air pendingin.</p>
  </details>
  <details>
  <summary><h3>B. Pengeluaran udara tak terkondensasi (ejector/pompa vakum)</h3></summary>
  <p><strong>Catatan:</strong> Udara yang masuk mengurangi perpindahan panas dan menaikkan tekanan parsial, dengan rujukan (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran ejector uap atau pompa vakum dalam menjaga kondisi kondensor.</p>
  <h4>Poin bahasan</h4><p>Perangkat ekstraksi membuang udara dan gas tak terkondensasi dari ruang kondensor sambil membatasi kehilangan uap.</p>
  <h4>Definisi &amp; notasi</h4><p>Gas tak terkondensasi adalah gas yang tetap berada pada fase gas pada kondisi operasi kondensor (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan total campuran mengikuti hukum Dalton, yaitu P total = P uap + P udara, untuk campuran gas ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan total 8,0 kPa dan tekanan parsial udara 1,2 kPa, tekanan parsial uap 6,8 kPa; Latihan: hitung tekanan uap saat P total 7,5 kPa dan P udara 0,9 kPa.</p>
  <h4>Batas Cakupan</h4><p>Uraian mencakup prinsip ekstraksi gas kondensor, bukan desain rinci ejector atau spesifikasi pompa.</p>
  <h4>Keterkaitan</h4><p>Tekanan parsial dan laju ekstraksi memengaruhi kinerja kondensor permukaan Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah mengabaikan tekanan parsial udara saat menafsirkan tekanan vakum.</p>
  </details>
  <details>
  <summary><h3>C. Sistem pendingin sekali lewat vs cooling tower</h3></summary>
  <p><strong>Catatan:</strong> Pilihan sistem pendingin bergantung pada ketersediaan air, lingkungan, dan batas pembuangan panas, dengan rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan aliran sekali lewat dengan sirkulasi ulang berbantuan menara pendingin.</p>
  <h4>Poin bahasan</h4><p>Sistem sekali lewat mengambil dan membuang air sumber, sedangkan cooling tower melepaskan panas ke udara dan mengembalikan air ke siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Cooling tower adalah menara yang mendinginkan air sirkulasi melalui kontak dengan udara dan penguapan sebagian air (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beban pendinginan sensibel air adalah Q = laju alir massa air kali kalor jenis kali (suhu keluar − suhu masuk).</p>
  <h4>Contoh &amp; latihan</h4><p>Air 1.000 kg/s naik dari 20 °C ke 30 °C dengan kalor jenis 4,18 kJ/kg K menyerap 41,8 MW; Latihan: hitung Q untuk 750 kg/s dan kenaikan 8 K.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi perbandingan pada pembuangan panas PLTU dan tidak membahas sistem pendinginan GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Suhu air masuk kondensor memengaruhi tekanan balik yang dibahas pada Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menganggap cooling tower menghilangkan seluruh panas tanpa kehilangan air melalui penguapan.</p>
  </details>
  <details>
  <summary><h3>D. Dampak fouling pipa terhadap kenaikan back-pressure</h3></summary>
  <p><strong>Catatan:</strong> Deposit pada pipa menambah hambatan termal dan dapat menurunkan kinerja kondensor, dengan rujukan (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan jalur pengaruh fouling terhadap suhu kondensasi dan tekanan balik turbin.</p>
  <h4>Poin bahasan</h4><p>Lapisan deposit mengurangi koefisien perpindahan panas efektif, sehingga suhu kondensasi dapat naik pada beban panas yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Fouling adalah akumulasi deposit pada permukaan perpindahan panas yang menambah tahanan termal (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahanan total per luas dapat diperkirakan R total = 1 dibagi U bersih + R fouling, dengan U sebagai koefisien perpindahan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 1 dibagi U bersih 0,00020 m² K/W dan R fouling 0,00010 m² K/W, U efektif 3.333 W/m² K; Latihan: hitung U efektif untuk R fouling 0,00015 m² K/W.</p>
  <h4>Batas Cakupan</h4><p>Analisis dibatasi pada fouling pipa kondensor dan tidak merinci metode kimia pembersihan.</p>
  <h4>Keterkaitan</h4><p>Kenaikan back-pressure dapat mengurangi ekspansi efektif turbin LP pada Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menyimpulkan fouling selalu menaikkan tekanan tanpa memeriksa suhu dan laju pendingin.</p>
  </details>
  <details>
  <summary><h3>E. Neraca energi air pendingin</h3></summary>
  <p><strong>Catatan:</strong> Neraca energi menghubungkan beban kondensor dengan kenaikan suhu aliran pendingin, dengan rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju alir air pendingin dari beban panas dan batas kenaikan suhu.</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan tunak, panas yang diterima air sebanding dengan penurunan entalpi uap dan rugi panas dapat dinyatakan terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca energi adalah persamaan konservasi energi antara aliran masuk, aliran keluar, kerja, dan perpindahan panas (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan mengabaikan rugi ke lingkungan, laju alir air = Q dibagi (kalor jenis air kali kenaikan suhu).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q 100 MW, kalor jenis 4,18 kJ/kg K, dan kenaikan 10 K, laju alir air 2.392 kg/s; Latihan: hitung laju alir untuk 85 MW dan kenaikan 8 K.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mengasumsikan air cair dengan kalor jenis konstan dan tidak mencakup desain hidraulik saluran.</p>
  <h4>Keterkaitan</h4><p>Hasil neraca menentukan kebutuhan pendinginan pada Bab 8C dan beban kalor kondensor pada Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah mencampur satuan MW dengan kJ/s tanpa konversi yang konsisten.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sistem Air Umpan dan Pompa Utama</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sistem air umpan dan pompa utama dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Pompa kondensat (CEP) dan deaerator</h3></summary>
  <p><strong>Catatan:</strong> Mengulas lintasan kondensat, pemanasan, dan pelepasan gas terlarut; rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi CEP dan deaerator dalam memasok air umpan dengan gas terlarut yang terkendali.</p>
  <h4>Poin bahasan</h4><p>Bahas tekanan isap CEP, pemulihan panas, kontak uap-air, ventilasi gas, dan kendali permukaan deaerator.</p>
  <h4>Definisi &amp; notasi</h4><p>Deaerator adalah bejana kontak langsung yang memanaskan air dan melepaskan gas nonkondensabel melalui ventilasi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca energi deaerator adiabatik: jumlah laju massa masuk dikali entalpi sama dengan jumlah laju massa keluar dikali entalpi.</p>
  <h4>Contoh &amp; latihan</h4><p>Air 20 kg/s naik entalpinya 100 kJ/kg memerlukan 2.000 kW; Latihan: hitung daya pemanasan untuk kenaikan 75 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada pengondisian kondensat dan pelepasan gas, tanpa membahas siklus motor bakar ICE atau GTCC.</p>
  <h4>Keterkaitan</h4><p>Keluaran deaerator menjadi pasokan isap BFP dan menentukan kondisi awal analisis NPSH.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengabaikan ventilasi gas atau kehilangan tekanan pada saluran isap CEP.</p>
  </details>
  <details>
  <summary><h3>B. Pompa air umpan boiler (BFP) tekanan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Meninjau pemompaan air menuju boiler dan kebutuhan daya penggerak; rujukan (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan tekanan, daya hidraulik, dan efisiensi BFP pada kondisi operasi.</p>
  <h4>Poin bahasan</h4><p>Uraikan pompa bertingkat, katup minimum alir, pemanasan awal, dan pengaruh tekanan discharge terhadap operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>BFP adalah pompa yang menaikkan tekanan air umpan hingga cukup untuk memasuki rangkaian boiler (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya poros pompa: P = laju massa dikali perubahan entalpi dibagi efisiensi pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju 50 kg/s, kenaikan entalpi 20 kJ/kg, dan efisiensi 0,80, daya poros 1.250 kW; Latihan: hitung daya bila efisiensi 0,85.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada BFP PLTU, bukan kompresor turbin gas atau pompa sistem motor bakar ICE.</p>
  <h4>Keterkaitan</h4><p>Tekanan discharge BFP harus terkoordinasi dengan tekanan boiler dan proteksi aliran minimum.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai daya hidraulik sebagai daya poros tanpa membagi dengan efisiensi.</p>
  </details>
  <details>
  <summary><h3>C. Persyaratan kimia air umpan (pH, O2, silika)</h3></summary>
  <p><strong>Catatan:</strong> Membahas kendali pH, oksigen terlarut, dan silika untuk membatasi korosi serta deposit; rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan mutu kimia air dengan integritas pipa, pemindahan panas, dan kemurnian uap.</p>
  <h4>Poin bahasan</h4><p>Jelaskan pengambilan sampel, tren konduktivitas, pengendalian pH, batas oksigen, serta pemantauan silika.</p>
  <h4>Definisi &amp; notasi</h4><p>Silika terlarut adalah senyawa silikon dalam air yang dapat terbawa uap dan membentuk deposit turbin (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beban kontaminan per waktu = konsentrasi massa dikali laju alir volumetrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 0,02 mg/L silika dan 100 L/s, beban silika 7,2 g/jam; Latihan: hitung beban untuk konsentrasi 0,03 mg/L.</p>
  <h4>Batas Cakupan</h4><p>Cakupan membahas air umpan dan uap PLTU, bukan kimia pendingin mesin ICE atau GTCC.</p>
  <h4>Keterkaitan</h4><p>Hasil analisis kimia menentukan kebutuhan deaerasi, dosing, blowdown, dan tindakan korektif operator.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah membandingkan pH sampel tanpa mencatat suhu dan prosedur pengambilan.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan kavitasi dan NPSH pada BFP</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan margin tekanan isap pompa terhadap tekanan uap dan risiko kerusakan impeler; rujukan (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kecukupan NPSH tersedia terhadap NPSH yang disyaratkan pompa.</p>
  <h4>Poin bahasan</h4><p>Bahas tinggi statis, rugi isap, suhu air, tekanan deaerator, dan gejala getaran akibat kavitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>NPSH tersedia adalah tinggi energi isap di atas tinggi tekanan uap cairan pada acuan pompa (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tangki bertekanan, NPSH tersedia = tekanan absolut permukaan dibagi rho g, ditambah tinggi statis, dikurangi rugi dan tinggi tekanan uap.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan bersih 180 kPa, rho 950 kg/m3, dan g 9,81 m/s2 memberi tinggi 19,3 m; Latihan: kurangi rugi 2,0 m dan tinggi uap 1,5 m.</p>
  <h4>Batas Cakupan</h4><p>Analisis dibatasi pada isap BFP dan tidak mencakup kavitasi kompresor atau turbin gas GTCC.</p>
  <h4>Keterkaitan</h4><p>Kondisi deaerator dan suhu air menentukan tekanan isap serta margin operasi BFP.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai tekanan ukur, bukan tekanan absolut, dalam perhitungan NPSH.</p>
  </details>
  <details>
  <summary><h3>E. Dosing hidrazin/oksigen scavenger</h3></summary>
  <p><strong>Catatan:</strong> Menilai penghilangan oksigen kimia dan pengendalian dosis secara terkendali; rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dasar stoikiometri, titik injeksi, verifikasi residu, serta bahaya penanganan bahan kimia.</p>
  <h4>Poin bahasan</h4><p>Bandingkan reaksi scavenger, mutu reagen, pengenceran, pompa dosing, dan pemantauan oksigen terlarut.</p>
  <h4>Definisi &amp; notasi</h4><p>Oxygen scavenger adalah bahan kimia yang bereaksi dengan oksigen terlarut untuk menekan korosi (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kebutuhan massa teoretis = mol oksigen dikali rasio stoikiometri reagen dikali massa molar reagen.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghilangkan 1,0 g O2 memerlukan sekitar 1,0 g hidrazin murni (N₂H₄) secara stoikiometris (rasio massa molar 32,05/32,00 ≈ 1:1); Latihan: hitung kebutuhan untuk 0,4 g O2.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada prinsip dosis air umpan, bukan sintesis bahan atau prosedur produksi kimia.</p>
  <h4>Keterkaitan</h4><p>Dosing mengikuti hasil analisis oksigen dan berkoordinasi dengan deaerator serta kendali korosi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan dosis stoikiometris dengan dosis operasi tanpa memperhitungkan kemurnian dan respons sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengendalian Emisi PLTU</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengendalian emisi PLTU dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Electrostatic precipitator (ESP) untuk partikulat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pengisian, pengumpulan, dan pelepasan debu dari gas buang; rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir efisiensi penangkapan partikulat dan mengenali faktor yang membatasi kinerja ESP.</p>
  <h4>Poin bahasan</h4><p>Bahas medan listrik, elektroda, resistivitas abu, rapper, hopper, dan kehilangan tekanan gas.</p>
  <h4>Definisi &amp; notasi</h4><p>ESP adalah alat pemisah yang mengendapkan partikel bermuatan pada elektroda kolektor (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi penangkapan menurut Deutsch-Anderson: eta = 1 dikurangi exp dari negatif A w dibagi Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A 10.000 m2, w 0,10 m/s, dan Q 100 m3/s, efisiensi ideal 99,995 persen; Latihan: hitung bila Q 150 m3/s.</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya pengendalian partikulat gas buang PLTU, bukan emisi mesin ICE atau GTCC.</p>
  <h4>Keterkaitan</h4><p>Kinerja ESP dipengaruhi karakter abu hasil pembakaran dan menentukan mutu aliran menuju cerobong.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap efisiensi ideal tetap berlaku saat rapper, medan, atau aliran terganggu.</p>
  </details>
  <details>
  <summary><h3>B. Flue gas desulfurization (FGD) penangkap SO2</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan absorpsi sulfur dioksida dengan slurry batu kapur dan pembentukan produk samping; rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan reagen dasar dan memahami operasi absorber basah.</p>
  <h4>Poin bahasan</h4><p>Bahas rasio cair-gas, pH slurry, oksidasi sulfit, pemisahan gipsum, dan kendali kerak.</p>
  <h4>Definisi &amp; notasi</h4><p>FGD adalah sistem penghilangan SO2 dari gas buang melalui absorpsi dan reaksi kimia (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Reaksi utama: CaCO3 + SO2 + 0,5 O2 + 2H2O menghasilkan CaSO4·2H2O + CO2.</p>
  <h4>Contoh &amp; latihan</h4><p>Menangkap 64 kg SO2 memerlukan secara stoikiometris 100 kg CaCO3 murni; Latihan: hitung kebutuhan batu kapur 90 persen kemurnian.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup pengendalian SO2 PLTU, bukan pemrosesan gas buang kendaraan atau GTCC.</p>
  <h4>Keterkaitan</h4><p>FGD menerima gas setelah pengendalian partikulat dan menghasilkan residu yang perlu dikelola.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengabaikan kemurnian batu kapur dan kebutuhan oksidasi saat menaksir konsumsi.</p>
  </details>
  <details>
  <summary><h3>C. Low-NOx burner dan SCR/SNCR</h3></summary>
  <p><strong>Catatan:</strong> Membahas pembentukan serta pengurangan oksida nitrogen melalui kendali pembakaran dan reduksi selektif; rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan strategi pembakaran rendah NOx, SCR, dan SNCR berdasarkan lokasi serta kondisi operasi.</p>
  <h4>Poin bahasan</h4><p>Uraikan pencampuran bertahap, suhu reaksi, injeksi amonia atau urea, katalis, dan risiko slip amonia.</p>
  <h4>Definisi &amp; notasi</h4><p>SCR mereduksi NOx dengan pereaksi pada katalis, sedangkan SNCR melakukannya tanpa katalis (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Reaksi SCR utama: 4NO + 4NH3 + O2 menghasilkan 4N2 + 6H2O.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 4 mol NO diperlukan 4 mol NH3 secara stoikiometris; Latihan: hitung massa NH3 bagi 120 kg NO.</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada pengendalian NOx boiler PLTU, bukan ruang bakar motor ICE atau GTCC.</p>
  <h4>Keterkaitan</h4><p>Suhu gas, beban boiler, dan mutu pembakaran memengaruhi pemilihan serta kinerja sistem reduksi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menaikkan injeksi pereaksi tanpa memeriksa slip amonia dan distribusi aliran.</p>
  </details>
  <details>
  <summary><h3>D. Pemantauan emisi kontinu (CEMS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengukuran berkelanjutan, validasi, dan pelaporan kadar pencemar cerobong; rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan data CEMS dengan koreksi dasar dan pemeriksaan mutu pengukuran.</p>
  <h4>Poin bahasan</h4><p>Bahas probe, pengondisian sampel, kalibrasi, waktu rata-rata, basis kering atau basah, dan ketersediaan data.</p>
  <h4>Definisi &amp; notasi</h4><p>CEMS adalah rangkaian instrumen yang mengukur dan merekam parameter emisi secara berkelanjutan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konsentrasi terkoreksi oksigen = konsentrasi terukur dikali (21 dikurangi O2 acuan) dibagi (21 dikurangi O2 terukur).</p>
  <h4>Contoh &amp; latihan</h4><p>Konsentrasi 100 mg/Nm3 pada O2 6 persen menjadi 120 mg/Nm3 pada acuan O2 3 persen; Latihan: hitung untuk 80 mg/Nm3.</p>
  <h4>Batas Cakupan</h4><p>Cakupan membahas pemantauan cerobong PLTU, bukan telemetri kendaraan ICE atau pembangkit GTCC.</p>
  <h4>Keterkaitan</h4><p>Data CEMS memverifikasi dampak ESP, FGD, dan pengendalian NOx terhadap emisi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah membandingkan konsentrasi tanpa menyamakan basis oksigen, kelembapan, dan kondisi normal.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan abu terbang (fly ash) dan abu dasar</h3></summary>
  <p><strong>Catatan:</strong> Meninjau pemisahan, pengangkutan, penyimpanan, dan pemanfaatan residu pembakaran; rujukan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakter abu terbang dan abu dasar serta menghitung laju pembentukannya.</p>
  <h4>Poin bahasan</h4><p>Bahas penangkapan abu terbang, ekstraksi abu dasar, pengendalian debu, karakterisasi, dan ketertelusuran penanganan.</p>
  <h4>Definisi &amp; notasi</h4><p>Abu terbang terbawa gas buang, sedangkan abu dasar jatuh dan terkumpul di bagian bawah boiler (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju abu = laju bahan bakar dikali fraksi abu bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Batu bara 20 kg/s dengan fraksi abu 0,12 menghasilkan 2,4 kg/s abu; Latihan: hitung untuk 18 kg/s dan fraksi 0,10.</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada residu PLTU, tanpa pembahasan limbah pembakaran motor ICE atau GTCC.</p>
  <h4>Keterkaitan</h4><p>Neraca abu menghubungkan mutu bahan bakar, efisiensi ESP, dan kapasitas penanganan residu.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan abu tertangkap ESP dengan total abu tanpa menghitung abu dasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sistem Kontrol dan Otomasi PLTU</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sistem kontrol dan otomasi PLTU dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Arsitektur DCS dan koordinasi boiler-turbin</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pembagian kendali terdistribusi dan koordinasi respons boiler-turbin.</p>
  <h4>Poin bahasan</h4><p>DCS menghubungkan pengendali, antarmuka operator, jaringan komunikasi, dan instrumen lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinasi boiler-turbin menyelaraskan masukan bahan bakar, udara, dan uap dengan permintaan beban (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca daya: dE/dt = Q masuk − W keluar; kendali beban mengatur permintaan turbin dan pembangkitan boiler.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan beban 10 MW selama 60 s setara tambahan energi E = 10 MW × 60 s = 600 MJ; Latihan: hitung tambahan energi selama 120 s jika kenaikan beban sebesar 15 MW.</p>
  <h4>Batas Cakupan</h4><p>Membahas kendali PLTU, bukan kendali motor bakar ICE Buku 24 atau siklus GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Koordinasi ini menyediakan permintaan beban bagi pengendali level drum dan temperatur uap.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap respons turbin dan boiler berlangsung serentak tanpa jeda proses.</p>
  </details>
  <details>
  <summary><h3>B. Pengendalian level steam drum tiga elemen</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan pengendalian level drum berbasis level, aliran uap, dan aliran air umpan.</p>
  <h4>Poin bahasan</h4><p>Pengendali tiga elemen mengoreksi ketidakseimbangan massa sambil menolak gangguan pembengkakan dan penyusutan level.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga elemen adalah level drum, aliran uap keluar, dan aliran air umpan masuk (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca massa: dM/dt = ṁ air umpan − ṁ uap; sinyal kendali menggabungkan galat level dan selisih aliran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 20 kg/s air masuk dan 19 kg/s uap keluar menaikkan massa 1 kg/s; Latihan: hitung perubahan massa selama 30 s.</p>
  <h4>Batas Cakupan</h4><p>Membahas kontrol level drum, bukan desain bejana tekan atau kendali pembakaran menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Sinyal aliran uap berasal dari beban turbin, sedangkan keluaran pengendali mengatur katup air umpan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengoreksi level saja sehingga efek pembengkakan akibat perubahan tekanan disalahartikan.</p>
  </details>
  <details>
  <summary><h3>C. Kontrol suhu uap dengan attemperator/spray</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaturan temperatur uap dengan injeksi air pendingin terukur.</p>
  <h4>Poin bahasan</h4><p>Pengendali temperatur memodulasi katup spray berdasarkan galat suhu keluaran dan batas operasi peralatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Attemperator adalah perangkat yang menurunkan temperatur uap melalui pencampuran air semprot (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca energi pencampuran: ṁu hu + ṁa ha = (ṁu + ṁa) hc, dengan indeks u uap, a air, dan c campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 10 kg/s uap (h₁ = 3400 kJ/kg) dicampur 0,2 kg/s air semprot (h₂ = 400 kJ/kg) menghasilkan entalpi campuran h_c = (10×3400 + 0,2×400)/10,2 = 3341 kJ/kg; Latihan: hitung h_c bila laju air semprot dinaikkan menjadi 0,5 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Membahas kontrol spray dan neraca pencampuran, bukan rancangan nozzle atau metalurgi pipa.</p>
  <h4>Keterkaitan</h4><p>Keluaran pengendali mengikuti perubahan beban dan melindungi batas temperatur turbin.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai suhu saja tanpa memeriksa aliran spray, tekanan, dan penguapan sempurna.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi interlock MFT (Master Fuel Trip)</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi trip bahan bakar utama dan urutan respons proteksi pembakaran.</p>
  <h4>Poin bahasan</h4><p>Logika MFT menutup suplai bahan bakar setelah kondisi trip tervalidasi dan mencatat urutan kejadian.</p>
  <h4>Definisi &amp; notasi</h4><p>MFT adalah perintah proteksi yang menghentikan masukan bahan bakar ke boiler (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: validasi masukan trip, laksanakan pemutusan bahan bakar, verifikasi status katup, lalu ikuti urutan pembersihan sesuai prosedur fasilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembacaan tekanan tungku −2500 Pa melewati ambang trip −2000 Pa selama tunda 2 s sehingga memicu MFT (penutupan katup bahan bakar dalam <1 s); Latihan: tentukan apakah pembacaan −1800 Pa selama 3 s memicu trip pada setelan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip interlock keselamatan, bukan nilai setelan universal atau penggantian prosedur pabrikan.</p>
  <h4>Keterkaitan</h4><p>MFT berinteraksi dengan DCS, sistem pembakaran, alarm, dan prosedur shutdown boiler.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengabaikan validasi sensor atau menganggap satu nilai setelan berlaku bagi semua unit.</p>
  </details>
  <details>
  <summary><h3>E. Alarm manajemen beban kritis</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan prioritas alarm dan respons operator ketika variabel kritis menyimpang.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan alarm mempertimbangkan urgensi, konsekuensi, waktu respons, dan tindakan operator yang jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Alarm kritis menandai kondisi yang memerlukan respons segera untuk mencegah gangguan keselamatan atau operasi (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritas risiko sederhana: R = P × K, dengan P peluang kejadian dan K konsekuensi yang dinilai menurut skala fasilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang 0,02 per tahun dan konsekuensi 5 menghasilkan R 0,10; Latihan: bandingkan dua alarm memakai skala risiko yang sama.</p>
  <h4>Batas Cakupan</h4><p>Membahas rasionalisasi alarm PLTU, bukan sistem kendali beban jaringan atau proteksi transmisi.</p>
  <h4>Keterkaitan</h4><p>Alarm menginformasikan operator atas respons DCS, interlock, dan perubahan beban unit.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menetapkan terlalu banyak alarm prioritas tinggi hingga perhatian operator terpecah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Prosedur Start-up, Operasi, dan Shutdown</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prosedur start-up, operasi, dan shutdown dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Cold start, warm start, dan hot start</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan prosedur start berdasarkan kondisi termal komponen setelah unit berhenti.</p>
  <h4>Poin bahasan</h4><p>Kategori start ditentukan dari temperatur logam dan lama outage menurut prosedur pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cold, warm, dan hot start masing-masing menunjukkan kondisi unit dingin, hangat, dan panas sebelum penyalaan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: verifikasi kesiapan, lakukan pemanasan sesuai kategori, naikkan tekanan dan temperatur bertahap, lalu ikuti urutan penyalaan unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suhu logam turbin 120 °C (<150 °C) setelah outage 48 jam diklasifikasikan sebagai cold start yang membutuhkan waktu pemanasan sekitar 4–6 jam sebelum sinkronisasi; Latihan: klasifikasikan start bila suhu logam turbin 360 °C setelah outage 10 jam.</p>
  <h4>Batas Cakupan</h4><p>Membahas start PLTU, bukan penyalaan motor bakar ICE Buku 24 atau start turbin gas GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Kategori start menentukan laju pemanasan dan batas ramp operasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menetapkan kategori hanya dari lama outage tanpa memeriksa temperatur logam.</p>
  </details>
  <details>
  <summary><h3>B. Pemanasan lambat untuk mencegah tegangan termal</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengendalian laju pemanasan untuk membatasi gradien suhu dan tegangan termal.</p>
  <h4>Poin bahasan</h4><p>Laju pemanasan mengikuti batas desain komponen, beda temperatur, dan pemantauan ekspansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan termal timbul ketika pemuaian akibat perubahan suhu tertahan atau tidak seragam (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi elastis sederhana: σ = E α ΔT, dengan E modulus elastisitas, α koefisien muai, dan ΔT beda suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: E 200 GPa, α 12 × 10⁻⁶ K⁻¹, dan ΔT 20 K memberi σ 48 MPa; Latihan: hitung σ untuk ΔT 15 K.</p>
  <h4>Batas Cakupan</h4><p>Estimasi tidak menggantikan analisis tegangan desain atau batas pemanasan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Pemanasan terkendali mengikuti kategori start dan kesiapan boiler serta turbin.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai suhu rata-rata saja dan mengabaikan gradien antarpermukaan.</p>
  </details>
  <details>
  <summary><h3>C. Sinkronisasi generator ke jaringan listrik</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemeriksaan kesesuaian generator sebelum pemutus ke jaringan ditutup.</p>
  <h4>Poin bahasan</h4><p>Operator mencocokkan tegangan, frekuensi, urutan fasa, dan sudut fasa sesuai ketentuan jaringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinkronisasi adalah penyamaan kondisi listrik generator dengan jaringan sebelum penyambungan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beda frekuensi: Δf = fg − fj; laju sudut relatif: Δω = 2πΔf.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fg 50,02 Hz dan fj 50,00 Hz memberi Δf 0,02 Hz; Latihan: hitung Δω dalam rad/s.</p>
  <h4>Batas Cakupan</h4><p>Membahas sinkronisasi generator PLTU, bukan desain jaringan atau pengaturan proteksi sistem tenaga.</p>
  <h4>Keterkaitan</h4><p>Sinkronisasi dilakukan setelah kesiapan start dan sebelum unit menaikkan beban.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menutup pemutus tanpa memastikan urutan fasa dan beda sudut aman.</p>
  </details>
  <details>
  <summary><h3>D. Operasi ramp rate dan beban minimum teknis</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perubahan beban terkendali dan batas beban stabil minimum unit.</p>
  <h4>Poin bahasan</h4><p>Ramp rate dibatasi respons termal, pembakaran, tekanan, temperatur, dan persyaratan jaringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ramp rate adalah laju perubahan daya keluaran per satuan waktu (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ramp rate = (P₂ − P₁) / (t₂ − t₁), dinyatakan dalam MW/min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan beban 60 MW selama 15 min setara ramp rate 4 MW/min; Latihan: hitung waktu minimum untuk menaikkan beban 45 MW pada ramp rate 3 MW/min.</p>
  <h4>Batas Cakupan</h4><p>Membahas batas operasi PLTU, bukan ramp mesin ICE Buku 24 atau siklus GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Ramp rate dipilih dengan mempertimbangkan temperatur, tekanan, kontrol boiler-turbin, dan permintaan jaringan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menerapkan ramp maksimum tanpa mempertimbangkan batas termal dan kestabilan pembakaran.</p>
  </details>
  <details>
  <summary><h3>E. Pengeringan dan preservasi boiler saat outage</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan pilihan pengeringan dan preservasi untuk mengurangi korosi boiler selama penghentian.</p>
  <h4>Poin bahasan</h4><p>Metode preservasi dipilih menurut durasi outage, kondisi kelembapan, akses, dan prosedur fasilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Preservasi boiler adalah tindakan menjaga permukaan dan sistem dari kerusakan selama unit tidak beroperasi (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelembapan relatif: φ = pᵥ / pₛ × 100 persen, dengan pᵥ tekanan parsial uap air dan pₛ tekanan jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pᵥ 1,2 kPa dan pₛ 2,0 kPa menghasilkan φ 60 persen; Latihan: hitung φ untuk pᵥ 0,9 kPa dan pₛ 1,5 kPa.</p>
  <h4>Batas Cakupan</h4><p>Membahas pengeringan dan preservasi boiler, bukan pengawetan turbin atau prosedur kimia khusus pabrikan.</p>
  <h4>Keterkaitan</h4><p>Preservasi menjadi bagian rencana shutdown dan menentukan pemeriksaan sebelum start berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menutup sistem lembap tanpa pengeringan atau pemantauan kondisi preservasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Neraca Massa dan Energi Unit PLTU</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas neraca massa dan energi unit PLTU dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Input energi bahan bakar dan laju alir batubara</h3></summary>
  <p><strong>Catatan:</strong> Neraca masukan menghubungkan mutu batubara, konsumsi massa, dan energi kimia pembangkit (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung masukan energi bahan bakar berdasarkan laju alir dan nilai kalor.</p>
  <h4>Poin bahasan</h4><p>Gunakan nilai kalor bawah secara konsisten dan nyatakan laju alir dalam kilogram per detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju energi bahan bakar adalah hasil kali laju massa batubara dan nilai kalor bawahnya (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q̇ bahan bakar = ṁ batubara × LHV; ṁ batubara = Q̇ bahan bakar ÷ LHV.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 12 kg/s dan LHV 24 MJ/kg, masukan 288 MW; Latihan: hitung masukan untuk 9 kg/s dan 22 MJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Membahas batubara dan neraca PLTU, bukan pembakaran motor bakar ICE Buku 24 atau siklus GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Masukan energi ini menjadi penyebut efisiensi unit dan dasar evaluasi kehilangan boiler.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mencampur nilai kalor atas dengan bawah atau mengabaikan basis kelembapan batubara.</p>
  </details>
  <details>
  <summary><h3>B. Daya bruto, pemakaian sendiri (auxiliary), dan daya netto</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan keluaran generator dan beban internal menunjukkan daya yang benar-benar disalurkan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan daya netto setelah memperhitungkan kebutuhan listrik peralatan bantu.</p>
  <h4>Poin bahasan</h4><p>Catat daya generator bruto dan setiap beban auxiliary pada batas ukur yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya netto adalah daya bruto generator dikurangi pemakaian listrik sendiri unit (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pnet = Pbruto − Paux; fraksi auxiliary = Paux ÷ Pbruto.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 500 MW dengan beban bantu 35 MW menghasilkan 465 MW netto; Latihan: hitung daya netto untuk 420 MW dan 28 MW.</p>
  <h4>Batas Cakupan</h4><p>Mencakup neraca listrik unit PLTU, bukan rancangan penggerak ICE Buku 24 atau konfigurasi GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Daya netto dipakai dalam pelaporan kinerja dan perhitungan heat rate netto.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan daya terminal generator dengan daya yang dikirim ke jaringan.</p>
  </details>
  <details>
  <summary><h3>C. Pembagian kehilangan kalor boiler (heat loss method)</h3></summary>
  <p><strong>Catatan:</strong> Metode kehilangan kalor menguraikan energi bahan bakar yang tidak berubah menjadi keluaran berguna (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi efisiensi boiler dari kehilangan kalor utama pada basis energi yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Kelompokkan kehilangan gas buang, kelembapan, karbon tak terbakar, radiasi, dan faktor tak terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi boiler adalah satu dikurangi jumlah fraksi kehilangan kalor terhadap masukan bahan bakar (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>ηboiler = 1 − ΣLᵢ; Lᵢ = Qloss,i ÷ Qfuel.</p>
  <h4>Contoh &amp; latihan</h4><p>Kehilangan 8, 3, dan 2 persen memberi efisiensi 87 persen; Latihan: tentukan efisiensi bila total kehilangan 14 persen.</p>
  <h4>Batas Cakupan</h4><p>Membahas evaluasi termal boiler PLTU, bukan desain ruang bakar mesin ICE Buku 24 atau GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Hasilnya membantu menjelaskan selisih antara masukan bahan bakar dan energi uap keluaran.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menjumlahkan kehilangan dengan basis berbeda atau menghitung komponen yang sama dua kali.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan heat rate bruto dan netto</h3></summary>
  <p><strong>Catatan:</strong> Heat rate menyatakan energi bahan bakar yang dibutuhkan per satuan energi listrik keluaran (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi pembangkitan berdasarkan keluaran bruto dan netto.</p>
  <h4>Poin bahasan</h4><p>Samakan basis waktu, nilai kalor, serta batas ukur sebelum membandingkan unit.</p>
  <h4>Definisi &amp; notasi</h4><p>Heat rate adalah laju energi bahan bakar dibagi laju daya listrik yang ditetapkan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>HR = Q̇fuel ÷ P; η = 3600 ÷ HR, bila HR dalam kJ/kWh.</p>
  <h4>Contoh &amp; latihan</h4><p>Masukan 1.080 MW dan daya netto 450 MW memberi 8.640 kJ/kWh; Latihan: hitung heat rate bruto untuk 1.000 MW dan 500 MW.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan berlaku untuk keluaran PLTU, tidak mengambil alih analisis ICE Buku 24 atau GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Heat rate netto mencerminkan dampak efisiensi siklus sekaligus konsumsi auxiliary.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai daya bruto pada evaluasi netto atau mencampur satuan MJ dan kJ.</p>
  </details>
  <details>
  <summary><h3>E. Analisis faktor kapasitas dan ketersediaan</h3></summary>
  <p><strong>Catatan:</strong> Indikator operasi membedakan produksi aktual, potensi energi terpasang, dan waktu unit siap beroperasi (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor kapasitas serta ketersediaan untuk menilai pemanfaatan unit.</p>
  <h4>Poin bahasan</h4><p>Gunakan periode pelaporan yang sama dan pisahkan jam beroperasi dari jam siap.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kapasitas membandingkan energi aktual dengan energi maksimum pada daya terpasang selama periode (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor kapasitas = Eaktual ÷ (Pterpasang × Δt); ketersediaan = jam siap ÷ jam periode.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit 500 MW menghasilkan 3.000 MWh dalam 10 jam, faktor kapasitas 60 persen; Latihan: hitung faktor untuk 2.400 MWh.</p>
  <h4>Batas Cakupan</h4><p>Indikator ini berlaku pada unit PLTU, bukan pemetaan performa ICE Buku 24 atau GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Ketersediaan membantu menafsirkan produksi energi dan heat rate sepanjang periode operasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut faktor kapasitas sebagai efisiensi termal atau menyamakan ketersediaan dengan operasi penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Keselamatan Bejana Tekan dan Operasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas keselamatan bejana tekan dan operasional dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Katup pengaman boiler (safety valve) ASME</h3></summary>
  <p><strong>Catatan:</strong> Katup pengaman membatasi tekanan berlebih melalui pelepasan fluida sesuai kode dan data desain (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami fungsi, pemeriksaan, dan pengaturan katup pengaman tanpa menggantikan prosedur kode.</p>
  <h4>Poin bahasan</h4><p>Verifikasi setelan, kapasitas pelepasan, segel, sertifikasi, dan jalur buang aman sesuai kode berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan setel adalah tekanan saat katup mulai membuka menurut persyaratan desain dan kode (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya tekanan pada cakram F = P × A; tekanan operasi harus berada di bawah batas desain bejana.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekanan 10 MPa dan luas efektif 0,002 m², gaya teoritis 20 kN; Latihan: hitung gaya untuk 8 MPa dan 0,003 m².</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan setelan lapangan; penerapan wajib mengikuti kode ASME, dokumentasi bejana, dan personel berwenang.</p>
  <h4>Keterkaitan</h4><p>Perlindungan tekanan terintegrasi dengan kendali pembakaran, instrumentasi, dan prosedur darurat boiler.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengisolasi katup, mengubah setelan tanpa otorisasi, atau menghalangi pipa pelepasan.</p>
  </details>
  <details>
  <summary><h3>B. Risiko ledakan ruang bakar (furnace implosion/explosion)</h3></summary>
  <p><strong>Catatan:</strong> Akumulasi bahan bakar tak terbakar atau tekanan negatif berlebih dapat merusak ruang bakar boiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi pemicu dan memahami respons aman berdasarkan prosedur operasi pabrik.</p>
  <h4>Poin bahasan</h4><p>Pantau nyala, aliran udara, tekanan ruang bakar, urutan purge, dan interlock pembakar.</p>
  <h4>Definisi &amp; notasi</h4><p>Implosi adalah keruntuhan ke dalam akibat tekanan luar melampaui tekanan internal struktur (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan ukur = tekanan absolut − tekanan atmosfer; gaya bersih dinding = selisih tekanan × luas.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih tekanan 2 kPa pada bidang 100 m² menghasilkan gaya 200 kN; Latihan: hitung gaya untuk 1,5 kPa dan 80 m².</p>
  <h4>Batas Cakupan</h4><p>Respons mengikuti logika trip dan prosedur pabrikan; tidak menggantikan desain proteksi ataupun pembahasan ICE Buku 24 dan GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Pemantauan tekanan tungku melengkapi sistem pembakaran dan interlock keselamatan boiler.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyalakan ulang tanpa purge yang disyaratkan atau mengabaikan indikasi tekanan tungku abnormal.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur lockout/tagout jalur uap panas</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian energi berbahaya mencegah pelepasan uap dan pengoperasian tak sengaja saat pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan isolasi, penguncian, pelabelan, dan verifikasi energi nol sebelum pekerjaan.</p>
  <h4>Poin bahasan</h4><p>Identifikasi sumber, hentikan, isolasi, kunci, buang tekanan sesuai prosedur, lalu uji kondisi aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Lockout/tagout adalah pengendalian fisik dan administratif untuk mencegah pelepasan energi tanpa izin (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi tekanan tersimpan ideal gas pada volume tetap: ΔU = m cv ΔT; prosedur utama tetap isolasi dan verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Uap jenuh/panas lanjut pada 2 MPa dan 250 °C menyimpan entalpi sekitar 2902 kJ/kg dan gaya dorong 2 MPa sehingga wajib diisolasi ganda, depressurisasi hingga 0 kPa(g), dan didinginkan di bawah 60 °C sebelum dibuka; Latihan: hitung gaya tekan pada tutup flens berdiameter 0,10 m (A = 0,00785 m²) oleh tekanan 1,5 MPa.</p>
  <h4>Batas Cakupan</h4><p>Hanya personel berwenang mengikuti prosedur fasilitas; contoh tidak menjadi instruksi pengoperasian katup lapangan.</p>
  <h4>Keterkaitan</h4><p>Isolasi jalur uap mendukung pekerjaan aman pada katup, turbin, dan pemanas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengandalkan indikator tertutup tanpa verifikasi isolasi dan pelepasan energi tersimpan.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan bahaya suhu dan kebisingan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Paparan panas dan bising perlu dikendalikan melalui rekayasa, pembatasan paparan, serta perlindungan sesuai penilaian risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pengendalian paparan dan memahami indikator dasar bahaya termal serta kebisingan.</p>
  <h4>Poin bahasan</h4><p>Gunakan penghalang panas, ventilasi, jarak aman, pemantauan kebisingan, rotasi, dan alat pelindung sesuai kajian.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat tekanan bunyi mengukur tekanan akustik relatif terhadap tekanan acuan dalam skala logaritmik (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lp = 20 log10(p ÷ pref); perpindahan kalor konduksi satu dimensi q̇ = kAΔT ÷ L.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan bunyi 0,2 Pa dengan acuan 20 µPa memberi sekitar 80 dB; Latihan: hitung tingkat untuk 0,1 Pa.</p>
  <h4>Batas Cakupan</h4><p>Nilai contoh bukan ambang paparan; patuhi standar keselamatan kerja setempat dan penilaian higiene industri.</p>
  <h4>Keterkaitan</h4><p>Pengendalian paparan melengkapi izin kerja, pemantauan area, dan kesiapan tanggap darurat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap alat pelindung menggantikan pengendalian sumber atau mengabaikan durasi paparan.</p>
  </details>
  <details>
  <summary><h3>E. Kesiapan tanggap darurat kebakaran</h3></summary>
  <p><strong>Catatan:</strong> Kesiapsiagaan mengurangi dampak kebakaran melalui deteksi, komunikasi, evakuasi, dan koordinasi respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kesiapan personel dan sistem tanggap darurat di lingkungan PLTU.</p>
  <h4>Poin bahasan</h4><p>Tetapkan alarm, jalur evakuasi, titik kumpul, peran tim, komunikasi, dan latihan berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu evakuasi adalah durasi dari alarm hingga personel mencapai lokasi aman yang ditetapkan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak evakuasi d = v × t; waktu respons total = waktu deteksi + waktu mobilisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Berjalan 1,2 m/s selama 150 s menempuh 180 m; Latihan: hitung jarak untuk 1 m/s selama 210 s.</p>
  <h4>Batas Cakupan</h4><p>Rencana wajib mengikuti analisis bahaya, ketentuan kebakaran setempat, dan komando darurat fasilitas.</p>
  <h4>Keterkaitan</h4><p>Kesiapan kebakaran terhubung dengan isolasi bahan bakar, pemadaman, pertolongan, dan pelaporan insiden.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah jalur evakuasi terhalang, alarm tak diuji, atau latihan tidak mencakup pergantian sif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perawatan Preventif dan Inspeksi NDT</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perawatan preventif dan inspeksi NDT dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Inspeksi kebocoran pipa boiler (tube leak)</h3></summary>
  <p><strong>Catatan:</strong> Deteksi tube leak menggabungkan tren make-up, suara akustik, suhu gas, dan pemeriksaan terencana; hindari mendekati area bertekanan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan indikasi kebocoran dari perubahan beban dan gangguan instrumen sebelum kerusakan meluas.</p>
  <h4>Poin bahasan</h4><p>Bandingkan aliran air umpan dengan uap, pantau suara frekuensi tinggi, lalu isolasi dan dinginkan boiler sebelum inspeksi langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Tube leak ialah kehilangan fluida kerja melalui retak atau lubang pada pipa bertekanan boiler (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketidakseimbangan massa sesaat adalah selisih laju massa masuk dan keluar, yaitu Δṁ = ṁ masuk − ṁ keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika umpan 52,0 kg/s dan uap 51,8 kg/s, selisih 0,2 kg/s; Latihan: hitung selisih saat uap 51,6 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup pipa boiler dan prosedur isolasi; tidak membahas diagnosis ruang bakar motor bakar ICE Buku 24 atau turbin gas GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Selisih massa terukur membantu menentukan lokasi pemeriksaan ultrasonik pada bagian pipa yang dicurigai.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyimpulkan kebocoran dari selisih aliran kecil tanpa memeriksa kalibrasi instrumen dan perubahan inventori drum.</p>
  </details>
  <details>
  <summary><h3>B. Uji ultrasonik ketebalan dinding pipa</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran ultrasonik memakai waktu rambat gelombang pantul dan kecepatan suara bahan; permukaan serta kalibrasi memengaruhi hasil (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai ketebalan sisa dan laju penipisan untuk mendukung keputusan inspeksi atau penggantian pipa.</p>
  <h4>Poin bahasan</h4><p>Bersihkan titik ukur, gunakan couplant, kalibrasi pada bahan sejenis, catat suhu, lalu ulangi pembacaan pada kisi lokasi tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan ultrasonik adalah jarak dinding yang dihitung dari waktu tempuh pulsa suara di dalam material (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketebalan dinding dihitung dengan t = cΔt/2, dengan c kecepatan suara bahan dan Δt waktu pulang-pergi pulsa.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk baja dengan c = 5900 m/s dan Δt = 1,02 μs, t = 3,01 mm; Latihan: hitung t jika Δt 0,90 μs.</p>
  <h4>Batas Cakupan</h4><p>Metode ini menilai ketebalan lokal, bukan keseluruhan integritas las; cakupan tetap pada pipa boiler, bukan mesin ICE Buku 24 atau GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Peta ketebalan dari pengukuran berulang menyediakan data laju korosi dan prioritas perawatan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mengukur pada permukaan berkerak tanpa couplant memadai atau membandingkan titik yang berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Analisis vibrasi bantalan turbin dan pompa</h3></summary>
  <p><strong>Catatan:</strong> Spektrum vibrasi membantu mengenali ketakseimbangan, ketidakselarasan, dan kerusakan bantalan pada mesin berputar pembangkit (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tingkat dan frekuensi getaran dengan kondisi bantalan serta kebutuhan tindakan korektif.</p>
  <h4>Poin bahasan</h4><p>Ukur getaran radial dan aksial pada kondisi beban tercatat; bandingkan spektrum, fase, suhu bantalan, dan riwayat mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai RMS vibrasi adalah akar rerata kuadrat amplitudo kecepatan getaran selama interval pengukuran (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai RMS dihitung sebagai v_RMS = √[(1/N)Σvᵢ²]; frekuensi putaran adalah f = n/60.</p>
  <h4>Contoh &amp; latihan</h4><p>Putaran 3000 rpm menghasilkan 50 Hz; pembacaan 3,2 mm/s RMS menjadi acuan tren, bukan batas universal; Latihan: hitung frekuensi pada 1500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Analisis ini mencakup bantalan turbin uap dan pompa; tidak mencakup diagnosis mesin ICE Buku 24 atau turbin gas GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Tren vibrasi mendukung keputusan inspeksi bantalan saat penghentian terjadwal dan membantu memisahkan gejala mekanis dari hidraulis.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menilai satu angka vibrasi tanpa mempertimbangkan arah sensor, putaran, beban, dan spektrum.</p>
  </details>
  <details>
  <summary><h3>D. Penjadwalan overhaul mayor dan minor</h3></summary>
  <p><strong>Catatan:</strong> Overhaul direncanakan menurut jam operasi, start, kondisi komponen, risiko kegagalan, serta ketersediaan suku cadang (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun penghentian unit yang menekan risiko keselamatan dan kehilangan produksi tanpa mengabaikan kondisi aktual.</p>
  <h4>Poin bahasan</h4><p>Tetapkan lingkup kerja, durasi, tenaga, suku cadang, izin kerja, serta jalur kritis; perbarui jadwal setelah temuan inspeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Overhaul minor memulihkan komponen terbatas, sedangkan overhaul mayor mencakup pemeriksaan dan perbaikan luas pada unit (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketersediaan terencana dapat diperkirakan A = (T − tₛ)/T, dengan T periode kalender dan tₛ waktu penghentian terjadwal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T = 8760 jam dan tₛ = 240 jam, A = 0,973; Latihan: hitung A bila penghentian 360 jam.</p>
  <h4>Batas Cakupan</h4><p>Jadwal dibahas untuk peralatan PLTU; tidak merancang overhaul kendaraan ICE Buku 24 atau siklus GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Hasil NDT dan tren vibrasi menentukan prioritas lingkup kerja serta komponen yang disiapkan sebelum penghentian.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menetapkan tanggal tetap tanpa memakai temuan kondisi, waktu pengadaan, dan konsekuensi kegagalan.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian korosi sisi air dan gas</h3></summary>
  <p><strong>Catatan:</strong> Korosi sisi air dipengaruhi kimia dan suhu, sedangkan korosi sisi gas berkaitan dengan komposisi, kelembapan, serta temperatur permukaan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi penipisan logam melalui pemantauan kimia air, temperatur, deposit, dan komposisi gas buang.</p>
  <h4>Poin bahasan</h4><p>Pantau pH, konduktivitas, oksigen terlarut, deposit, temperatur gas, serta titik embun; tindak lanjuti tren abnormal.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju korosi adalah kehilangan ketebalan logam per satuan waktu akibat reaksi kimia atau elektrokimia (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju penipisan rata-rata r = (t₁ − t₂)/Δτ, dengan ketebalan dalam mm dan waktu dalam tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketebalan turun dari 5,0 mm menjadi 4,7 mm selama 3 tahun, sehingga r = 0,10 mm/tahun; Latihan: hitung r untuk kehilangan 0,4 mm dalam 2 tahun.</p>
  <h4>Batas Cakupan</h4><p>Cakupan meliputi permukaan air dan gas pada boiler PLTU, bukan korosi sistem mesin ICE Buku 24 atau turbin gas GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Peta korosi menentukan titik pengukuran ultrasonik dan membantu memilih waktu penggantian pipa saat overhaul.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap satu nilai pH mewakili seluruh kimia air atau mengabaikan korosi sisi gas saat temperatur rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum Operasi dan Evaluasi PLTU</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kesalahan umum operasi dan evaluasi PLTU dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Mencampur basis efisiensi HHV dan LHV</h3></summary>
  <p><strong>Catatan:</strong> HHV memasukkan panas kondensasi uap air hasil pembakaran, sedangkan LHV tidak; perbandingan wajib memakai basis konsisten (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pelaporan efisiensi boiler atau unit yang menyesatkan akibat perbedaan nilai kalor bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Catat basis nilai kalor, kadar air, konsumsi bahan bakar, serta keluaran energi sebelum membandingkan efisiensi.</p>
  <h4>Definisi &amp; notasi</h4><p>HHV adalah nilai kalor atas yang mencakup panas kondensasi, sementara LHV adalah nilai kalor bawah tanpa pemulihan panas tersebut (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi termal berbasis nilai kalor adalah η = E_guna/(m_b Q), dengan Q berupa HHV atau LHV yang konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika E_guna = 120 GJ dan bahan bakar 10 000 kg dengan HHV 30 MJ/kg (E_masuk = 300 GJ), η_HHV = 0,40 (40%); Latihan: hitung η_LHV untuk energi masuk berdasar LHV 27 MJ/kg (E_masuk = 270 GJ).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi dibatasi pada basis efisiensi pembangkit uap; tidak mengalihkan pembahasan ke motor ICE Buku 24 atau GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Basis kalor yang benar diperlukan sebelum membandingkan hasil uji performa dan konsumsi bahan bakar unit.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah membagi keluaran dengan LHV lalu melaporkan hasil seolah-olah berbasis HHV.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan konsumsi daya auxiliary saat menghitung netto</h3></summary>
  <p><strong>Catatan:</strong> Daya netto adalah keluaran generator setelah dikurangi beban internal pembangkit yang diperlukan untuk operasi (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya yang benar-benar tersedia untuk jaringan dan membedakannya dari daya bruto generator.</p>
  <h4>Poin bahasan</h4><p>Jumlahkan daya pompa, kipas, pulverizer, pendingin, dan peralatan bantu lain pada interval ukur yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya auxiliary ialah daya listrik yang dipakai peralatan pendukung proses pembangkitan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya netto dihitung sebagai P_net = P_gross − ΣP_aux; efisiensi netto memakai keluaran netto pada pembilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator menghasilkan 600 MW dan auxiliary memakai 45 MW, sehingga P_net = 555 MW (bukan 600 MW yang dilaporkan bruto); Latihan: hitung P_net dan persentase pemakaian sendiri bila auxiliary naik menjadi 54 MW.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mencakup neraca daya PLTU; tidak mencakup konsumsi sistem kendaraan ICE Buku 24 atau GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Daya netto menjadi dasar evaluasi ekspor listrik dan perbandingan kinerja antarperiode operasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah melaporkan daya generator sebagai daya jual tanpa mengurangi beban internal.</p>
  </details>
  <details>
  <summary><h3>C. Menaikkan excess air berlebihan</h3></summary>
  <p><strong>Catatan:</strong> Udara berlebih membantu pembakaran lengkap, tetapi peningkatan berlebihan memperbesar aliran gas buang dan rugi panas cerobong (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan excess air sesuai kebutuhan pembakaran sambil mengendalikan karbon tak terbakar dan kehilangan energi.</p>
  <h4>Poin bahasan</h4><p>Gunakan oksigen gas buang, karbon tak terbakar, kestabilan nyala, beban, dan distribusi udara untuk penyetelan bertahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Excess air adalah udara pembakaran yang diberikan melebihi kebutuhan stoikiometri bahan bakar (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio udara lebih λ = udara aktual/udara stoikiometri; persentase excess air = 100(λ − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan operasi dari λ = 1,15 (udara lebih 15%) menuju λ = 1,40 (udara lebih 40%) meningkatkan aliran gas buang kering sekitar 22% sehingga memperbesar rugi kalor cerobong; Latihan: hitung persentase udara lebih untuk λ = 1,35.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pembakaran boiler PLTU; tidak membahas pengendalian pembakaran motor ICE Buku 24 atau turbin gas GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Penyetelan udara pembakaran memengaruhi kadar oksigen gas buang, rugi cerobong, dan efisiensi boiler.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menaikkan udara hanya untuk menurunkan karbon tak terbakar tanpa menilai rugi panas cerobong.</p>
  </details>
  <details>
  <summary><h3>D. Membiarkan vakum kondensor turun tanpa koreksi</h3></summary>
  <p><strong>Catatan:</strong> Vakum kondensor menurun ketika tekanan balik turbin meningkat, sehingga kemampuan ekspansi uap dan keluaran turbin dapat berkurang (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan tekanan kondensor dengan temperatur saturasi, perpindahan panas, dan kinerja siklus Rankine.</p>
  <h4>Poin bahasan</h4><p>Periksa tekanan absolut, temperatur air pendingin, kebersihan permukaan, debit pendingin, serta kebocoran udara nonkondensabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Vakum kondensor adalah tekanan di bawah tekanan atmosfer yang terbentuk saat uap buang dikondensasikan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan absolut kondensor dapat ditentukan dari temperatur saturasi air, yaitu p_cond = p_sat(T_sat).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T_sat sekitar 40 °C, tekanan jenuh air sekitar 7,4 kPa absolut; Latihan: tentukan tekanan jenuh pada 45 °C dari tabel uap.</p>
  <h4>Batas Cakupan</h4><p>Analisis dibatasi pada kondensor siklus uap PLTU; tidak membahas kondensor ICE Buku 24 atau sistem GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Tekanan kondensor menjadi kondisi batas ekspansi turbin uap dan memengaruhi daya serta laju panas siklus.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah membaca tekanan ukur sebagai tekanan absolut atau mengabaikan perubahan suhu air pendingin.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan kimia air umpan di beban parsial</h3></summary>
  <p><strong>Catatan:</strong> Pada beban parsial, perubahan aliran, temperatur, dan kendali kimia dapat mengubah konsentrasi zat terlarut serta risiko deposit (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga mutu air umpan dan uap ketika debit serta kondisi operasi menyimpang dari beban nominal.</p>
  <h4>Poin bahasan</h4><p>Sampel air umpan dan uap, pantau konduktivitas serta oksigen terlarut, dan sesuaikan blowdown menurut prosedur kendali kimia.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban parsial adalah operasi pembangkit pada keluaran di bawah kapasitas nominalnya (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca energi aliran air umpan dinyatakan Q̇ = ṁ(h₂ − h₁), dengan laju massa dan entalpi pada titik ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ṁ = 40 kg/s dan kenaikan entalpi 150 kJ/kg, Q̇ = 6 MW; Latihan: hitung Q̇ untuk 32 kg/s dan 180 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Cakupan berfokus pada air umpan dan uap PLTU saat beban parsial; tidak meliputi fluida ICE Buku 24 atau GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Kimia air yang stabil membantu mencegah deposit dan korosi pada boiler serta mendukung perpindahan panas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai setelan kimia beban nominal tanpa memeriksa perubahan debit, suhu, dan hasil analisis sampel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Fleksibilitas PLTU dan Co-firing Biomassa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fleksibilitas PLTU dan co-firing biomassa dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Penurunan minimum load untuk integrasi surya/angin</h3></summary>
  <p><strong>Catatan:</strong> Penurunan beban minimum membantu PLTU mengikuti perubahan produksi surya dan angin (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai batas teknis pengoperasian unit pada beban rendah.</p>
  <h4>Poin bahasan</h4><p>Tinjau kestabilan nyala, temperatur uap, emisi, dan laju perubahan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban minimum adalah keluaran terendah yang dapat dipertahankan unit secara stabil (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beban minimum relatif dihitung sebagai Pmin dibagi Prated dikalikan 100 persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Pmin 120 MW dan Prated 300 MW, rasio minimum 40 persen; Latihan: hitung rasio jika Pmin 105 MW dan Prated 300 MW.</p>
  <h4>Batas Cakupan</h4><p>Bahasan terbatas pada fleksibilitas PLTU, bukan kendali pembangkit surya atau angin.</p>
  <h4>Keterkaitan</h4><p>Hasil penurunan beban menjadi masukan evaluasi kebutuhan bahan bakar dan emisi pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan kemampuan beban minimum dengan kemampuan menaikkan beban cepat.</p>
  </details>
  <details>
  <summary><h3>B. Strategi co-firing serbuk kayu dan cangkang sawit</h3></summary>
  <p><strong>Catatan:</strong> Co-firing mengganti sebagian energi bahan bakar fosil dengan biomassa melalui sistem pembakaran yang disesuaikan (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang perbandingan energi biomassa dan batubara pada umpan boiler.</p>
  <h4>Poin bahasan</h4><p>Periksa kadar air, nilai kalor, ukuran partikel, serta kestabilan pasokan serbuk kayu dan cangkang sawit.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi energi biomassa ialah energi biomassa dibagi total energi bahan bakar (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fraksi energi biomassa sama dengan mb LHVb dibagi jumlah mb LHVb dan mc LHVc.</p>
  <h4>Contoh &amp; latihan</h4><p>Biomassa 2 kg/s pada 15 MJ/kg dan batubara 8 kg/s pada 25 MJ/kg memberi fraksi 13 persen; Latihan: hitung fraksi untuk biomassa 3 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain gasifier atau mesin pembakaran internal.</p>
  <h4>Keterkaitan</h4><p>Komposisi bahan bakar menentukan karakter abu yang dibahas pada subbab 17C.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai persentase massa sebagai pengganti fraksi energi tanpa memperhitungkan nilai kalor.</p>
  </details>
  <details>
  <summary><h3>C. Dampak slagging dan fouling akibat abu biomassa</h3></summary>
  <p><strong>Catatan:</strong> Komposisi mineral dan temperatur leleh abu biomassa memengaruhi endapan pada permukaan pemanas (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi risiko slagging dan fouling akibat perubahan bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Amati kandungan alkali, klorin, silika, temperatur abu, dan tekanan diferensial gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Slagging adalah endapan abu melebur pada bagian bersuhu tinggi, sedangkan fouling ialah deposit pada permukaan konvektif (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Indeks fouling sederhana dihitung dari fraksi alkali abu dikalikan fraksi silika dan alumina.</p>
  <h4>Contoh &amp; latihan</h4><p>Fraksi alkali 0,18 dan fraksi silika-alumina 0,42 menghasilkan indeks 0,0756; Latihan: hitung indeks untuk fraksi 0,12 dan 0,50.</p>
  <h4>Batas Cakupan</h4><p>Analisis dibatasi pada dampak abu biomassa di boiler PLTU.</p>
  <h4>Keterkaitan</h4><p>Risiko deposit berkaitan dengan pilihan campuran bahan bakar pada subbab 17B.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan temperatur leleh abu hanya dari kadar abu total.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi pengurangan emisi CO2 netto</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan emisi netto bergantung pada batas sistem, sumber biomassa, transportasi, dan efisiensi konversi (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan emisi siklus hidup akibat substitusi bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Pisahkan emisi langsung pembakaran dari emisi rantai pasok dan perubahan stok karbon.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan emisi netto adalah selisih emisi acuan dan emisi skenario setelah penyesuaian batas sistem (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengurangan netto sama dengan Eacuan dikurangi Eskenario, dengan Eskenario mencakup emisi rantai pasok.</p>
  <h4>Contoh &amp; latihan</h4><p>Emisi acuan 900 kg CO2/MWh dan skenario 810 kg CO2/MWh memberi pengurangan 90 kg CO2/MWh; Latihan: hitung pengurangan untuk skenario 840 kg CO2/MWh.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan biomassa otomatis netral karbon dan tidak membahas kebijakan kredit karbon.</p>
  <h4>Keterkaitan</h4><p>Nilai kalor dan fraksi biomassa dari subbab 17B menentukan perbandingan emisi.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan emisi pengeringan, pengolahan, dan pengangkutan biomassa.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi keausan mill dan biaya</h3></summary>
  <p><strong>Catatan:</strong> Sifat abrasif dan ukuran partikel biomassa dapat mengubah umur pakai mill serta biaya operasi (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya tambahan penggilingan dengan manfaat penggantian bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Catat daya mill, laju produksi serbuk, waktu henti, dan frekuensi penggantian komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya penggilingan spesifik adalah biaya operasi mill per satuan massa bahan bakar olahan (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Biaya spesifik sama dengan biaya mill per jam dibagi laju massa olahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya mill 1.200.000 rupiah/jam pada laju 12.000 kg/jam setara 100 rupiah/kg; Latihan: hitung biaya jika lajunya 15.000 kg/jam.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi hanya mencakup mill dan biaya terkait, bukan turbin atau sistem transmisi.</p>
  <h4>Keterkaitan</h4><p>Keausan mill dipengaruhi jenis dan ukuran bahan bakar pada subbab 17B.</p>
  <h4>Kesalahan umum</h4><p>Jangan menilai biaya hanya dari konsumsi listrik tanpa memasukkan perawatan dan waktu henti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Evaluasi Kinerja PLTU 300 MW</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas studi kasus evaluasi kinerja PLTU 300 MW dalam rekayasa konversi energi dan termofluida.</p>
  <details>
  <summary><h3>A. Data operasi uap utama 16,7 MPa / 538 °C</h3></summary>
  <p><strong>Catatan:</strong> Data uap utama 16,7 MPa dan 538 °C menjadi kondisi batas evaluasi siklus unit (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan keadaan termodinamika uap utama untuk analisis kinerja.</p>
  <h4>Poin bahasan</h4><p>Gunakan tekanan dan temperatur terukur bersama tabel uap untuk memperoleh entalpi dan entropi.</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan uap ditentukan oleh pasangan sifat intensif yang independen pada kondisi satu fase (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Entalpi spesifik h diperoleh dari tabel uap sebagai fungsi tekanan 16,7 MPa dan temperatur 538 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kondisi uap utama subkritikal 16,7 MPa dan 538 °C, tabel uap menunjukkan entalpi h ≈ 3398 kJ/kg dan entropi s ≈ 6,41 kJ/(kg·K); Latihan: estimasikan perubahan entalpi spesifik bila tekanan turun ke 15 MPa pada 530 °C (h ≈ 3394 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup siklus gas turbin atau kombinasi siklus gas-uap.</p>
  <h4>Keterkaitan</h4><p>Entalpi uap utama diperlukan untuk neraca panas boiler pada subbab 18B.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai nilai entalpi jenuh ketika data menunjukkan uap panas lanjut.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan laju alir batubara dan efisiensi boiler</h3></summary>
  <p><strong>Catatan:</strong> Laju batubara dan efisiensi boiler ditentukan melalui neraca energi bahan bakar dan uap (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi kebutuhan batubara dari keluaran panas berguna boiler.</p>
  <h4>Poin bahasan</h4><p>Gunakan laju uap, perubahan entalpi air-uap, nilai kalor bawah, dan efisiensi boiler.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi boiler adalah laju panas yang diserap fluida kerja dibagi laju energi bahan bakar (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi boiler sama dengan laju massa uap dikalikan perubahan entalpi, dibagi laju massa batubara dikalikan nilai kalor bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk uap 250 kg/s, kenaikan entalpi 2.500 kJ/kg, batubara 35.000 kJ/kg, dan efisiensi 0,90, kebutuhan batubara 19,84 kg/s; Latihan: hitung untuk uap 240 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kinerja motor bakar atau turbin gas siklus gabungan.</p>
  <h4>Keterkaitan</h4><p>Kebutuhan bahan bakar menjadi masukan neraca daya dan evaluasi emisi.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencampur nilai kalor atas dengan nilai kalor bawah dalam satu perhitungan.</p>
  </details>
  <details>
  <summary><h3>C. Neraca daya bruto, auxiliary, dan netto</h3></summary>
  <p><strong>Catatan:</strong> Daya netto unit adalah daya bruto setelah dikurangi konsumsi listrik bantu pembangkit (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan keluaran generator dari daya yang tersedia untuk jaringan.</p>
  <h4>Poin bahasan</h4><p>Ukur daya generator, mill, pompa, kipas, dan beban bantu lain pada batas unit yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya bantu adalah total daya listrik yang digunakan peralatan pendukung operasi unit (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya netto sama dengan daya bruto dikurangi daya bantu, sedangkan fraksi bantu sama dengan daya bantu dibagi daya bruto.</p>
  <h4>Contoh &amp; latihan</h4><p>Daya bruto 300 MW dan daya bantu 24 MW memberi daya netto 276 MW; Latihan: hitung daya netto untuk daya bantu 21 MW.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung rugi jaringan transmisi di luar batas pembangkit.</p>
  <h4>Keterkaitan</h4><p>Daya netto menjadi dasar pembandingan manfaat peningkatan efisiensi pada subbab 18E.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap kapasitas generator sama dengan daya netto yang dikirim.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi rugi akibat penurunan vakum 2 kPa</h3></summary>
  <p><strong>Catatan:</strong> Penurunan vakum kondensor menaikkan tekanan buang turbin dan dapat mengurangi kerja ekspansi (Çengel, Boles, & Kanoğlu, 2019).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir dampak kenaikan tekanan kondensor sebesar 2 kPa terhadap keluaran turbin.</p>
  <h4>Poin bahasan</h4><p>Bandingkan keadaan buang, entalpi, kerja turbin, dan laju aliran uap sebelum serta sesudah perubahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Vakum kondensor menyatakan tekanan absolut kondensor yang lebih rendah daripada tekanan atmosfer (Nag, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan daya turbin ideal sama dengan laju massa uap dikalikan perubahan kerja spesifik turbin.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika laju uap 250 kg/s dan kerja spesifik turun 8 kJ/kg, daya turun 2 MW; Latihan: hitung penurunan untuk 6 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagnosis kebocoran udara atau rancangan kondensor secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Kehilangan daya netto akibat vakum buruk perlu dibandingkan dengan opsi peningkatan subbab 18E.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengubah selisih tekanan 2 kPa langsung menjadi kehilangan daya tanpa model ekspansi.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi peningkatan efisiensi 1,2% poin</h3></summary>
  <p><strong>Catatan:</strong> Peningkatan efisiensi perlu dinilai sebagai perubahan terukur terhadap kondisi acuan, bukan sekadar target nominal (Nag, 2017).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi sasaran peningkatan efisiensi sebesar 1,2 poin persentase.</p>
  <h4>Poin bahasan</h4><p>Uji opsi pemulihan panas, pengendalian oksigen berlebih, kebersihan permukaan, dan biaya penerapannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Poin persentase menyatakan selisih langsung antara dua nilai persentase (Çengel, Boles, &amp; Kanoğlu, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi sasaran sama dengan efisiensi acuan ditambah 1,2 poin persentase.</p>
  <h4>Contoh &amp; latihan</h4><p>Efisiensi acuan 38,0 persen menjadi 39,2 persen; Latihan: tentukan sasaran dari efisiensi acuan 36,5 persen.</p>
  <h4>Batas Cakupan</h4><p>Rekomendasi hanya untuk efisiensi PLTU, tidak mengambil alih analisis ICE Buku 24 atau GTCC Buku 26.</p>
  <h4>Keterkaitan</h4><p>Neraca daya netto dan kebutuhan batubara memberi dasar penilaian manfaat efisiensi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut kenaikan 1,2 poin persentase sebagai kenaikan relatif 1,2 persen.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (9th ed., SI Units). McGraw-Hill Education. ISBN 978-981-315-787-3.</li>
  <li>Nag, P. K. (2017). <em>Power Plant Engineering</em> (4th ed.). McGraw-Hill Education India. ISBN 978-93-392-0404-4.</li>
</ol>
