<h1>Starter DOL dan Star-Delta: Rangkaian dan Aplikasi</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Direct-on-line starter; star-delta reduced voltage; starting current 6-8x FLC; kontaktor sizing; timer relay. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>

<p><strong>Sumber Utama:</strong> <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>; <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>; <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>; <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>; <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>; <a href="https://library.e.abb.com/public/aba78e23f28f48d595c853b7be318181/1SXU000023C0203_01.pdf?x-sign=P7osem2EZLvR4hS1fC97snb4FqYHQGMgUN5q6ArTkGNgPqaKdVvq1fvlvbxJ6TXq">ABB Contactors Technical Catalogue (AC-3 / AC-4 IEC 60947-4-1)</a>.</p>

<details>
<summary><h2>Bab 1: Karakteristik Asut Motor Induksi Tiga Fasa dan Peran Starter</h2></summary>
<p><strong>Catatan:</strong> Landasan fisika arus asut tinggi (6-8x FLC), torsi awal, dan pemetaan metode starter elektromekanik konvensional.</p>
  <details>
  <summary><h3>A. Prinsip Dasar Arus Asut (Locked-Rotor Current) pada Motor Sangkar Tupai</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan arus sesaat ketika slip s = 1 saat motor mulai berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung besar arus asut awal motor induksi sangkar tupai dari data pelat nama dan rasio I_LRC/I_n.</p>
  <h4>Poin bahasan</h4><p>Saat energi pertama kali diberikan pada rotor diam (slip s = 1), impedansi rotor hampir seluruhnya berupa reaktansi bocor sehingga arus asut melonjak hingga 6 sampai 8 kali arus beban penuh (FLC). Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>FLC (Full Load Current, I_n): arus nominal pada beban penuh (A). I_LRC: Locked-Rotor Current atau I_a (A). Slip s = (n_s - n_r) / n_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_a = k_start x I_n, dengan k_start umumnya 6,0 hingga 8,0 untuk motor IE2/IE3 sangkar tupai standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 15 kW, 400 V AC dengan FLC I_n = 28 A dan k_start = 7,2 menghasilkan arus asut DOL I_a = 7,2 x 28 = 201,6 A. Latihan: hitung arus asut DOL untuk motor 22 kW (FLC = 42 A) apabila rasio arus asut k_start = 6,8.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1A (Prinsip Dasar Arus Asut (Locked-Rotor Current) pada Motor Sangkar Tupai): Berfokus pada karakteristik asut motor induksi dan pemetaan arus 6–8× FLC; rincian rangkaian daya DOL dibahas di Bab 2 dan sizing kontaktor di Bab 4. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan metode starter pada Bab 1B serta batas proteksi termal/magnetik pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sekring atau pemutus motor harus berperingkat sebesar I_a penuh, padahal arus asut hanya berlangsung beberapa detik.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Tegangan Terminal terhadap Arus dan Torsi Asut</h3></summary>
  <p><strong>Catatan:</strong> Hukum kuadrat torsi asut terhadap tegangan terminal stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara kuantitatif mengapa penurunan tegangan 1/sqrt(3) menurunkan arus dan torsi menjadi sepertiganya.</p>
  <h4>Poin bahasan</h4><p>Pada motor induksi, arus asut sebanding dengan tegangan fasa stator, sedangkan torsi elektromagnetik sebanding dengan kuadrat tegangan fasa tersebut. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_ph: tegangan fasa stator (V). T_s: torsi asut (N.m). Faktor reduksi tegangan k_v = V_star / V_delta = 1/sqrt(3) = 0,577.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_start_reduksi / I_DOL = k_v^2 = (1/sqrt(3))^2 = 1/3 (33,3%) untuk arus saluran Star-Delta; T_start_reduksi / T_DOL = k_v^2 = 1/3 (33,3%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 30 kW memiliki arus asut DOL 360 A dan torsi asut 240 N.m. Dalam hubungan bintang (star), arus saluran turun menjadi 360 / 3 = 120 A dan torsi turun menjadi 240 / 3 = 80 N.m. Latihan: hitung arus saluran asut dan torsi asut hubungan bintang untuk motor dengan I_DOL = 480 A dan T_DOL = 390 N.m.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1B (Hubungan Tegangan Terminal terhadap Arus dan Torsi Asut): Berfokus pada karakteristik asut motor induksi dan pemetaan arus 6–8× FLC; rincian rangkaian daya DOL dibahas di Bab 2 dan sizing kontaktor di Bab 4. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis kecukupan torsi beban pada Bab 7 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan arus saluran Star-Delta hanya sebesar 58% (keliru menyamakan arus saluran dengan arus fasa belitan).</p>
  </details>
  <details>
  <summary><h3>C. Jatuh Tegangan Jaringan (Voltage Dip) Saat Pengasutan Motor Besar</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi kestabilan busbar ketika motor besar diasut langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung estimasi persentase jatuh tegangan pada transformator saat motor diasut secara DOL.</p>
  <h4>Poin bahasan</h4><p>Lonjakan arus asut reaktif (cos phi rendah sekitar 0,2-0,4) menyebabkan jatuh tegangan sementara pada impedansi transformator dan kabel pengumpan. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_V (%): jatuh tegangan saat asut. S_start: daya semu asut (kVA). S_sc: daya hubung singkat busbar (kVA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta_V (%) = (S_start / (S_sc + S_start)) x 100%, dengan S_sc = S_trafo / u_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: trafo 1.000 kVA (u_k = 5%, S_sc = 20.000 kVA) mengasut motor dengan S_start = 1.200 kVA. Jatuh tegangan Delta_V = 1.200 / (20.000 + 1.200) x 100% = 5,66%. Latihan: hitung persentase jatuh tegangan jika trafo 630 kVA (u_k = 4%) mengasut motor dengan S_start = 900 kVA.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1C (Jatuh Tegangan Jaringan (Voltage Dip) Saat Pengasutan Motor Besar): Berfokus pada karakteristik asut motor induksi dan pemetaan arus 6–8× FLC; rincian rangkaian daya DOL dibahas di Bab 2 dan sizing kontaktor di Bab 4. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menentukan ambang batas kewajiban beralih dari DOL (Bab 2) ke Star-Delta (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan impedansi kabel panjang dari panel utama ke motor sehingga jatuh tegangan aktual di terminal lebih parah.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Akselerasi Rotor dan Beban Termal Selama Pengasutan</h3></summary>
  <p><strong>Catatan:</strong> Kaitan momen inersia beban dengan durasi arus asut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan waktu percepatan motor dari diam hingga kecepatan nominal berdasarkan torsi akselerasi rata-rata.</p>
  <h4>Poin bahasan</h4><p>Selama motor berakselerasi, panas berbanding lurus dengan kuadrat arus dan durasi (I^2 t); pengasutan berat melebihi 10 detik memicu relai beban lebih trip. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>J: momen inersia total motor dan beban (kg.m^2). omega: kecepatan sudut nominal (rad/s). T_acc: torsi akselerasi rata-rata (N.m).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_acc = (J x omega) / T_acc, dengan omega = (2 x pi x n) / 60.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 1.500 rpm (omega = 157,1 rad/s) dengan inersia total J = 4,0 kg.m^2 dan torsi akselerasi rata-rata T_acc = 120 N.m memerlukan t_acc = (4,0 x 157,1) / 120 = 5,24 s. Latihan: hitung waktu akselerasi apabila inersia total naik menjadi J = 7,5 kg.m^2 dengan T_acc = 150 N.m pada kecepatan 1.500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1D (Waktu Akselerasi Rotor dan Beban Termal Selama Pengasutan): Berfokus pada karakteristik asut motor induksi dan pemetaan arus 6–8× FLC; rincian rangkaian daya DOL dibahas di Bab 2 dan sizing kontaktor di Bab 4. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menentukan kelas trip relai beban lebih (Class 10/20/30) pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang relai termal Class 10 pada blower berinersia tinggi yang waktu akselerasinya 18 detik.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Cakupan: DOL, Star-Delta, dan Batas ke Buku 03</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan teknis kapan memakai starter elektromekanik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan pemilihan antara DOL dan Star-Delta serta mengenali kondisi yang menuntut soft starter atau VFD.</p>
  <h4>Poin bahasan</h4><p>Starter DOL dan Star-Delta mengandalkan kontaktor dan timer elektromekanik yang ekonomis serta mudah dirawat. Untuk pengaturan arus tanpa lonjakan transisi atau kendali kecepatan, cakupan berpindah ke Buku 03. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>DOL: Direct-On-Line. Y-Delta: Star-Delta. k_t: rasio torsi asut terhadap torsi beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan DOL bila Delta_V ≤ 5% dan mekanik tahan torsi penuh; gunakan Star-Delta bila motor 6-terminal terpasang Delta saat normal dan torsi beban awal rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada jaringan dengan batas Delta_V = 5%, motor 45 kW (I_n = 84 A, I_a DOL = 588 A) memberi Delta_V DOL = 7,8% (gagal). Dengan Star-Delta, arus saluran turun menjadi 588 / 3 = 196 A sehingga Delta_V = 2,6% (lulus). Latihan: hitung Delta_V estimasi Star-Delta apabila pengasutan DOL suatu motor menimbulkan Delta_V sebesar 10,5%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 1E (Perbandingan Cakupan: DOL, Star-Delta, dan Batas ke Buku 03): Berfokus pada karakteristik asut motor induksi dan pemetaan arus 6–8× FLC; rincian rangkaian daya DOL dibahas di Bab 2 dan sizing kontaktor di Bab 4. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menutup bab pengantar dan mengarahkan langsung ke desain rangkaian DOL pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih Star-Delta untuk motor 3-terminal yang belitan internalnya tidak dapat dibuka menjadi konfigurasi bintang-segitiga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Rangkaian Daya Starter Direct-On-Line (DOL)</h2></summary>
<p><strong>Catatan:</strong> Arsitektur rangkaian daya paling ringkas: pemutus hubung singkat, kontaktor utama, dan relai beban lebih.</p>
  <details>
  <summary><h3>A. Anatomi Rangkaian Daya DOL Tiga Fasa (SCPD, KM, OL)</h3></summary>
  <p><strong>Catatan:</strong> Susunan seri komponen utama dari busbar ke terminal motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengurutkan fungsi dan posisi fisik SCPD, kontaktor KM, serta relai beban lebih F2 pada rangkaian DOL.</p>
  <h4>Poin bahasan</h4><p>Rangkaian daya DOL menghubungkan tiga fasa L1/L2/L3 langsung ke terminal U1/V1/W1 motor melalui satu kontaktor daya tanpa pengurangan tegangan. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>SCPD: Short-Circuit Protective Device (MCCB/MPCB/Sekring). KM: kontaktor daya utama. OL/F2: relai beban lebih termal atau elektronik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan aliran arus: Busbar -&gt; SCPD (Q1) -&gt; Kontaktor Utama (KM1) -&gt; Relai Beban Lebih (F2) -&gt; Terminal Motor (U1, V1, W1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah motor 7,5 kW (400 V AC, I_n = 15,2 A) memakai MPCB rentang 13-18 A, kontaktor AC-3 18 A, dan kabel 4 x 2,5 mm^2 (KHA 21 A). Margin KHA kabel terhadap FLC = (21 - 15,2) / 15,2 x 100% = 38,2%. Latihan: hitung persentase margin KHA kabel 4 x 4 mm^2 (KHA 28 A) terhadap motor 11 kW dengan FLC 21,5 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2A (Anatomi Rangkaian Daya DOL Tiga Fasa (SCPD, KM, OL)): Berfokus pada rangkaian daya starter DOL; rangkaian kontrol dan pengaman operasional dibahas di Bab 3. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Terintegrasi dengan rangkaian kontrol pengunci diri pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan relai beban lebih di hulu kontaktor sehingga menyulitkan koordinasi ruang kabel dan uji reset lokal.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Koneksi Kabel dan Terminal Motor DOL (U1, V1, W1)</h3></summary>
  <p><strong>Catatan:</strong> Penataan jembatan (link) bintang atau segitiga di kotak terminal motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memastikan konfigurasi pelat jembatan terminal motor sesuai tegangan jala-jala yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Motor induksi standar bertanda 230/400 V wajib dirangkai bintang (link horizontal W2-U2-V2) pada jaringan 400 V AC, sedangkan motor 400/690 V wajib dirangkai segitiga (link vertikal) pada jaringan 400 V AC. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_line: tegangan antar fasa jala-jala (V). V_coil: tegangan nominal per belitan stator (V). Hubungan Y: V_coil = V_line / sqrt(3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada jaringan 400 V AC: motor 230/400 V -&gt; Star (V_coil = 230 V); motor 400/690 V -&gt; Delta (V_coil = 400 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 230/400 V yang keliru dirangkai Delta pada jala-jala 400 V menerima tegangan belitan 400 / 230 = 1,739 kali nominal (kelebihan 73,9%), memicu arus magnetisasi jenuh dan kebakaran belitan. Latihan: hitung berapa volt tegangan per belitan bila motor 400/690 V dirangkai Star pada jala-jala 400 V AC dan rasio torsi yang tersisa terhadap torsi nominal.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2B (Sistem Koneksi Kabel dan Terminal Motor DOL (U1, V1, W1)): Berfokus pada rangkaian daya starter DOL; rangkaian kontrol dan pengaman operasional dibahas di Bab 3. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat sebelum mempelajari pelepasan link internal untuk Star-Delta pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyambung motor 230/400 V dalam koneksi Delta pada panel 400 V tanpa memeriksa pelat nama.</p>
  </details>
  <details>
  <summary><h3>C. DOL Pembalik Arah Putaran (Reversing DOL Starter)</h3></summary>
  <p><strong>Catatan:</strong> Penukaran dua fasa untuk membalik arah medan putar stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang dua kontaktor KM_FWD dan KM_REV dengan urutan penukaran fasa L1-L3 dan interlock ganda.</p>
  <h4>Poin bahasan</h4><p>Membalik arah putaran motor 3 fasa dicapai dengan menukar tepat dua fasa suplai (umumnya L1 dan L3) di hilir kontaktor pembalik sementara L2 tetap lurus. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>KM_FWD: kontaktor arah maju. KM_REV: kontaktor arah mundur. t_dead: jeda minimum perpindahan arah (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan terminal maju: L1-&gt;U1, L2-&gt;V1, L3-&gt;W1. Urutan mundur: L3-&gt;U1, L2-&gt;V1, L1-&gt;W1. Wajib interlock mekanik + elektrik NC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada operasi pembalikan arah (plugging) tanpa jeda berhenti, arus puncak dapat mencapai 1,2 x I_a DOL. Untuk motor 11 kW (I_a = 150 A), arus plugging mencapai 1,2 x 150 = 180 A. Latihan: hitung estimasi arus plugging untuk motor 18,5 kW apabila I_n = 35 A dan k_start = 7,0 (asumsi faktor plugging 1,25).</p>
  <h4>Batas Cakupan</h4><p>Subbab 2C (DOL Pembalik Arah Putaran (Reversing DOL Starter)): Berfokus pada rangkaian daya starter DOL; rangkaian kontrol dan pengaman operasional dibahas di Bab 3. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Memerlukan pemilihan kontaktor kelas AC-4 (Bab 4) bila pembalikan sering terjadi saat rotor masih berputar.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan interlock elektrik tombol tanpa interlock mekanik antar kontaktor sehingga berisiko hubung singkat antar fasa.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Kabel Daya, Jatuh Tegangan, dan Proteksi Hubung Singkat</h3></summary>
  <p><strong>Catatan:</strong> Ukuran penampang konduktor DOL berdasarkan KHA dan panjang jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi ukuran kabel daya DOL terhadap batas jatuh tegangan 3% saat beban penuh dan 10% saat asut.</p>
  <h4>Poin bahasan</h4><p>Panjang jalur kabel ke motor di pabrik sering melampaui 50 m; meski KHA terpenuhi, jatuh tegangan berlebih melemahkan torsi asut motor. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>L: panjang kabel satu arah (m). rho: resistivitas tembaga (~0,0225 Ohm.mm^2/m pada 70 C). S: luas penampang kabel (mm^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta_V = sqrt(3) x I x L x (R cos phi + X sin phi), atau pendekatan resistif Delta_V = (1,732 x I x 0,0225 x L x cos phi) / S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 15 kW (I_n = 28 A, cos phi = 0,85) dengan kabel Cu 6 mm^2 sepanjang L = 80 m memiliki Delta_V = (1,732 x 28 x 0,0225 x 80 x 0,85) / 6 = 12,37 V (3,09% pada 400 V, sedikit di atas 3%). Latihan: hitung Delta_V dalam volt dan persen bila penampang kabel dinaikkan menjadi 10 mm^2 untuk panjang dan beban yang sama.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2D (Pemilihan Kabel Daya, Jatuh Tegangan, dan Proteksi Hubung Singkat): Berfokus pada rangkaian daya starter DOL; rangkaian kontrol dan pengaman operasional dibahas di Bab 3. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjamin kinerja tegangan aktual yang dibahas pada Bab 1C dan sistem proteksi pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor suhu lingkungan dan pengelompokan (grouping factor) pada tray kabel padat.</p>
  </details>
  <details>
  <summary><h3>E. Batas Daya Praktis dan Aplikasi Industri Starter DOL</h3></summary>
  <p><strong>Catatan:</strong> Kriteria rekayasa untuk menetapkan ukuran motor maksimum DOL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi kelayakan DOL pada pompa, kipas, konveyor, dan kompresor kecil berdasarkan kapasitas trafo.</p>
  <h4>Poin bahasan</h4><p>Tidak ada batas kW kaku untuk DOL; pabrik kecil dengan trafo 400 kVA biasanya membatasi DOL hingga 5,5-7,5 kW, sedangkan pembangkit dengan trafo 2.500 kVA dapat mengasut motor 110 kW secara DOL. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_max_DOL: batas daya motor maksimum untuk asut langsung (kW). r_sc: rasio kapasitas trafo terhadap daya motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis konservatif: S_motor ≤ 10% dari S_trafo untuk jaringan bersama, atau verifikasi Delta_V ≤ 5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: trafo 630 kVA (cos phi = 0,85) dengan batas praktis 10% mengizinkan motor DOL hingga sekitar 630 x 0,10 x 0,85 = 53,5 kW jika tidak ada beban sensitif bersama (umumnya dibatasi aman di 15-22 kW pada jaringan umum). Latihan: hitung estimasi batas kasar kW motor (5% dari daya aktif trafo) untuk trafo 1.600 kVA dengan cos phi 0,85.</p>
  <h4>Batas Cakupan</h4><p>Subbab 2E (Batas Daya Praktis dan Aplikasi Industri Starter DOL): Berfokus pada rangkaian daya starter DOL; rangkaian kontrol dan pengaman operasional dibahas di Bab 3. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan evaluasi menuju rangkaian kontrol DOL pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memukul rata batas maksimum DOL selalu 7,5 kW tanpa melihat kapasitas hubung singkat sumber listrik lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Rangkaian Kontrol Starter DOL dan Pengaman Operasional</h2></summary>
<p><strong>Catatan:</strong> Skema pengunci diri (seal-in/latching), tombol Start/Stop, indikator status, dan kontrol lokal-jauh.</p>
  <details>
  <summary><h3>A. Prinsip Pengunci Diri (Self-Holding / Latching Circuit)</h3></summary>
  <p><strong>Catatan:</strong> Logika kontak bantu NO (13-14) paralel dengan tombol Start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar dan menganalisis logika rangkaian pengunci diri 3-wire control dibanding 2-wire control.</p>
  <h4>Poin bahasan</h4><p>Rangkaian 3-wire control menggunakan tombol Start sesaat (NO) yang diparalel dengan kontak bantu NO kontaktor KM1 agar koil tetap aktif setelah tombol dilepas dan tidak otomatis menyala ulang saat listrik pulih. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>S1: tombol Stop (NC). S2: tombol Start (NO). KM1 (13-14): kontak bantu pengunci. F2 (95-96): kontak trip relai beban lebih (NC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat koil aktif: (S1=NC) AND (F2=NC) AND (S2=NO tertutup OR KM1_13-14 tertutup).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada sistem kontrol 230 V AC, daya tahan (seal-in) koil KM1 sebesar 9 VA menyerap arus kontinu I_koil = 9 / 230 = 0,039 A (39 mA). Untuk 12 rangkaian DOL aktif serempak, arus kontrol kontinu = 12 x 0,039 = 0,47 A. Latihan: hitung arus kontrol kontinu total (A) untuk 20 rangkaian DOL dengan koil 24 V DC berdaya masing-masing 3,6 W.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3A (Prinsip Pengunci Diri (Self-Holding / Latching Circuit)): Berfokus pada rangkaian kontrol starter DOL; pemilihan kontaktor AC-3/AC-4 dibahas di Bab 4. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Merupakan blok logika dasar yang diperluas pada rangkaian kontrol Star-Delta Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai sakelar selektor 2-wire untuk pompa berbahaya tanpa proteksi no-volt release sehingga motor menyala mendadak saat listrik pulih.</p>
  </details>
  <details>
  <summary><h3>B. Tegangan Sirkuit Kontrol: 24 V DC, 110 V AC, dan 230 V AC</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan tegangan kendali berdasarkan keamanan dan panjang kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih tegangan sirkuit kontrol paling sesuai serta menghitung jatuh tegangan kabel kontrol jarak jauh.</p>
  <h4>Poin bahasan</h4><p>Kontrol 24 V DC sangat aman terhadap kejut listrik dan mudah terhubung ke PLC, tetapi memiliki jatuh tegangan relatif lebih besar pada kabel panjang dibanding kontrol 230 V AC. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_ctrl: tegangan kontrol (V). I_inrush: arus kejut tarik awal koil AC (A). Delta_V_ctrl: jatuh tegangan bolak-balik kabel (2 x L).</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta_V_ctrl = (2 x L x I_inrush x 0,0175) / S_ctrl (untuk Cu pada 20 C); batas aman minimum di terminal koil ≥ 85% V_ctrl.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kabel kontrol Cu 1,5 mm^2 sepanjang L = 60 m (bolak-balik 120 m) menyuplai koil 24 V DC berarus 0,30 A. Jatuh tegangan Delta_V = (120 x 0,30 x 0,0175) / 1,5 = 0,42 V (1,75%, aman). Latihan: hitung jatuh tegangan dalam volt dan persen bila arus beban kontrol naik menjadi 1,2 A pada kabel 1,5 mm^2 sepanjang L = 80 m (bolak-balik 160 m) di sistem 24 V DC.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3B (Tegangan Sirkuit Kontrol: 24 V DC, 110 V AC, dan 230 V AC): Berfokus pada rangkaian kontrol starter DOL; pemilihan kontaktor AC-3/AC-4 dibahas di Bab 4. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menentukan ukuran transformator kontrol (CPT) atau catu daya DC pada panel MCC.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan arus inrush koil AC jarak jauh tanpa memeriksa apakah tegangan di ujung kabel turun di bawah 85% nominal.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Selektor Local/Remote dan Interlock Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Pengalihan mode kendali manual lokal dan otomatis PLC/level switch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun rangkaian selektor 3-posisi (Hand-Off-Auto / HOA) beserta permisif proses.</p>
  <h4>Poin bahasan</h4><p>Selektor HOA memungkinkan operator menguji motor secara lokal (Hand), menghentikan total untuk inspeksi (Off), atau menyerahkan perintah start ke PLC/sakelar pelampung (Auto). Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>HOA: Hand-Off-Auto selector. K_perm: kontak permisif eksternal (aliran, tekanan, pintu pengaman).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mode Hand: daya melalui S1/S2 lokal. Mode Auto: daya melalui kontak kering output PLC dan permisif proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bila 1 sakelar selektor HOA dipasang di pintu panel ditambah 1 tombol Stop darurat lokal di dekat motor berjarak 45 m, total panjang kabel kontrol 4-inti yang ditarik ke lapangan sekitar 45 m x 1,10 (kelonggaran tekuk) = 49,5 m. Latihan: hitung total kebutuhan kabel kontrol untuk 6 pompa identik yang masing-masing berjarak 38 m dari panel MCC dengan kelonggaran 12%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3C (Integrasi Selektor Local/Remote dan Interlock Eksternal): Berfokus pada rangkaian kontrol starter DOL; pemilihan kontaktor AC-3/AC-4 dibahas di Bab 4. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan desain tombol darurat dan prosedur LOTO di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang tombol Emergency Stop hanya di input lunak PLC tanpa memutus jalur daya koil kontaktor secara keras (hardwired).</p>
  </details>
  <details>
  <summary><h3>D. Sirkuit Indikator Status (Run, Stop, Trip) dan Sinyal Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan kontak bantu 1NO+1NC dan 97-98 untuk lampu pilot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan kontak bantu untuk lampu hijau (Run), merah (Stop/Standby), dan kuning (Trip).</p>
  <h4>Poin bahasan</h4><p>Kontak bantu tambahan pada kontaktor dan kontak NO (97-98) pada relai beban lebih memisahkan sinyal indikasi dari jalur koil utama agar kegagalan lampu tidak mematikan motor. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>H1 (Run): kontak NO KM1. H2 (Stop): kontak NC KM1. H3 (Trip): kontak NO (97-98) relai F2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus total beban lampu indikator LED 230 V AC (sekitar 0,02 A/lampu) jauh lebih kecil dibanding bohlam pijar lama (0,08-0,12 A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: satu panel dengan 15 starter DOL masing-masing memiliki 3 lampu LED (rata-rata 1 aktif per starter + 1 sinyal trip uji = 15 x 20 mA = 0,30 A), dibanding lampu pijar 15 x 100 mA = 1,50 A (hemat daya 80%). Latihan: hitung total arus indikator (A) untuk 30 starter jika masing-masing mengoperasikan 2 lampu LED 15 mA secara bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3D (Sirkuit Indikator Status (Run, Stop, Trip) dan Sinyal Umpan Balik): Berfokus pada rangkaian kontrol starter DOL; pemilihan kontaktor AC-3/AC-4 dibahas di Bab 4. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Memudahkan pemeliharaan dan pelacakan gangguan cepat yang diuraikan pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengambil suplai lampu indikator Run langsung dari terminal A1 koil sehingga teknisi sulit membedakan koil putus vs lampu mati.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Transformator Kontrol (CPT) dan Koordinasi Sekring Kendali</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan MCB/sekring primer dan sekunder pada suplai kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kapasitas VA transformator kontrol dari jumlah daya sealed dan inrush koil kontaktor.</p>
  <h4>Poin bahasan</h4><p>Transformator kontrol harus mampu menahan lonjakan arus inrush koil terbesar yang masuk bersamaan tanpa menjatuhkan tegangan sekunder di bawah batas penguncian kontaktor. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>S_sealed: daya kontinu seluruh koil aktif (VA). S_inrush: daya kejut tarik awal koil terbesar (VA).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_CPT_min ≥ sum(S_sealed) + S_inrush_terbesar (dengan margin 20%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: lima kontaktor masing-masing memiliki S_sealed = 10 VA dan S_inrush = 90 VA. Bila maksimal 4 aktif lalu yang ke-5 masuk, S_min = (4 x 10) + 90 = 130 VA; dengan margin 20% = 156 VA (dipilih CPT standar 200 VA). Latihan: hitung kapasitas CPT minimum (termasuk margin 20%) untuk 8 kontaktor dengan S_sealed = 12 VA dan S_inrush = 110 VA bila 7 aktif lalu ke-8 masuk.</p>
  <h4>Batas Cakupan</h4><p>Subbab 3E (Proteksi Transformator Kontrol (CPT) dan Koordinasi Sekring Kendali): Berfokus pada rangkaian kontrol starter DOL; pemilihan kontaktor AC-3/AC-4 dibahas di Bab 4. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan seluruh rangkaian kontrol Bab 3 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih CPT hanya berdasarkan total S_sealed sehingga kontaktor gagal mengunci dan bergetar (chattering) saat start.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sizing Kontaktor dan Kategori Pemanfaatan IEC 60947-4-1</h2></summary>
<p><strong>Catatan:</strong> Klasifikasi beban AC-1, AC-3, AC-4, umur elektrik, serta derating suhu lingkungan.</p>
  <details>
  <summary><h3>A. Kategori Pemanfaatan AC-1, AC-3, dan AC-4 Menurut IEC 60947-4-1</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan arus tutup (making) dan arus buka (breaking) tiap kategori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan syarat pengujian kontak AC-1, AC-3, dan AC-4 serta memilih kategori tepat bagi aplikasi motor.</p>
  <h4>Poin bahasan</h4><p>AC-3 dirancang untuk motor sangkar tupai yang dimatikan saat sudah berputar penuh (arus buka ~1x I_e), sedangkan AC-4 mencakup pemutusan saat arus asut masih 6x I_e (inching/plugging). Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_e: arus operasional pengenal (A). I_c: arus buka (breaking current). Making/Breaking ratio: kelipatan arus terhadap I_e.</p>
  <h4>Rumus &amp; prosedur</h4><p>AC-1: I_make=1,5x, I_break=1,5x (beban resistif). AC-3: I_make=8-10x, I_break=1x (motor normal). AC-4: I_make=6x, I_break=6x (inching/plugging).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 22 kW (400 V AC, I_n = 42 A) yang beroperasi normal hanya memutus 42 A pada kontaktor AC-3. Namun pada mode inching (AC-4), kontaktor harus memutus 6 x 42 = 252 A berulang kali. Latihan: hitung arus pemutusan (breaking current) AC-4 pada 6x I_e untuk motor 15 kW berarus nominal 28 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4A (Kategori Pemanfaatan AC-1, AC-3, dan AC-4 Menurut IEC 60947-4-1): Berfokus pada sizing kontaktor sesuai IEC 60947-4-1; proteksi relai beban lebih dan koordinasi Tipe 1/2 dibahas di Bab 5. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penentuan kontaktor utama, delta, dan bintang pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai rating arus AC-1 (resistif) untuk mengasut motor induksi sehingga kontak cepat aus dan mengelas (welding).</p>
  </details>
  <details>
  <summary><h3>B. Sizing Kontaktor AC-3 untuk Beban Normal (Pompa, Kipas, Konveyor)</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan rating arus dan daya kW pada 400 V AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih ukuran frame kontaktor berdasarkan I_e(AC-3) ≥ I_n motor pada suhu kabinet aktual.</p>
  <h4>Poin bahasan</h4><p>Katalog pabrikan mencantumkan rating AC-3 pada suhu sekitar ≤ 55 C atau 40 C. Selalu jadikan arus nominal FLC motor sebagai acuan utama, bukan semata angka kW. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_e_AC3: rating arus kontaktor AC-3 (A). k_T: faktor derating suhu ruang di atas rating standar katalog.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_e_AC3_perlu ≥ I_n_motor / k_T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 37 kW (400 V AC, I_n = 69 A) dipasang dalam panel tertutup bersuhu 55 C dengan faktor derating kontaktor k_T = 0,88. Arus rating katalog minimum = 69 / 0,88 = 78,4 A (dipilih kontaktor AC-3 80 A atau 95 A). Latihan: hitung rating katalog minimum AC-3 bila motor 55 kW (I_n = 102 A) berada di lingkungan 60 C dengan k_T = 0,82.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4B (Sizing Kontaktor AC-3 untuk Beban Normal (Pompa, Kipas, Konveyor)): Berfokus pada sizing kontaktor sesuai IEC 60947-4-1; proteksi relai beban lebih dan koordinasi Tipe 1/2 dibahas di Bab 5. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan manajemen termal panel dan koordinasi Hubung Singkat pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih kontaktor hanya dari kolom kW katalog tanpa memeriksa arus FLC pelat nama motor berefisiensi rendah.</p>
  </details>
  <details>
  <summary><h3>C. Derating Kontaktor untuk Tugas Campuran AC-3 / AC-4 (Inching &amp; Jogging)</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan kurva umur elektrik saat porsi operasi berat meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perkiraan umur elektrik kontak kontaktor untuk siklus operasi campuran AC-3 dan AC-4.</p>
  <h4>Poin bahasan</h4><p>Operasi inching 10% saja dalam siklus kerja motor secara drastis memangkas umur elektrik kontaktor karena energi busur pemutusan AC-4 jauh lebih besar daripada AC-3. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>N_mix: umur elektrik campuran (siklus). p: fraksi operasi AC-4 (%). N_3, N_4: umur elektrik murni AC-3 dan AC-4.</p>
  <h4>Rumus &amp; prosedur</h4><p>1 / N_mix = ((1 - p) / N_3) + (p / N_4).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kontaktor memiliki N_3 = 1.000.000 siklus dan N_4 = 50.000 siklus. Bila p = 0,10 (10% inching), maka 1/N_mix = (0,90/1.000.000) + (0,10/50.000) = 0,0000029 -&gt; N_mix = 344.828 siklus (turun 65,5%). Latihan: hitung umur elektrik campuran N_mix apabila p = 0,20 (20% inching) dengan N_3 = 1.200.000 siklus dan N_4 = 60.000 siklus.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4C (Derating Kontaktor untuk Tugas Campuran AC-3 / AC-4 (Inching &amp; Jogging)): Berfokus pada sizing kontaktor sesuai IEC 60947-4-1; proteksi relai beban lebih dan koordinasi Tipe 1/2 dibahas di Bab 5. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Penting untuk motor crane, mixer berat, dan pintu industri yang dibahas di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan umur mekanik (10 juta siklus tanpa beban) dengan umur elektrik kontak daya.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Tegangan Koil, Daya Tahan (Holding), dan Supresi Transien</h3></summary>
  <p><strong>Catatan:</strong> Koordinasi koil AC konvensional vs elektronik dan perangkat snubber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan jenis perangkat supresi lonjakan tegangan koil (RC snubber, varistor, dioda flyback).</p>
  <h4>Poin bahasan</h4><p>Memutus arus induktif koil kontaktor membangkitkan lonjakan tegangan balik yang dapat merusak modul PLC; perangkat supresi wajib dipasang paralel pada terminal A1-A2. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_clamp: tegangan jepit varistor (V). RC: jaringan resistor-kapasitor untuk koil AC. Dioda flyback: untuk koil DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koil AC: RC snubber atau varistor (MOV). Koil DC: dioda flyback (waktu lepas sedikit bertambah 3-5x) atau dioda zener/TVS untuk pelepasan cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: koil kontaktor 24 V DC dengan induktansi L = 0,5 H dan arus I = 0,2 A menyimpan energi magnetik E = 0,5 x L x I^2 = 0,5 x 0,5 x 0,04 = 0,01 J (10 mJ) yang akan berubah menjadi lonjakan ratusan volt jika tidak diberi dioda flyback. Latihan: hitung energi magnetik tersimpan (mJ) pada koil DC dengan L = 0,8 H dan arus kerja 0,25 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4D (Pemilihan Tegangan Koil, Daya Tahan (Holding), dan Supresi Transien): Berfokus pada sizing kontaktor sesuai IEC 60947-4-1; proteksi relai beban lebih dan koordinasi Tipe 1/2 dibahas di Bab 5. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan papan kontrol dan mengurangi gangguan EMC pada jaringan PLC.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda polaritas biasa pada koil AC sehingga langsung terjadi hubung singkat pada setengah siklus negatif.</p>
  </details>
  <details>
  <summary><h3>E. Frekuensi Switching Maksimum (Operasi per Jam) dan Pengaruh Ketinggian</h3></summary>
  <p><strong>Catatan:</strong> Batas termal koil dan kontak pada siklus start-stop tinggi serta dataran tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan faktor derating ketinggian (altitude) di atas 2.000 m dpl untuk tegangan dan arus kontaktor.</p>
  <h4>Poin bahasan</h4><p>Pada ketinggian di atas 2.000 m, kerapatan udara berkurang sehingga pendinginan konveksi dan kekuatan dielektrik udara menurun. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>h: ketinggian instalasi (m dpl). k_alt_I: faktor derating arus. k_alt_U: faktor derating tegangan isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di atas 2.000 m dpl: terapkan tabel pabrikan (umumnya tiap naik 1.000 m di atas 2.000 m, I_e turun ~5% dan U_e/U_i turun ~10%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kontaktor 400 V AC dengan I_e = 65 A di permukaan laut dipasang di tambang berketinggian 3.000 m (k_alt_I = 0,95; k_alt_U = 0,90). Kapasitas efektifnya menjadi I_e = 61,8 A dan U_e maks = 360 V (perlu naik frame bila U_e jaringan tetap 400 V). Latihan: hitung kapasitas arus efektif kontaktor 95 A yang dipasang pada ketinggian 3.500 m dengan faktor derating arus k_alt_I = 0,92.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4E (Frekuensi Switching Maksimum (Operasi per Jam) dan Pengaruh Ketinggian): Berfokus pada sizing kontaktor sesuai IEC 60947-4-1; proteksi relai beban lebih dan koordinasi Tipe 1/2 dibahas di Bab 5. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan verifikasi instalasi tambang atau pegunungan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas operasi maksimum per jam sehingga kumparan kontaktor terbakar meski arus motor di bawah nominal.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Kenaikan Suhu dan Umur Kontak Elektromekanik AC-3</h3></summary>
  <p><strong>Catatan:</strong> Estimasi umur layanan tahunan operasi AC-3 murni serta verifikasi kenaikan suhu kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung umur kontak tahunan kontaktor AC-3 dari kurva keawetan listrik katalog dan frekuensi start harian serta memeriksa batas kenaikan suhu kontak.</p>
  <h4>Poin bahasan</h4><p>Setiap pemutusan arus beban mengikis material kontak perak-nikel atau perak-timah oksida serta menaikkan resistansi kontak seiring umur pakai. Batas kenaikan suhu terminal kontak pada IEC 60947-4-1 menentukan apakah ukuran frame kontaktor aman untuk tugas kontinu. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>N_e: umur listrik AC-3 dari kurva katalog (siklus). f_s: frekuensi penyalaan per jam. H_op: jam operasi per tahun. dT_kontak: kenaikan suhu terminal kontak terhadap suhu ruang (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_umur = N_e / (f_s x H_op) tahun; kenaikan suhu terukur dT_kontak = T_terminal - T_amb ≤ batas IEC (umumnya 65 K untuk terminal tembaga telanjang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kontaktor AC-3 memiliki N_e = 1.000.000 siklus dan beroperasi 20 kali/jam selama 4.000 jam/tahun (80.000 siklus/tahun), sehingga umur teoritis T_umur = 1.000.000 / 80.000 = 12,5 tahun; bila suhu ruang 40 C dan terminal terukur 98 C, maka dT_kontak = 58 K (aman di bawah 65 K). Latihan: hitung umur tahunan T_umur untuk kontaktor AC-3 dengan N_e = 1.500.000 siklus pada frekuensi f_s = 25 start/jam dan H_op = 5.000 jam/tahun, lalu periksa dT_kontak jika T_amb = 45 C dan T_terminal = 114 C.</p>
  <h4>Batas Cakupan</h4><p>Subbab 4F (Verifikasi Kenaikan Suhu dan Umur Kontak Elektromekanik AC-3): Berfokus pada sizing kontaktor sesuai IEC 60947-4-1; proteksi relai beban lebih dan koordinasi Tipe 1/2 dibahas di Bab 5. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Untuk perhitungan umur listrik campuran AC-3/AC-4 (inching), rujuk Subbab 4C; hasil verifikasi menjadi acuan jadwal pemeliharaan preventif pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka umur mekanik (mis. 10 juta siklus) sebagai acuan penggantian kontak daya listrik atau mengabaikan oksidasi terminal penyebab panas berlebih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Proteksi Motor: Relai Beban Lebih dan Koordinasi Tipe 1 / Tipe 2</h2></summary>
<p><strong>Catatan:</strong> Pemilihan relai termal bimetal, relai elektronik, kelas trip IEC 60947-4-1, serta koordinasi hubung singkat.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Relai Beban Lebih Termal (Bimetal) vs Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme deteksi arus lebih dan proteksi kehilangan fasa (phase-loss).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan ketelitian, sensitivitas suhu, dan daya rugi antara relai termal bimetal dan relai elektronik.</p>
  <h4>Poin bahasan</h4><p>Relai bimetal mengandalkan pembengkokan pelat logam akibat panas I^2 R (murah, sederhana), sedangkan relai elektronik mengukur arus via CT mikroprosesor (akurasi tinggi, daya rugi sangat rendah, kelas trip dapat diatur). Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_r: setelan arus beban lebih (A). Class 10A/10/20/30: waktu trip maksimum pada 7,2x I_r (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelan normal DOL: I_r = 1,00 x FLC motor. Disipasi panas bimetal tipikal 2-3 W/fasa vs elektronik ~0,1-0,3 W/fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada motor 15 kW (28 A), relai bimetal mendisipasi sekitar 3 x 2,5 = 7,5 W, sedangkan relai elektronik hanya 3 x 0,2 = 0,6 W (penghematan panas 92%). Latihan: hitung penghematan total rugi panas (W) pada panel dengan 20 starter apabila tiap relai bimetal mendisipasi 6,6 W dan relai elektronik 0,6 W.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5A (Prinsip Kerja Relai Beban Lebih Termal (Bimetal) vs Elektronik): Berfokus pada proteksi beban lebih dan koordinasi hubung singkat starter DOL; timer relay dibahas di Bab 6. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan penempatan relai beban lebih pada Star-Delta di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyetel relai beban lebih di atas 105% FLC motor agar 'tidak sering trip' sehingga merusak isolasi belitan.</p>
  </details>
  <details>
  <summary><h3>B. Kelas Trip IEC 60947-4-1 (Class 10A, 10, 20, dan 30)</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian kurva trip dengan waktu akselerasi beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih kelas trip relai beban lebih berdasarkan waktu asut motor agar tidak terjadi nuisance tripping.</p>
  <h4>Poin bahasan</h4><p>IEC 60947-4-1 mendefinisikan waktu trip pada arus 7,2 kali setelan I_r dalam kondisi dingin: Class 10A (2-10 s), Class 10 (4-10 s), Class 20 (6-20 s), dan Class 30 (9-30 s). Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_trip_7.2: waktu trip pada 7,2 x I_r (s). t_start: waktu akselerasi motor (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aman: t_start &lt; batas bawah kelas trip dan t_trip &lt; batas ketahanan termal rotor (locked-rotor time).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor kompresor memiliki waktu akselerasi t_start = 12 detik pada arus asut 6,5x FLC. Relai Class 10 (maks 10 s pada 7,2x) akan trip palsu; wajib memakai Class 20 (6-20 s). Latihan: tentukan kelas trip minimum yang sesuai apabila blower industri memiliki waktu akselerasi t_start = 22 detik dan batas tahan rotor panas 35 detik.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5B (Kelas Trip IEC 60947-4-1 (Class 10A, 10, 20, dan 30)): Berfokus pada proteksi beban lebih dan koordinasi hubung singkat starter DOL; timer relay dibahas di Bab 6. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan perhitungan waktu akselerasi pada Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Memakai Class 30 untuk pompa kecil biasa sehingga proteksi terhadap kemacetan rotor menjadi terlalu lambat.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Hubung Singkat Tipe 1 dan Tipe 2 (IEC 60947-4-1)</h3></summary>
  <p><strong>Catatan:</strong> Tingkat kerusakan komponen yang diizinkan pasca gangguan hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih antara koordinasi Tipe 1 dan Tipe 2 berdasarkan biaya downtime dan kebutuhan kontinuitas operasi.</p>
  <h4>Poin bahasan</h4><p>Koordinasi Tipe 1 mengizinkan kerusakan kontaktor/relai setelah hubung singkat asal tidak membahayakan operator; Tipe 2 mensyaratkan starter tetap layak pakai tanpa kerusakan parah (pengelasan ringan kontak mudah dipisahkan). Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>SCPD: Short-Circuit Protective Device (MCCB/MPCB/Sekring). I_q: arus hubung singkat teruji (kA). I_co: arus batas koordinasi overload.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga titik uji IEC 60947-4-1: I_co (&lt;10 I_n), arus menengah r (10-50 I_n), dan arus gangguan maksimum I_q (misal 50 kA).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah starter Tipe 2 memiliki harga Rp1.200.000 lebih mahal dari Tipe 1, tetapi mencegah biaya perbaikan darurat Rp2.500.000 serta 2 jam downtime Rp8.000.000/jam. Penghematan satu kali insiden = Rp18.500.000 - Rp1.200.000 = Rp17.300.000. Latihan: hitung selisih biaya bersih bila selisih harga Tipe 2 Rp1.800.000 dan menghindari 1 kali downtime 3 jam bernilai Rp5.000.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5C (Koordinasi Hubung Singkat Tipe 1 dan Tipe 2 (IEC 60947-4-1)): Berfokus pada proteksi beban lebih dan koordinasi hubung singkat starter DOL; timer relay dibahas di Bab 6. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemilihan SCPD pada rangkaian Star-Delta Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencampur merek pemutus sirkuit dan kontaktor tanpa tabel koordinasi pabrikan teruji (tested combination).</p>
  </details>
  <details>
  <summary><h3>D. Motor Protection Circuit Breaker (MPCB) vs Kombinasi Sekring + MCCB</h3></summary>
  <p><strong>Catatan:</strong> Pilihan perangkat pemutus arus hubung singkat di hulu kontaktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan setelan trip magnetik MPCB dan kelebihan penggunaan sekring cepat aM untuk motor.</p>
  <h4>Poin bahasan</h4><p>MPCB menyatukan fungsi pemutus beban, proteksi magnetik instan (~13x I_n), dan proteksi termal overload dalam satu unit ringkas; sekring aM unggul dalam pembatasan energi puncak I^2 t. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_m: ambang trip magnetik instan MPCB (A). aM: kelas sekring motor (hanya hubung singkat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Trip magnetik instan I_m ≥ 12-14 x FLC motor agar tahan puncak asimetris arus asut pertama (1,7-2,0 x I_a rms).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 11 kW (FLC = 21,5 A) memiliki arus asut simetris 7 x 21,5 = 150,5 A dan puncak sesaat siklus pertama 1,8 x 150,5 = 270,9 A. Trip magnetik MPCB minimal harus di atas 271 A (tipikal 13 x 21,5 = 279,5 A atau 325 A pada frame 25 A). Latihan: hitung arus puncak asimetris siklus pertama dan ambang trip magnetik minimum bila motor 18,5 kW (FLC = 35 A) memiliki I_a = 7,2 x FLC dan faktor asimetris 1,75.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5D (Motor Protection Circuit Breaker (MPCB) vs Kombinasi Sekring + MCCB): Berfokus pada proteksi beban lebih dan koordinasi hubung singkat starter DOL; timer relay dibahas di Bab 6. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Memastikan keandalan proteksi saat transisi Star-Delta di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan MCB kurva C biasa untuk motor besar sehingga sering trip seketika tepat pada detik pertama penyalaan.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Kehilangan Fasa (Phase-Loss), Ketidakseimbangan, dan Thermistor PTC</h3></summary>
  <p><strong>Catatan:</strong> Perlindungan tambahan untuk motor kritis terhadap panas berlebih lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kenaikan suhu akibat ketidakseimbangan tegangan dan memahami peran sensor PTC tertanam di belitan.</p>
  <h4>Poin bahasan</h4><p>Ketidakseimbangan tegangan kecil sebesar 2-3% menghasilkan ketidakseimbangan arus 15-20%, memicu panas berlebih lokal di stator yang tidak terdeteksi sempurna oleh relai bimetal biasa. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_unb (%): ketidakseimbangan tegangan fasa. PTC: Positive Temperature Coefficient thermistor tertanam di lilitan stator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi kenaikan arus tak seimbang: I_unb (%) ~ 6-10 x V_unb (%). Kenaikan rugi panas rotor meningkat proporsional kuadrat arus urutan negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tegangan tiga fasa terbaca 408 V, 398 V, dan 394 V (rata-rata 400 V). Deviasi maksimum = |408 - 400| = 8 V, sehingga V_unb = (8 / 400) x 100% = 2,0%. Arus tak seimbang dapat mencapai 6 x 2% = 12%. Latihan: hitung persentase ketidakseimbangan tegangan bila tegangan fasa terukur 412 V, 396 V, dan 392 V.</p>
  <h4>Batas Cakupan</h4><p>Subbab 5E (Proteksi Kehilangan Fasa (Phase-Loss), Ketidakseimbangan, dan Thermistor PTC): Berfokus pada proteksi beban lebih dan koordinasi hubung singkat starter DOL; timer relay dibahas di Bab 6. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Melengkapi sistem diagnosis gangguan motor di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan proteksi arus pada motor yang ventilasi pendinginnya tersumbat debu tebal (perlu sensor PTC).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Timer Relay dan Penjadwalan Waktu pada Starter Motor</h2></summary>
<p><strong>Catatan:</strong> Karakteristik timer elektromekanik, elektronik, on-delay, serta jeda pergantian star-delta.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Timer On-Delay (TON) dan Off-Delay (TOF)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan diagram waktu (timing diagram) TON vs TOF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca dan menerapkan diagram waktu on-delay untuk tunda akselerasi bintang.</p>
  <h4>Poin bahasan</h4><p>Pada starter Star-Delta digunakan timer on-delay (TON) khusus: saat koil diberi daya, kontak NC bintang langsung aktif sementara kontak tunda pindah ke segitiga setelah waktu setelan t_Y tercapai. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_Y: waktu akselerasi bintang (s). t_p: jeda waktu terbuka (pause/dead time, ms). TON: Timer On-Delay.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan TON Star-Delta: t=0 koil aktif (Star ON) -&gt; t=t_Y Star OFF -&gt; jeda t_p (40-100 ms) -&gt; Delta ON.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: timer disetel pada t_Y = 8,0 s dengan jeda mati internal t_p = 50 ms (0,05 s). Total waktu sejak tombol Start ditekan hingga kontaktor Delta terhubung penuh = 8,00 + 0,05 = 8,05 s. Latihan: hitung total waktu hingga Delta terhubung apabila t_Y = 12,5 s dan jeda internal timer adalah 80 ms.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6A (Prinsip Kerja Timer On-Delay (TON) dan Off-Delay (TOF)): Berfokus pada timer relay dan penjadwalan transisi; topologi daya Star-Delta dibahas di Bab 7. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen inti rangkaian kontrol Star-Delta Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan timer on-delay standar tanpa jeda t_p (pause time) sehingga berisiko terjadi hubung singkat fasa saat pergantian.</p>
  </details>
  <details>
  <summary><h3>B. Timer Star-Delta Khusus dengan Jeda Pergantian (Pause Time 40-100 ms)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa busur listrik kontaktor bintang harus padam sebelum segitiga menutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan durasi jeda pergantian minimum agar busur listrik pada kontaktor Star padam total.</p>
  <h4>Poin bahasan</h4><p>Waktu padam busur listrik (arc extinguishing) kontaktor AC standar berkisar 15-30 ms. Timer khusus Star-Delta menyisipkan jeda mati mekanis/elektronik 40-100 ms agar kontak Star dan Delta tidak pernah terhubung lewat busur. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_arc: waktu padam busur kontaktor Star (ms). t_close: waktu tutup mekanik kontaktor Delta (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat bebas hubung singkat busur: t_pause + t_close_Delta &gt; t_open_Star + t_arc_Star.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kontaktor Star memiliki t_open = 18 ms dan t_arc = 22 ms (total 40 ms untuk padam bersih). Jika kontaktor Delta menutup dalam 15 ms, jeda timer minimum harus &gt; 40 - 15 = 25 ms (dipilih aman 50 ms). Latihan: hitung batas minimum jeda timer (ms) apabila kontaktor Star besar butuh t_open = 25 ms dan t_arc = 30 ms, sementara waktu tutup Delta 18 ms.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6B (Timer Star-Delta Khusus dengan Jeda Pergantian (Pause Time 40-100 ms)): Berfokus pada timer relay dan penjadwalan transisi; topologi daya Star-Delta dibahas di Bab 7. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penyebab utama kegagalan hubung singkat fasa-fasa pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengatur jeda terlalu pendek (&lt; 30 ms) pada motor berdaya besar atau memakai timer umum tanpa kontak jeda khusus.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan Waktu Perpindahan (t_Y) Optimal Berdasarkan Kurva Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Kapan saat terbaik berpindah dari bintang ke segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan setelan timer t_Y agar arus transien perpindahan sekecil mungkin.</p>
  <h4>Poin bahasan</h4><p>Perpindahan ideal terjadi saat motor mencapai 75-85% kecepatan sinkron dan arus bintang sudah melandai mendekati arus stabil. Berpindah terlalu cepat menimbulkan lonjakan arus menyerupai DOL. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>n_trans: kecepatan transisi (rpm). I_Y_stabil: arus motor saat stabil pada hubungan bintang (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Transisi optimal: pantau arus bintang hingga turun ≤ 1,5 x FLC (atau kecepatan mencapai 80% n_n); biasanya 5-15 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 4-kutub (n_s = 1.500 rpm, n_n = 1.460 rpm) disarankan berpindah pada rentang 75-85% n_s yaitu 0,75 x 1.500 = 1.125 rpm hingga 0,85 x 1.500 = 1.275 rpm. Latihan: hitung rentang kecepatan transisi optimal (75-85% n_s) dalam rpm untuk motor 2-kutub dengan kecepatan sinkron n_s = 3.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6C (Penentuan Waktu Perpindahan (t_Y) Optimal Berdasarkan Kurva Kecepatan): Berfokus pada timer relay dan penjadwalan transisi; topologi daya Star-Delta dibahas di Bab 7. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Divalidasi langsung melalui pengujian komisioning tang ampere pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyetel timer terlalu singkat (misal 2 detik) untuk kipas besar sehingga arus kembali melompat tinggi saat pindah ke Delta.</p>
  </details>
  <details>
  <summary><h3>D. Timer Berbasis Deteksi Arus vs Timer Waktu Tetap (Fixed-Time)</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan transisi berbasis arus pada beban yang bervariasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan keandalan timer waktu tetap dengan relai pengindera arus otomatis.</p>
  <h4>Poin bahasan</h4><p>Jika beban awal motor berubah-ubah (misal konveyor kosong vs penuh), timer waktu tetap bisa terlalu cepat saat penuh atau terlalu lama saat kosong; pemantauan arus memastikan transisi selalu tepat. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_fixed: waktu tetap (s). I_threshold: ambang arus perpindahan (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Timer tetap cocok untuk pompa/kipas berbeban konsisten; deteksi arus disarankan untuk mesin dengan variasi inersia beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: konveyor membutuhkan t_acc = 4 s saat kosong dan t_acc = 11 s saat penuh. Timer tetap harus disetel di atas 11 s (misal 13 s), sehingga membuang 9 detik tambahan pada setiap start kosong. Latihan: jika terjadi 20 kali start kosong/hari dengan kelebihan waktu bintang 8 detik/start, hitung total menit waktu akselerasi berlebih per bulan (30 hari).</p>
  <h4>Batas Cakupan</h4><p>Subbab 6D (Timer Berbasis Deteksi Arus vs Timer Waktu Tetap (Fixed-Time)): Berfokus pada timer relay dan penjadwalan transisi; topologi daya Star-Delta dibahas di Bab 7. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi peningkatan efisiensi pada desain aplikasi industri Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyetel timer tetap berdasarkan pengukuran saat pengujian tanpa beban di bengkel (no-load test).</p>
  </details>
  <details>
  <summary><h3>E. Akurasi, Umur Kontak, dan Proteksi Timer Relay</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan timer elektronik solid-state vs pneumatik mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi deviasi pengulangan (repeat accuracy) timer serta dampaknya pada jeda pergantian.</p>
  <h4>Poin bahasan</h4><p>Timer elektronik memiliki repeat accuracy +-0,5% dibanding timer pneumatik lama yang menyimpang +-10-15% akibat debu dan perubahan suhu. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_t_err: batas kesalahan absolut timer (s). e_pct: toleransi persentase timer (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta_t_err = t_set x (e_pct / 100).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada setelan t_Y = 10,0 s, timer elektronik (+-0,5%) menyimpang maksimal +-0,05 s, sedangkan timer pneumatik (+-15%) menyimpang hingga +-1,50 s (30 kali lipat lebih besar). Latihan: hitung rentang waktu transisi aktual minimum dan maksimum untuk setelan t_Y = 14,0 s bila digunakan timer pneumatik dengan toleransi +-12%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 6E (Akurasi, Umur Kontak, dan Proteksi Timer Relay): Berfokus pada timer relay dan penjadwalan transisi; topologi daya Star-Delta dibahas di Bab 7. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok komponen utama sebelum memasuki rangkaian daya Star-Delta pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang timer pneumatik pada lingkungan berdebu semen atau getaran tinggi sehingga mekanisme diafragma macet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rangkaian Daya Starter Star-Delta (Wye-Delta)</h2></summary>
<p><strong>Catatan:</strong> Topologi 6-kabel menuju motor, sambungan kontaktor Utama, Delta, dan Bintang, serta reduksi arus 1/3.</p>
  <details>
  <summary><h3>A. Syarat Motor 6-Terminal dan Verifikasi Tegangan Belitan</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi terminal U1-V1-W1 dan U2-V2-W2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi kelayakan pelat nama motor untuk aplikasi Star-Delta pada jaringan tertentu.</p>
  <h4>Poin bahasan</h4><p>Starter Star-Delta hanya boleh dipakai jika tegangan nominal belitan Delta motor sama dengan tegangan jala-jala sistem (contoh: motor 400/690 V pada jaringan 400 V AC). Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>U1, V1, W1: pangkal belitan stator. U2, V2, W2: ujung belitan stator. V_line: tegangan jala-jala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaringan 400 V AC wajib menggunakan motor 400 V Delta / 690 V Star (bukan 230/400 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 400/690 V yang dioperasikan pada jaringan 400 V AC menerima tegangan per belitan 400 / 1,732 = 230,9 V saat Star (57,7% nominal) dan 400 V penuh saat Delta (100% nominal). Latihan: hitung tegangan per belitan saat fase Star dan fase Delta untuk motor 440/760 V yang dihubungkan ke jaringan industri 440 V AC.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7A (Syarat Motor 6-Terminal dan Verifikasi Tegangan Belitan): Berfokus pada rangkaian daya starter Star-Delta; sizing kontaktor KM1/KM2/KM3 dibahas di Bab 8. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip pelat nama motor dari Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Melepas link motor 230/400 V lalu memasangnya pada panel Star-Delta 400 V yang langsung membakar isolasi saat pindah ke Delta.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Rangkaian Daya Tiga Kontaktor (KM1 Utama, KM2 Delta, KM3 Bintang)</h3></summary>
  <p><strong>Catatan:</strong> Aliran arus saat mode Bintang (Y) dan mode Segitiga (Delta).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menelusuri arah arus fase melalui ketiga kontaktor pada kedua tahap operasi.</p>
  <h4>Poin bahasan</h4><p>Kontaktor Utama (KM1) selalu aktif selama motor berjalan; Kontaktor Bintang (KM3) menjumper U2-V2-W2 selama akselerasi, lalu Kontaktor Delta (KM2) menyambung belitan seri-segitiga saat kecepatan penuh. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>KM1: Main contactor. KM2: Delta contactor. KM3: Star contactor (dengan jumper sisi atas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mode Star: KM1 + KM3 aktif (U2-V2-W2 terhubung singkat membentuk titik netral). Mode Delta: KM1 + KM2 aktif (U1-W2, V1-U2, W1-V2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: saat beroperasi penuh pada mode Delta, motor 37 kW (FLC = 69 A) menarik arus saluran 69 A. Setiap kontaktor KM1 dan KM2 hanya memikul arus fasa belitan sebesar 69 / 1,732 = 39,8 A (57,7% FLC). Latihan: hitung arus yang mengalir melewati masing-masing kontaktor KM1 dan KM2 saat fase Delta untuk motor 55 kW berarus saluran nominal FLC = 102 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7B (Topologi Rangkaian Daya Tiga Kontaktor (KM1 Utama, KM2 Delta, KM3 Bintang)): Berfokus pada rangkaian daya starter Star-Delta; sizing kontaktor KM1/KM2/KM3 dibahas di Bab 8. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan sizing ketiga kontaktor secara presisi pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan fasa pada kontaktor Delta sehingga arah putaran medan magnet terbalik saat pindah dari Star ke Delta.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Arus Saluran vs Arus Belitan pada Mode Star dan Delta</h3></summary>
  <p><strong>Catatan:</strong> Pembuktian matematis rasio 1/3 pada arus saluran dan 1/sqrt(3) pada arus fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun tabel perbandingan arus saluran, arus fasa belitan, dan torsi untuk DOL, Star, dan Delta.</p>
  <h4>Poin bahasan</h4><p>Rasio 1/3 pada Star-Delta timbul karena tegangan per belitan turun 1/sqrt(3) sehingga arus belitan turun 1/sqrt(3); pada konfigurasi Star, arus saluran sama dengan arus belitan. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_line_Y: arus saluran Star (A). I_line_D: arus saluran Delta (A). Z_ph: impedansi per belitan stator (Ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_line_D = sqrt(3) x (V_line / Z_ph); I_line_Y = (V_line / sqrt(3)) / Z_ph -&gt; rasio I_line_Y / I_line_D = 1/3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor memiliki impedansi asut per belitan Z_ph = 2,0 Ohm pada jaringan 400 V AC. Arus asut Delta (DOL) = 1,732 x (400 / 2,0) = 346,4 A. Arus asut Star = (400 / 1,732) / 2,0 = 115,5 A (tepat 1/3 dari 346,4 A). Latihan: hitung arus saluran asut Delta dan Star bila impedansi per belitan Z_ph = 1,6 Ohm pada tegangan jala-jala 400 V AC.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7C (Analisis Arus Saluran vs Arus Belitan pada Mode Star dan Delta): Berfokus pada rangkaian daya starter Star-Delta; sizing kontaktor KM1/KM2/KM3 dibahas di Bab 8. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penghematan kabel suplai utama dibanding lonjakan DOL pada Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Membayangkan arus belitan pada mode Star hanya 1/3 dari DOL, padahal arus belitan Star adalah 1/sqrt(3) = 57,7% dari arus belitan DOL.</p>
  </details>
  <details>
  <summary><h3>D. Sizing dan Penarikan 6 Kabel Daya dari Panel ke Motor</h3></summary>
  <p><strong>Catatan:</strong> Keuntungan penurunan penampang kabel fasa karena beban arus 0,58 x FLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung luas penampang 6 kabel cabang antara kontaktor panel dan kotak terminal motor.</p>
  <h4>Poin bahasan</h4><p>Karena tiap jalur dari 6 kabel motor hanya membawa arus fasa sebesar 57,7% FLC, ukuran penampang masing-masing kabel dapat lebih kecil dibanding 3 kabel tunggal DOL. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_kabel_cabang = 0,577 x I_n (A). Kabel suplai masuk SCPD tetap membawa 1,00 x I_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>KHA setiap kabel cabang (6 utas) ≥ 0,577 x FLC / faktor grouping; pastikan tetap memenuhi batas jatuh tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 75 kW (FLC = 135 A) membutuhkan kabel suplai tunggal DOL 3 x 70 mm^2. Dengan 6 kabel Star-Delta, arus tiap utas = 0,577 x 135 = 77,9 A sehingga cukup memakai dua tarikan 3 x 25 mm^2 (lebih lentur dipasang). Latihan: hitung arus desain per utas pada konfigurasi 6 kabel motor untuk motor 90 kW berarus beban penuh FLC = 162 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7D (Sizing dan Penarikan 6 Kabel Daya dari Panel ke Motor): Berfokus pada rangkaian daya starter Star-Delta; sizing kontaktor KM1/KM2/KM3 dibahas di Bab 8. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi desain ukuran gland plate dan wireway panel pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menukar pasangan kabel U2-V2-W2 saat terminasi lapangan yang memicu arus hubung singkat saat kontaktor Delta masuk.</p>
  </details>
  <details>
  <summary><h3>E. Skema Pengkabelan Alternatif (Standar vs Alternatif Overload)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan peletakan terminal kabel pada KM1/KM2 untuk kabel 6-core.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi hubungan yang benar antara ujung belitan U1-V1-W1 dan U2-V2-W2 di blok terminal panel.</p>
  <h4>Poin bahasan</h4><p>Kabel nomor 1 (U1), 2 (V1), 3 (W1) selalu terhubung ke KM1; kabel 4 (W2), 5 (U2), 6 (V2) terhubung ke jembatan KM2 dan KM3 dengan urutan fasa pasangan yang konsisten. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan fasa Delta standar: U1-W2 (L1-L3), V1-U2 (L2-L1), W1-V2 (L3-L2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tiap belitan stator terhubung di antara dua fasa berbeda (bukan satu fasa yang sama) ketika KM2 menutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dalam satu panel dengan 5 starter Star-Delta, jumlah total terminasi daya motor adalah 5 x 6 = 30 titik kabel (ditambah 5 PE = 35 titik), dibanding 5 x 3 = 15 titik daya pada DOL. Latihan: hitung total jumlah titik terminasi daya motor (termasuk PE per motor) pada panel yang memuat 8 starter Star-Delta dan 4 starter DOL.</p>
  <h4>Batas Cakupan</h4><p>Subbab 7E (Skema Pengkabelan Alternatif (Standar vs Alternatif Overload)): Berfokus pada rangkaian daya starter Star-Delta; sizing kontaktor KM1/KM2/KM3 dibahas di Bab 8. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke perhitungan detail sizing ketiga kontaktor pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan U1 dan U2 ke fasa L1 yang sama sehingga satu belitan motor kehilangan tegangan saat masuk Delta.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sizing Kontaktor Star-Delta (Utama, Delta, dan Bintang)</h2></summary>
<p><strong>Catatan:</strong> Kaidah faktor 0,58 FLC untuk KM1/KM2 dan 0,33 FLC untuk KM3 sesuai standar ABB, Schneider, dan Siemens.</p>
  <details>
  <summary><h3>A. Sizing Kontaktor Utama (KM1) dengan Faktor 0,58 x FLC</h3></summary>
  <p><strong>Catatan:</strong> Mengapa KM1 pada topologi Star-Delta standar tidak harus sebesar 100% FLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ukuran minimum kontaktor Utama KM1 berdasarkan arus belitan motor.</p>
  <h4>Poin bahasan</h4><p>Jika KM1 dipasang di dalam loop cabang segitiga (di hilir titik percabangan ke KM2), arus yang melewatinya hanya arus fasa sebesar I_n / sqrt(3) = 0,577 x I_n (dibulatkan 0,58 x I_n). Sumber: <a href="https://library.e.abb.com/public/aba78e23f28f48d595c853b7be318181/1SXU000023C0203_01.pdf?x-sign=P7osem2EZLvR4hS1fC97snb4FqYHQGMgUN5q6ArTkGNgPqaKdVvq1fvlvbxJ6TXq">ABB Contactors Technical Catalogue (AC-3 / AC-4 IEC 60947-4-1)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_KM1 = 0,58 x I_n (A). Berlaku hanya bila titik tap menuju KM2 berada di sisi suplai (atas) KM1.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_e_AC3(KM1) ≥ 0,58 x I_n_motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 45 kW (400 V AC, FLC = 84 A) memerlukan kontaktor Utama KM1 dengan rating AC-3 minimal 0,58 x 84 = 48,7 A (dipilih kontaktor standar 50 A atau 65 A). Latihan: hitung arus rating minimum KM1 apabila motor 110 kW memiliki FLC = 195 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8A (Sizing Kontaktor Utama (KM1) dengan Faktor 0,58 x FLC): Berfokus pada sizing kontaktor utama, delta, dan bintang; logika kontrol dan interlock dibahas di Bab 9. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan tata letak penempatan kontaktor pada Bab 7B dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai aturan 0,58 x FLC padahal kabel menuju KM2 diambil di sisi bawah (hilir) KM1 sehingga KM1 dialiri 100% FLC dan terbakar.</p>
  </details>
  <details>
  <summary><h3>B. Sizing Kontaktor Delta (KM2) dengan Faktor 0,58 x FLC</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik beban tutup dan buka pada kontaktor Delta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi bahwa KM2 memikul arus kerja yang sama besar dengan KM1 saat mode Delta.</p>
  <h4>Poin bahasan</h4><p>Pada saat mode Delta berjalan stabil, KM1 dan KM2 berada dalam rangkaian tertutup seri dengan masing-masing fasa belitan stator sehingga arus kerja kontinu KM2 identik sebesar 0,58 x FLC. Sumber: <a href="https://library.e.abb.com/public/aba78e23f28f48d595c853b7be318181/1SXU000023C0203_01.pdf?x-sign=P7osem2EZLvR4hS1fC97snb4FqYHQGMgUN5q6ArTkGNgPqaKdVvq1fvlvbxJ6TXq">ABB Contactors Technical Catalogue (AC-3 / AC-4 IEC 60947-4-1)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_KM2 = 0,58 x I_n (A). Kapasitas tutup KM2 wajib mampu menahan lonjakan transien open-transition.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_e_AC3(KM2) ≥ 0,58 x I_n_motor; pertimbangkan naik satu ukuran bila transien peralihan sangat tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk motor 75 kW (FLC = 135 A), arus kerja kontinu KM2 adalah 0,58 x 135 = 78,3 A (dipilih kontaktor AC-3 80 A atau 95 A). Latihan: hitung ukuran minimum arus AC-3 kontaktor Delta KM2 untuk motor pompa 132 kW berarus nominal 230 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8B (Sizing Kontaktor Delta (KM2) dengan Faktor 0,58 x FLC): Berfokus pada sizing kontaktor utama, delta, dan bintang; logika kontrol dan interlock dibahas di Bab 9. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan evaluasi arus transien perpindahan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ukuran KM2 dengan kontaktor Bintang KM3 yang hanya berkapasitas 0,33 x FLC.</p>
  </details>
  <details>
  <summary><h3>C. Sizing Kontaktor Bintang (KM3) dengan Faktor 0,33 x FLC</h3></summary>
  <p><strong>Catatan:</strong> Beban jangka pendek dan arus saluran bintang yang hanya sepertiga DOL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ukuran minimum kontaktor Bintang KM3 sesuai pedoman pabrikan IEC 60947-4-1.</p>
  <h4>Poin bahasan</h4><p>Kontaktor Bintang hanya aktif selama beberapa detik saat akselerasi awal dengan arus sebesar 1/3 arus asut DOL (~0,33 x FLC setara termal). Setelah terbuka, KM3 sama sekali tidak membawa arus kerja. Sumber: <a href="https://library.e.abb.com/public/aba78e23f28f48d595c853b7be318181/1SXU000023C0203_01.pdf?x-sign=P7osem2EZLvR4hS1fC97snb4FqYHQGMgUN5q6ArTkGNgPqaKdVvq1fvlvbxJ6TXq">ABB Contactors Technical Catalogue (AC-3 / AC-4 IEC 60947-4-1)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_KM3 = 0,33 x I_n (A). Catatan: kapasitas making/breaking AC-3 tetap harus mencukupi arus asut bintang.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_e_AC3(KM3) ≥ 0,33 x I_n_motor (beberapa pabrikan menetapkan minimal 0,33 hingga 0,35 x I_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk motor 45 kW (FLC = 84 A), kontaktor Bintang KM3 minimal 0,33 x 84 = 27,7 A (dipilih kontaktor standar 32 A). Latihan: hitung arus minimum KM3 untuk motor 90 kW berarus nominal FLC = 162 A dan pilih ukuran standar berikutnya (50 A / 65 A / 80 A).</p>
  <h4>Batas Cakupan</h4><p>Subbab 8C (Sizing Kontaktor Bintang (KM3) dengan Faktor 0,33 x FLC): Berfokus pada sizing kontaktor utama, delta, dan bintang; logika kontrol dan interlock dibahas di Bab 9. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan pemilihan jeda padam busur pada Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kontaktor KM3 yang terlalu kecil di bawah 0,33 x FLC sehingga kontak cepat rusak saat sering melakukan start.</p>
  </details>
  <details>
  <summary><h3>D. Sizing Jumper Sisi Atas Kontaktor Bintang (Star Point Link)</h3></summary>
  <p><strong>Catatan:</strong> Ukuran penampang batang/kabel jumper untuk membentuk titik netral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kebutuhan arus pada jembatan penghubung terminal 1-3-5 kontaktor Bintang.</p>
  <h4>Poin bahasan</h4><p>Jembatan jumper di sisi atas KM3 menghubungkan ketiga fasa U2-V2-W2 menjadi satu titik bintang selama pengasutan dan harus tahan arus asut bintang (~2-2,5x FLC) selama durasi t_Y. Sumber: <a href="https://library.e.abb.com/public/aba78e23f28f48d595c853b7be318181/1SXU000023C0203_01.pdf?x-sign=P7osem2EZLvR4hS1fC97snb4FqYHQGMgUN5q6ArTkGNgPqaKdVvq1fvlvbxJ6TXq">ABB Contactors Technical Catalogue (AC-3 / AC-4 IEC 60947-4-1)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_jumper_Y = I_start_Y ~ (k_start / 3) x I_n (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bar tembaga pabrikan (busbar link) atau kabel berperingkat minimal 0,33 x FLC kontinu dan tahan termal I^2 t selama t_Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 55 kW (FLC = 102 A, k_start = 7,2) menghasilkan arus asut bintang I_start_Y = (7,2 / 3) x 102 = 244,8 A selama 8 detik. Jumper sisi atas KM3 harus tahan arus puncak ini tanpa mengalami pemanasan berlebih. Latihan: hitung arus asut bintang yang melintasi jumper KM3 untuk motor 75 kW (FLC = 135 A, k_start = 6,6).</p>
  <h4>Batas Cakupan</h4><p>Subbab 8D (Sizing Jumper Sisi Atas Kontaktor Bintang (Star Point Link)): Berfokus pada sizing kontaktor utama, delta, dan bintang; logika kontrol dan interlock dibahas di Bab 9. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Memastikan keutuhan mekanik dan dielektrik saat arus hubung singkat di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang kawat tunggal tipis sebagai jumper titik bintang karena mengira titik netral tidak berarus pada beban seimbang.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Pengaruh Derating Suhu dan Beban Berat pada Kit Star-Delta</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian faktor 0,58/0,33 ketika suhu panel di atas 40 C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan derating suhu simultan pada ketiga kontaktor Star-Delta.</p>
  <h4>Poin bahasan</h4><p>Di dalam panel tertutup yang padat (IP54), suhu sekitar kontaktor sering mencapai 55 C sehingga rating efektif ketiga kontaktor turun serentak sekitar 10-15%. Sumber: <a href="https://library.e.abb.com/public/aba78e23f28f48d595c853b7be318181/1SXU000023C0203_01.pdf?x-sign=P7osem2EZLvR4hS1fC97snb4FqYHQGMgUN5q6ArTkGNgPqaKdVvq1fvlvbxJ6TXq">ABB Contactors Technical Catalogue (AC-3 / AC-4 IEC 60947-4-1)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>k_T: faktor derating suhu kabinet. I_eff: arus nominal setelah koreksi suhu (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>KM1/KM2 ≥ (0,58 x I_n) / k_T; KM3 ≥ (0,33 x I_n) / k_T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 55 kW (FLC = 102 A) di panel bersuhu 55 C (k_T = 0,88) membutuhkan KM1/KM2 ≥ (0,58 x 102) / 0,88 = 67,2 A (dipilih 80 A) dan KM3 ≥ (0,33 x 102) / 0,88 = 38,3 A (dipilih 40 A atau 50 A). Latihan: hitung ukuran minimum KM1/KM2 dan KM3 setelah derating untuk motor 75 kW (FLC = 135 A) pada suhu panel 60 C dengan k_T = 0,82.</p>
  <h4>Batas Cakupan</h4><p>Subbab 8E (Validasi Pengaruh Derating Suhu dan Beban Berat pada Kit Star-Delta): Berfokus pada sizing kontaktor utama, delta, dan bintang; logika kontrol dan interlock dibahas di Bab 9. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan tata letak ventilasi kabinet pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor derating suhu ketika tiga kontaktor besar dipasang berdampingan rapat dalam satu rak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Rangkaian Kontrol Starter Star-Delta dan Interlock</h2></summary>
<p><strong>Catatan:</strong> Skema pengaktifan otomatis KM1-KM3-Timer menuju KM1-KM2 dengan interlock ganda mekanis dan elektrikal.</p>
  <details>
  <summary><h3>A. Urutan Logika Operasi Star-Delta Otomatis (Start -&gt; Star -&gt; Delta)</h3></summary>
  <p><strong>Catatan:</strong> Tahapan penyalaan koil secara sekuensial tanpa tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan kondisi aktif/mati keempat koil (KM1, KM2, KM3, KT1) pada setiap fase kerja.</p>
  <h4>Poin bahasan</h4><p>Saat tombol Start ditekan, timer KT1 mengaktifkan KM3 (Star) dan KM1 (Main) sekaligus mengunci rangkaian; setelah t_Y tercapai, kontak NC KT1 melepas KM3, menunggu jeda t_p, lalu kontak NO KT1 mengaktifkan KM2 (Delta). Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>KT1: Star-Delta timer relay. t_Y: waktu bintang. t_p: jeda pergantian (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Status fase: (1) Idle: semua OFF; (2) Star: KT1, KM3, KM1 ON; (3) Pause: KT1, KM1 ON; (4) Delta: KT1 (atau lepas), KM1, KM2 ON.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika arus inrush koil KM1 = 180 VA, KM2 = 180 VA, KM3 = 90 VA, dan KT1 = 5 VA, beban awal terbesar saat tombol Start ditekan (KM3 + KM1 + KT1 bersamaan) = 90 + 180 + 5 = 275 VA. Latihan: hitung beban puncak inrush CPT (VA) saat awal start jika KM1 = 220 VA, KM3 = 110 VA, dan KT1 = 6 VA.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9A (Urutan Logika Operasi Star-Delta Otomatis (Start -&gt; Star -&gt; Delta)): Berfokus pada rangkaian kontrol dan interlock Star-Delta; penempatan dan setelan relai beban lebih dibahas di Bab 10. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Memperluas rangkaian kontrol dasar DOL dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan KM1 terlebih dahulu sebelum KM3 menutup sehingga motor sempat mengalami kondisi fasa terbuka sesaat.</p>
  </details>
  <details>
  <summary><h3>B. Interlock Elektrikal (Cross-Interlock NC) antara KM2 dan KM3</h3></summary>
  <p><strong>Catatan:</strong> Pemutusan silang koil untuk mencegah keduanya aktif bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memasang kontak bantu NC KM3 pada jalur koil KM2 dan kontak NC KM2 pada jalur koil KM3.</p>
  <h4>Poin bahasan</h4><p>Cross-interlock elektrik memastikan selama KM3 secara fisik masih menutup (atau kontaknya macet/mengelas), koil KM2 tidak mungkin menerima tegangan. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>KM3 (NC 21-22): ditempatkan seri sebelum koil A1 KM2. KM2 (NC 21-22): seri sebelum koil A1 KM3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat mutlak aktif: KM2 = (KT1_Delta AND KM3_NC); KM3 = (KT1_Star AND KM2_NC).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada panel dengan 10 starter Star-Delta, tiap starter memakai 2 kontak bantu NC tambahan khusus untuk interlock silang sehingga total 20 kontak bantu NC wajib diverifikasi kontinuitasnya saat FAT. Latihan: hitung total kontak bantu NC interlock silang yang harus diuji apabila sebuah panel MCC berisi 14 starter Star-Delta.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9B (Interlock Elektrikal (Cross-Interlock NC) antara KM2 dan KM3): Berfokus pada rangkaian kontrol dan interlock Star-Delta; penempatan dan setelan relai beban lebih dibahas di Bab 10. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Wajib dipadukan dengan interlock mekanik pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kontak tunda timer saja tanpa cross-interlock NC sehingga saat kontak KM3 mengelas, KM2 langsung menutup dan meledak.</p>
  </details>
  <details>
  <summary><h3>C. Interlock Mekanik Antar Kontaktor Delta (KM2) dan Bintang (KM3)</h3></summary>
  <p><strong>Catatan:</strong> Pengunci fisik batang/tuas di antara rumah KM2 dan KM3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi kerja interlock mekanik yang menghalangi penutupan manual paksa pada kontaktor lawan.</p>
  <h4>Poin bahasan</h4><p>Interlock mekanik mengunci jangkar KM2 dan KM3 secara fisik sehingga bahkan bila teknisi menekan tombol uji manual pada KM2 saat KM3 aktif, tuas mekanik menahannya. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>M_interlock: kit mekanik yang dipasang di sisi antara KM2 dan KM3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji: tahan koil KM3 aktif secara mekanis, lalu tekan paksa tuas uji KM2; kontak utama KM2 tidak boleh menutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jarak pemasangan horizontal antar sasis kontaktor dengan kit interlock mekanik rata-rata memerlukan ruang tambahan 15 mm di antara KM2 dan KM3. Untuk 6 starter Star-Delta dalam satu baris, total ruang tambahan = 6 x 15 = 90 mm. Latihan: hitung tambahan lebar baris (mm) untuk 8 starter Star-Delta bila tiap kit interlock mekanik memakan celah 18 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9C (Interlock Mekanik Antar Kontaktor Delta (KM2) dan Bintang (KM3)): Berfokus pada rangkaian kontrol dan interlock Star-Delta; penempatan dan setelan relai beban lebih dibahas di Bab 10. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Mencegah kecelakaan hubung singkat tiga fasa mematikan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang KM2 dan KM3 berjauhan atau berbeda ukuran ekstrem sehingga kit interlock mekanik pabrikan tidak dapat terpasang.</p>
  </details>
  <details>
  <summary><h3>D. Pelepasan Koil Timer Setelah Masuk Delta (Timer De-energization)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga umur pakai timer relay selama operasi jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang penguncian KM2 yang sekaligus memutus suplai koil timer KT1 setelah transisi selesai.</p>
  <h4>Poin bahasan</h4><p>Pada sebagian besar desain industri, setelah KM2 mengunci diri secara paralel melewati kontak NO KT1, sebuah kontak NC KM2 dapat memutus suplai KT1 agar timer tidak panas terus-menerus selama motor bekerja berjam-jam. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>S_KT1: daya kontinu koil timer (VA). T_run: durasi operasi tahunan motor (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi dihemat per tahun = (S_KT1 x T_run) / 1.000 (kWh per starter).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bila 1 timer menyerap daya 4 W dan beroperasi 6.000 jam/tahun, melepas koilnya saat Delta menghemat 4 x 6.000 / 1.000 = 24 kWh/tahun per starter (atau 480 kWh/tahun untuk 20 starter). Latihan: hitung penghematan energi tahunan (kWh) untuk 35 starter jika tiap timer mengonsumsi 5 W dan motor bekerja 5.000 jam/tahun.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9D (Pelepasan Koil Timer Setelah Masuk Delta (Timer De-energization)): Berfokus pada rangkaian kontrol dan interlock Star-Delta; penempatan dan setelan relai beban lebih dibahas di Bab 10. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keandalan keseluruhan panel kontrol dan mengurangi beban termal kabinet.</p>
  <h4>Kesalahan umum</h4><p>Memutus koil KT1 sebelum kontak pengunci KM2 sempat menutup sempurna sehingga motor langsung padam sesaat setelah pindah ke Delta.</p>
  </details>
  <details>
  <summary><h3>E. Rangkaian Kontrol Star-Delta Pembalik Arah (Reversing Star-Delta)</h3></summary>
  <p><strong>Catatan:</strong> Penambahan kontaktor arah maju-mundur terpisah di hulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang interlock ganda untuk 4 kontaktor (KM_FWD, KM_REV, KM_Delta, KM_Star).</p>
  <h4>Poin bahasan</h4><p>Starter Star-Delta pembalik arah menggunakan empat kontaktor daya: sepasang KM_FWD/KM_REV yang saling ter-interlock untuk arah fasa, ditambah pasangan KM_Delta/KM_Star untuk transisi tegangan. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Total 4 kontaktor daya + 1 timer relay + 2 kit interlock mekanik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Interlock wajib: (KM_FWD vs KM_REV) AND (KM_Delta vs KM_Star); dilarang membalik arah sebelum rotor berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: satu starter Star-Delta biasa selebar 165 mm bertambah sekitar 75 mm menjadi 240 mm ketika ditambah kontaktor pembalik arah (+45,5% lebar panel). Latihan: hitung total lebar rel DIN (mm) yang dibutuhkan untuk 4 unit reversing Star-Delta jika masing-masing selebar 250 mm dengan spasi pendingin 20 mm antar unit.</p>
  <h4>Batas Cakupan</h4><p>Subbab 9E (Rangkaian Kontrol Star-Delta Pembalik Arah (Reversing Star-Delta)): Berfokus pada rangkaian kontrol dan interlock Star-Delta; penempatan dan setelan relai beban lebih dibahas di Bab 10. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Digunakan pada mixer bolak-balik dan mesin cuci industri besar pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan urutan arah putaran ditukar hanya pada kontaktor Delta yang menyebabkan torsi pengereman kejut berbahaya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penempatan dan Setelan Relai Beban Lebih pada Star-Delta</h2></summary>
<p><strong>Catatan:</strong> Perbedaan kritis setelan 0,58 x FLC vs 1,00 x FLC tergantung lokasi fisik relai beban lebih.</p>
  <details>
  <summary><h3>A. Lokasi A: Relai Beban Lebih di Dalam Loop (Hilir KM1) — Setelan 0,58 x FLC</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi paling umum dan paling hemat biaya di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung setelan arus tepat relai beban lebih ketika dipasang langsung di bawah kontaktor Utama KM1.</p>
  <h4>Poin bahasan</h4><p>Ketika relai beban lebih dipasang di bawah KM1 (mengalirkan arus fasa belitan motor), ia melindungi motor baik pada mode Star maupun mode Delta dengan setelan 0,58 kali FLC. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_r_loop = 0,577 x I_n (dibulatkan 0,58 x I_n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: motor 45 kW (FLC = 84 A) -&gt; setelan I_r = 0,58 x 84 = 48,7 A (pakai relai rentang 42-55 A atau 48-65 A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 30 kW (FLC = 57 A) memakai relai di bawah KM1 sehingga setelan arus I_r = 0,58 x 57 = 33,1 A. Jika terjadi kelebihan beban 120% (arus saluran 68,4 A), arus yang melewati relai = 0,58 x 68,4 = 39,7 A (tepat 120% dari 33,1 A). Latihan: hitung setelan arus I_r (A) relai di bawah KM1 untuk motor 75 kW (FLC = 135 A) serta arus melewati relai saat motor dibebani 115%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 10A (Lokasi A: Relai Beban Lebih di Dalam Loop (Hilir KM1) — Setelan 0,58 x FLC): Berfokus pada lokasi dan penyetelan relai beban lebih Star-Delta; proteksi hubung singkat (SCPD) dibahas di Bab 11. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Selaras penuh dengan sizing kontaktor KM1 pada Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menyetel relai di bawah KM1 sebesar 100% FLC sehingga motor tidak pernah terlindungi dan terbakar hingga 173% beban!</p>
  </details>
  <details>
  <summary><h3>B. Lokasi B: Relai Beban Lebih di Jalur Suplai Utama — Setelan 1,00 x FLC</h3></summary>
  <p><strong>Catatan:</strong> Proteksi penuh baik pada mode Star maupun saat terjadi gangguan di dalam loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi kelebihan dan kekurangan penempatan relai beban lebih di hulu titik percabangan KM1/KM2.</p>
  <h4>Poin bahasan</h4><p>Relai yang dipasang di jalur masuk utama membawa 100% arus saluran pada mode Delta (setelan 1,00 x FLC), namun pada mode Star arus saluran hanya 1/3 sehingga proteksi termal saat start sedikit berbeda dari loop dalam. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_r_main = 1,00 x I_n (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Membutuhkan ukuran frame relai lebih besar (~1,73x) dibanding Lokasi A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 55 kW (FLC = 102 A) membutuhkan relai 102 A di Lokasi B dibanding hanya 0,58 x 102 = 59,2 A di Lokasi A (selisih arus rating 42,8 A). Latihan: hitung selisih ukuran arus rating relai (dalam ampere) antara Lokasi B dan Lokasi A untuk motor 110 kW dengan FLC = 195 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 10B (Lokasi B: Relai Beban Lebih di Jalur Suplai Utama — Setelan 1,00 x FLC): Berfokus pada lokasi dan penyetelan relai beban lebih Star-Delta; proteksi hubung singkat (SCPD) dibahas di Bab 11. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Bisa diatasi secara lebih baik memakai relai elektronik di jalur utama (Bab 10D).</p>
  <h4>Kesalahan umum</h4><p>Memasang relai termal di Lokasi B tetapi menyetelnya 0,58 x FLC sehingga starter langsung trip beberapa detik setelah masuk Delta.</p>
  </details>
  <details>
  <summary><h3>C. Lokasi C: Relai Beban Lebih di Jalur KM2 (Hanya Mode Delta) — Risiko Tanpa Proteksi Star</h3></summary>
  <p><strong>Catatan:</strong> Mengapa lokasi di bawah KM2 berbahaya jika waktu akselerasi macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan teknis pelarangan pemasangan relai beban lebih di bawah kontaktor Delta KM2.</p>
  <h4>Poin bahasan</h4><p>Apabila relai beban lebih diletakkan di bawah KM2, arus sama sekali tidak melaluinya saat fase Star sehingga jika rotor macet atau timer rusak di mode Star, motor tidak terlindungi sama sekali. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu proteksi fase Star = tak terhingga (0 arus terdeteksi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekomendasi rekayasa: hindari Lokasi C; pindahkan relai ke Lokasi A (bawah KM1) atau Lokasi B (hulu percabangan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika timer gagal pindah sehingga motor tertahan di mode Star pada arus macet 2,4 x FLC (motor 30 kW, FLC = 57 A -&gt; 136,8 A), relai di bawah KM2 tetap membaca 0 A sementara belitan cepat melampaui suhu kelas isolasi F (155 C). Latihan: hitung arus asut macet (A) yang dibiarkan tanpa proteksi di mode Star apabila motor 45 kW (FLC = 84 A, k_start = 7,5) tertahan pada posisi bintang.</p>
  <h4>Batas Cakupan</h4><p>Subbab 10C (Lokasi C: Relai Beban Lebih di Jalur KM2 (Hanya Mode Delta) — Risiko Tanpa Proteksi Star): Berfokus pada lokasi dan penyetelan relai beban lebih Star-Delta; proteksi hubung singkat (SCPD) dibahas di Bab 11. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi daftar periksa utama saat inspeksi FAT/SAT pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan relai di bawah KM2 karena kemudahan ruang busbar tanpa menyadari bahaya macet di fase Star.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan Relai Beban Lebih Elektronik dengan Fitur Jam-Protection</h3></summary>
  <p><strong>Catatan:</strong> Proteksi kemacetan rotor dan ketidakseimbangan fasa pada motor besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan fitur deteksi arus asut berlebih dan ground-fault pada relai elektronik Star-Delta.</p>
  <h4>Poin bahasan</h4><p>Relai elektronik modern dapat langsung dikaitkan pada jalur utama (Lokasi B) memakai CT internal/eksternal tanpa disipasi panas tinggi, serta dapat diprogram mode Star-Delta otomatis. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_jam: ambang arus macet rotor (umumnya 150-300% FLC). t_jam: tunda waktu trip (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio penghematan rugi termal elektronik terhadap bimetal pada motor 90 kW ~ 90%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 90 kW (FLC = 162 A) yang dilindungi relai elektronik dengan setelan I_jam = 250% dan t_jam = 2 s akan langsung diputus bila arus melonjak di atas 2,5 x 162 = 405 A setelah akselerasi selesai. Latihan: hitung ambang arus trip jam-protection (A) jika setelan I_jam = 220% pada motor 132 kW berarus FLC = 230 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 10D (Keunggulan Relai Beban Lebih Elektronik dengan Fitur Jam-Protection): Berfokus pada lokasi dan penyetelan relai beban lebih Star-Delta; proteksi hubung singkat (SCPD) dibahas di Bab 11. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keandalan koordinasi proteksi hubung singkat di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai CT ukuran tidak sesuai rasio pada relai elektronik sehingga pembacaan arus meleset setengah atau dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Ringkas Verifikasi Setelan Relai Beban Lebih Saat Komisioning</h3></summary>
  <p><strong>Catatan:</strong> Prosedur pengecekan silang sebelum tombol Start pertama kali ditekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi kesesuaian lokasi fisik, faktor pengali (0,58 vs 1,00), dan kelas trip relai.</p>
  <h4>Poin bahasan</h4><p>Sebelum energisasi, teknisi wajib mencocokkan gambar as-built dengan pengkabelan aktual: bila relai berada di jalur fasa KM1 gunakan 0,58 x FLC, dan bila di jalur saluran utama gunakan 1,00 x FLC. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist: (1) FLC pelat nama; (2) Lokasi relai A/B; (3) Faktor pengali; (4) Posisi Reset Manual/Auto.</p>
  <h4>Rumus &amp; prosedur</h4><p>Toleransi kalibrasi dial bimetal umumnya +-5% terhadap angka tertulis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 37 kW (FLC = 69 A) dengan relai Lokasi A (dial 0,58 x 69 = 40,0 A). Jika teknisi keliru menyetelnya di angka 46 A (+15%), batas trip sesungguhnya melonjak menjadi 46 / 0,58 = 79,3 A (115% FLC sebelum mulai mendekati titik trip). Latihan: hitung berapa ampere arus saluran ekuivalen motor jika relai Lokasi A pada motor 22 kW (FLC = 42 A) keliru disetel pada angka 30 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 10E (Tabel Ringkas Verifikasi Setelan Relai Beban Lebih Saat Komisioning): Berfokus pada lokasi dan penyetelan relai beban lebih Star-Delta; proteksi hubung singkat (SCPD) dibahas di Bab 11. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok proteksi beban lebih sebelum masuk ke koordinasi SCPD pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan mode Auto-Reset pada starter motor industri sehingga motor hidup kembali sendiri saat suhu turun dan membahayakan pekerja.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh Ketidakseimbangan Tegangan terhadap Setelan TOR Star-Delta</h3></summary>
  <p><strong>Catatan:</strong> Dampak unbalance tegangan fasa terhadap lonjakan arus negatif dan trip dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor penurunan daya (derating) dan kenaikan suhu belitan akibat ketidakseimbangan tegangan saluran.</p>
  <h4>Poin bahasan</h4><p>Ketidakseimbangan tegangan kecil sebesar 2-3% pada suplai tiga fasa dapat menimbulkan ketidakseimbangan arus 6 sampai 10 kali lebih besar, sehingga salah satu fasa belitan delta menerima arus di atas setelan TOR (0,58 x FLC). Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_unb: persen ketidakseimbangan tegangan = (maks deviasi terhadap V_rata / V_rata) x 100%. I_unb: persen ketidakseimbangan arus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan kenaikan rugi panas tambahan ~ 2 x (V_unb)^2 dalam persen; jika V_unb &gt; 1%, lakukan derating motor sesuai NEMA MG 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada motor 55 kW (FLC = 102 A, setelan TOR belitan delta = 0,58 x 102 = 59,2 A), tegangan saluran terukur L1-L2 = 410 V, L2-L3 = 395 V, dan L3-L1 = 395 V (rata-rata 400 V). Deviasi maksimum = |410 - 400| = 10 V sehingga V_unb = (10 / 400) x 100% = 2,5%, yang menaikkan pemanasan belitan sekitar 2 x (2,5)^2 = 12,5% dan mendorong salah satu fasa delta melampaui batas termal TOR 59,2 A. Latihan: hitung V_unb dan estimasi tambahan pemanasan belitan untuk starter Star-Delta dengan tegangan saluran terukur 414 V, 394 V, dan 392 V (motor 45 kW, FLC = 84 A, TOR = 48,7 A).</p>
  <h4>Batas Cakupan</h4><p>Subbab 10F (Pengaruh Ketidakseimbangan Tegangan terhadap Setelan TOR Star-Delta): Berfokus pada lokasi dan penyetelan relai beban lebih Star-Delta; proteksi hubung singkat (SCPD) dibahas di Bab 11. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis trip palsu relai beban lebih pada pengujian komisioning Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan dial TOR di atas 0,58 x FLC untuk menghindari trip palsu akibat tegangan suplai yang pincang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Proteksi Hubung Singkat (SCPD) pada Starter Star-Delta</h2></summary>
<p><strong>Catatan:</strong> Pemilihan MCCB, MPCB, atau sekring aM/gG agar tahan arus asut bintang namun tetap peka terhadap hubung singkat.</p>
  <details>
  <summary><h3>A. Sizing MCCB / MPCB di Hulu Starter Star-Delta</h3></summary>
  <p><strong>Catatan:</strong> Penentuan arus nominal dan ambang trip magnetik di jalur suplai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih rating arus MCCB/MPCB dan memverifikasi kecukupan daya putus I_cu terhadap arus hubung singkat panel.</p>
  <h4>Poin bahasan</h4><p>Perangkat proteksi hubung singkat dipasang di hulu percabangan KM1/KM2 sehingga membawa arus saluran penuh (1,00 x FLC). Ratingnya minimal 1,15-1,25 x FLC agar tahan kenaikan suhu dan arus transien. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_cu: kapasitas pemutusan maksimum (kA). I_n_SCPD: rating nominal pemutus (A). I_m: setelan trip magnetik (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_n_SCPD ≥ 1,15 x FLC (untuk MCCB non-thermal/magnetic-only) dan I_cu ≥ I_cc_panel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 75 kW (FLC = 135 A) pada panel dengan I_cc = 35 kA membutuhkan MCCB magnetic-only minimal 1,15 x 135 = 155,3 A (dipilih frame 160 A atau 250 A dengan I_cu ≥ 36 kA). Latihan: hitung arus minimum MCCB untuk motor 110 kW (FLC = 195 A) menggunakan faktor pengali 1,20 dan pilih ukuran standar (225 A / 250 A / 320 A).</p>
  <h4>Batas Cakupan</h4><p>Subbab 11A (Sizing MCCB / MPCB di Hulu Starter Star-Delta): Berfokus pada sizing SCPD (MCCB/MPCB/sekring) pada Star-Delta; analisis transien open-transition dibahas di Bab 12. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Melengkapi koordinasi Tipe 1/Tipe 2 yang telah diuraikan pada Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Memasang MCCB berkapasitas pemutusan 18 kA pada panel yang arus gangguan simetrisnya mencapai 36 kA.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Sekring Kelas aM dan gG pada Rangkaian Star-Delta</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sekring aM sangat hemat ruang untuk arus puncak besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan ukuran arus sekring aM (hanya hubung singkat) vs gG (tujuan umum).</p>
  <h4>Poin bahasan</h4><p>Sekring aM dirancang khusus tahan lonjakan arus asut motor tanpa mudah putus sehingga ukurannya lebih rapat dengan FLC; sekring gG harus berukuran jauh lebih besar untuk menghindari putus palsu. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>aM: accompanied Motor (khusus hubung singkat). gG: general purpose. I^2 t: energi leleh elemen sekring (A^2 s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Umumnya pada Star-Delta: sekring aM ~ 1,1-1,25 x FLC; sekring gG ~ 1,5-2,0 x FLC (cek kurva I-t pabrikan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk motor 45 kW (FLC = 84 A), pilihan sekring aM cukup sekitar 100 A (1,19x FLC), sedangkan sekring gG membutuhkan sekitar 160 A (1,90x FLC). Latihan: hitung selisih rating arus antara sekring gG (1,75x FLC) dan sekring aM (1,15x FLC) untuk motor 75 kW (FLC = 135 A).</p>
  <h4>Batas Cakupan</h4><p>Subbab 11B (Koordinasi Sekring Kelas aM dan gG pada Rangkaian Star-Delta): Berfokus pada sizing SCPD (MCCB/MPCB/sekring) pada Star-Delta; analisis transien open-transition dibahas di Bab 12. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Memastikan keandalan proteksi terhadap arus transien perpindahan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengganti sekring aM yang putus dengan sekring gG berukuran sama sehingga kembali putus seketika saat motor diasut.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Ketahanan Trip Magnetik Terhadap Puncak Transien Peralihan</h3></summary>
  <p><strong>Catatan:</strong> Lonjakan arus saat perpindahan Open-Transition Star ke Delta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memastikan setelan trip magnetik pemutus sirkuit tidak terpicu oleh arus lonjakan peralihan.</p>
  <h4>Poin bahasan</h4><p>Pada open-transition, perbedaan fasa antara tegangan sisa rotor dan tegangan jala-jala saat KM2 menutup dapat memicu lonjakan sesaat hingga 8-12x FLC selama 1-2 siklus. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_tr_peak: arus transien puncak perpindahan (A). t_tr: durasi lonjakan transien (~20-40 ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelan trip magnetik instan I_m ≥ 1,2 x I_tr_peak (atau gunakan tabel koordinasi pabrikan khusus Star-Delta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 30 kW (FLC = 57 A) mengalami lonjakan arus transien perpindahan 9 x 57 = 513 A selama 25 ms. Ambang trip magnetik minimum pemutus sebaiknya ≥ 1,2 x 513 = 615,6 A. Latihan: hitung ambang trip magnetik minimum bila motor 55 kW (FLC = 102 A) mengalami transien peralihan sebesar 8,5 x FLC dengan margin keamanan 1,2.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11C (Verifikasi Ketahanan Trip Magnetik Terhadap Puncak Transien Peralihan): Berfokus pada sizing SCPD (MCCB/MPCB/sekring) pada Star-Delta; analisis transien open-transition dibahas di Bab 12. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi utama beralih ke closed-transition pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyetel trip magnetik MCCB adjustable terlalu rendah di 5x FLC sehingga selalu trip tepat ketika timer berpindah dari Star ke Delta.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Kabel Cabang 6-Core dari Arus Hubung Singkat</h3></summary>
  <p><strong>Catatan:</strong> Validasi batas termal adiabatik I^2 t kabel cabang yang lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi apakah kabel cabang (0,58 x FLC) tahan terhadap energi gangguan sebelum SCPD memutus.</p>
  <h4>Poin bahasan</h4><p>Meskipun beban normal kabel cabang hanya 57,7% FLC, bila terjadi hubung singkat di dalam kotak terminal motor, seluruh arus gangguan melewati kabel tersebut hingga SCPD memutus. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>S_min: luas penampang minimum adiabatik (mm^2). k: konstanta termal konduktor (Cu XLPE = 143; Cu PVC = 115).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_min = sqrt(I^2 t_let_through) / k (mengacu energi lewat I^2 t dari pemutus sirkuit/sekring).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pemutus sirkuit membatasi energi lewat I^2 t = 250.000 A^2 s (0,25 MA^2 s) pada hubung singkat. Untuk kabel Cu PVC (k = 115), penampang minimum S_min = sqrt(250.000) / 115 = 4,35 mm^2 (kabel ≥ 6 mm^2 aman). Latihan: hitung luas penampang minimum kabel Cu XLPE (k = 143) jika energi lewat hubung singkat I^2 t = 490.000 A^2 s.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11D (Proteksi Kabel Cabang 6-Core dari Arus Hubung Singkat): Berfokus pada sizing SCPD (MCCB/MPCB/sekring) pada Star-Delta; analisis transien open-transition dibahas di Bab 12. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi jatuh tegangan kabel cabang pada Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecilkan ukuran 6 kabel motor demi efisiensi biaya tanpa memeriksa kurva I^2 t pemutus sirkuit.</p>
  </details>
  <details>
  <summary><h3>E. Isolasi Pemeliharaan dan Syarat Lockout Pada SCPD</h3></summary>
  <p><strong>Catatan:</strong> Persyaratan fungsi disconnector/isolator sesuai IEC 60947-2/-3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memastikan SCPD di hulu starter memenuhi fungsi isolasi aman (suitable for isolation) untuk LOTO.</p>
  <h4>Poin bahasan</h4><p>Tidak semua MCB/MCCB lama memenuhi syarat isolasi; simbol pemutus standar IEC memastikan jarak celah kontak cukup untuk mengunci panel secara aman saat perawatan motor. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>U_imp: ketahanan impuls celah kontak terbuka. LOTO: Lockout/Tagout.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa simbol pemutus horizontal berpanah sesuai IEC 60947-2 dan kelengkapan gagang pintu (rotary handle) berkunci gembok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: satu panel MCC memiliki 8 starter Star-Delta dengan masing-masing rotary handle pintu berlubang 3 gembok. Total kapasitas titik kunci fisik standar = 8 x 3 = 24 gembok. Latihan: jika satu baris berisi 12 starter dengan rotary handle 2-lubang, hitung total kapasitas gembok fisik sebelum diperlukan pengait hasp.</p>
  <h4>Batas Cakupan</h4><p>Subbab 11E (Isolasi Pemeliharaan dan Syarat Lockout Pada SCPD): Berfokus pada sizing SCPD (MCCB/MPCB/sekring) pada Star-Delta; analisis transien open-transition dibahas di Bab 12. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan protokol keselamatan listrik di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan penghentian koil dari tombol Stop sebagai pengganti pembukaan isolator mekanis saat bekerja pada terminal motor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Transisi Terbuka (Open-Transition) dan Analisis Transien</h2></summary>
<p><strong>Catatan:</strong> Fisika tegangan sisa rotor saat jeda terbuka dan strategi meredam lonjakan arus serta torsi kejut.</p>
  <details>
  <summary><h3>A. Empat Fase Operasi Open-Transition Star-Delta</h3></summary>
  <p><strong>Catatan:</strong> OFF -&gt; Star -&gt; Open (Coasting) -&gt; Delta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan perilaku magnetik rotor pada saat transisi terbuka berlangsung.</p>
  <h4>Poin bahasan</h4><p>Ketika kontaktor Star terbuka dan Delta belum menutup, motor berputar bebas tanpa suplai tetapi medan magnet rotor tidak hilang seketika sehingga stator bertindak seperti generator sementara. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>E_res: tegangan induksi sisa stator (V). tau_r: konstanta waktu peluruhan rotor (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_res(t) = E_0 x exp(-t / tau_r), dengan tau_r motor besar dapat mencapai 0,3 hingga 1,5 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor dengan konstanta waktu rotor tau_r = 0,60 s mengalami peluruhan tegangan sisa selama jeda terbuka t_p = 0,06 s. Rasio tegangan sisa = exp(-0,06 / 0,60) = exp(-0,10) = 0,905 (masih tersisa 90,5%!). Latihan: hitung persentase tegangan sisa E_res/E_0 apabila tau_r = 0,50 s dan jeda terbuka diperpanjang menjadi t_p = 0,10 s.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12A (Empat Fase Operasi Open-Transition Star-Delta): Berfokus pada transisi terbuka (open-transition) dan lonjakan transien; solusi transisi tertutup dibahas di Bab 13. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa jeda 50 ms tidak menghilangkan medan magnet rotor secara total.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan tegangan motor langsung nol begitu kontaktor Star dibuka.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Terjadinya Lonjakan Arus Penutupan Ulang (Out-of-Phase)</h3></summary>
  <p><strong>Catatan:</strong> Bahaya superposisi vektor tegangan jala-jala dan generator sisa rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung tegangan resultan terburuk ketika KM2 menutup pada perbedaan sudut fasa 180 derajat.</p>
  <h4>Poin bahasan</h4><p>Karena rotor melambat selama jeda terbuka, frekuensi tegangan sisa turun dibanding jala-jala; jika KM2 menutup saat beda sudut mendekati 180 derajat, tegangan efektif mencapai hampir dua kali nominal. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>V_res: tegangan selisih pemicu arus transien (V). theta: sudut fasa saat penutupan ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_res = sqrt(V_line^2 + E_res^2 - 2 V_line E_res cos theta); kasus terburuk (theta = 180 deg): V_res = V_line + E_res.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada jaringan 400 V AC dengan tegangan sisa E_res = 320 V dan beda fasa terburuk 180 derajat, tegangan pemicu sesaat V_res = 400 + 320 = 720 V (1,8x tegangan nominal), menimbulkan arus puncak sangat besar. Latihan: hitung tegangan pemicu sesaat V_res apabila V_line = 400 V AC, E_res = 280 V, dan penutupan terjadi tepat pada theta = 180 derajat.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12B (Mekanisme Terjadinya Lonjakan Arus Penutupan Ulang (Out-of-Phase)): Berfokus pada transisi terbuka (open-transition) dan lonjakan transien; solusi transisi tertutup dibahas di Bab 13. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan batas trip magnetik di Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Memperpanjang jeda terbuka hingga 200-300 ms tanpa analisis sudut fasa yang justru memberi waktu rotor melambat menuju posisi 180 derajat.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Torsi Kejut Mekanik (Torque Spike) pada Poros dan Kopling</h3></summary>
  <p><strong>Catatan:</strong> Efek water hammer pada pompa dan beban geser pada sabuk V-belt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai risiko kerusakan kopling, roda gigi, dan pipa saat transisi terbuka berlangsung.</p>
  <h4>Poin bahasan</h4><p>Lonjakan arus penutupan ulang menciptakan torsi kejut sekejap yang dapat melampaui 2 hingga 3 kali torsi start DOL, menggetarkan pipa dan mempercepat keausan kopling elastomer. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>T_spike: torsi kejut transien (N.m). T_rated: torsi nominal motor (N.m).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_rated = (9.550 x P_kW) / n_rpm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor pompa 55 kW (1.470 rpm) memiliki torsi nominal T_rated = (9.550 x 55) / 1.470 = 357,3 N.m. Bila transien memicu torsi kejut 4,5x nominal, torsi puncak sesaat mencapai 4,5 x 357,3 = 1.607,9 N.m. Latihan: hitung torsi nominal dan estimasi torsi kejut (4,0x nominal) untuk motor kipas 75 kW pada 1.480 rpm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12C (Dampak Torsi Kejut Mekanik (Torque Spike) pada Poros dan Kopling): Berfokus pada transisi terbuka (open-transition) dan lonjakan transien; solusi transisi tertutup dibahas di Bab 13. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan utama memilih closed-transition (Bab 13) atau soft starter (Buku 03).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan keluhan bunyi 'dentuman' keras saat pindah ke Delta yang menandakan stres mekanik ekstrem.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Memperkecil Transien pada Open-Transition</h3></summary>
  <p><strong>Catatan:</strong> Pengaturan kecepatan transisi dan pemilihan jeda waktu pendek terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan dua cara praktis menekan lonjakan tanpa menambah kontaktor ke-4.</p>
  <h4>Poin bahasan</h4><p>Pertama, pastikan transisi terjadi mendekati 80-85% kecepatan sinkron (pergeseran frekuensi masih kecil); kedua, gunakan timer jeda presisi 40-60 ms agar rotor tidak sempat melambat jauh. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>delta_f: selisih frekuensi stator terhadap rotor saat transisi (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran sudut fasa ~ 360 x delta_f x t_p (derajat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bila motor baru mencapai slip 10% (delta_f = 5 Hz pada jaringan 50 Hz) dan jeda timer t_p = 0,06 s, pergeseran sudut fasa = 360 x 5 x 0,06 = 108 derajat. Bila jeda ditekan ke 0,04 s, sudut turun menjadi 72 derajat. Latihan: hitung pergeseran sudut fasa (derajat) saat transisi apabila slip 12% (delta_f = 6 Hz pada 50 Hz) dan jeda timer t_p = 0,05 s.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12D (Strategi Memperkecil Transien pada Open-Transition): Berfokus pada transisi terbuka (open-transition) dan lonjakan transien; solusi transisi tertutup dibahas di Bab 13. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan setelan akurasi timer elektronik di Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan jeda mati secara acak ke 0,5 detik yang justru melambatkan motor dan memperbesar arus masuk kembali.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kapan Open-Transition Tidak Lagi Dapat Diterima</h3></summary>
  <p><strong>Catatan:</strong> Batas daya motor dan sensitivitas sistem perpipaan/jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi instalasi yang wajib naik kelas ke Closed-Transition atau soft starter (Buku 03).</p>
  <h4>Poin bahasan</h4><p>Motor besar di atas 90-110 kW pada sistem pasokan lemah atau pompa berhead tinggi yang rentan water hammer sebaiknya tidak lagi mengandalkan open-transition standar. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SXU100105C0201&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB STAr Series Motor Protection &amp; Control (Star-Delta Starters)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>S_sc / S_motor: rasio kekuatan jaringan terhadap daya motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga indikator: lonjakan arus &gt; 2x I_start_Y, hentakan pipa berulang, atau trip magnetik SCPD berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: sebuah pompa air 110 kW yang mengalami 2 kali penggantian kopling per tahun senilai Rp8.500.000/kejadian mengeluarkan biaya perawatan berlebih Rp17.000.000/tahun akibat torsi kejut open-transition. Latihan: hitung total biaya kerusakan mekanis selama 3 tahun jika pompa mengalami 3 kali perbaikan bantalan/kopling per tahun bernilai Rp6.200.000/kejadian.</p>
  <h4>Batas Cakupan</h4><p>Subbab 12E (Kriteria Kapan Open-Transition Tidak Lagi Dapat Diterima): Berfokus pada transisi terbuka (open-transition) dan lonjakan transien; solusi transisi tertutup dibahas di Bab 13. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan menuju sistem Closed-Transition pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memaksa memakai open-transition murah pada jaringan genset kecil yang langsung mengalami collapse tegangan saat transisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Starter Star-Delta Transisi Tertutup (Closed-Transition)</h2></summary>
<p><strong>Catatan:</strong> Penambahan kontaktor ke-4 (KM4) dan resistor transisi untuk menjaga kontinuitas suplai selama perpindahan.</p>
  <details>
  <summary><h3>A. Arsitektur 4-Kontaktor dan Bank Resistor Transisi</h3></summary>
  <p><strong>Catatan:</strong> Susunan paralel resistor transisi terhadap kontak kontaktor Delta KM2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar lima status kerja Closed-Transition (OFF, Star, Star+R, Closed-Transition, Delta).</p>
  <h4>Poin bahasan</h4><p>Closed-transition menambahkan kontaktor bantu KM4 dan tiga buah resistor daya. Sebelum KM3 membuka, KM4 menutup memasukkan resistor paralel agar saat KM3 lepas arus tetap mengalir terus ke motor. Sumber: <a href="https://library.e.abb.com/public/aba78e23f28f48d595c853b7be318181/1SXU000023C0203_01.pdf?x-sign=P7osem2EZLvR4hS1fC97snb4FqYHQGMgUN5q6ArTkGNgPqaKdVvq1fvlvbxJ6TXq">ABB Contactors Technical Catalogue (AC-3 / AC-4 IEC 60947-4-1)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>KM4: kontaktor transisi. R_tr: resistor transisi per fasa (Ohm). Lima fase kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan: (1) Star (KM1+KM3); (2) KM4 ON (R paralel KM2); (3) KM3 OFF (arus melalui R_tr); (4) KM2 ON (R_tr di-short); (5) KM4 OFF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk motor 75 kW (400 V AC, FLC = 135 A) dengan beban resistor transisi aktif singkat, ukuran kontaktor ke-4 KM4 biasanya cukup setengah ukuran KM1 (~0,4-0,5 x FLC) yakni 50-65 A AC-1/AC-3. Latihan: hitung estimasi rating arus minimum KM4 (0,45 x FLC) untuk motor 132 kW dengan FLC = 230 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13A (Arsitektur 4-Kontaktor dan Bank Resistor Transisi): Berfokus pada starter Star-Delta transisi tertutup dengan resistor transisi; komponen bantu dan integrasi PLC dibahas di Bab 14. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Memecahkan masalah lonjakan open-transition dari Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang KM4 dan resistor pada sisi bintang (KM3) bukan paralel dengan kontak Delta (KM2).</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Nilai Ohmik dan Energi Termal Resistor Transisi</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan nilai R_tr yang menyeimbangkan arus tahan dan jatuh tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan nilai resistansi per fasa R_tr dan daya sesaat saat jeda transisi.</p>
  <h4>Poin bahasan</h4><p>Jika R_tr terlalu besar, tegangan motor tetap turun drastis menyerupai open-transition; jika R_tr terlalu kecil, arus sirkulasi ketika KM3 dan KM4 aktif bersamaan menjadi terlalu tinggi. Sumber: <a href="https://library.e.abb.com/public/aba78e23f28f48d595c853b7be318181/1SXU000023C0203_01.pdf?x-sign=P7osem2EZLvR4hS1fC97snb4FqYHQGMgUN5q6ArTkGNgPqaKdVvq1fvlvbxJ6TXq">ABB Contactors Technical Catalogue (AC-3 / AC-4 IEC 60947-4-1)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_tr: resistansi per fasa (Ohm). P_pulse: daya kejut resistor (W). t_R: durasi arus melewati R_tr (~50-100 ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan umum: R_tr ~ (0,6 hingga 1,0) x (V_line / (sqrt(3) x I_n)); energi E = I^2 x R_tr x t_R (J).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 45 kW (400 V AC, I_n = 84 A) memakai faktor 0,75: R_tr = 0,75 x (400 / (1,732 x 84)) = 2,06 Ohm/fasa. Bila arus 84 A lewat selama 0,08 s, energi per fasa = 84^2 x 2,06 x 0,08 = 1.163 J. Latihan: hitung estimasi resistansi R_tr (faktor 0,80) dan energi per fasa (selama 0,06 s pada arus FLC) untuk motor 75 kW dengan FLC = 135 A pada 400 V AC.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13B (Perhitungan Nilai Ohmik dan Energi Termal Resistor Transisi): Berfokus pada starter Star-Delta transisi tertutup dengan resistor transisi; komponen bantu dan integrasi PLC dibahas di Bab 14. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menentukan dimensi ruang pendingin bank resistor di atas atau samping panel pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor wirewound kontinu berukuran terlalu kecil yang langsung putus saat terjadi start berulang.</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian Kontrol dan Pengaturan Waktu Kontaktor Ke-4 (KM4)</h3></summary>
  <p><strong>Catatan:</strong> Koordinasi dua timer atau timer multi-tahap untuk urutan overlap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memastikan KM4 menutup sejenak sebelum KM3 lepas dan membuka segera setelah KM2 menutup.</p>
  <h4>Poin bahasan</h4><p>Tumpang tindih singkat antara KM4 dan KM3 hanya berlangsung sekitar 50-100 ms untuk menghindari pemanasan berlebih pada resistor transisi. Sumber: <a href="https://library.e.abb.com/public/aba78e23f28f48d595c853b7be318181/1SXU000023C0203_01.pdf?x-sign=P7osem2EZLvR4hS1fC97snb4FqYHQGMgUN5q6ArTkGNgPqaKdVvq1fvlvbxJ6TXq">ABB Contactors Technical Catalogue (AC-3 / AC-4 IEC 60947-4-1)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_overlap: durasi penyertaan resistor (ms). KM4 interlock: dikunci terhadap timer gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat termal: pasang sakelar pengaman suhu (thermal switch) pada bank resistor untuk memutus kontrol bila terlalu panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: siklus penyalaan lengkap memakai t_Y = 10,0 s, diikuti t_KM4_lead = 0,05 s, t_KM3_open = 0,05 s, lalu KM2 menutup dan KM4 lepas. Total waktu resistor teraliri arus penuh hanya sekitar 0,10 s per start. Latihan: bila bank resistor diberi batas maksimum 3 start per jam dan motor mengalami gagal transisi selama 2 detik penuh, hitung rasio energi berlebih dibanding operasi normal 0,10 detik.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13C (Rangkaian Kontrol dan Pengaturan Waktu Kontaktor Ke-4 (KM4)): Berfokus pada starter Star-Delta transisi tertutup dengan resistor transisi; komponen bantu dan integrasi PLC dibahas di Bab 14. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjamin umur panjang kontaktor KM2 dan keselamatan jaringan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan interlock yang memutus KM4 bila KM2 gagal menutup sehingga resistor membara terus-menerus hingga kebakaran.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Biaya-Manfaat: Open-Transition vs Closed-Transition vs Soft Starter</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan ekonomis berdasarkan kW dan kekritisan jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan biaya panel, ukuran kabinet, dan kinerja transien ketiga solusi.</p>
  <h4>Poin bahasan</h4><p>Closed-transition membutuhkan 4 kontaktor + resistor + ruang besar sehingga harganya sering mendekati atau bahkan menyamai soft starter elektronik (dibahas di Buku 03). Sumber: <a href="https://library.e.abb.com/public/aba78e23f28f48d595c853b7be318181/1SXU000023C0203_01.pdf?x-sign=P7osem2EZLvR4hS1fC97snb4FqYHQGMgUN5q6ArTkGNgPqaKdVvq1fvlvbxJ6TXq">ABB Contactors Technical Catalogue (AC-3 / AC-4 IEC 60947-4-1)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>ROI: Return on Investment. CapEx: biaya investasi awal. OpEx: biaya perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: Open Y-Delta (biaya 1,0x), Closed Y-Delta (biaya ~1,8-2,2x), Soft Starter elektronik (Buku 03).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk motor 110 kW, panel Open Y-Delta seharga Rp45.000.000 dan Closed Y-Delta Rp90.000.000 (selisih +Rp45.000.000 atau +100%), dengan tambahan lebar kabinet dari 600 mm menjadi 800 mm (+33,3%). Latihan: hitung selisih biaya persen dan tambahan panjang dinding untuk 3 unit starter 90 kW apabila Open Y-Delta seharga Rp38.000.000 (lebar 600 mm) dan Closed Y-Delta Rp72.000.000 (lebar 800 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab 13D (Analisis Biaya-Manfaat: Open-Transition vs Closed-Transition vs Soft Starter): Berfokus pada starter Star-Delta transisi tertutup dengan resistor transisi; komponen bantu dan integrasi PLC dibahas di Bab 14. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Memberi panduan keputusan pengadaan proyek industri di Bab 17 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Merancang Closed-Transition untuk motor kecil 15 kW yang jauh lebih efisien ditangani Open-Transition biasa.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Spesifik Closed-Transition pada Jaringan Sensitif</h3></summary>
  <p><strong>Catatan:</strong> Kapan Closed-Transition tetap dipilih dibanding elektronika daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi lokasi suhu ekstrem atau atmosfer berdebu yang lebih cocok memakai solusi elektromekanik penuh.</p>
  <h4>Poin bahasan</h4><p>Di lingkungan ruang listrik sangat panas (&gt;50 C) tanpa pendingin AC atau lokasi dengan harmonisa sensitif, Closed-Transition bebas dari disipasi panas thyristor dan distorsi harmonisa. Sumber: <a href="https://library.e.abb.com/public/aba78e23f28f48d595c853b7be318181/1SXU000023C0203_01.pdf?x-sign=P7osem2EZLvR4hS1fC97snb4FqYHQGMgUN5q6ArTkGNgPqaKdVvq1fvlvbxJ6TXq">ABB Contactors Technical Catalogue (AC-3 / AC-4 IEC 60947-4-1)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>THD: Total Harmonic Distortion (0% pada Closed-Transition elektromekanik murni).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocok untuk pompa air besar jarak jauh pada jaringan utilitas ketat yang mensyaratkan 0% injeksi harmonisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada motor 160 kW beroperasi kontinu, kerugian disipasi panas bypass elektromekanik ~ 0 W (tanpa beban harmonisa), menghemat kebutuhan kipas kabinet tambahan sekitar 150 m^3/jam. Latihan: hitung perkiraan energi disipasi harmonisa/pendinginan tahunan (kWh) yang dihemat untuk operasi 8.000 jam/tahun bila beban daya bantu pendingin berkurang 180 W.</p>
  <h4>Batas Cakupan</h4><p>Subbab 13E (Aplikasi Spesifik Closed-Transition pada Jaringan Sensitif): Berfokus pada starter Star-Delta transisi tertutup dengan resistor transisi; komponen bantu dan integrasi PLC dibahas di Bab 14. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian variasi Star-Delta sebelum masuk ke tata letak fisik dan perakitan.</p>
  <h4>Kesalahan umum</h4><p>Memasang bank resistor di dalam kotak tertutup IP54 tanpa memperhitungkan pelepasan panas sesaat ke kabel sekitar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Komponen Bantu, Proteksi Sekunder, dan Kontrol Berbasis PLC</h2></summary>
<p><strong>Catatan:</strong> Antarmuka starter DOL/Star-Delta dengan sistem otomasi industri, relay perantara, dan pengukur daya.</p>
  <details>
  <summary><h3>A. Antarmuka Starter DOL / Star-Delta dengan Digital Output PLC</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan interposing relay untuk mengisolasi kartu PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang rangkaian relai perantara (interposing relay) 24 V DC ke koil kontaktor 230 V AC.</p>
  <h4>Poin bahasan</h4><p>Kartu output PLC (biasanya rating 0,5-2 A) tidak disarankan memicu langsung arus inrush koil kontaktor besar; relai perantara tipis (slim relay) mengisolasi tegangan sekaligus mempermudah penggantian. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>DO_PLC: Digital Output PLC. DI_PLC: Digital Input PLC. K_int: interposing relay 24 V DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimum 1 DO (Command Start/Stop) dan 3 DI (Run Status, Trip Status, Auto Mode) per starter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk mengendalikan 12 starter Star-Delta dari PLC dengan masing-masing 1 DO dan 3 DI, dibutuhkan 12 DO dan 36 DI (dengan cadangan 20% menjadi minimal 15 DO dan 44 DI). Latihan: hitung kebutuhan modul DI dan DO (termasuk cadangan 25%) untuk 16 starter DOL yang masing-masing memakai 1 DO dan 3 DI.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14A (Antarmuka Starter DOL / Star-Delta dengan Digital Output PLC): Berfokus pada komponen bantu, proteksi sekunder, dan antarmuka PLC; tata letak panel serta manajemen panas dibahas di Bab 15. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan logika kontrol Bab 3 dan Bab 9 ke sistem SCADA pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mengambil daya koil kontaktor 230 V AC langsung dari common output PLC transistor 24 V DC sehingga merusak kartu output.</p>
  </details>
  <details>
  <summary><h3>B. Pemantauan Arus dan Tegangan Lokal (Ammeter, Voltmeter, CT)</h3></summary>
  <p><strong>Catatan:</strong> Skala penunjuk dan pemilihan rasio Transformator Arus (CT).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih rasio CT pengukur dan memastikan keamanan terminal sekunder CT.</p>
  <h4>Poin bahasan</h4><p>Ammeter panel menampilkan arus aktual motor sehingga operator segera mendeteksi beban lebih atau kerja abnormal sebelum relai beban lebih memutus. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>k_CT: rasio transformator arus (misal 100/5 A). Burden: beban VA instrumen ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih primer CT ~ 1,2-1,5 x FLC motor; jangan pernah membiarkan sisi sekunder CT terbuka saat motor berarus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 55 kW (FLC = 102 A) dipasangi CT rasio 150/5 A (k_CT = 30). Saat motor beroperasi di arus 96 A, arus sekunder yang menuju ammeter adalah 96 / 30 = 3,20 A. Latihan: hitung arus sekunder CT yang mengalir ke ammeter bila CT berasio 250/5 A dipasang pada motor 90 kW berarus aktual 175 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14B (Pemantauan Arus dan Tegangan Lokal (Ammeter, Voltmeter, CT)): Berfokus pada komponen bantu, proteksi sekunder, dan antarmuka PLC; tata letak panel serta manajemen panas dibahas di Bab 15. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Membantu verifikasi komisioning dan diagnosis gangguan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang CT di kabel cabang dalam loop Star-Delta sehingga pembacaan arus hanya 58% dari FLC sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Faktor Daya Lokal (Kapasitor Tetap) pada Starter DOL/Star-Delta</h3></summary>
  <p><strong>Catatan:</strong> Bahaya self-excitation ketika kapasitor disambung langsung ke motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung batas maksimum kVAR kapasitor koreksi daya yang boleh diparalelkan dengan starter motor.</p>
  <h4>Poin bahasan</h4><p>Jika ukuran kapasitor koreksi daya melebihi daya reaktif tanpa beban motor (Q_0), saat kontaktor dibuka motor akan terus membangkitkan tegangan sendiri (self-excitation) dan merusak isolasi. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_c_max: daya reaktif kapasitor maksimum (kVAR). I_0: arus tanpa beban motor (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_c_max ≤ 0,9 x sqrt(3) x V_line x I_0 / 1.000 (untuk Star-Delta, wajib sambung di sisi Delta dengan hati-hati).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 30 kW (400 V AC) memiliki arus tanpa beban I_0 = 16 A. Daya reaktif tanpa beban Q_0 = 1,732 x 400 x 16 / 1.000 = 11,08 kVAR; kapasitor maksimum aman = 0,9 x 11,08 = 9,98 kVAR (dipilih 7,5 kVAR). Latihan: hitung batas maksimum kVAR kapasitor aman untuk motor 45 kW (400 V AC) dengan arus tanpa beban I_0 = 24 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14C (Koreksi Faktor Daya Lokal (Kapasitor Tetap) pada Starter DOL/Star-Delta): Berfokus pada komponen bantu, proteksi sekunder, dan antarmuka PLC; tata letak panel serta manajemen panas dibahas di Bab 15. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas tegangan sisa pada analisis transien Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kapasitor tetap melampaui 100% daya reaktif tanpa beban atau menyambungnya langsung di antara KM1 dan KM3.</p>
  </details>
  <details>
  <summary><h3>D. Pemanas Anti-Kondensasi Ruang Motor (Space Heater) Interlock</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian NC kontaktor utama yang mengaktifkan pemanas saat motor berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun kontrol pemanas belitan motor otomatis agar tahanan isolasi tetap tinggi di area lembap.</p>
  <h4>Poin bahasan</h4><p>Motor yang sering berhenti di area lembap atau luar ruang mengalami pengembunan di dalam stator; pemanas anti-kondensasi diaktifkan secara otomatis melalui kontak bantu NC kontaktor utama KM1. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_heater: daya pemanas stator (W). R_iso: tahanan isolasi belitan (MOhm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontrol: (KM1_NC) mengaktifkan relai pemanas 230 V AC saat motor OFF; wajib diberi label peringatan 'Tegangan Pemanas Aktif'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dua elemen pemanas 75 W per motor (total 150 W) pada 230 V AC menyerap arus 150 / 230 = 0,65 A. Saat motor berhenti selama 12 jam/hari, konsumsi energi = 0,15 x 12 = 1,80 kWh/hari. Latihan: hitung arus dan konsumsi energi harian (kWh) untuk pemanas ruang motor 240 W (230 V AC) yang menyala 10 jam setiap malam.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14D (Pemanas Anti-Kondensasi Ruang Motor (Space Heater) Interlock): Berfokus pada komponen bantu, proteksi sekunder, dan antarmuka PLC; tata letak panel serta manajemen panas dibahas di Bab 15. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan awal saat pemeriksaan megger komisioning di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pemanas menyala terus bersamaan ketika motor sedang berjalan penuh sehingga memicu suhu berlebih pada belitan.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Sensor Getaran, Suhu Bantalan, dan Aliran (Flow Switch)</h3></summary>
  <p><strong>Catatan:</strong> Pengamanan proses mekanis dengan tunda waktu saat awal pengasutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang sirkuit bypass sementara bagi flow switch selama fase pengasutan motor pompa.</p>
  <h4>Poin bahasan</h4><p>Saat pompa baru mulai berputar, aliran fluida belum terbentuk sempurna sehingga sakelar aliran (flow switch) masih terbuka; timer tunda awal (start bypass) menahan sinyal trip selama 5-15 detik pertama. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_bypass: durasi pengabaian sinyal flow switch saat start (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalur trip = (Flow_Switch_NC) AND (Start_Bypass_Timer_Done).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pompa sentrifugal membutuhkan waktu 7 detik untuk mengisi pipa dan membuka flow switch. Timer bypass disetel 10 detik (margin +3 s) agar pompa tidak langsung trip palsu saat start. Latihan: jika waktu pengisian pipa naik menjadi 12 detik pada pipa panjang, tentukan setelan aman timer bypass (margin 30%) dalam detik.</p>
  <h4>Batas Cakupan</h4><p>Subbab 14E (Integrasi Sensor Getaran, Suhu Bantalan, dan Aliran (Flow Switch)): Berfokus pada komponen bantu, proteksi sekunder, dan antarmuka PLC; tata letak panel serta manajemen panas dibahas di Bab 15. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan operasional pompa pada studi kasus Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sinyal flow switch langsung memutus koil tanpa tunda start sehingga pompa tidak pernah bisa dinyalakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Tata Letak Panel, Manajemen Panas, dan Pengkabelan Starter</h2></summary>
<p><strong>Catatan:</strong> Penyusunan fisik SCPD, kontaktor, rel DIN, wireway, penomoran kabel, dan pelepasan panas kabinet.</p>
  <details>
  <summary><h3>A. Zonasi Fisik dan Urutan Tata Letak Komponen di Pelat Dasar</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan zona daya atas-bawah dan zona kontrol tegangan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun tata letak panel DOL dan Star-Delta yang ringkas, ergonomis, dan mudah dirawat.</p>
  <h4>Poin bahasan</h4><p>Prinsip tata letak standar mengalir dari atas ke bawah: SCPD di baris atas, kontaktor KM1/KM2/KM3 di baris tengah, relai beban lebih serta blok terminal motor di baris bawah dengan wireway memadai di antaranya. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Backplate: pelat pemasangan baja galvanis. Ducting: saluran kabel PVC berlubang (slotted trunking).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tersedia jarak bebas pembuangan busur listrik (arc clearance) minimal 25-50 mm di atas SCPD/kontaktor sesuai manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: satu set Star-Delta 37 kW (lebar KM1+KM2+KM3 = 180 mm) memerlukan jarak bebas samping 20 mm dan wireway 60 mm di kiri-kanan = 180 + 20 + 120 = 320 mm lebar bersih per unit. Latihan: hitung total lebar bersih panel (mm) untuk 3 set Star-Delta berderet dalam satu baris apabila tiap unit memakai kontaktor selebar 210 mm dan wireway pemisah bersama selebar 60 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 15A (Zonasi Fisik dan Urutan Tata Letak Komponen di Pelat Dasar): Berfokus pada layout panel, rugi daya panas, dan pengkabelan starter; aplikasi pompa serta kipas dibahas di Bab 16. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan tata letak MCC penuh pada Buku 01.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan timer dan relai PLC tepat di atas celah ventilasi buang busur kontaktor utama.</p>
  </details>
  <details>
  <summary><h3>B. Dimensi Saluran Kabel (Wireway/Ducting) dan Rasio Pengisian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran ducting berdasarkan luas penampang luar kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan ukuran slotted trunking yang tidak melampaui fill factor 40-50%.</p>
  <h4>Poin bahasan</h4><p>Ducting yang terlalu penuh memicu penumpukan panas, menyulitkan pelacakan kabel saat perbaikan, dan menghambat pembuangan panas kontaktor. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>FF: Fill Factor rasio luas kabel terhadap luas dalam ducting (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>FF = (sum(pi x (D_i / 2)^2) / (W x H)) x 100%, target desain ≤ 40-50%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: delapan belas kabel daya 10 mm^2 (D = 6,5 mm) memiliki luas total 18 x 33,18 = 597,3 mm^2. Pada ducting 40 x 60 mm (luas dalam 2.400 mm^2), fill factor = 597,3 / 2.400 x 100% = 24,9% (sangat lega). Latihan: hitung fill factor (%) apabila 24 kabel daya 16 mm^2 (D = 8,0 mm) dimasukkan ke dalam ducting berukuran 50 x 60 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab 15B (Dimensi Saluran Kabel (Wireway/Ducting) dan Rasio Pengisian): Berfokus pada layout panel, rugi daya panas, dan pengkabelan starter; aplikasi pompa serta kipas dibahas di Bab 16. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Mencegah hotspot internal kabinet yang dibahas pada subbab selanjutnya.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kabel daya 35 mm^2 dan kabel kontrol 0,75 mm^2 berdempetan ketat di satu ducting sempit.</p>
  </details>
  <details>
  <summary><h3>C. Neraca Disipasi Panas Panel Starter dan Kebutuhan Ventilasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total rugi daya komponen (SCPD, kontaktor, relai, kabel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan kenaikan suhu internal panel dan menentukan kebutuhan kipas berfilter.</p>
  <h4>Poin bahasan</h4><p>Seluruh rugi panas I^2 R pada pemutus sirkuit, kontak kontaktor, dan relai beban lebih terakumulasi di dalam kotak IP54. Bila kenaikan suhu internal melampaui batas 55 C, diperlukan kipas berfilter. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_total: total rugi panas internal (W). Q_fan: laju aliran udara minimum (m^3/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_fan = 3,1 x P_total / Delta_T (dengan Delta_T = suhu maks internal - suhu ruang sekitar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: panel berisi 6 starter Star-Delta masing-masing mendisipasi 55 W (total P_total = 330 W). Dengan suhu ruang 35 C dan batas dalam 50 C (Delta_T = 15 K), dibutuhkan Q_fan = 3,1 x 330 / 15 = 68,2 m^3/jam (ditambah margin filter 25% = 85,3 m^3/jam). Latihan: hitung laju aliran udara kipas minimum (dan setelah margin filter 25%) bila total rugi panas panel mencapai 480 W dengan Delta_T = 12 K.</p>
  <h4>Batas Cakupan</h4><p>Subbab 15C (Neraca Disipasi Panas Panel Starter dan Kebutuhan Ventilasi): Berfokus pada layout panel, rugi daya panas, dan pengkabelan starter; aplikasi pompa serta kipas dibahas di Bab 16. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip manajemen termal kabinet industri.</p>
  <h4>Kesalahan umum</h4><p>Memasang kipas isap di bagian atas tanpa lubang kisi/filter udara masuk di bagian bawah sehingga tidak terjadi aliran silang.</p>
  </details>
  <details>
  <summary><h3>D. Kode Warna Kabel, Penomoran Ferrule, dan Label Pintu</h3></summary>
  <p><strong>Catatan:</strong> Standarisasi identifikasi jalur untuk mempercepat diagnosis gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan sistem penomoran unik pada ujung kabel daya 6-core (U1-V1-W1-U2-V2-W2) dan kontrol.</p>
  <h4>Poin bahasan</h4><p>Penandaan yang tegas pada kedua ujung kabel Star-Delta menghilangkan risiko terbaliknya kabel U2/V2/W2 saat pemeliharaan motor di lapangan. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>L1/L2/L3: daya utama. U1/V1/W1/U2/V2/W2: cabang motor. 24 VDC / 230 VAC: kode warna kontrol terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap wire tag wajib merujuk nomor baris gambar skematik (misal X1:14 -&gt; KM1:13) agar pelacakan tanpa tebakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: satu starter Star-Delta membutuhkan 6 label daya motor + 3 label suplai + sekitar 18 kabel kontrol = 27 kabel (54 buah ferrule berlabel di kedua ujung). Untuk 8 starter diperlukan 8 x 54 = 432 buah ferrule. Latihan: hitung total kebutuhan ferrule berlabel (kedua ujung) untuk panel berisi 10 starter DOL jika tiap unit memiliki 7 kabel daya dan 12 kabel kontrol.</p>
  <h4>Batas Cakupan</h4><p>Subbab 15D (Kode Warna Kabel, Penomoran Ferrule, dan Label Pintu): Berfokus pada layout panel, rugi daya panas, dan pengkabelan starter; aplikasi pompa serta kipas dibahas di Bab 16. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Memangkas waktu perbaikan gangguan lapangan pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya memberi label di sisi panel tanpa memberi penanda yang cocok di dalam kotak terminal motor.</p>
  </details>
  <details>
  <summary><h3>E. Torsi Pengencangan Terminal dan Pemisahan Pembumian (PE)</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan titik panas (hotspot) akibat baut kendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi torsi pengencangan standar pada terminal kontaktor dan blok terminal daya.</p>
  <h4>Poin bahasan</h4><p>Baut terminal daya yang terlalu longgar menaikkan resistansi kontak dan melelehkan rumah kontaktor; torsi berlebih merusak ulir kuningan terminal. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>T_tight: torsi pengencangan (N.m). PE: Protective Earth. Torque seal: cat penanda cek torsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan obeng/kunci torsi terkalibrasi sesuai angka yang tercetak pada badan kontaktor lalu beri garis cat torque seal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: baut terminal kontaktor frame 65 A memerlukan torsi 4,0 N.m (3 kontaktor x 6 baut daya = 18 titik torsi per starter). Untuk 5 starter Star-Delta terdapat 5 x 18 = 90 titik baut daya yang wajib diperiksa. Latihan: hitung total titik baut daya (kontaktor + SCPD 6 baut/unit) yang wajib diberi torque seal pada 8 unit starter DOL.</p>
  <h4>Batas Cakupan</h4><p>Subbab 15E (Torsi Pengencangan Terminal dan Pemisahan Pembumian (PE)): Berfokus pada layout panel, rugi daya panas, dan pengkabelan starter; aplikasi pompa serta kipas dibahas di Bab 16. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian wajib uji kualitas akhir pabrik pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut terminal kontaktor dengan obeng biasa 'sampai mentok' yang sering mematahkan dudukan isolator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Starter DOL dan Star-Delta pada Beban Pompa &amp; Kipas</h2></summary>
<p><strong>Catatan:</strong> Kesesuaian kurva torsi kuadratik (pompa sentrifugal &amp; fan) dengan profil torsi asut Star-Delta.</p>
  <details>
  <summary><h3>A. Kurva Torsi Beban Kuadratik pada Pompa Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik torsi awal rendah (15-25% nominal) saat katup tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan mengapa pompa sentrifugal adalah pasangan paling ideal bagi starter Star-Delta.</p>
  <h4>Poin bahasan</h4><p>Torsi lawan pompa sentrifugal sebanding dengan kuadrat kecepatannya (T_L ~ n^2); saat awal start torsinya sangat rendah sehingga torsi bintang (33% DOL) masih cukup untuk mempercepat rotor. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>T_L: torsi beban (N.m). T_m: torsi motor (N.m). Margin akselerasi = T_m - T_L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada 80% kecepatan sinkron, torsi lawan pompa dengan katup tertutup hanya ~ 0,25-0,40 T_n (sedangkan dengan katup terbuka penuh bisa &gt; 0,64 T_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pompa sentrifugal 45 kW (1.470 rpm) memiliki T_n = 292 N.m. Saat katup discharge ditutup, torsi awal pada 80% kecepatan sekitar 0,30 x 292 = 87,6 N.m. Jika torsi motor pada mode bintang 160 N.m, margin akselerasi = 160 - 87,6 = +72,4 N.m (berhasil berakselerasi penuh). Latihan: hitung margin akselerasi pada 80% kecepatan bila motor menghasilkan torsi bintang 190 N.m sementara torsi beban katup terbuka mencapai 215 N.m (tentukan berhasil atau gagal!).</p>
  <h4>Batas Cakupan</h4><p>Subbab 16A (Kurva Torsi Beban Kuadratik pada Pompa Sentrifugal): Berfokus pada aplikasi DOL dan Star-Delta untuk beban pompa dan kipas; beban torsi konstan dan pembalik arah dibahas di Bab 17. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Memvalidasi hukum kuadrat tegangan dari Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pompa sentrifugal besar ber-head tinggi dengan katup terbuka penuh saat fase bintang sehingga motor berhenti di 70% rpm.</p>
  </details>
  <details>
  <summary><h3>B. Kipas Sentrifugal Berinersia Tinggi (ID Fan &amp; Blower)</h3></summary>
  <p><strong>Catatan:</strong> Risiko waktu akselerasi panjang yang melebihi batas termal motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung energi panas rotor saat mengasut kipas besar dan memilih kelas trip relai yang tepat.</p>
  <h4>Poin bahasan</h4><p>Kipas berdiameter besar memiliki torsi awal rendah tetapi momen inersia GD^2/J sangat tinggi sehingga waktu akselerasi bintang sering mencapai 15-25 detik. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>J_fan: momen inersia sudu kipas (kg.m^2). t_acc_Y: waktu akselerasi pada mode bintang (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika t_acc_Y &gt; 15 s, wajib gunakan relai beban lebih Class 20 atau Class 30 dan periksa batas start per jam motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kipas 90 kW (1.480 rpm, omega = 155 rad/s) memiliki J_total = 35 kg.m^2 dan torsi akselerasi rata-rata bintang 280 N.m. Waktu akselerasi = (35 x 155) / 280 = 19,4 s (membutuhkan relai Class 30). Latihan: hitung waktu akselerasi bintang jika inersia kipas J_total = 28 kg.m^2 pada 1.480 rpm dengan torsi akselerasi rata-rata 240 N.m.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16B (Kipas Sentrifugal Berinersia Tinggi (ID Fan &amp; Blower)): Berfokus pada aplikasi DOL dan Star-Delta untuk beban pompa dan kipas; beban torsi konstan dan pembalik arah dibahas di Bab 17. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan pemilihan kelas trip IEC 60947-4-1 di Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Memakai relai Class 10 untuk blower besar sehingga starter selalu trip tepat sebelum timer berpindah ke Delta.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi Water Hammer dan Peran Katup Check Valve pada Pompa</h3></summary>
  <p><strong>Catatan:</strong> Hubungan antara transisi terbuka Star-Delta dan gelombang tekanan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi batas tekanan lonjakan saat pompa berpindah dari bintang ke segitiga.</p>
  <h4>Poin bahasan</h4><p>Pada sistem pipa bertekanan tinggi, perubahan kecepatan sesaat saat open-transition memicu gelombang tekanan balik (water hammer) yang merusak sambungan flensa dan check valve. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta_P: lonjakan tekanan sesaat (bar). v: kecepatan aliran fluida (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pipa panjang &gt; 100 m dengan kecepatan aliran tinggi, pertimbangkan Closed-Transition (Bab 13) atau soft starter (Buku 03).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: menurut persamaan Joukowsky sederhana (air dalam pipa baja, c ~ 1.000 m/s), perubahan kecepatan tiba-tiba Delta_v = 0,5 m/s menghasilkan lonjakan tekanan Delta_P = (1.000 x 1.000 x 0,5) / 100.000 = 5,0 bar. Latihan: hitung lonjakan tekanan water hammer (bar) apabila perubahan kecepatan sesaat fluida mencapai 0,35 m/s.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16C (Mitigasi Water Hammer dan Peran Katup Check Valve pada Pompa): Berfokus pada aplikasi DOL dan Star-Delta untuk beban pompa dan kipas; beban torsi konstan dan pembalik arah dibahas di Bab 17. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan mekanis torsi kejut pada Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gejala pipa bergetar hebat saat pergantian bintang-segitiga yang berakhir pada pecahnya katup.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Pompa Sumur Dalam (Submersible) dan Batas Kabel Panjang</h3></summary>
  <p><strong>Catatan:</strong> Keterbatasan Star-Delta pada instalasi submersible bertarikan kabel 150 m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penghematan biaya kabel dan jatuh tegangan pada pompa submersible 3-kabel DOL vs 6-kabel Star-Delta.</p>
  <h4>Poin bahasan</h4><p>Pada pompa sumur dalam yang letaknya 100-200 m di bawah tanah, menarik 6 kabel panjang sangat mahal dan rawan kebocoran sambungan; seringkali DOL lebih praktis selama trafo mencukupi. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>L_sumur: kedalaman pemasangan pompa (m). P_loss_kabel: rugi daya tembaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi daya kabel 3-fasa = 3 x I^2 x R_kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pompa submersible 22 kW (FLC = 42 A) sedalam 120 m dengan kabel 3 x 16 mm^2 (DOL) membutuhkan 120 m kabel (Rp18.000.000), sedangkan 6 kabel 10 mm^2 (Star-Delta) butuh 240 m kabel (Rp22.800.000, selisih +Rp4.800.000 lebih mahal). Latihan: hitung selisih biaya kabel bila pompa sedalam 150 m memakai 3 x 25 mm^2 (Rp220.000/m) dibanding 2 x (3 x 16 mm^2) (Rp145.000/m per tarikan).</p>
  <h4>Batas Cakupan</h4><p>Subbab 16D (Aplikasi Pompa Sumur Dalam (Submersible) dan Batas Kabel Panjang): Berfokus pada aplikasi DOL dan Star-Delta untuk beban pompa dan kipas; beban torsi konstan dan pembalik arah dibahas di Bab 17. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan contoh nyata kapan DOL (Bab 2) tetap unggul dibanding Star-Delta.</p>
  <h4>Kesalahan umum</h4><p>Menentukan Star-Delta untuk pompa sumur dalam tanpa menghitung biaya penggandaan kabel dan sambungan tahan air.</p>
  </details>
  <details>
  <summary><h3>E. Kompresor Udara Piston/Sekrup dan Katup Unloader</h3></summary>
  <p><strong>Catatan:</strong> Syarat pembongkaran beban awal sebelum pengasutan bintang-segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi urutan kerja katup unloader agar motor kompresor sanggup berakselerasi penuh di mode bintang.</p>
  <h4>Poin bahasan</h4><p>Kompresor memiliki torsi awal tinggi bila silinder masih bertekanan. Katup unloader wajib membuka membuang tekanan selama fase bintang dan baru menutup beberapa detik setelah Delta aktif. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>t_unload: durasi buka katup pembuang tekanan (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan: Star ON (Unloader OPEN) -&gt; Delta ON -&gt; tunda 2-3 s -&gt; Unloader CLOSE (kompresi beban penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kompresor 37 kW membutuhkan t_Y = 6 s untuk mencapai 82% rpm tanpa beban, lalu jeda stabilisasi 3 s di mode Delta sebelum katup unloader menutup (total 9 detik sejak tombol Start ditekan). Latihan: hitung total waktu hingga kompresor memikul beban penuh apabila t_Y = 8,5 s dan jeda stabilisasi Delta ditetapkan 4,0 s.</p>
  <h4>Batas Cakupan</h4><p>Subbab 16E (Kompresor Udara Piston/Sekrup dan Katup Unloader): Berfokus pada aplikasi DOL dan Star-Delta untuk beban pompa dan kipas; beban torsi konstan dan pembalik arah dibahas di Bab 17. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh integrasi sensor dan solenoid proses seperti Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan katup unloader tertutup saat start sehingga arus bintang bertahan tinggi dan motor gagal mencapai kecepatan nominal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Beban Torsi Konstan, Konveyor Berat, dan Pembalik Arah</h2></summary>
<p><strong>Catatan:</strong> Evaluasi batas keberhasilan Star-Delta pada konveyor, mixer, crusher, dan pengoperasian berat AC-4.</p>
  <details>
  <summary><h3>A. Mengapa Beban Torsi Konstan Berat Gagal dengan Star-Delta</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan torsi lawan 100% vs torsi asut bintang 33%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara grafis/angka mengapa crusher penuh atau hoist tidak mampu berakselerasi pada hubungan bintang.</p>
  <h4>Poin bahasan</h4><p>Pada beban torsi konstan (seperti konveyor penuh muatan atau lift/hoist), torsi gesek awal bisa melampaui 70-100% torsi nominal. Karena mode bintang hanya memberi sekitar 33% torsi DOL, motor akan tertahan diam (stall). Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>T_breakaway: torsi gesek awal untuk mulai bergerak (N.m). T_Y_start: torsi asut bintang (N.m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat mutlak start: T_Y_start &gt; T_breakaway + margin minimal 20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: konveyor penuh memiliki T_n = 300 N.m, T_DOL = 600 N.m (200%), sehingga T_Y_start = 600 / 3 = 200 N.m. Jika T_breakaway muatan penuh = 240 N.m, maka 200 N.m &lt; 240 N.m (gagal berputar dan akan terbakar). Latihan: evaluasi apakah motor dengan T_DOL = 780 N.m mampu mengasut beban secara bintang bila T_breakaway = 220 N.m dengan syarat margin 20%.</p>
  <h4>Batas Cakupan</h4><p>Subbab 17A (Mengapa Beban Torsi Konstan Berat Gagal dengan Star-Delta): Berfokus pada aplikasi torsi konstan, konveyor berat, dan reversing; prosedur keselamatan LOTO dibahas di Bab 18. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas pemilihan metode starter pada Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Star-Delta pada mesin pemecah batu (stone crusher) yang masih penuh batu saat start.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan DOL Pembalik Arah pada Hoist dan Konveyor Transfer</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan rating AC-4 dan batas frekuensi siklus kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan apakah motor pembalik arah membutuhkan sizing kontaktor khusus kelas AC-4.</p>
  <h4>Poin bahasan</h4><p>Aplikasi crane/hoist dan pintu geser pabrik melibatkan pembalikan arah berulang dalam jarak pendek (jogging/inching). Kontaktor wajib dipilih dari kolom rating AC-4 bukan AC-3. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Z: frekuensi operasi start-stop per jam. ED (%): duty factor / siklus kerja intermiten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan kasar rasio derating AC-4 terhadap AC-3 untuk motor 400 V umumnya menaikkan ukuran frame kontaktor 2-3 tingkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor hoist 7,5 kW (FLC = 15,2 A) cukup memakai kontaktor 18 A untuk beban AC-3. Namun untuk tugas murni AC-4 (umur 200.000 siklus), sering kali dibutuhkan kontaktor frame 32-40 A (2,1x lebih besar). Latihan: jika kontaktor AC-4 untuk motor 11 kW membutuhkan derating rating 2,2 kali terhadap FLC (21,5 A), tentukan arus rating AC-3 katalog terdekat (40 A / 50 A / 65 A).</p>
  <h4>Batas Cakupan</h4><p>Subbab 17B (Penggunaan DOL Pembalik Arah pada Hoist dan Konveyor Transfer): Berfokus pada aplikasi torsi konstan, konveyor berat, dan reversing; prosedur keselamatan LOTO dibahas di Bab 18. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan teori derating siklus campuran Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Hanya memesan dua kontaktor ukuran AC-3 standar untuk crane kecil sehingga kontak habis terbakar dalam beberapa bulan.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Rem Elektromagnetik (Brake Motor) dengan Starter DOL</h3></summary>
  <p><strong>Catatan:</strong> Pengambilan suplai penyearah rem dari terminal kontaktor utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang pengkabelan rem AC/DC agar rem melepas tepat saat motor bertegangan dan mengunci saat berhenti.</p>
  <h4>Poin bahasan</h4><p>Motor pengangkat (hoist/conveyor menanjak) wajib memakai rem fail-safe (terkunci saat tanpa daya). Penyearah rem (brake rectifier) terhubung di sisi hilir kontaktor KM1 agar rem langsung mencengkeram saat tombol Stop ditekan. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Brake coil: koil pelepas rem. AC switching vs DC switching (fast-stop).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk penghentian sangat cepat (fast-stop), tambahkan kontak bantu NO tambahan dari KM1 untuk memutus sisi DC penyearah rem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pemutusan sisi AC pada penyearah rem menghasilkan waktu henti (clamping delay) sekitar 180 ms; pada konveyor berkecepatan 1,2 m/s, beban meluncur sejauh 1,2 x 0,18 = 0,216 m (21,6 cm). Dengan pemutusan sisi DC (40 ms), jarak luncur turun menjadi 4,8 cm. Latihan: hitung penghematan jarak luncur (cm) bila kecepatan konveyor 1,5 m/s dan pemutusan berpindah dari sisi AC (200 ms) ke sisi DC (50 ms).</p>
  <h4>Batas Cakupan</h4><p>Subbab 17C (Koordinasi Rem Elektromagnetik (Brake Motor) dengan Starter DOL): Berfokus pada aplikasi torsi konstan, konveyor berat, dan reversing; prosedur keselamatan LOTO dibahas di Bab 18. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjamin keselamatan operator terhadap beban jatuh pada aplikasi industri.</p>
  <h4>Kesalahan umum</h4><p>Mengambil daya rem dari sisi hulu kontaktor sehingga motor dan rem bekerja saling melawan saat beroperasi.</p>
  </details>
  <details>
  <summary><h3>D. Starter Star-Delta pada Mixer dan Pengaduk (Pengisian Bertahap)</h3></summary>
  <p><strong>Catatan:</strong> Start tanpa beban dulu, baru material dimasukkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan prosedur operasional agar mixer tetap dapat memakai starter Star-Delta ekonomis.</p>
  <h4>Poin bahasan</h4><p>Mixer beton/kimia berdaya besar dapat memakai Star-Delta hanya bila ruang pengaduk dikosongkan sebelum start; bila selalu berisi penuh, beralihlah ke soft starter atau VFD (Buku 03). Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Interlock proses: sensor berat/katup pengisian hanya terbuka setelah status Delta tercapai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkaian kontrol memberi sinyal 'Ready to Fill' ke PLC dari kontak bantu NO kontaktor KM2 (Delta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: satu unit mixer 55 kW beroperasi 20 batch/hari. Dengan mengosongkan mixer saat start, arus asut dibatasi 204 A (bintang) dibanding 612 A (DOL), menekan jatuh tegangan jaringan hingga 66,7%. Latihan: hitung arus asut bintang (A) yang dihemat dibanding DOL untuk motor mixer 75 kW (FLC = 135 A, k_start = 6,8).</p>
  <h4>Batas Cakupan</h4><p>Subbab 17D (Starter Star-Delta pada Mixer dan Pengaduk (Pengisian Bertahap)): Berfokus pada aplikasi torsi konstan, konveyor berat, dan reversing; prosedur keselamatan LOTO dibahas di Bab 18. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sinergi antara urutan proses mekanis dan kontrol listrik Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuka katup pengisian adonan berat saat motor masih dalam fase akselerasi bintang.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Multi-Motor dalam Satu Starter (Grup Motor) vs Individu</h3></summary>
  <p><strong>Catatan:</strong> Mengapa motor berlainan daya dilarang berbagi satu relai beban lebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan aturan IEC/NEC bahwa setiap motor wajib memiliki proteksi beban lebih tersendiri.</p>
  <h4>Poin bahasan</h4><p>Dua motor kecil kadang berbagi satu kontaktor utama (multi-motor group), tetapi masing-masing motor tetap wajib memiliki relai beban lebih/MPCB tersendiri sesuai FLC masing-masing. Sumber: <a href="https://assets.new.siemens.com/siemens/assets/api/uuid:2e16eb01-4de6-4ddd-9bbd-834cbc5978f4/chapter-2-contactors.pdf">Siemens Industrial Control Product Catalogue — Contactors &amp; AC-3/AC-4 Assemblies</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_total = sum(I_n_i). Kontaktor grup harus dipilih berdasarkan jumlah arus seluruh motor + arus asut bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu relai beban lebih besar tidak mampu mendeteksi macet pada salah satu motor kecil di dalam grup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dua kipas pendingin 3 kW (FLC = 6,4 A/motor) berbagi satu kontaktor 18 A. Jika satu kipas macet (arus 20 A) sementara satunya mati, relai tunggal yang disetel 12,8 A membutuhkan waktu lebih lama untuk memutus dibanding relai individu 6,4 A. Latihan: hitung total arus gabungan bila tiga kipas masing-masing 4 kW (FLC = 8,2 A) dijalankan bersamaan melalui satu kontaktor grup.</p>
  <h4>Batas Cakupan</h4><p>Subbab 17E (Evaluasi Multi-Motor dalam Satu Starter (Grup Motor) vs Individu): Berfokus pada aplikasi torsi konstan, konveyor berat, dan reversing; prosedur keselamatan LOTO dibahas di Bab 18. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok aplikasi beban sebelum masuk ke keselamatan dan pengujian.</p>
  <h4>Kesalahan umum</h4><p>Melindungi empat motor konveyor kecil memakai satu relai termal gabungan tanpa sekring/MPCB cabang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Keselamatan Listrik, LOTO, dan Prosedur Kerja Aman Starter</h2></summary>
<p><strong>Catatan:</strong> Kepatuhan keselamatan kerja saat mengoperasikan, mengisolasi, dan menguji starter DOL serta Star-Delta.</p>
  <details>
  <summary><h3>A. Prosedur Lockout/Tagout (LOTO) Sebelum Perawatan Motor</h3></summary>
  <p><strong>Catatan:</strong> Delapan langkah isolasi energi nol pada rangkaian DOL/Star-Delta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan urutan pemadaman, penguncian SCPD, dan verifikasi tegangan nol secara disiplin.</p>
  <h4>Poin bahasan</h4><p>Sebelum membuka kotak terminal motor atau membersihkan kontaktor, SCPD wajib dimatikan, dikunci dengan gembok pribadi, diberi label nama, dan diuji tegangan nol menggunakan multimeter terkalibrasi. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO: Lockout/Tagout. Live-Dead-Live: uji alat ukur pada sumber hidup -&gt; ukur titik kerja -&gt; uji ulang pada sumber hidup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Titik ukur wajib pada DOL: 3 kombinasi (L1-L2, L2-L3, L3-L1) + 3 kombinasi (L1/L2/L3-PE) = 6 titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada starter Star-Delta terdapat 6 terminal motor (U1-V1-W1-U2-V2-W2) ditambah 3 terminal suplai SCPD. Pemeriksaan tegangan nol terhadap bumi dan antar fasa mencakup minimal 9 titik pemeriksaan langsung. Latihan: hitung total titik ukur fasa-fasa dan fasa-bumi bila seorang teknisi memverifikasi isolasi pada 3 unit starter Star-Delta berbeda (9 titik/starter).</p>
  <h4>Batas Cakupan</h4><p>Subbab 18A (Prosedur Lockout/Tagout (LOTO) Sebelum Perawatan Motor): Berfokus pada keselamatan listrik, isolasi energi, dan LOTO panel starter; FAT/SAT serta diagnosis gangguan dibahas di Bab 19. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan spesifikasi rotary handle berkunci pada Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Mengerjakan terminal motor hanya dengan mengunci tombol Stop lokal tanpa mematikan dan menggembok pemutus sirkuit utama.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya Tegangan Kontrol Eksternal (Foreign Voltage) di Dalam Panel</h3></summary>
  <p><strong>Catatan:</strong> Label peringatan kabel kontrol yang tetap bertegangan meski SCPD motor mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi kabel suplai kontrol PLC atau pemanas anti-kondensasi yang tetap hidup.</p>
  <h4>Poin bahasan</h4><p>Meski MCCB daya utama sudah dimatikan, kontak bantu menuju PLC (24 V DC / 230 V AC) atau rangkaian pemanas anti-kondensasi motor sering masih bertegangan dari sumber lain. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Foreign Voltage: tegangan asing dari luar pemutus sirkuit lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Standar pengkabelan: gunakan warna kabel berbeda (misal oranye) untuk jalur tegangan asing dan pasang label peringatan di pintu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: satu panel berisi 10 starter yang masing-masing memiliki 4 kawat kontrol interlock eksternal menuju PLC dan 2 kawat pemanas. Total terdapat 10 x 6 = 60 titik konduktor yang berpotensi tetap hidup meski pemutus daya utama terbuka. Latihan: hitung total konduktor tegangan asing pada panel dengan 14 starter apabila tiap unit memiliki 5 jalur sinyal eksternal.</p>
  <h4>Batas Cakupan</h4><p>Subbab 18B (Bahaya Tegangan Kontrol Eksternal (Foreign Voltage) di Dalam Panel): Berfokus pada keselamatan listrik, isolasi energi, dan LOTO panel starter; FAT/SAT serta diagnosis gangguan dibahas di Bab 19. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman rangkaian antarmuka PLC pada Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh bagian dalam kompartemen langsung aman disentuh begitu sakelar daya utama di pintu diturunkan.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan Tombol Emergency Stop (E-Stop) Sesuai ISO 13850</h3></summary>
  <p><strong>Catatan:</strong> Pemutusan langsung jalur koil kontaktor secara keras (hardwired).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memasang tombol jamur merah berkunci putar dengan pemutusan seri pada jalur kontrol.</p>
  <h4>Poin bahasan</h4><p>Tombol Emergency Stop wajib berwarna merah berlatar kuning, berjenis latching (terkunci saat ditekan), dan memutus daya koil kontaktor secara mekanis langsung tanpa hanya mengandalkan logika PLC. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>E-Stop: Emergency Stop (Stop Category 0 — pemutusan daya langsung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat reset: melepaskan kunci tombol E-Stop tidak boleh membuat motor menyala sendiri sebelum tombol Start ditekan ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika 4 tombol E-Stop dipasang seri sepanjang jalur konveyor 60 m menggunakan kabel 1,5 mm^2 (bolak-balik 120 m) pada arus koil 0,25 A (24 V DC), jatuh tegangan total = (120 x 0,25 x 0,0175) / 1,5 = 0,35 V (1,46%, aman). Latihan: hitung jatuh tegangan pada loop E-Stop sepanjang 100 m (bolak-balik 200 m) kabel 1,5 mm^2 dengan arus kerja 0,40 A pada sistem 24 V DC.</p>
  <h4>Batas Cakupan</h4><p>Subbab 18C (Penggunaan Tombol Emergency Stop (E-Stop) Sesuai ISO 13850): Berfokus pada keselamatan listrik, isolasi energi, dan LOTO panel starter; FAT/SAT serta diagnosis gangguan dibahas di Bab 19. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Terintegrasi dengan rangkaian kontrol 3-wire Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Memakai tombol merah standar tidak mengunci (momentary) sebagai E-Stop sehingga tidak memenuhi standar keselamatan.</p>
  </details>
  <details>
  <summary><h3>D. Bahaya Busur Api Saat Pengetesan Manual Kontaktor Bertegangan</h3></summary>
  <p><strong>Catatan:</strong> Larangan menekan plunger uji kontaktor menggunakan obeng tidak terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan risiko arc flash saat menguji kontaktor KM2/KM3 pada kondisi pintu panel terbuka.</p>
  <h4>Poin bahasan</h4><p>Menekan kontaktor Star-Delta secara manual saat daya aktif dapat mematahkan urutan interlock atau menimbulkan hubung singkat fasa-fasa apabila ada kesalahan kabel awal. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>APD: Alat Pelindung Diri. CAT III/IV: peringkat kategori tegangan multimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh uji urutan logika wajib dilakukan dengan sumber daya utama motor terputus (dry-run control test) terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada arus hubung singkat panel 25 kA selama waktu trip pemutus 0,04 detik (2 siklus 50 Hz), energi gangguan I^2 t = 25^2 x 0,04 = 25 kA^2 s, cukup untuk melontarkan percikan logam cair ke wajah teknisi tanpa pelindung wajah arc-rated. Latihan: hitung nilai I^2 t gangguan (kA^2 s) apabila arus hubung singkat panel 35 kA dengan waktu pemutusan 0,05 detik.</p>
  <h4>Batas Cakupan</h4><p>Subbab 18D (Bahaya Busur Api Saat Pengetesan Manual Kontaktor Bertegangan): Berfokus pada keselamatan listrik, isolasi energi, dan LOTO panel starter; FAT/SAT serta diagnosis gangguan dibahas di Bab 19. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke prosedur komisioning aman di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memotong langkah pengujian kontrol kering (dry-run) dan langsung menyalakan sumber 400 V AC di depan pintu terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan dan Pembuangan Kontak Aus serta Kebersihan Ruang Panel</h3></summary>
  <p><strong>Catatan:</strong> Disiplin kerapian panel dari potongan kawat dan debu logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar periksa keamanan fisik sebelum pintu panel dikunci dan dienergisasi.</p>
  <h4>Poin bahasan</h4><p>Serpihan tembaga hasil pengupasan kabel yang jatuh di atas celah fasa kontaktor menjadi pemicu utama ledakan busur api saat penyalaan perdana. Sumber: <a href="https://www.eaton.com/content/dam/eaton/products/industrialcontrols-drives-automation-sensors/overload-relays/User's%20Guide%20to%20IEC%20Type%201%20and%20Type%202%20Coordination.PDF">Eaton User's Guide to IEC Type 1 and Type 2 Coordination (AP03407001E)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>FOD: Foreign Object Debris (benda asing tertinggal di dalam panel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penyedot debu (vacuum) berujung plastik/karet non-konduktif sebelum penutupan panel terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: inspeksi akhir 12 kompartemen starter (rata-rata 4 menit/kompartemen untuk vakum, cek torsi, dan cek benda asing) membutuhkan 48 menit kerja terstruktur yang mencegah risiko kegagalan jutaan rupiah. Latihan: hitung total waktu pemeriksaan kebersihan dan torsi (menit dan jam) untuk panel MCC dengan 22 kompartemen starter bila tiap kompartemen butuh 3,5 menit.</p>
  <h4>Batas Cakupan</h4><p>Subbab 18E (Penanganan dan Pembuangan Kontak Aus serta Kebersihan Ruang Panel): Berfokus pada keselamatan listrik, isolasi energi, dan LOTO panel starter; FAT/SAT serta diagnosis gangguan dibahas di Bab 19. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menutup aspek keselamatan kerja sebelum masuk ke pengujian &amp; troubleshooting.</p>
  <h4>Kesalahan umum</h4><p>Meniup debu karbon atau serpihan kawat menggunakan angin kompresor yang justru menerbangkan kotoran masuk ke dalam kontak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pengujian (FAT/SAT), Komisioning, dan Diagnosis Gangguan</h2></summary>
<p><strong>Catatan:</strong> Protokol uji tahanan isolasi (megger), dry-run timer, uji beban penuh, serta tabel troubleshooting lapangan.</p>
  <details>
  <summary><h3>A. Uji Tahanan Isolasi (Megger Test) Sebelum Energisasi</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi kabel daya dan belitan motor menggunakan tegangan uji DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoperasikan insulation tester 500 V / 1.000 V DC dan menafsirkan batas kelulusan standar.</p>
  <h4>Poin bahasan</h4><p>Sebelum tenaga listrik dihubungkan, ukur tahanan isolasi antar fasa dan terhadap bumi pada kabel serta belitan motor; pastikan seluruh komponen elektronik (PLC, timer) dilepas saat uji. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>R_iso: tahanan isolasi (MOhm). U_test_DC: 500 V DC untuk sistem ≤ 400 V; 1.000 V DC untuk &gt; 400 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas minimum layak operasi IEEE 43 untuk motor tegangan rendah baru umumnya ≥ 5-10 MOhm (minimum mutlak 1 MOhm/kV + 1 MOhm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada sistem 400 V AC (0,4 kV), batas minimum teoretis IEEE 43 adalah 0,4 + 1,0 = 1,4 MOhm (praktik baik ≥ 50 MOhm untuk motor/kabel kering baru). Latihan: hitung batas minimum teoretis tahanan isolasi menurut rumus (kV + 1 MOhm) untuk motor tegangan 690 V AC.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19A (Uji Tahanan Isolasi (Megger Test) Sebelum Energisasi): Berfokus pada pengujian FAT/SAT, komisioning, dan troubleshooting; studi kasus desain terpadu dibahas di Bab 20. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menjamin tidak ada hubung singkat tersembunyi sebelum pengujian dry-run.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan modul timer elektronik atau kartu PLC tetap tersambung saat menginjeksi tegangan uji megger 1.000 V DC.</p>
  </details>
  <details>
  <summary><h3>B. Uji Kontrol Kering (Dry-Run) Tanpa Tegangan Daya Motor</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi urutan aktif KM1, KM3, jeda timer, dan KM2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguji fungsi pengunci diri, cross-interlock, tombol Stop, dan simulasi trip relai F2 secara aman.</p>
  <h4>Poin bahasan</h4><p>Pengujian dry-run menyuplai hanya tegangan sirkuit kontrol (daya motor tetap terbuka/terlepas) untuk memastikan KM1+KM3 masuk saat start, KM3 lepas setelah t_Y, lalu KM2 masuk tanpa getaran. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Dry-run: simulasi urutan kontrol penuh tanpa arus daya utama motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji wajib: tekan tombol Trip manual pada relai beban lebih F2; seluruh kontaktor dan lampu Run harus langsung padam dan lampu Trip menyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pengujian dry-run satu unit Star-Delta (uji start, ukur t_Y dengan stopwatch, uji stop, uji interlock, uji tombol trip) memakan waktu 8 menit/unit; untuk 10 unit butuh 80 menit (1 jam 20 menit). Latihan: hitung total waktu uji dry-run (menit dan jam) untuk panel berisi 12 starter Star-Delta (7,5 menit/unit) dan 8 starter DOL (4 menit/unit).</p>
  <h4>Batas Cakupan</h4><p>Subbab 19B (Uji Kontrol Kering (Dry-Run) Tanpa Tegangan Daya Motor): Berfokus pada pengujian FAT/SAT, komisioning, dan troubleshooting; studi kasus desain terpadu dibahas di Bab 20. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Memvalidasi desain logika kontrol Bab 3 dan Bab 9 secara praktis.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan simulasi pengujian tombol Trip relai beban lebih sehingga baru ketahuan kabel 95-96 terlepas saat motor sudah terbakar.</p>
  </details>
  <details>
  <summary><h3>C. Komisioning Beban: Pengukuran Arus Star, Transisi, dan Delta</h3></summary>
  <p><strong>Catatan:</strong> Validasi kurva arus menggunakan tang ampere (clamp meter) true-RMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca waktu optimal perpindahan timer dari pengamatan pelandaian arus bintang.</p>
  <h4>Poin bahasan</h4><p>Saat pertama kali motor dienergisasi, rekam arus puncak awal bintang, waktu saat arus mulai melandai stabil, lonjakan saat perpindahan ke Delta, serta keseimbangan arus tiga fasa. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_Y_start, I_Y_end, I_D_run: titik ukur arus fasa utama (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: ketidakseimbangan arus antar tiga fasa pada kondisi stabil Delta harus ≤ 5-10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: motor 37 kW (FLC = 69 A) menunjukkan arus tiga fasa stabil: L1 = 62 A, L2 = 64 A, L3 = 63 A (rata-rata 63 A). Deviasi maksimum = 1 A -&gt; ketidakseimbangan = 1 / 63 x 100% = 1,59% (sangat baik). Latihan: hitung persentase ketidakseimbangan arus apabila pembacaan stabil menunjukkan L1 = 94 A, L2 = 102 A, dan L3 = 98 A.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19C (Komisioning Beban: Pengukuran Arus Star, Transisi, dan Delta): Berfokus pada pengujian FAT/SAT, komisioning, dan troubleshooting; studi kasus desain terpadu dibahas di Bab 20. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menutup proses kalibrasi timer relay yang dibahas di Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur arus pada mode Delta menggunakan clamp meter rata-rata murah tanpa fitur max-hold untuk melihat puncak transisi.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis Gangguan Umum pada Starter DOL (Gejala &amp; Akar Masalah)</h3></summary>
  <p><strong>Catatan:</strong> Matriks troubleshooting cepat untuk gangguan paling sering di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengisolasi penyebab kontaktor bergetar (chattering), koil tidak menarik, atau relai sering trip.</p>
  <h4>Poin bahasan</h4><p>Kontaktor bergetar umumnya akibat tegangan kontrol di bawah 85% atau celah udara inti magnet kotor; trip berulang menandakan setelan beban lebih terlalu rendah, beban mekanik berat, atau kehilangan fasa. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Chattering: getaran bising inti magnet kontaktor. Shading coil: cincin tembaga penstabil fluks AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur cek: (1) Ukur tegangan A1-A2; (2) Ukur arus tiga fasa; (3) Periksa kondisi fisik ujung kontak dan suhu terminal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tegangan kontrol terukur di terminal koil 230 V AC turun ke 184 V AC (184 / 230 = 80,0% nominal, di bawah batas aman 85% = 195,5 V), menjelaskan mengapa kontaktor terus bergetar. Latihan: hitung batas tegangan minimum 85% untuk koil kontrol 110 V AC dan nyatakan apakah tegangan terukur 91 V AC menyebabkan risiko chattering.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19D (Diagnosis Gangguan Umum pada Starter DOL (Gejala &amp; Akar Masalah)): Berfokus pada pengujian FAT/SAT, komisioning, dan troubleshooting; studi kasus desain terpadu dibahas di Bab 20. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan pemeliharaan preventif pada seluruh instalasi DOL.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti kontaktor baru tanpa memeriksa penyebab tegangan drop pada transformator kontrol.</p>
  </details>
  <details>
  <summary><h3>E. Diagnosis Gangguan Spesifik pada Starter Star-Delta</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi motor terbalik arah saat Delta atau sekring putus di peralihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi kesalahan pengkabelan 6-core dan kegagalan kontaktor Delta/Bintang.</p>
  <h4>Poin bahasan</h4><p>Jika motor berputar halus di bintang namun langsung trip/berdengung keras saat pindah ke Delta, periksa urutan pasangan U2-V2-W2. Jika motor tidak mau pindah dari bintang, periksa kontak tunda timer dan NC interlock KM3. Sumber: <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK10103A3488&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB Manual Motor Starters, Contactors and Overload Relays (IEC 60947-4-1 &amp; Star-Delta)</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Gejala khas: (1) Trip saat Delta masuk; (2) Berhenti di bintang; (3) Bintang meledak saat start.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat dengan multimeter kontinuitas pada seluruh kontak bantu NC (21-22) di KM2 dan KM3 dalam kondisi listrik mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari riwayat 40 tiket gangguan Star-Delta di pabrik, 14 kasus (35%) akibat salah setel/kerusakan timer, 12 kasus (30%) akibat baut kendor/hotspot, 8 kasus (20%) akibat kontak aus, dan 6 kasus (15%) akibat beban mekanik. Latihan: hitung persentase masing-masing kategori bila dari 50 gangguan terdapat 18 kasus timer, 10 kasus kontak aus, dan sisanya baut kendor.</p>
  <h4>Batas Cakupan</h4><p>Subbab 19E (Diagnosis Gangguan Spesifik pada Starter Star-Delta): Berfokus pada pengujian FAT/SAT, komisioning, dan troubleshooting; studi kasus desain terpadu dibahas di Bab 20. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk mengerjakan studi kasus penuh di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda kehitaman atau bau hangus pada selungkup KM3 yang mengindikasikan kontak hampir mengelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Desain Terpadu: Starter Pompa 55 kW Star-Delta &amp; Konveyor 11 kW DOL</h2></summary>
<p><strong>Catatan:</strong> Contoh rekayasa end-to-end dari data pelat nama hingga daftar komponen (BOM) dan jadwal komisioning.</p>
  <details>
  <summary><h3>A. Profil Beban dan Analisis Jatuh Tegangan Sumber</h3></summary>
  <p><strong>Catatan:</strong> Data jaringan 400 V AC, trafo 630 kVA, u_k = 4%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan secara kuantitatif alasan pemilihan DOL untuk konveyor 11 kW dan Star-Delta untuk pompa 55 kW.</p>
  <h4>Poin bahasan</h4><p>Pada jaringan trafo 630 kVA (S_sc = 15.750 kVA), konveyor 11 kW diasut langsung (DOL) karena jatuh tegangannya kecil, sedangkan pompa 55 kW wajib memakai Star-Delta untuk menekan jatuh tegangan di bawah 5%. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Motor A: Konveyor 11 kW (FLC = 21,5 A). Motor B: Pompa 55 kW (FLC = 102 A, k_start = 7,2).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_start = sqrt(3) x V x I_start / 1.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pompa 55 kW jika diasut DOL menarik 7,2 x 102 = 734,4 A (S_start = 508,8 kVA), menimbulkan jatuh tegangan 508,8 / (15.750 + 508,8) = 3,13% (namun melebihi batas utilitas lokal 2% bila banyak motor). Dengan Star-Delta, arus turun ke 244,8 A (S_start = 169,6 kVA) -&gt; jatuh tegangan hanya 1,07%. Latihan: hitung arus asut dan jatuh tegangan (%) Star-Delta untuk pompa kedua berdaya 75 kW (FLC = 135 A, k_start = 7,0) pada trafo 630 kVA yang sama (S_sc = 15.750 kVA).</p>
  <h4>Batas Cakupan</h4><p>Subbab 20A (Profil Beban dan Analisis Jatuh Tegangan Sumber): Berfokus pada sintesis perhitungan dan BOM studi kasus pompa 55 kW Star-Delta serta konveyor 11 kW DOL dari Bab 1–19. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung rumus Bab 1C dan Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan metode starter tanpa menghitung dampak terhadap beban penerangan dan kontrol pada trafo yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Sizing Komponen Lengkap Motor A (Konveyor 11 kW DOL)</h3></summary>
  <p><strong>Catatan:</strong> Penentuan MPCB, kontaktor AC-3/AC-4, relai beban lebih, dan kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar komponen siap beli (BOM) lengkap untuk starter DOL 11 kW.</p>
  <h4>Poin bahasan</h4><p>Dengan mempertimbangkan faktor operasi normal konveyor dan suhu panel 50 C (k_T = 0,92), komponen dipilih untuk memenuhi koordinasi Tipe 2 IEC 60947-4-1. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>I_n = 21,5 A. Koordinasi Tipe 2. Suhu kabinet 50 C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontaktor ≥ 21,5 / 0,92 = 23,4 A -&gt; pilih 25 A atau 32 A AC-3. MPCB: 20-25 A. Kabel: 4 x 4 mm^2 (KHA ~28 A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: arus koreksi suhu untuk kontaktor konveyor 11 kW adalah 21,5 / 0,92 = 23,37 A (dipilih kontaktor standar 25 A AC-3 dengan margin +6,9% atau 32 A AC-3 untuk umur lebih panjang). Latihan: hitung arus koreksi kontaktor dan rekomendasi rating standar apabila daya konveyor dinaikkan menjadi 15 kW (FLC = 28 A) dengan k_T = 0,92.</p>
  <h4>Batas Cakupan</h4><p>Subbab 20B (Sizing Komponen Lengkap Motor A (Konveyor 11 kW DOL)): Berfokus pada sintesis perhitungan dan BOM studi kasus pompa 55 kW Star-Delta serta konveyor 11 kW DOL dari Bab 1–19. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Merangkum kaidah Bab 2, Bab 4, dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran kontaktor pas-pasan di 22 A tanpa memperhitungkan suhu lingkungan panel tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Sizing Komponen Lengkap Motor B (Pompa 55 kW Star-Delta)</h3></summary>
  <p><strong>Catatan:</strong> Penentuan MCCB, KM1, KM2, KM3, relai lokasi A, timer, dan 6 kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung seluruh parameter utama kit Star-Delta 55 kW sesuai standar pabrikan.</p>
  <h4>Poin bahasan</h4><p>Relai beban lebih ditempatkan di Lokasi A (bawah KM1) sehingga setelan arus = 0,58 x 102 = 59,2 A. Pada suhu panel 50 C (k_T = 0,92), kontaktor dikoreksi ke atas. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Motor B: 55 kW, 400/690 V, FLC = 102 A. Relai Lokasi A.</p>
  <h4>Rumus &amp; prosedur</h4><p>SCPD: MCCB 160 A (I_cu ≥ 36 kA). KM1/KM2 ≥ (0,58x102)/0,92 = 64,3 A -&gt; 65/80 A. KM3 ≥ (0,33x102)/0,92 = 36,6 A -&gt; 40/50 A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kabel cabang 6-core untuk pompa 55 kW masing-masing memikul 0,58 x 102 = 59,2 A, sehingga dua tarikan kabel 3 x 16 mm^2 Cu XLPE (KHA &gt; 75 A) memadai dengan margin +26,7%. Latihan: hitung ukuran minimum KM1/KM2, KM3, dan setelan relai beban lebih Lokasi A untuk pompa 90 kW (FLC = 162 A) pada suhu panel 50 C (k_T = 0,92).</p>
  <h4>Batas Cakupan</h4><p>Subbab 20C (Sizing Komponen Lengkap Motor B (Pompa 55 kW Star-Delta)): Berfokus pada sintesis perhitungan dan BOM studi kasus pompa 55 kW Star-Delta serta konveyor 11 kW DOL dari Bab 1–19. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menyatukan kaidah Bab 7, Bab 8, Bab 10, dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melupakan koreksi suhu kabinet dan hanya memakai ukuran katalog 40 C.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Panas Panel Gabungan, Ruang Kerja, dan Wireway</h3></summary>
  <p><strong>Catatan:</strong> Estimasi ukuran kotak dinding/berdiri bebas serta kipas pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan dimensi selungkup IP54 serta laju aliran udara kipas pendingin untuk gabungan kedua starter.</p>
  <h4>Poin bahasan</h4><p>Dengan menggabungkan rugi panas kedua starter ditambah rugi transformator kontrol CPT, perancang memastikan suhu internal tetap di bawah 50 C pada suhu ruang 35 C. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>P_DOL ~ 22 W. P_YD ~ 65 W. P_CPT ~ 18 W. Total P = 105 W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_fan = 3,1 x P_total / Delta_T (dengan margin filter 25%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: total rugi panas panel gabungan = 22 + 65 + 18 = 105 W. Untuk Delta_T = 15 K, aliran udara minimum Q_fan = 3,1 x 105 / 15 = 21,7 m^3/jam (setelah margin filter 25% = 27,1 m^3/jam; cukup kipas standar kecil 50 m^3/jam atau konveksi alami jika luas panel ≥ 1,3 m^2). Latihan: hitung aliran udara kipas minimum (termasuk margin filter 25%) apabila panel diperbesar menjadi 4 starter Star-Delta dan 4 starter DOL dengan total rugi panas 380 W pada Delta_T = 12 K.</p>
  <h4>Batas Cakupan</h4><p>Subbab 20D (Perhitungan Panas Panel Gabungan, Ruang Kerja, dan Wireway): Berfokus pada sintesis perhitungan dan BOM studi kasus pompa 55 kW Star-Delta serta konveyor 11 kW DOL dari Bab 1–19. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan tata letak dan disipasi termal Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang kedua starter di kotak sangat sempit tanpa menghitung akumulasi panas total.</p>
  </details>
  <details>
  <summary><h3>E. Rencana Komisioning, Estimasi Anggaran Komponen, dan Catatan Akhir</h3></summary>
  <p><strong>Catatan:</strong> Checklist verifikasi akhir sebelum serah terima ke operasi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun jadwal uji komisioning serta ringkasan verifikasi akhir proyek.</p>
  <h4>Poin bahasan</h4><p>Pengujian akhir meliputi megger test, dry-run kontrol dengan stopwatch (t_Y pompa = 8 s, t_p = 50 ms), pengukuran arus tiga fasa stabil, dan dokumentasi as-built lengkap. Sumber: <a href="https://download.se.com/doc/partida_combinada-catalogo-2009-en/partida_combinada-catalogo-2009-en.pdf">Schneider Electric TeSys Motor Starters — Type 1 &amp; Type 2 Coordination Catalogue</a>.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi uji total = megger (20 menit) + dry-run (25 menit) + uji beban (45 menit) + dokumen (30 menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total waktu komisioning gabungan kedua starter = 120 menit (2,0 jam).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: estimasi anggaran komponen utama proyek (DOL 11 kW Rp4.500.000 + Star-Delta 55 kW Rp21.500.000 + panel IP54 &amp; aksesori Rp9.000.000) total = Rp35.000.000, sehingga biaya pengujian komisioning Rp2.800.000 setara 8,0% nilai panel. Latihan: hitung persentase biaya pengujian terhadap total nilai panel apabila proyek menambah 1 unit Star-Delta 55 kW lagi (total komponen naik Rp21.500.000) dan biaya komisioning bertambah Rp1.200.000.</p>
  <h4>Batas Cakupan</h4><p>Subbab 20E (Rencana Komisioning, Estimasi Anggaran Komponen, dan Catatan Akhir): Berfokus pada sintesis perhitungan dan BOM studi kasus pompa 55 kW Star-Delta serta konveyor 11 kW DOL dari Bab 1–19. TIDAK membahas soft starter (dibahas di Buku 03, rumpun Instalasi Industri dan Pusat Kendali Motor).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 02 dan siap dilanjutkan ke Buku 03 (Soft Starter / VFD).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan panel ke tim produksi tanpa lembar pencatatan nilai tahanan isolasi awal dan setelan dial relai beban lebih.</p>
  </details>
</details>
