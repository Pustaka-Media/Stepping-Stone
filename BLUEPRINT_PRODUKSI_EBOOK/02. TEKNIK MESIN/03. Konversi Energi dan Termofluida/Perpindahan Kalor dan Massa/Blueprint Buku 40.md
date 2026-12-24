<h1>Mendidih dan Mengembun: Boiling dan Kondensasi</h1>

<h2>Daftar Bab Buku 40</h2>

<p><strong>Batas Cakupan:</strong> Buku 40 membahas perpindahan kalor perubahan fasa meliputi mekanisme dan rezim pendidihan kolam (kurva Nukiyama, ONB, nucleate boiling, CHF Zuber, transition boiling, Leidenfrost, dan film boiling Bromley), pengantar flow boiling dalam pipa, peningkatan permukaan serta fouling, aplikasi ketel uap dan pendinginan elektronik, serta kondensasi filmwise dan dropwise, pengaruh gas tak terkondensasi, teori film Nusselt pada pelat vertikal, rezim gelombang Kutateladze dan turbulen Labuntsov, bank tabung horizontal, kondensasi internal pipa Chato, dan pengantar perpindahan massa campuran uap-gas. Konveksi satu fasa tetap pada Buku 39, radiasi termal dibahas pada Buku 41, dan penukar panas LMTD/NTU dibahas pada Buku 42.</p>

<details>
<summary><h2>Bab 1: Dasar Perpindahan Kalor Perubahan Fasa</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini menjelaskan mengapa pendidihan dan kondensasi mampu menghasilkan koefisien perpindahan kalor jauh lebih tinggi daripada konveksi satu fasa.</p>

  <details>
  <summary><h3>A. Konveksi satu fasa vs perpindahan kalor dua fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme pertukaran energi pada fluida tanpa perubahan fasa dari proses pendidihan dan kondensasi yang melibatkan kalor laten (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran kalor sensibel (c_p dT) dibanding kalor laten penguapan (h_fg).</li>
    <li>Rentang orde besar koefisien konveksi h untuk gas, cairan satu fasa, dan perubahan fasa.</li>
    <li>Keuntungan proses isotermal pada temperatur saturasi T_sat.</li>
    <li>Aplikasi utama di ketel uap, kondensor pembangkit, evaporator refrigerasi, dan pendingin elektronik.</li>
    <li>Tantangan tambahan: tegangan permukaan, pembentukan gelembung, dan ketahanan fluks kritis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perpindahan kalor dua fasa memanfaatkan kalor laten h_fg sehingga fluks kalor sangat besar dapat ditransfer dengan selisih temperatur permukaan terhadap fluida (delta T) yang relatif kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju kalor dasar: q = h A_s (T_s - T_sat) = m_dot * h_fg (pada keadaan jenuh).</p>
  <ul>
    <li>Tentukan tekanan operasi sistem untuk membaca nilai h_fg dan T_sat dari tabel uap.</li>
    <li>Bandingkan laju kalor sensibel pemanasan awal terhadap kalor laten perubahan fasa.</li>
    <li>Pilih korelasi dua fasa sesuai apakah fluida mendidih atau mengembun.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Air mendidih pada 1 atm (h_fg = 2257 kJ/kg) dengan laju perpindahan kalor q = 22,57 kW. Hitung laju massa uap m_dot yang dihasilkan. Kunci jawaban: m_dot = q / h_fg = 22,57 / 2257 = 0,010 kg/s (10 g/s).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar perbandingan fasa tunggal dan fasa ganda tanpa menurunkan korelasi Nusselt konveksi satu fasa (Buku 39).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari konveksi satu fasa Buku 39 menuju mekanisme boiling (Bab 2-9) dan kondensasi (Bab 10-16).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kapasitas kalor sensibel c_p (T_out - T_in) saat menghitung kebutuhan kalor penguapan tanpa menambahkan suku m_dot * h_fg.</p>
  </details>

  <details>
  <summary><h3>B. Diagram fasa, tekanan jenuh, dan superheat dinding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan temperatur saturasi T_sat(P), panas berlebih dinding (excess temperature) delta T_e, serta beda temperatur kondensasi (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara tekanan operasi P dan temperatur jenuh T_sat.</li>
    <li>Definisi excess temperature delta T_e = T_s - T_sat pada proses pendidihan.</li>
    <li>Definisi subcooling permukaan (T_sat - T_s) pada proses kondensasi.</li>
    <li>Perbedaan cairan subcooled (T_inf < T_sat) dari cairan jenuh (T_inf = T_sat).</li>
    <li>Pengaruh kenaikan tekanan terhadap penurunan kalor laten h_fg.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya dorong perpindahan kalor perubahan fasa dinyatakan sebagai selisih antara temperatur permukaan padat T_s dan temperatur jenuh fluida T_sat pada tekanan lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Boiling: delta T_e = T_s - T_sat > 0. Kondensasi: delta T_c = T_sat - T_s > 0.</p>
  <ul>
    <li>Baca tekanan absolut sistem (bukan tekanan gauge).</li>
    <li>Ambil T_sat, h_fg, rho_l, rho_v pada tekanan tersebut.</li>
    <li>Hitung delta T_e = T_s - T_sat atau delta T_c = T_sat - T_s.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Air pada tekanan 1 atm memiliki T_sat = 100 C. Jika dinding panci bersuhu T_s = 112 C, berapa excess temperature delta T_e? Kunci jawaban: delta T_e = 112 - 100 = 12 C (atau 12 K).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada tekanan konstan selama proses perubahan fasa lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumbu mendatar kurva pendidihan Nukiyama pada Bab 2 dan persamaan film kondensasi pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung delta T dengan temperatur bulk air dingin (T_inf) alih-alih T_sat saat mengevaluasi korelasi pool boiling jenuh.</p>
  </details>

  <details>
  <summary><h3>C. Sifat fisik penting: rho_l, rho_v, sigma, dan mu_l</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali sifat termofisika utama cairan jenuh dan uap jenuh serta suhu evaluasi film dalam korelasi perubahan fasa (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan massa jenis cair dan uap (rho_l - rho_v) sebagai penggerak gaya apung.</li>
    <li>Peran tegangan permukaan sigma dalam menahan gelembung dan menentukan ukuran lepas gelembung.</li>
    <li>Viskositas cairan mu_l dan konduktivitas termal k_l pada lapisan batas dekat dinding.</li>
    <li>Bilangan Prandtl cairan Pr_l dan panas jenis cairan c_p,l.</li>
    <li>Aturan suhu evaluasi sifat: T_sat untuk boiling dan T_f = (T_s + T_sat)/2 untuk film kondensasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi pendidihan dan kondensasi sangat peka terhadap rasio massa jenis uap-cair dan tegangan permukaan sehingga pemilihan suhu evaluasi sifat wajib tepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Temperatur film kondensasi: T_f = (T_s + T_sat) / 2. Kalor laten terkoreksi: h_fg' = h_fg + 0,68 c_p,l (T_sat - T_s).</p>
  <ul>
    <li>Daftar tekanan absolut dan temperatur permukaan T_s.</li>
    <li>Tentukan apakah rumus memakai T_sat atau T_f.</li>
    <li>Salin seluruh sifat dalam satuan SI konsisten (kg/m^3, N/m, Pa s, W/m K, J/kg).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada kondensasi uap air T_sat = 100 C di atas dinding T_s = 80 C, pada suhu berapa sifat cairan (mu_l, k_l, rho_l) harus dibaca? Kunci jawaban: Pada T_f = (80 + 100) / 2 = 90 C (sedangkan rho_v dan h_fg pada T_sat = 100 C).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk fluida murni komponen tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan input sifat fisik bagi Rohsenow (Bab 4), Zuber (Bab 5), dan Nusselt (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi seluruh sifat cairan pada suhu dinding dingin T_s atau seluruhnya pada T_sat saat kondensasi.</p>
  </details>

  <details>
  <summary><h3>D. Energi antarmuka, tegangan permukaan, dan pembasahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan sudut kontak theta terhadap kemampuan fluida membasahi dinding padat (hydrophilic vs hydrophobic) dan dampaknya pada fasa dua (Welty et al., 2019, Bab 21).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan keseimbangan Young antara tiga tegangan antarmuka.</li>
    <li>Permukaan hidrofilik (sudut kontak kecil) memudahkan cairan kembali membasahi permukaan saat boiling.</li>
    <li>Permukaan hidrofobik (sudut kontak besar) mendorong pembentukan tetesan pada dropwise condensation.</li>
    <li>Perbedaan tekanan kapiler Laplace delta P = 2 sigma / r di dalam gelembung bola.</li>
    <li>Hubungan radius rongga nukleasi minimum terhadap superheat dinding.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterbasahan permukaan menentukan dua hal berlawanan: pada boiling permukaan yang mudah basah menunda dry-out, sedangkan pada kondensasi permukaan penolak air mempercepat lepasnya tetesan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum Young: sigma_sv = sigma_sl + sigma_lv cos(theta). Tekanan Laplace gelembung: P_v - P_l = 2 sigma / r.</p>
  <ul>
    <li>Ukur atau identifikasi sudut kontak pasangan fluida dan material padat.</li>
    <li>Evaluasi perbedaan tekanan kapiler memakai radius rongga aktif.</li>
    <li>Kaitkan keterbasahan dengan target operasi (boiling vs kondensasi).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Gelembung uap berjari-jari r = 0,05 mm (5e-5 m) berada di dalam air pada 100 C (sigma = 0,0589 N/m). Hitung kelebihan tekanan uap di dalam gelembung. Kunci jawaban: delta P = 2 * 0,0589 / 5e-5 = 2356 Pa (2,36 kPa).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar fisika antarmuka untuk permukaan ideal halus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mekanisme nukleasi gelembung (Bab 3) dan perbedaan filmwise vs dropwise (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sifat permukaan yang ideal untuk dropwise condensation juga otomatis optimal untuk mencapai CHF tertinggi pada boiling.</p>
  </details>

  <details>
  <summary><h3>E. Latihan satuan dan bilangan tak berdimensi dua fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi satuan SI dan menghitung bilangan Jakob (Ja) serta panjang kapiler pada sistem air 1 atm (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi bilangan Jakob Ja = c_p,l delta T / h_fg (rasio kalor sensibel terhadap kalor laten).</li>
    <li>Definisi panjang kapiler l_c = sqrt(sigma / (g (rho_l - rho_v))).</li>
    <li>Konversi umum kJ/kg ke J/kg sebelum dibagi W/m^2 atau J/kg K.</li>
    <li>Makna fisik Ja << 1 pada mayoritas aplikasi uap air industri.</li>
    <li>Daftar periksa satuan sebelum memasukkan angka ke korelasi empiris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Jakob dan panjang kapiler membandingkan gaya termal dan gaya permukaan terhadap energi laten dan gaya apung dalam semua sistem dua fasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ja = c_p,l delta T / h_fg; l_c = sqrt(sigma / (g (rho_l - rho_v))).</p>
  <ul>
    <li>Konversi semua besaran energi ke Joule (J), bukan kiloJoule (kJ).</li>
    <li>Evaluasi Ja dan periksa nilainya biasanya kecil (0,005 sampai 0,1).</li>
    <li>Evaluasi panjang kapiler l_c dalam satuan meter.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Air pada 1 atm memiliki c_p,l = 4217 J/kg K, h_fg = 2257 kJ/kg, sigma = 0,0589 N/m, rho_l = 958 kg/m^3, rho_v = 0,6 kg/m^3, dan delta T = 10 K. Hitung Ja dan l_c. Kunci jawaban: Ja = (4217*10)/2257000 = 0,0187; l_c = sqrt(0,0589 / (9,81 * 957,4)) = 0,00250 m (2,50 mm).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk fluida murni jenuh pada kondisi atmosfer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan cek satuan wajib sepanjang seluruh bab korelasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan h_fg dalam kJ/kg sementara c_p dalam J/kg K sehingga nilai Ja meleset 1000 kali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kurva Pendidihan Nukiyama dan Rezim Boiling</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan seluruh empat rezim pool boiling dari konveksi bebas hingga film boiling beserta perbedaan kendali fluks kalor vs kendali temperatur.</p>

  <details>
  <summary><h3>A. Empat rezim utama pada kurva Nukiyama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi keempat rezim pendidihan kolam (pool boiling) berdasarkan rentang excess temperature delta T_e untuk air pada 1 atm (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rezim I: Konveksi bebas (delta T_e <= 5 C) tanpa pembentukan gelembung.</li>
    <li>Rezim II: Nucleate boiling (5 C < delta T_e <= 30 C) dengan pertumbuhan gelembung aktif.</li>
    <li>Rezim III: Transition boiling (30 C < delta T_e <= 120 C) tidak stabil karena selimut uap parsial.</li>
    <li>Rezim IV: Film boiling (delta T_e > 120 C) diselimuti lapisan uap tipis kontinu.</li>
    <li>Bentuk kurva log-log fluks kalor q'' terhadap delta T_e.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva Nukiyama memetakan perilaku perpindahan kalor pendidihan kolam dari fluks kecil hingga titik maksimum (CHF), penurunan transisi, dan pemulihan film boiling akibat radiasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan rezim air 1 atm: Bebas (<5 C) -> Nukleat (5-30 C) -> Transisi (30-120 C) -> Film (>120 C).</p>
  <ul>
    <li>Hitung delta T_e = T_s - T_sat.</li>
    <li>Cocokkan dengan batas suhu titik ONB, CHF, dan Leidenfrost.</li>
    <li>Pilih model perpindahan kalor yang sesuai rezim aktif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah pemanas tercelup dalam air 1 atm memiliki suhu permukaan T_s = 118 C. Dalam rezim apa pendidihan berlangsung? Kunci jawaban: delta T_e = 118 - 100 = 18 C, berada di rezim Nucleate Boiling (5-30 C).</p>

  <h4>Batas Cakupan</h4>
  <p>Rentang suhu acuan berlaku khusus air pada tekanan 1 atm; fluida refrigeran atau tekanan tinggi memiliki batas berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan besar yang menghubungkan Bab 3-4 (nukleat), Bab 5 (CHF), dan Bab 6 (transisi dan film).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kenaikan suhu permukaan selalu memperbesar fluks kalor; pada rezim transisi fluks justru turun drastis.</p>
  </details>

  <details>
  <summary><h3>B. Titik kunci: ONB, CHF, dan Leidenfrost</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan makna fisik titik awal pendidihan nukleat (ONB), fluks kalor kritis (CHF), dan titik Leidenfrost (minimum film boiling) (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik A (ONB): onset of nucleate boiling ketika gelembung pertama muncul di rongga aktif.</li>
    <li>Titik C (CHF): puncak fluks kalor maksimum sekitar 1 MW/m^2 pada air 1 atm.</li>
    <li>Titik D (Leidenfrost): fluks kalor minimum tempat lapisan uap kontinu mulai stabil.</li>
    <li>Hubungan efek tetesan air menari di atas wajan sangat panas dengan titik Leidenfrost.</li>
    <li>Pentingnya merancang boiler di bawah batas CHF dengan margin aman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga titik batas kurva Nukiyama menentukan jendela operasi aman dan ekonomis bagi setiap peralatan pendidihan industri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk air 1 atm pada permukaan datar: q''_max (CHF) sekitar 1,0-1,3 MW/m^2 pada delta T_e sekitar 30 C.</p>
  <ul>
    <li>Identifikasi apakah sistem bekerja di sisi kiri puncak CHF (aman) atau melewati titik kritis.</li>
    <li>Evaluasi suhu permukaan terhadap batas titik Leidenfrost bila terjadi kondisi abnormal.</li>
    <li>Catat margin fluks kalor terhadap q''_max.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa tetesan air di atas pelat baja 250 C bertahan jauh lebih lama daripada di atas pelat 120 C? Kunci jawaban: Pada 250 C (delta T_e = 150 C > titik Leidenfrost) terbentuk lapisan uap tipis yang mengisolasi tetesan dari pelat, sedangkan pada 120 C berlangsung nucleate boiling cepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai numerik contoh khusus air murni tekanan atmosfer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembahasan khusus CHF (Bab 5) dan Leidenfrost (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap titik Leidenfrost sama dengan titik CHF padahal letaknya berada di lembah minimum setelah rezim transisi.</p>
  </details>

  <details>
  <summary><h3>C. Kendali fluks kalor vs kendali temperatur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perilaku sistem pendidihan saat dikendalikan oleh sumber fluks kalor konstan (elemen listrik/reaktor nuklir) dibanding sumber temperatur konstan (uap kondensasi) (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kendali fluks konstan: melampaui CHF menyebabkan lonjakan mendadak ke suhu sangat tinggi (burnout).</li>
    <li>Pada kendali temperatur konstan: seluruh kurva termasuk rezim transisi dapat dicapai dengan stabil.</li>
    <li>Fenomena histeresis saat menurunkan fluks kalor dari rezim film kembali ke nukleat.</li>
    <li>Mengapa titik burnout menjadi bahaya terbesar pada elemen pemanas listrik dan bahan bakar nuklir.</li>
    <li>Contoh praktis reboiler pemanas uap vs ketel listrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cara kita memasok kalor menentukan apakah melewati puncak CHF hanya menurunkan fluks atau memicu kerusakan leleh permukaan secara seketika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat bahaya burnout: q''_supplied > q''_CHF pada pemanas fluks terkendali.</p>
  <ul>
    <li>Identifikasi jenis batas termal peralatan (fluks terkendali atau suhu terkendali).</li>
    <li>Jika fluks terkendali, terapkan margin aman minimal 20-30 persen di bawah q''_CHF.</li>
    <li>Pantau indikasi lonjakan suhu dinding mendadak sebagai tanda awal dry-out.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Kawat pemanas listrik nichrome (titik leleh ~1400 C) berada di air 1 atm pada kondisi CHF 1,1 MW/m^2. Bila daya listrik dinaikkan sedikit ke 1,2 MW/m^2, apa yang terjadi? Kunci jawaban: Sistem melompat melintasi rezim transisi ke film boiling di mana delta T_e > 1000 C, menyebabkan kawat meleleh (burnout).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perilaku kualitatif perpindahan titik kerja di atas kurva Nukiyama.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat krusial pada keselamatan boiler dan reaktor nuklir di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengoperasikan pemanas listrik fluks konstan pada daerah lereng negatif rezim transisi.</p>
  </details>

  <details>
  <summary><h3>D. Pendidihan subcooled vs pendidihan jenuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kondisi ketika gelembung terbentuk di dinding panas lalu menyusut di air dingin (subcooled) dibanding gelembung yang naik hingga permukaan bebas (saturated) (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat subcooled boiling: T_bulk < T_sat tetapi T_s > T_sat.</li>
    <li>Fenomena suara mendesis sebelum air di panci benar-benar mendidih penuh.</li>
    <li>Efek pengadukan lokal kuat akibat kolaps gelembung (peningkatan h).</li>
    <li>Syarat saturated boiling: T_bulk = T_sat sehingga gelembung bertahan mencapai permukaan.</li>
    <li>Peran derajat subcooling dalam sedikit menaikkan batas CHF.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tahap awal pemanasan, pendidihan sudah dapat terjadi tepat di dinding panas walaupun suhu rata-rata cairan di tengah tangki belum mencapai titik didih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Derajat subcooling: delta T_sub = T_sat - T_bulk.</p>
  <ul>
    <li>Bandingkan T_s terhadap T_sat untuk mengetahui ada tidaknya nukleasi dinding.</li>
    <li>Bandingkan T_bulk terhadap T_sat untuk membedakan subcooled vs jenuh.</li>
    <li>Catat tambahan beban kalor sensibel bila cairan masih subcooled.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Air di dasar ketel bertekanan 1 atm bersuhu dinding 108 C sementara suhu cairan di bagian atas masih 75 C. Jenis pendidihan apa yang terjadi? Kunci jawaban: Subcooled nucleate boiling (delta T_e = 8 C dan delta T_sub = 25 C).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya konsep kualitatif pembeda subcooled dan jenuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari proses pemanasan awal evaporator dan pendinginan mesin otomotif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tidak mungkin ada gelembung uap sama sekali sebelum termometer air tengah menunjukkan tepat 100 C.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memetakan titik operasi di kurva Nukiyama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rezim pendidihan, risiko burnout, dan perkiraan orde fluks kalor untuk beberapa skenario operasi air 1 atm (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: T_s = 103 C (konveksi bebas).</li>
    <li>Kasus 2: T_s = 115 C (nucleate boiling aktif).</li>
    <li>Kasus 3: T_s = 180 C dengan pemanas uap (transition boiling).</li>
    <li>Kasus 4: T_s = 400 C (film boiling).</li>
    <li>Verifikasi apakah pemanas terkendali suhu atau fluks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penempatan cepat satu pasangan kondisi (T_s, P, q'') pada peta Nukiyama menghindari kesalahan pemilihan korelasi di seluruh tahap perancangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi selalu dimulai dari delta T_e = T_s - T_sat(P).</p>
  <ul>
    <li>Hitung delta T_e terlebih dahulu.</li>
    <li>Identifikasi rezim pada kurva Nukiyama.</li>
    <li>Tentukan apakah suhu dinding harus diturunkan atau dinaikkan untuk mencapai target fluks.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dinding baja bersuhu T_s = 150 C memanaskan air jenuh 1 atm melalui oli panas (kendali suhu). Di rezim mana ia bekerja dan apa risikonya bila suhu oli dinaikkan menjadi 200 C? Kunci jawaban: Pada delta T_e = 50 C (transition boiling), menaikkan suhu dinding ke 200 C justru menurunkan fluks kalor karena selimut uap makin menutupi permukaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus fluida air murni tekanan atmosfer.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi sebelum masuk ke detail mekanisme gelembung di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Rohsenow (khusus nucleate boiling) untuk kasus delta T_e = 100 C.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme Gelembung dan Nukleasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan fisika skala mikro terbentuknya, tumbuhnya, dan lepasnya gelembung uap dari permukaan padat panas.</p>

  <details>
  <summary><h3>A. Nukleasi homogen vs nukleasi heterogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pendidihan nyata selalu dimulai pada rongga mikro dinding (heterogen) dengan superheat jauh lebih kecil dibanding di tengah cairan murni (homogen) (Welty et al., 2019, Bab 21).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi bebas tinggi yang dibutuhkan untuk membentuk embrio gelembung di cairan murni.</li>
    <li>Peran celah mikroskopik dan udara terjebak sebagai bibit nukleasi.</li>
    <li>Alasan air bersih dalam wadah kaca sangat halus bisa mengalami superheating mendadak.</li>
    <li>Pengaruh kekasaran permukaan terhadap penurunan superheat ONB.</li>
    <li>Kaitan dengan peningkatan kerapatan situs nukleasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rongga mikro pada permukaan logam menjebak kantong uap atau gas kecil sehingga gelembung baru dapat tumbuh hanya pada excess temperature beberapa derajat saja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Radius kritis embrio gelembung uap: r_c = 2 sigma T_sat / (rho_v h_fg delta T_e).</p>
  <ul>
    <li>Evaluasi sifat pada T_sat dalam satuan Kelvin.</li>
    <li>Hitung radius kritis r_c dalam meter.</li>
    <li>Bandingkan r_c dengan ukuran kekasaran mikro dinding.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk air 1 atm (sigma = 0,0589 N/m, T_sat = 373 K, rho_v = 0,6 kg/m^3, h_fg = 2,257e6 J/kg) dengan delta T_e = 10 K, hitung radius rongga kritis r_c. Kunci jawaban: r_c = (2*0,0589*373) / (0,6*2,257e6*10) = 3,24e-6 m (3,24 mikrometer).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan Clausius-Clapeyron linier untuk delta T_e kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal pengaruh konstanta permukaan C_s,f pada korelasi Rohsenow (Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap permukaan paling licin mengilap justru paling cepat mendidih; kenyataannya permukaan halus menunda nukleasi.</p>
  </details>

  <details>
  <summary><h3>B. Siklus pertumbuhan dan lepasnya gelembung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan tahapan satu siklus hidup gelembung: penungguan (waiting), pertumbuhan (growth), pelepasan (departure), dan pengisian cairan dingin (rewetting) (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap waiting: cairan di sekitar rongga memanas kembali hingga melewati batas nukleasi.</li>
    <li>Tahap growth: penguapan lapisan tipis cairan (microlayer) di dasar gelembung.</li>
    <li>Tahap departure: gaya apung mengatasi tegangan permukaan penahan.</li>
    <li>Tahap rewetting: cairan dingin menyapu tempat bekas gelembung dan memicu transfer kalor sangat tinggi.</li>
    <li>Alasan konveksi lokal oleh gerak gelembung jauh melebihi konveksi bebas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju perpindahan kalor tinggi pada nucleate boiling terutama digerakkan oleh pengadukan lokal hebat saat gelembung lepas dan cairan dingin menyapu kembali permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keseimbangan gaya lepas: gaya apung (rho_l - rho_v) g V_b seimbang dengan gaya tegangan permukaan.</p>
  <ul>
    <li>Lacak urutan empat tahap siklus gelembung.</li>
    <li>Tandai peran lapisan microlayer tipis di dasar gelembung.</li>
    <li>Periksa apakah frekuensi lepas gelembung didukung oleh aliran cairan pengisi kembali.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika gravitasi ditiadakan (lingkungan mikrogravitasi luar angkasa), apa yang terjadi pada pelepasan gelembung? Kunci jawaban: Gaya apung hilang sehingga gelembung tidak mau lepas, cepat menyatu membentuk selimut uap isolasi, dan CHF turun drastis.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fisika kualitatif siklus gelembung tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari alasan mengapa parameter gravitasi g dan tegangan permukaan sigma hadir pada persamaan Rohsenow Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sebagian besar panas pada nucleate boiling langsung dibawa pergi sebagai uap panas di dalam gelembung saja.</p>
  </details>

  <details>
  <summary><h3>C. Diameter lepas gelembung Fritz</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir ukuran tipikal gelembung saat terlepas dari permukaan horizontal menggunakan korelasi Fritz (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran sudut kontak theta (dalam derajat) pada korelasi Fritz.</li>
    <li>Ketergantungan diameter terhadap panjang kapiler sqrt(sigma / (g (rho_l - rho_v))).</li>
    <li>Mengapa gelembung di air bertekanan tinggi jauh lebih kecil daripada pada 1 atm.</li>
    <li>Keterbatasan akurasi untuk cairan dengan sudut kontak sangat kecil atau sangat besar.</li>
    <li>Estimasi jumlah gelembung per detik dari laju kalor total.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi Fritz memberikan taksiran ukuran karakteristik gelembung yang lepas dengan menyeimbangkan gaya apung terhadap gaya tegangan permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>D_b = 0,0208 * theta_deg * sqrt( sigma / (g (rho_l - rho_v)) ).</p>
  <ul>
    <li>Pastikan sudut kontak dalam derajat (bukan radian).</li>
    <li>Hitung panjang kapiler dalam meter.</li>
    <li>Kalikan dengan 0,0208 * theta_deg.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk air 1 atm dengan panjang kapiler l_c = 2,50 mm dan sudut kontak theta_deg = 45 derajat, hitung diameter lepas gelembung Fritz D_b. Kunci jawaban: D_b = 0,0208 * 45 * 2,50 = 2,34 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pendidihan gelembung terisolasi di pelat horizontal datar.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk mengestimasi kerapatan gelembung dan membandingkan diameter antar fluida.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sudut kontak theta dalam radian ke koefisien empiris 0,0208 yang dirancang khusus untuk satuan derajat.</p>
  </details>

  <details>
  <summary><h3>D. Gelembung terisolasi vs kolom dan jet uap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sub-rezim gelembung terisolasi (flux rendah) dari sub-rezim jet dan kolom uap (flux tinggi) di dalam nucleate boiling (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sub-rezim A (gelembung terisolasi): gelembung jarang saling menyentuh.</li>
    <li>Sub-rezim B (jet dan kolom): laju pembentukan sangat cepat sehingga gelembung menyatu menjadi kolom uap kontinu.</li>
    <li>Perubahan kemiringan kurva Nukiyama saat berpindah dari gelembung terisolasi ke jet.</li>
    <li>Transisi menuju ketidakstabilan hidrodinamik ketika laju uap ke atas menghalangi cairan turun.</li>
    <li>Kaitan langsung dengan timbulnya titik CHF (Bab 5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin tinggi fluks kalor, semakin banyak situs nukleasi aktif hingga akhirnya uap naik berbentuk kolom rapat yang mulai menyulitkan cairan dingin mencapai dinding.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Transisi terjadi ketika jarak antar situs aktif mendekati diameter gelembung lepas.</p>
  <ul>
    <li>Amati visual apakah gelembung terpisah atau sudah menyatu menjadi kolom.</li>
    <li>Tandai lonjakan cepat laju uap superfisial saat mendekati puncak kurva.</li>
    <li>Siapkan evaluasi batas CHF bila memasuki rezim kolom uap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa menaikkan fluks kalor terlalu rapat pada kolom uap akhirnya memicu penurunan perpindahan kalor (CHF)? Kunci jawaban: Terjadi kemacetan hidrodinamik (counter-current flow limit) di mana semburan uap ke atas memutus pasokan cairan dingin yang seharusnya membasahi permukaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Deskripsi kualitatif sub-rezim dalam nucleate boiling.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Bab 3 menuju penurunan model CHF Zuber di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap gelembung tetap tumbuh terpisah rapi hingga tepat sesaat sebelum mencapai titik burnout.</p>
  </details>

  <details>
  <summary><h3>E. Latihan estimasi laju pembentukan gelembung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi perkiraan gelembung yang lepas per detik dari suatu permukaan pemanas kecil berdasarkan laju kalor dan ukuran gelembung (Welty et al., 2019, Bab 21).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung volume satu gelembung bola V_b = (pi/6) D_b^3.</li>
    <li>Menghitung massa uap satu gelembung m_b = rho_v * V_b.</li>
    <li>Menghitung energi laten per gelembung E_b = m_b * h_fg.</li>
    <li>Membagi daya kalor total q dengan E_b untuk estimasi batas atas laju gelembung.</li>
    <li>Catatan porsi panas yang berpindah lewat konveksi cairan pengisi ulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi laju pelepasan gelembung memberikan gambaran skala fisik proses penguapan di atas permukaan pemanas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>N_dot = q / (rho_v * (pi/6) D_b^3 * h_fg) (batas atas bila seluruh kalor langsung menjadi uap).</p>
  <ul>
    <li>Konversi diameter gelembung ke meter.</li>
    <li>Hitung volume bola lalu kalikan rho_v dan h_fg.</li>
    <li>Bagi daya kalor q (Watt) dengan energi satu gelembung (Joule).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pelat memindahkan kalor q = 100 W pada air 1 atm (rho_v = 0,6 kg/m^3, h_fg = 2,257e6 J/kg) dengan D_b = 2,5 mm. Hitung estimasi batas atas jumlah gelembung per detik. Kunci jawaban: V_b = 8,18e-9 m^3; E_b = 0,6 * 8,18e-9 * 2,257e6 = 0,0111 J; N_dot ≈ 100 / 0,0111 ≈ 9.000 gelembung/detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi batas atas untuk intuisi skala mikro.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup analisis gelembung sebelum beralih ke korelasi kuantitatif Rohsenow di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai massa jenis cairan rho_l alih-alih massa jenis uap rho_v saat menghitung massa isi gelembung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Korelasi Nucleate Pool Boiling (Rohsenow)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan korelasi klasik Rohsenow untuk menghitung fluks kalor atau excess temperature pada pendidihan kolam nukleat.</p>

  <details>
  <summary><h3>A. Bentuk baku persamaan Rohsenow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan dan menafsirkan setiap suku serta pangkat dalam korelasi pool boiling nukleat Rohsenow (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan kuat q'' terhadap pangkat tiga excess temperature (delta T_e^3).</li>
    <li>Peran konstanta kombinasi permukaan-fluida C_s,f.</li>
    <li>Peran eksponen Prandtl n (n = 1,0 untuk air; n = 1,7 untuk mayoritas fluida lain).</li>
    <li>Faktor hidrodinamik g(rho_l - rho_v) / sigma.</li>
    <li>Akurasi tipikal Rohsenow (galat sekitar plus minus 100 persen untuk q'' atau plus minus 25 persen untuk delta T_e).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi Rohsenow menghubungkan fluks kalor pendidihan nukleat dengan kelebihan temperatur dinding melalui kombinasi sifat fluida, gravitasi, dan koefisien interaksi permukaan C_s,f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q''_s = mu_l h_fg [ g (rho_l - rho_v) / sigma ]^(1/2) [ c_p,l delta T_e / (C_s,f h_fg Pr_l^n) ]^3.</p>
  <ul>
    <li>Pastikan kondisi berada di rezim nucleate boiling.</li>
    <li>Evaluasi seluruh sifat cairan dan uap pada T_sat.</li>
    <li>Pilih nilai C_s,f dan n sesuai pasangan fluida-permukaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika excess temperature delta T_e dinaikkan dua kali lipat di dalam rezim nucleate boiling, berapa kali lipat fluks kalor q'' meningkat menurut Rohsenow? Kunci jawaban: Karena berpangkat tiga, 2^3 = 8 kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku hanya pada rezim nucleate pool boiling jenuh untuk permukaan bersih.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi korelasi kuantitatif utama dalam perancangan evaporator dan ketel listrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan eksponen n = 1,7 untuk air atau sebaliknya n = 1,0 untuk fluida refrigeran/organik.</p>
  </details>

  <details>
  <summary><h3>B. Memilih nilai C_s,f dan eksponen Prandtl n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami sensitivitas ekstrem hasil perhitungan Rohsenow terhadap nilai C_s,f (karena berpangkat -3) dan kondisi kekasaran permukaan (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai acuan air pada tembaga terpoles: C_s,f = 0,013.</li>
    <li>Nilai acuan air pada baja tahan karat (stainless steel) tergosok mekanis: C_s,f = 0,0133.</li>
    <li>Nilai acuan air pada kuningan: C_s,f = 0,006.</li>
    <li>Pengaruh oksidasi, kerak mineral (fouling), dan proses pemesinan terhadap C_s,f.</li>
    <li>Sensitivitas pangkat tiga: perubahan 20 persen di C_s,f mengubah q'' hampir dua kali lipat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta C_s,f merangkum interaksi mikroskopik antara fluida dan kekasaran dinding padat sehingga harus diambil secara cermat dari tabel empiris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio sensitivitas: q''_2 / q''_1 = (C_sf,1 / C_sf,2)^3.</p>
  <ul>
    <li>Identifikasi jenis material dan kondisi penyelesaian permukaan pemanas.</li>
    <li>Cari nilai C_s,f untuk pasangan fluida-logam yang cocok.</li>
    <li>Periksa apakah n = 1,0 (air) atau n = 1,7 (fluida lain).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Permukaan tembaga (C_s,f = 0,013) diganti dengan kuningan (C_s,f = 0,006) pada delta T_e yang sama. Berapa rasio fluks kalor menurut Rohsenow? Kunci jawaban: (0,013 / 0,006)^3 = (2,167)^3 = 10,2 kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai acuan bersifat tipikal; validasi eksperimental tetap disarankan untuk desain kritis.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kaitan antara fisika nukleasi permukaan (Bab 3) dan korelasi desain (Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai C_s,f air-tembaga untuk seluruh jenis logam tanpa memeriksa tabel pasangan yang tepat.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung q'' bila T_s diketahui vs mencari T_s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan kedua arah pemakaian persamaan Rohsenow: evaluasi langsung q'' dari delta T_e maupun inversi mencari T_s dari q'' target (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah langsung: substitusi delta T_e -> hasil q''.</li>
    <li>Arah terbalik: tarik akar pangkat tiga untuk mendapatkan delta T_e dari q''.</li>
    <li>Alasan arah terbalik memberi galat relatif jauh lebih kecil (sepertiga dari galat q'').</li>
    <li>Menghitung koefisien konveksi efektif h = q'' / delta T_e.</li>
    <li>Memeriksa selalu apakah q'' hasil masih di bawah batas CHF (Bab 5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika merancang pemanas listrik berdaya tetap, persamaan Rohsenow dibalik dengan akar pangkat tiga untuk menaksir temperatur permukaan dinding T_s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>delta T_e = (C_s,f h_fg Pr_l^n / c_p,l) * [ q''_s / (mu_l h_fg) * sqrt(sigma / (g (rho_l - rho_v))) ]^(1/3).</p>
  <ul>
    <li>Pilih arah langsung atau arah inversi sesuai variabel yang diketahui.</li>
    <li>Evaluasi suku hidrodinamik terpisah agar tidak salah pangkat.</li>
    <li>Bandingkan selalu q'' terhadap CHF.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada air 1 atm di pelat tembaga, diketahui q''_1 = 100 kW/m^2 menghasilkan delta T_e = 10 C. Bila fluks dinaikkan menjadi 800 kW/m^2, estimasi delta T_e baru. Kunci jawaban: 10 * (800 / 100)^(1/3) = 10 * 2 = 20 C (T_s = 120 C).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah selama q'' tetap di bawah q''_CHF.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan langsung verifikasi CHF pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pemeriksaan akhir apakah q'' yang dihitung ternyata melampaui CHF sehingga solusi nukleat tidak berlaku.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh tekanan sistem dan akselerasi gravitasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana kenaikan tekanan operasi meningkatkan performa nucleate boiling secara signifikan (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan tekanan menurunkan sigma dan viskositas mu_l serta menaikkan massa jenis uap rho_v.</li>
    <li>Peningkatan laju perpindahan kalor pada boiler bertekanan tinggi dibanding 1 atm.</li>
    <li>Dampak gravitasi rendah (g kecil) terhadap penurunan q'' sebanding g^(1/2).</li>
    <li>Penggunaan pada boiler pembangkit listrik subkritik.</li>
    <li>Batas saat tekanan mendekati titik kritis fluida.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan tekanan kerja mempermudah pembentukan gelembung kecil dan menurunkan kebutuhan excess temperature dinding pada fluks kalor yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketergantungan gravitasi langsung dalam Rohsenow: q'' sebanding dengan g^(1/2).</p>
  <ul>
    <li>Baca tekanan absolut sistem yang sebenarnya.</li>
    <li>Perbarui seluruh sifat cairan dan uap sesuai tekanan tersebut.</li>
    <li>Uji ulang q'' dan batas CHF.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada percepatan efektif g_eff = 0,25 g, berapa rasio fluks kalor nucleate boiling pada delta T_e tetap menurut Rohsenow? Kunci jawaban: sqrt(0,25) = 0,5 (turun separuhnya).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rentang tekanan subkritik jauh di bawah titik kritis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem ketel uap industri bertekanan dengan persamaan dasar Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sifat air 1 atm saat menghitung boiler yang bekerja pada tekanan 10 bar.</p>
  </details>

  <details>
  <summary><h3>E. Latihan perhitungan numerik penuh Rohsenow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuntaskan satu kasus desain pelat tembaga horizontal pemanas air 1 atm lengkap langkah demi langkah memakai rumus Rohsenow (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan sifat air jenuh 1 atm: mu_l = 2,79e-4 Pa s, h_fg = 2,257e6 J/kg, c_p,l = 4217 J/kg K, Pr_l = 1,75, rho_l = 958 kg/m^3, rho_v = 0,6 kg/m^3, sigma = 0,0589 N/m.</li>
    <li>Menghitung faktor depan mu_l h_fg sqrt(g(rho_l-rho_v)/sigma).</li>
    <li>Menghitung kurung kedua berpangkat tiga untuk delta T_e = 10 K dan C_s,f = 0,013.</li>
    <li>Mendapatkan fluks kalor q'' dalam W/m^2 dan MW/m^2.</li>
    <li>Menghitung koefisien konveksi h dan daya total untuk luas A = 0,05 m^2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu perhitungan numerik penuh dari sifat mentah hingga daya total memastikan tidak ada kesalahan satuan maupun urutan pangkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suku depan: F_1 = mu_l h_fg sqrt(g (rho_l - rho_v) / sigma).</p>
  <ul>
    <li>Evaluasi suku hidrodinamik F_1 terlebih dahulu.</li>
    <li>Hitung rasio tak berdimensi c_p,l delta T_e / (C_s,f h_fg Pr_l^n) lalu pangkatkan tiga.</li>
    <li>Kalikan keduanya untuk mendapatkan q'' dan cek terhadap CHF.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dengan data sifat di atas (g = 9,81 m/s^2), hitung suku F_1. Kunci jawaban: g(rho_l-rho_v)/sigma = 9,81*957,4/0,0589 = 159.458 m^(-2); sqrt = 399,3 m^(-1); F_1 = 2,79e-4 * 2,257e6 * 399,3 = 251.450 W/m^2 (0,251 MW/m^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan sifat standar air jenuh 100 C.</p>

  <h4>Keterkaitan</h4>
  <p>Data F_1 langsung dipakai bersama faktor kurung pangkat tiga untuk mengecek batas CHF Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan atau menarik akar pangkat dua pada suku hidrodinamik g(rho_l-rho_v)/sigma.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Fluks Kalor Kritis (CHF) dan Korelasi Zuber</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis batas atas perpindahan kalor nucleate boiling, ketidakstabilan hidrodinamik, dan cara memperkirakan batas aman operasi.</p>

  <details>
  <summary><h3>A. Mekanisme fisik ketidakstabilan hidrodinamik CHF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan teori ketidakstabilan Rayleigh-Taylor dan Helmholtz yang memicu terjadinya fluks kalor kritis (dry-out) pada pendidihan kolam (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Terbentuknya kolom-kolom uap berkecepatan tinggi yang menghalangi cairan turun.</li>
    <li>Munculnya selimut uap lokal sesaat yang mengisolasi permukaan panas.</li>
    <li>Peran tegangan permukaan dalam menahan antarmuka cairan-uap.</li>
    <li>Mengapa CHF adalah batas atas paling kritis pada elemen pemanas fluks konstan.</li>
    <li>Perbedaan istilah CHF pada pool boiling vs dry-out/DNB pada flow boiling.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluks kalor kritis tercapai ketika laju penguapan menjadi begitu besar sehingga semburan uap ke atas memutus pasokan cairan segar menuju dinding pemanas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada batas CHF, q'' mencapai puncak lokal dan koefisien h mulai jatuh drastis.</p>
  <ul>
    <li>Identifikasi jenis ketidakstabilan saat laju uap memuncak.</li>
    <li>Bandingkan fluks kalor desain terhadap estimasi q''_max.</li>
    <li>Pastikan ada margin keamanan desain yang cukup.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa menaikkan luas permukaan dengan sirip atau tekstur berpori dapat meningkatkan batas daya kritis total suatu pemanas? Kunci jawaban: Selain memperluas area, struktur kapiler membantu menyuplai cairan dingin masuk sementara uap keluar lewat jalur terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar mekanisme fisik tanpa penurunan penuh analisis stabilitas linier Helmholtz.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan Rohsenow (Bab 4) dengan batas aman atas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sifat material logam pemanas (misalnya tembaga vs baja) muncul dalam rumus Zuber ideal; pada korelasi dasar Zuber CHF murni ditentukan sifat fluida.</p>
  </details>

  <details>
  <summary><h3>B. Korelasi Zuber-Kutateladze untuk pelat datar luas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai maksimum fluks kalor q''_max pada permukaan datar horizontal tak hingga menggunakan persamaan Zuber (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku korelasi Zuber dengan konstanta C = 0,149 (atau Kutateladze pi/24 ≈ 0,131).</li>
    <li>Peran h_fg, rho_v^(1/2), dan [sigma g (rho_l - rho_v)]^(1/4).</li>
    <li>Evaluasi standar air pada 1 atm (~1,26 MW/m^2 dengan C = 0,149).</li>
    <li>Perbandingan CHF beberapa fluida (air vs etanol vs refrigeran R-134a).</li>
    <li>Alasan air jauh unggul dibanding refrigeran dalam kapasitas pendinginan CHF.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi Zuber memprediksi batas atas fluks kalor pool boiling hanya dari sifat termofisika fluida dan percepatan gravitasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q''_max = C * h_fg * rho_v^(1/2) * [ sigma g (rho_l - rho_v) ]^(1/4), dengan C = 0,149 (Bergman/Cengel untuk pelat horizontal besar).</p>
  <ul>
    <li>Evaluasi seluruh sifat fluida pada T_sat.</li>
    <li>Hitung rho_v^(1/2) dan [sigma g (rho_l - rho_v)]^(1/4) terpisah.</li>
    <li>Kalikan dengan C dan h_fg dalam satuan J/kg.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung q''_max air 1 atm (h_fg = 2,257e6 J/kg, rho_v = 0,596 kg/m^3, rho_l = 958 kg/m^3, sigma = 0,0589 N/m, g = 9,81 m/s^2, C = 0,149). Kunci jawaban: [sigma g (rho_l-rho_v)] = 553,2; pangkat 1/4 = 4,850; sqrt(0,596) = 0,7720; q''_max = 0,149 * 2,257e6 * 0,7720 * 4,850 = 1,26 MW/m^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk pelat datar horizontal besar pada cairan jenuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur utama semua desain boiler dan pendinginan chip daya tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik akar kuadrat (pangkat 1/2) alih-alih akar pangkat empat (pangkat 1/4) pada suku [sigma g (rho_l - rho_v)].</p>
  </details>

  <details>
  <summary><h3>C. Koreksi geometri silinder, bola, dan ukuran kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan nilai konstanta CHF ketika pemanas berupa kawat tipis, pipa silinder, atau bola kecil dibanding pelat datar luas (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter panjang tak berdimensi L' = L * sqrt(g (rho_l - rho_v) / sigma).</li>
    <li>Konstanta C = 0,116 untuk silinder horizontal besar (L' > 1,2).</li>
    <li>Faktor koreksi geometri ketika kawat pemanas sangat tipis (L' kecil).</li>
    <li>Pengaruh sudut kemiringan permukaan terhadap pembuangan uap.</li>
    <li>Mengapa orientasi permukaan menghadap ke bawah memiliki CHF sangat rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Geometri dan ukuran pemanas memengaruhi kemudahan gelembung uap melepaskan diri, sehingga koreksi geometri wajib diterapkan untuk silinder atau pelat miring.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Silinder horizontal besar (L' = R / l_c >= 1,2): C = 0,116 (sekitar 22 persen lebih rendah dari pelat datar 0,149).</p>
  <ul>
    <li>Tentukan bentuk pemanas (pelat datar, silinder, atau bola).</li>
    <li>Hitung bilangan tak berdimensi L' terhadap panjang kapiler.</li>
    <li>Pilih nilai konstanta C atau kurva koreksi yang sesuai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pelat datar luas menghasilkan q''_max = 1,26 MW/m^2. Berapa estimasi q''_max untuk pipa silinder horizontal berdiameter besar di air yang sama? Kunci jawaban: 1,26 * (0,116 / 0,149) = 0,98 MW/m^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada koreksi geometri klasik pool boiling.</p>

  <h4>Keterkaitan</h4>
  <p>Diaplikasikan pada tabung reboiler dan elemen pemanas celup silinder.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan C = 0,149 untuk permukaan bawah pelat yang menjebak uap dan cepat kering.</p>
  </details>

  <details>
  <summary><h3>D. Strategi peningkatan CHF dan margin desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum metode rekayasa nyata untuk meningkatkan batas CHF serta menetapkan faktor keamanan yang lazim di industri (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memodifikasi kekasaran dan struktur mikro-pori permukaan (wicking).</li>
    <li>Menggunakan pelapis hidrofilik yang mempercepat pembasahan ulang.</li>
    <li>Menambahkan aliran paksa atau subcooling fluida.</li>
    <li>Menaikkan tekanan operasi ke rentang optimal.</li>
    <li>Faktor keamanan desain lazim: operasi kontinu dijaga pada 50-70 persen dari q''_max.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun nilai CHF teoretis ditentukan sifat fluida, rekayasa permukaan dan sirkulasi cairan mampu memperbesar margin keselamatan secara nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio fluks kritis (Critical Heat Flux Ratio / DNBR) = q''_CHF / q''_operasi (target umumnya >= 1,3).</p>
  <ul>
    <li>Hitung prediksi q''_max menggunakan korelasi Zuber dan koreksi geometri.</li>
    <li>Tetapkan margin minimum DNBR sesuai risiko kegagalan peralatan.</li>
    <li>Pertimbangkan modifikasi permukaan bila ruang penukar panas terbatas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah evaporator air memiliki estimasi CHF 1,0 MW/m^2 dan dioperasikan pada fluks kalor desain 0,65 MW/m^2. Hitung rasio margin DNBR. Kunci jawaban: DNBR = 1,0 / 0,65 = 1,54 (aman di atas 1,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip rekayasa peningkatan daya kritis tingkat sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan desain keselamatan pada Bab 9 (aplikasi boiler).</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang pemanas listrik bekerja tepat di 98 persen nilai prediksi Zuber tanpa memperhatikan toleransi korelasi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan CHF air vs refrigeran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan batas fluks kalor kritis air terhadap fluida berkalor laten rendah (misalnya R-134a atau etanol) (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasukkan data sifat R-134a (h_fg jauh lebih rendah, sigma lebih kecil).</li>
    <li>Melihat bagaimana rho_v yang lebih tinggi sebagian mengompensasi h_fg rendah.</li>
    <li>Menghitung perbandingan daya maksimum untuk ukuran pemanas sama.</li>
    <li>Implikasi pemilihan ukuran evaporator sistem pendingin elektronik.</li>
    <li>Memeriksa kelayakan asumsi operasi nukleat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan lintas fluida menjelaskan mengapa refrigeran dielektrik aman untuk elektronik tetapi membutuhkan luas sirip jauh lebih besar daripada air.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rasio CHF menggunakan persamaan Zuber.</p>
  <ul>
    <li>Susun rasio tiap sifat fluida B terhadap fluida acuan air.</li>
    <li>Terapkan eksponen yang tepat (1, 1/2, dan 1/4).</li>
    <li>Kalikan untuk memperoleh rasio q''_max.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Fluida B memiliki h_fg sepersepuluh air, rho_v sepuluh kali air, dan [sigma g (rho_l-rho_v)]^(1/4) setengah air. Berapa rasio q''_max fluida B dibanding air? Kunci jawaban: 0,1 * sqrt(10) * 0,5 = 0,158 (sekitar 16 persen CHF air).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan rasio sifat termofisika standar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan pemilihan fluida pendingin pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap fluida dengan titik didih rendah otomatis memiliki kapasitas CHF lebih besar daripada air.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Transition Boiling, Film Boiling, dan Leidenfrost</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas wilayah pasca-CHF: ketidakstabilan rezim transisi, selimut uap film boiling, efek radiasi suhu tinggi, dan korelasi Bromley.</p>

  <details>
  <summary><h3>A. Karakteristik rezim transition boiling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme peralihan tak stabil di antara nucleate boiling dan film boiling ketika dinding berubah-ubah antara basah dan terselimuti uap (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan luas kontak cairan seiring kenaikan delta T_e.</li>
    <li>Lereng negatif kurva q'' terhadap delta T_e.</li>
    <li>Kesulitan memperoleh data empiris yang stabil dan pengulangan eksperimen.</li>
    <li>Kapan transisi berlangsung (terutama pada proses quenching logam panas).</li>
    <li>Batas atas pada titik Leidenfrost.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rezim transisi terjadi ketika sebagian permukaan masih sempat dibasahi cairan sementara bagian lain sudah tertutup lapisan uap yang mengisolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan praktis: interpolasi log-linier antara titik CHF (q''_max, delta T_CHF) dan titik Leidenfrost (q''_min, delta T_min).</p>
  <ul>
    <li>Identifikasi apakah sistem melewati transisi dari sisi kiri atau dari sisi kanan (quenching).</li>
    <li>Gunakan titik CHF dan titik Leidenfrost sebagai jangkar batas.</li>
    <li>Pantau laju perubahan suhu permukaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada proses pendinginan celup (quenching) baja merah dari 800 C ke air 100 C, sebutkan urutan rezim boiling yang dilewati permukaan baja. Kunci jawaban: Film boiling -> titik Leidenfrost -> Transition boiling -> CHF -> Nucleate boiling -> Konveksi bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan konseptual dan interpolasi teknik tanpa model mikroskopis rumit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan proses pengerasan baja (heat treatment) dengan media celup air.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengasumsikan laju pendinginan celup logam seragam tinggi sejak suhu 800 C; justru pendinginan paling lambat terjadi di awal saat film boiling.</p>
  </details>

  <details>
  <summary><h3>B. Korelasi titik minimum film boiling (Zuber/Berenson)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fluks kalor minimum q''_min pada titik Leidenfrost untuk pelat datar horizontal (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk korelasi q''_min = C * rho_v h_fg [ g sigma (rho_l - rho_v) / (rho_l + rho_v)^2 ]^(1/4).</li>
    <li>Nilai konstanta C = 0,09 untuk pelat datar horizontal.</li>
    <li>Nilai tipikal air pada 1 atm: q''_min sekitar 19 kW/m^2.</li>
    <li>Perbandingan rasio q''_max / q''_min (bisa mencapai lebih dari 50 kali lipat pada air 1 atm).</li>
    <li>Peran titik Leidenfrost pada akhir fase pendinginan lambat quenching.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik Leidenfrost menandai batas bawah keberadaan selimut uap stabil; di bawah suhu ini lapisan uap runtuh dan cairan kembali membasahi permukaan dengan cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q''_min = 0,09 * rho_v h_fg [ g sigma (rho_l - rho_v) / (rho_l + rho_v)^2 ]^(1/4).</p>
  <ul>
    <li>Hitung sifat pada T_sat.</li>
    <li>Evaluasi suku [g sigma (rho_l-rho_v) / (rho_l+rho_v)^2]^(1/4).</li>
    <li>Kalikan dengan 0,09 * rho_v * h_fg.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Bila pada air 1 atm diperoleh q''_max = 1,26 MW/m^2 dan q''_min = 19 kW/m^2, berapa rasio penurunan fluks kalor ketika beralih dari puncak CHF ke titik Leidenfrost? Kunci jawaban: 1260 / 19 ≈ 66 kali lipat penurunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada permukaan datar horizontal bersih.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik jangkar bawah untuk evaluasi rezim transisi dan film boiling.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan rho_v^(1/2) alih-alih rho_v linear seperti pada rumus q''_min Zuber.</p>
  </details>

  <details>
  <summary><h3>C. Korelasi film boiling Bromley untuk silinder/bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien konveksi film boiling h_conv pada tabung silinder horizontal atau bola panas menggunakan persamaan Bromley (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analogi konseptual antara lapisan uap film boiling dan lapisan cairan filmwise condensation.</li>
    <li>Bentuk korelasi Bromley dengan C = 0,62 (silinder horizontal) dan C = 0,67 (bola).</li>
    <li>Evaluasi sifat uap pada temperatur film T_f = (T_s + T_sat) / 2.</li>
    <li>Kalor laten terkoreksi h_fg' = h_fg + 0,80 c_p,v (T_s - T_sat) untuk superheat uap.</li>
    <li>Keterbatasan bila kecepatan aliran silang fluida tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Bromley memodelkan konduksi melewati lapisan uap tipis laminer yang menyelimuti silinder atau bola panas di dalam cairan diam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>h_conv = C * [ k_v^3 rho_v (rho_l - rho_v) g h_fg' / (mu_v D (T_s - T_sat)) ]^(1/4).</p>
  <ul>
    <li>Hitung temperatur film uap T_f = (T_s + T_sat)/2.</li>
    <li>Baca sifat uap pada T_f dan sifat cairan/h_fg pada T_sat.</li>
    <li>Hitung h_fg' lalu substitusi ke persamaan Bromley.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika diameter tabung silinder D diperbesar 16 kali lipat pada suhu tetap, bagaimana perubahan h_conv film boiling menurut Bromley? Kunci jawaban: Karena D^(-1/4), koefisien turun menjadi 16^(-1/4) = 0,5 kali semula.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pool film boiling fluida diam tanpa konveksi paksa.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesimetrian indah dengan rumus kondensasi film Nusselt pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi sifat k_v dan mu_v pada T_sat alih-alih temperatur film uap rata-rata T_f.</p>
  </details>

  <details>
  <summary><h3>D. Gabungan radiasi dan konveksi pada film boiling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan kontribusi radiasi termal pada suhu permukaan sangat tinggi (T_s > 300 C) dengan konveksi uap Bromley (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi koefisien radiasi ekivalen h_rad = eps * sigma_SB * (T_s^4 - T_sat^4) / (T_s - T_sat).</li>
    <li>Rumus penggabungan tak-linier Bromley: h = h_conv + (3/4) h_rad (atau iterasi h^(4/3)).</li>
    <li>Alasan radiasi mempertebal selimut uap sehingga koefisien konveksi sedikit turun.</li>
    <li>Wajib menggunakan satuan Kelvin mutlak pada T_s^4 dan T_sat^4.</li>
    <li>Dominasi radiasi saat suhu permukaan melewati 600-800 C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena selimut uap yang terbentuk cukup tebal dan temperatur dinding sangat tinggi, perpindahan kalor radiasi menjadi kontributor utama pada film boiling.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>h_total = h_conv + (3/4) h_rad, dengan h_rad = eps * sigma_SB * (T_s^4 - T_sat^4) / (T_s - T_sat) (T dalam K).</p>
  <ul>
    <li>Ubah T_s dan T_sat ke Kelvin mutlak.</li>
    <li>Hitung h_rad dan h_conv secara terpisah.</li>
    <li>Gabungkan dengan faktor koreksi 3/4 (atau persamaan implisit).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah batang T_s = 627 C (900 K, eps = 0,8) tercelup air T_sat = 100 C (373 K) dengan sigma_SB = 5,67e-8 W/m^2 K^4. Hitung h_rad. Kunci jawaban: (900^4 - 373^4) = 6,367e11; h_rad = 0,8 * 5,67e-8 * 6,367e11 / 527 = 54,8 W/m^2 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada uap relatif transparan terhadap radiasi; detail radiasi dibahas penuh di Buku 41.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pendidihan suhu tinggi dengan radiasi termal Buku 41.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan temperatur dalam Celcius ke pangkat empat sehingga h_rad meleset sangat jauh.</p>
  </details>

  <details>
  <summary><h3>E. Latihan quenching cepat dan pendinginan kriogenik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung estimasi laju pendinginan awal sebuah bola baja panas yang dicelupkan ke nitrogen cair atau air mendidih menggunakan film boiling (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi h_conv dan h_rad pada suhu awal benda.</li>
    <li>Menghitung laju kalor awal q = h_total A_s (T_s - T_sat).</li>
    <li>Menghitung laju penurunan suhu sesaat dT/dt = -q / (m c_p).</li>
    <li>Membandingkan lama waktu awal di film boiling dengan penurunan cepat di nucleate boiling.</li>
    <li>Interpretasi fisika efek kriogenik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menganalisis kondisi awal celup menggunakan model lumped capacitance menunjukkan betapa lambatnya pelepasan panas saat diselimuti uap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>dT/dt = -h_total A_s (T_s - T_sat) / (m c_p) (saat Bi < 0,1).</p>
  <ul>
    <li>Evaluasi h_conv dan h_rad pada T_s awal.</li>
    <li>Hitung daya panas keluar q.</li>
    <li>Bagi dengan kapasitas termal m c_p untuk memperoleh dT/dt.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Bola berkapasitas panas m c_p = 500 J/K, luas A_s = 0,02 m^2, T_s = 400 C dicelup air 100 C pada kondisi h_total = 250 W/m^2 K. Hitung laju pendinginan sesaat dT/dt. Kunci jawaban: q = 250 * 0,02 * 300 = 1500 W; dT/dt = -1500 / 500 = -3,0 K/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi temperatur bola seragam (bilangan Biot kecil).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian pool boiling sebelum beralih ke flow boiling di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap koefisien h bernilai tetap konstan sepanjang seluruh proses pendinginan dari 800 C sampai 100 C.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pengantar Pendidihan Aliran Paksa (Flow Boiling)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan rezim aliran dua fasa di dalam pipa berpanas dari cairan masuk hingga berubah menjadi uap superheat.</p>

  <details>
  <summary><h3>A. Pola aliran dua fasa dalam pipa vertikal berpemanas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurutkan evolusi pola aliran dua fasa sepanjang pipa evaporator vertikal saat kualitas uap x bertambah dari 0 menuju 1 (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Subcooled single-phase liquid (x <= 0).</li>
    <li>Bubbly flow: gelembung kecil tersebar di cairan.</li>
    <li>Slug flow: gelembung besar berbentuk peluru (Taylor bubbles).</li>
    <li>Annular flow: inti uap cepat di tengah dengan lapisan film cairan di dinding.</li>
    <li>Mist flow (pasca dry-out): tetesan cairan tersuspensi di uap; penurunan tajam h.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari pool boiling yang diam, aliran paksa di dalam pipa menampilkan urutan pola geometris uap-cair yang terus berubah sepanjang panjang pipa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kualitas uap termodinamika: x = (i - i_f) / h_fg.</p>
  <ul>
    <li>Lacak kenaikan kualitas uap x sepanjang arah aliran z.</li>
    <li>Tandai zona annular sebagai daerah efisiensi perpindahan kalor terbaik.</li>
    <li>Jaga kualitas keluar agar tidak masuk zona dry-out tak diinginkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada aliran air di dalam pipa evaporator, tepat ketika lapisan film cairan di dinding mulai mengering dan berubah ke mist flow, apa yang terjadi pada suhu dinding pipa? Kunci jawaban: Koefisien h jatuh tajam sehingga suhu dinding melonjak naik (kejadian dry-out).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar kualitatif pola aliran vertikal tanpa korelasi beda tekan dua fasa rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran pool boiling Bab 2-6 menuju aplikasi evaporator industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh panjang pipa evaporator memiliki pola aliran dan koefisien h yang sama rata.</p>
  </details>

  <details>
  <summary><h3>B. Kualitas uap, fraksi void, dan kesetimbangan energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang segmen pemanasan awal, panjang penguapan, dan kualitas uap keluaran pipa berfluks kalor konstan (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetimbangan energi cairan masuk: q = m_dot * [c_p,l (T_sat - T_in) + x_out h_fg].</li>
    <li>Definisi kualitas uap x (fraksi massa) vs fraksi void alpha (fraksi volume).</li>
    <li>Alasan nilai fraksi void jauh lebih besar daripada kualitas uap pada tekanan rendah.</li>
    <li>Menghitung titik awal penguapan jenuh z_sat.</li>
    <li>Dampak kenaikan laju alir massa m_dot terhadap kualitas keluar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesetimbangan energi sederhana menentukan berapa persen massa fluida telah menguap pada setiap titik sepanjang pipa penukar panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>x(z) = [ q'' pi D (z - z_sat) ] / (m_dot * h_fg).</p>
  <ul>
    <li>Hitung dulu panas sensibel bila fluida masuk dalam kondisi subcooled.</li>
    <li>Sisa daya kalor dibagi m_dot * h_fg untuk memperoleh x_out.</li>
    <li>Periksa bahwa 0 <= x_out <= 1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Air jenuh masuk pipa (x_in = 0) pada laju 0,1 kg/s (h_fg = 2257 kJ/kg) dan menerima daya total q = 90,28 kW. Hitung kualitas uap keluar x_out. Kunci jawaban: x_out = 90,28 / (0,1 * 2257) = 0,40 (40 persen massa menjadi uap).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan penurunan tekanan kecil sepanjang pipa sehingga T_sat hampir konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar ukuran panjang tabung boiler dan evaporator.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan fraksi volume uap (void fraction) dengan fraksi massa (kualitas uap x).</p>
  </details>

  <details>
  <summary><h3>C. Mekanisme perpindahan kalor: nukleat vs konveksi penguapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan dominasi pendidihan nukleat di kualitas rendah dari dominasi penguapan konvektif paksa (forced convective evaporation) di pola annular (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Superposisi Chen: h_tp = S * h_nb + F * h_l.</li>
    <li>Faktor penekan nukleasi S (turun saat aliran sangat cepat menekan pertumbuhan gelembung).</li>
    <li>Faktor penguat konveksi F (naik saat uap mempercepat film cairan).</li>
    <li>Mengapa di kualitas tinggi tidak lagi ada gelembung di dinding, hanya penguapan antarmuka.</li>
    <li>Konsep kasar batas dry-out pada x tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada flow boiling, perpindahan kalor total merupakan gabungan antara efek pendidihan nukleat di dinding dan penguapan konvektif oleh lapisan film cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model konseptual Chen: h_tp = S * h_nb + F * h_lo.</p>
  <ul>
    <li>Identifikasi apakah kualitas lokal rendah (bubbly/slug) atau tinggi (annular).</li>
    <li>Perkirakan kontribusi relatif komponen nukleat dan konvektif.</li>
    <li>Periksa kemungkinan dry-out lokal bila x mendekati 0,7-0,9.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada aliran annular berkecepatan tinggi di dalam pipa, apakah faktor dominannya gelembung nukleat di dinding atau penguapan permukaan film? Kunci jawaban: Penguapan permukaan film konvektif (karena kecepatan aliran menekan nukleasi gelembung di dinding).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; perhitungan penuh S dan F Chen merupakan topik lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani konveksi pipa satu fasa Buku 39 dengan pendidihan dua fasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan h_nb dan h_konveksi mentah tanpa faktor penekan S sehingga menaksir h terlalu tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Beda tekan dua fasa dan ketidakstabilan aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali komponen rugi tekanan dua fasa (gesekan, akselerasi uap, dan gravitasi) serta bahaya distribusi aliran tidak merata pada pipa paralel (Welty et al., 2019, Bab 21).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi tekanan gesekan melonjak tajam akibat volume jenis uap sangat besar.</li>
    <li>Rugi tekanan akselerasi karena fluida mengembang drastis saat menguap.</li>
    <li>Rugi tekanan hidrostatik menurun karena massa jenis rata-rata berkurang.</li>
    <li>Ketidakstabilan Ledinegg dan osilasi gelombang kerapatan.</li>
    <li>Penggunaan orifice pembatas aliran di saluran masuk pipa paralel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat cairan berubah menjadi uap di dalam pipa, kecepatannya melonjak puluhan hingga ratusan kali lipat sehingga membutuhkan perhitungan beda tekan dua fasa yang cermat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>delta P_total = delta P_fric + delta P_accel + delta P_grav.</p>
  <ul>
    <li>Identifikasi apakah aliran vertikal ke atas, ke bawah, atau horizontal.</li>
    <li>Perkirakan peningkatan volume jenis dari x = 0 ke x_out.</li>
    <li>Sertakan margin tekanan pompa untuk mengatasi rugi gesekan dua fasa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa evaporator dengan banyak tabung paralel sering dilengkapi pembatas aliran kecil (distributor) di ujung masuk masing-masing tabung? Kunci jawaban: Untuk meratakan pembagian cairan dan mencegah satu tabung mengalami dry-out sementara tabung lain terbanjiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar kualitatif beda tekan dan ketidakstabilan pipa paralel.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan perancangan praktis sistem boiler dan evaporator Buku 42.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kehilangan tekan pipa evaporator memakai kecepatan cairan masuk saja tanpa memperhitungkan ekspansi uap.</p>
  </details>

  <details>
  <summary><h3>E. Latihan penentuan titik awal jenuh pada pipa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jarak dari ujung masuk pipa hingga fluida mulai mencapai kondisi jenuh x = 0 untuk pemanas fluks seragam (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetimbangan energi segmen satu fasa: q'' pi D z_sat = m_dot c_p,l (T_sat - T_in).</li>
    <li>Menghitung z_sat dan sisa panjang untuk penguapan.</li>
    <li>Menentukan kualitas keluar di akhir panjang total L.</li>
    <li>Memeriksa apakah pipa cukup panjang untuk mencapai x = 1.</li>
    <li>Evaluasi suhu fluida pada posisi z < z_sat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menentukan lokasi z_sat membagi pipa evaporator menjadi daerah pemanasan sensibel satu fasa dan daerah penguapan dua fasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>z_sat = m_dot c_p,l (T_sat - T_in) / (q'' pi D).</p>
  <ul>
    <li>Hitung keliling dalam pi * D.</li>
    <li>Hitung beban pemanasan sensibel hingga T_sat.</li>
    <li>Bagi beban sensibel dengan laju kalor per meter pipa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Air masuk 20 C (T_sat = 100 C, c_p = 4200 J/kg K, m_dot = 0,05 kg/s) ke dalam pipa D = 0,02 m dengan fluks seragam q'' = 100 kW/m^2. Hitung z_sat. Kunci jawaban: Daya per meter = 100000 * pi * 0,02 = 6283 W/m; kebutuhan awal = 0,05*4200*80 = 16800 W; z_sat = 16800 / 6283 = 2,67 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Fluks kalor dinding konstan tanpa rugi panas ke luar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan boiling sebelum mengkaji peningkatan permukaan di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter luar alih-alih diameter dalam pipa saat menghitung luas perpindahan kalor cairan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Peningkatan Performa Pendidihan dan Fouling</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum cara rekayasa memperbesar koefisien h dan CHF melalui modifikasi permukaan sekaligus mengelola risiko kerak (fouling).</p>

  <details>
  <summary><h3>A. Permukaan berpori, mikro-sirip, dan rongga re-entrant</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja permukaan penguat pendidihan (enhanced boiling surfaces) yang menjaga kantong uap stabil pada superheat rendah (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rongga re-entrant (celah sempit di permukaan, lebar di dalam) menjaga nukleasi aktif.</li>
    <li>Lapisan sinter logam berpori memperbanyak situs nukleasi ratusan kali lipat.</li>
    <li>Penurunan delta T_e yang diperlukan untuk fluks kalor yang sama (hemat energi kompresor).</li>
    <li>Penggunaan pada chiller sentrifugal dan pendingin prosesor daya tinggi.</li>
    <li>Kerentanan permukaan berpori terhadap penyumbatan partikel atau kerak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan bertekstur khusus mampu memindahkan fluks kalor nucleate boiling besar hanya dengan selisih temperatur beberapa derajat saja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio peningkatan (Enhancement Factor): EF = h_enhanced / h_smooth (bisa mencapai 3 sampai 10 pada air/refrigeran).</p>
  <ul>
    <li>Periksa tingkat kebersihan fluida kerja (bersih vs mengandung mineral).</li>
    <li>Tinjau pengurangan beda temperatur terhadap efisiensi siklus.</li>
    <li>Evaluasi kemudahan pembersihan permukaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Bila sebuah tabung polos memiliki koefisien boiling 4000 W/m^2 K dan diganti tabung berpori dengan EF = 4 pada fluks yang sama, berapa kali lebih kecil excess temperature delta T_e yang dibutuhkan? Kunci jawaban: Seperempat dari semula (delta T_e turun 75 persen).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip kerja dan pemilihan umum tanpa rumus desain geometri mikro.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi nyata teori nukleasi Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang permukaan berpori halus pada air sadah berkerak tinggi sehingga rongga cepat tersumbat permanen.</p>
  </details>

  <details>
  <summary><h3>B. Dampak aditif, surfaktan, dan fluida campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai perubahan tegangan permukaan dan perpindahan massa saat terdapat zat aditif atau campuran biner pada cairan mendidih (Welty et al., 2019, Bab 21).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Surfaktan menurunkan tegangan permukaan sigma dan memperkecil ukuran gelembung.</li>
    <li>Busa berlebih akibat aditif pada boiler berisiko membawa cairan ke turbin (carryover).</li>
    <li>Campuran biner mengalami kenaikan suhu didih lokal saat komponen mudah menguap habis.</li>
    <li>Penurunan koefisien h pada campuran biner dibanding rata-rata linier komponen murninya.</li>
    <li>Pengaruh minyak pelumas terlarut pada evaporator refrigerasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kehadiran sedikit kontaminan, minyak, atau komponen campuran dapat mengubah tegangan permukaan dan dinamika gelembung secara drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahanan perpindahan massa tambahan menurunkan laju pertumbuhan gelembung pada campuran biner.</p>
  <ul>
    <li>Periksa kemurnian fluida kerja sebelum menerapkan korelasi fluida murni.</li>
    <li>Evaluasi risiko penumpukan residu minyak di titik terendah evaporator.</li>
    <li>Sertakan faktor penurunan performa bila fluida berupa campuran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa air ketel pembangkit listrik dijaga kemurniannya dan bebas minyak? Kunci jawaban: Minyak dan pengotor membentuk kerak atau busa yang menurunkan koefisien h, menaikkan suhu dinding pipa, dan berisiko membawa butiran air ke turbin.</p>

  <h4>Batas Cakupan</h4>
  <p>Gambaran fisis kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas air umpan dengan kinerja boiler pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sedikit campuran oli dalam evaporator tidak berpengaruh terhadap laju perpindahan kalor.</p>
  </details>

  <details>
  <summary><h3>C. Kerak termal (fouling) dan lonjakan suhu dinding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tambahan tahanan termal kerak R''_f terhadap kenaikan temperatur dinding pipa pada fluks kalor konstan (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber kerak: endapan kalsium karbonat, karat besi oksida, dan endapan organik.</li>
    <li>Konduktivitas termal kerak yang sangat rendah (sekitar 0,5 sampai 2 W/m K).</li>
    <li>Persamaan tahanan seri: delta T_fouling = q'' * R''_f.</li>
    <li>Bahaya creep dan kerusakan logam pipa boiler akibat panas terperangkap di bawah kerak.</li>
    <li>Jadwal pembersihan kimiawi (acid cleaning) dan pengolahan air umpan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan kerak setipis satu milimeter pada permukaan boiler sudah cukup menaikkan suhu dinding logam puluhan hingga ratusan derajat Celcius.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kenaikan suhu dinding akibat kerak: delta T_kerak = q'' * (t_kerak / k_kerak) = q'' * R''_f.</p>
  <ul>
    <li>Tetapkan nilai R''_f standar dari tabel TEMA atau data pemeliharaan pabrik.</li>
    <li>Hitung delta T tambahan pada fluks puncak operasi.</li>
    <li>Pastikan suhu logam masih di bawah batas izin material.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pipa boiler menerima fluks kalor q'' = 300 kW/m^2 dan tertutup kerak tebal t = 0,5 mm dengan k = 1,0 W/m K. Hitung tambahan lonjakan suhu dinding. Kunci jawaban: R''_f = 0,0005 / 1,0 = 0,0005 m^2 K/W; delta T = 300000 * 0,0005 = 150 C!</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis konduksi 1D sederhana pada kerak seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Penting bagi operasi pembangkit listrik dan penukar panas Buku 42.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor fouling R''_f saat memprediksi temperatur logam pipa selama operasi jangka panjang.</p>
  </details>

  <details>
  <summary><h3>D. Pendidihan pada permukaan vertikal dan miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai perubahan pola pengaliran gelembung dan efisiensi permukaan saat tabung atau pelat dipasang vertikal dibanding horizontal (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada dinding vertikal, gelembung naik menyapu sepanjang permukaan atas.</li>
    <li>Peningkatan h di bagian bawah akibat turbulensi naik, tetapi risiko selimut uap di puncak.</li>
    <li>Pemisahan arus uap pada permukaan miring menghadap atas vs menghadap bawah.</li>
    <li>Penerapan praktis pada tabung boiler vertikal dan piringan pendingin elektronik.</li>
    <li>Perubahan margin CHF akibat kemiringan sudut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi permukaan menentukan kemudahan gaya apung membersihkan gelembung uap dari permukaan panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Permukaan datar menghadap ke bawah memiliki margin CHF paling rendah karena gelembung terjebak.</p>
  <ul>
    <li>Periksa jalur keluar alami gelembung uap akibat gaya apung.</li>
    <li>Hindari kantong datar terbalik tempat uap bisa terkumpul.</li>
    <li>Tambahkan ruang bebas cukup di atas permukaan pemanas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk mendinginkan chip berdaya sangat tinggi dengan pool boiling, orientasi pelat manakah paling aman terhadap burnout: menghadap ke atas, vertikal, atau menghadap ke bawah? Kunci jawaban: Menghadap ke atas atau vertikal (menghindari jebakan selimut uap).</p>

  <h4>Batas Cakupan</h4>
  <p>Pertimbangan perancangan mekanis umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri pemanas terhadap keamanan operasi Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang permukaan pemanas daya tinggi menghadap ke bawah tanpa jalur pelepasan uap miring.</p>
  </details>

  <details>
  <summary><h3>E. Latihan analisis biaya-manfaat permukaan enhanced</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan pengurangan luas permukaan penukar panas saat beralih dari tabung polos ke tabung berpori dengan memperhitungkan batas fouling (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung luas permukaan yang dibutuhkan untuk daya q dan delta T target.</li>
    <li>Memeriksa rasio pengurangan panjang dan jumlah tabung.</li>
    <li>Menambahkan risiko penurunan performa apabila terjadi fouling tipis.</li>
    <li>Evaluasi apakah fluida cukup bersih untuk permukaan enhanced.</li>
    <li>Menulis rekomendasi teknis pemilihan tabung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan permukaan berkinerja tinggi hanya menguntungkan apabila fluida cukup bersih dan pengurangan ukuran peralatan menutup biaya tambahan manufaktur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A_baru = A_polos * (h_polos / h_baru) untuk q dan delta T yang sama.</p>
  <ul>
    <li>Periksa tahanan sisi mana yang mendominasi pada koefisien menyeluruh U.</li>
    <li>Evaluasi penurunan luas hanya terhadap kontribusi tahanan yang membaik.</li>
    <li>Verifikasi risiko penyumbatan kotoran selama umur pakai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Evaporator refrigeran bersih butuh luas 20 m^2 dengan tabung polos (h = 3000 W/m^2 K). Bila diganti tabung enhanced dengan h = 9000 W/m^2 K, berapa luas baru (asumsi sisi luar tetap atau dominan)? Kunci jawaban: Jika tahanan sisi boiling mendominasi penuh, luas turun menjadi 20 * (3000/9000) = 6,67 m^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan desain konseptual satu tahanan dominan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian pendidihan sebelum studi kasus aplikasi di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung penghematan luas penuh berdasarkan peningkatan h satu sisi padahal sisi fluida lain yang menjadi tahanan terbesar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Aplikasi dan Keselamatan Sistem Pendidihan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup paruh pertama ini menerapkan konsep boiling pada ketel uap, pendinginan elektronik, serta inspeksi keselamatan terhadap burnout dan kerak.</p>

  <details>
  <summary><h3>A. Ketel uap (boiler) dan margin keselamatan DNB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan batas fluks kalor kritis dan pemantauan sirkulasi pada pengoperasian ketel uap pipa air maupun pipa api (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi fluks kalor paling tinggi di dinding ruang bakar (radiasi api).</li>
    <li>Sirkulasi alami akibat beda kerapatan cairan turun (downcomer) dan campuran naik (riser).</li>
    <li>Bahaya dry-out dan overheating pipa ketika level air turun.</li>
    <li>Penggunaan katup pelepas tekanan (safety valve) dan alarm level air rendah.</li>
    <li>Prosedur pengujian hidrostasis dan inspeksi ketebalan pipa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keselamatan ketel uap bergantung pada terjaganya pasokan air cair yang terus membasahi dinding pipa di bawah fluks kalor kritis sepanjang waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Margin keselamatan boiler: q''_max_api < q''_CHF / DNBR_min.</p>
  <ul>
    <li>Pantau terus level air drum, tekanan, dan temperatur dinding pipa utama.</li>
    <li>Lakukan pembuangan endapan (blowdown) berkala untuk mencegah kerak.</li>
    <li>Pastikan margin DNBR di zona api terpanas tetap aman.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa kegagalan pompa air umpan yang menurunkan level air ketel sangat berbahaya meskipun api pembakar segera dimatikan beberapa menit kemudian? Kunci jawaban: Sisa panas dinding ruang bakar tetap tinggi sementara pendinginan dua fasa hilang, menyebabkan lonjakan suhu logam dan risiko pecahnya pipa.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan prinsip keselamatan operasional boiler (bukan kode penuh ASME).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan batas CHF Bab 5 dan fouling Bab 8 pada peralatan industri nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan boiler di atas tekanan desain atau mengabaikan alarm level air rendah sesaat.</p>
  </details>

  <details>
  <summary><h3>B. Pendinginan elektronik dengan perendaman dua fasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep pendinginan rendam (two-phase immersion cooling) menggunakan fluida dielektrik bertitik didih rendah untuk pusat data dan elektronika daya (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat fluida: isolator listrik (dielektrik), titik didih 45-65 C, tidak beracun.</li>
    <li>Pelepasan kalor langsung melalui nucleate boiling pada permukaan chip.</li>
    <li>Sirkulasi uap naik ke kondensor atas lalu menetes kembali ke tangki.</li>
    <li>Batasan CHF fluida dielektrik yang lebih rendah dibanding air.</li>
    <li>Integrasi dengan permukaan heat spreader berpori.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendinginan rendam dua fasa menggabungkan konduksi panas tinggi dengan operasi isotermal dan pompa sirkulasi minimal pada server berkerapatan daya tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang siklus tertutup: chip mendidihkan fluida -> uap mengembun di koil atas -> cairan kembali turun.</p>
  <ul>
    <li>Hitung fluks kalor chip q'' = P_chip / A_chip.</li>
    <li>Bandingkan dengan q''_CHF fluida dielektrik yang dipilih.</li>
    <li>Tambahkan penyebar panas (heat spreader) bila melebihi batas aman.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah chip prosesor 2 cm x 2 cm (A = 4e-4 m^2) melepaskan daya 200 W. Hitung fluks kalor permukaannya dan periksa apakah masih aman di bawah CHF fluida dielektrik 300 kW/m^2. Kunci jawaban: q'' = 200 / 4e-4 = 500 kW/m^2 > 300 kW/m^2 (TIDAK AMAN; butuh heat spreader untuk memperluas area).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus desain konseptual pendinginan termal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pool boiling (Bab 4-5) dengan kondensasi (Bab 10-16) dalam satu siklus tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempelkan chip daya tinggi langsung ke fluida dielektrik tanpa menghitung rasio luas terhadap batas CHF fluida.</p>
  </details>

  <details>
  <summary><h3>C. Heat pipe dan termosifon gravitasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan prinsip kerja heat pipe (pendidihan di evaporator dan kondensasi di kondensor dalam satu tabung tertutup) sebagai konduktor kalor super efisien (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga bagian utama: zona evaporator, adiabatik, dan kondensor.</li>
    <li>Mekanisme pengembalian cairan: gaya kapiler sumbu (wick) vs gravitasi (termosifon).</li>
    <li>Batas operasi heat pipe: kapiler, sonik, entrainment, dan boiling limit.</li>
    <li>Konduktivitas termal efektif ratusan kali lipat tembaga pejal.</li>
    <li>Pengaruh orientasi kemiringan terhadap kapasitas daya termosifon.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Heat pipe menggabungkan efisiensi perubahan fasa dalam sistem pasif tertutup tanpa bagian bergerak sehingga mampu memindahkan panas jauh dengan selisih suhu sangat kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas termal dibatasi nilai minimum dari keempat batas: q_max = min(q_cap, q_sonic, q_entrain, q_boil).</p>
  <ul>
    <li>Periksa orientasi evaporator terhadap kondensor.</li>
    <li>Pastikan fluks panas di evaporator tidak melewati batas boiling limit.</li>
    <li>Pilih fluida kerja sesuai rentang temperatur operasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa sebuah termosifon (tanpa sumbu kapiler) gagal memindahkan panas apabila ujung evaporatornya dipasang di atas ujung kondensor? Kunci jawaban: Karena cairan hasil kondensasi mengumpul di bawah dan tidak ada gaya kapiler maupun gravitasi untuk mengembalikannya ke evaporator di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual batas operasi heat pipe.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami yang menghubungkan bagian Boiling (Bab 1-9) ke bagian Kondensasi (Bab 10-16).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang termosifon horizontal atau terbalik lalu mengira masih bekerja seefisien orientasi vertikal.</p>
  </details>

  <details>
  <summary><h3>D. Daftar periksa inspeksi dan diagnosis kegagalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tanda-tanda dini kerusakan sistem pendidihan mulai dari bunyi kavitasi, lonjakan suhu dinding, hingga warna oksidasi pipa (Welty et al., 2019, Bab 21).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Indikasi kerak: kenaikan bertahap beda temperatur evaporator pada beban tetap.</li>
    <li>Indikasi dry-out lokal: fluktuasi tajam suhu permukaan dinding pipa.</li>
    <li>Indikasi carryover: butiran air atau busa terbawa keluar jalur uap.</li>
    <li>Pemeriksaan visual pipa saat shutdown (pelepuhan/blistering, korosi bawah kerak).</li>
    <li>Kalibrasi rutin sensor tekanan dan temperatur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagnosis dini terhadap gejala operasional menjaga peralatan pendidihan terhindar dari kegagalan katastropik pipa pecah atau burnout.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tren pemantauan kunci: R_eff(t) = (T_s - T_sat) / q''.</p>
  <ul>
    <li>Rekam tren delta T pada daya dan tekanan standar setiap minggu.</li>
    <li>Jadwalkan pembersihan begitu tahanan termal naik melewati batas rencana.</li>
    <li>Lakukan pengujian ketebalan dinding pipa di zona fluks puncak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada boiler berbeban fluks tetap, suhu logam dinding pipa naik perlahan dari 280 C menjadi 340 C dalam enam bulan. Apa penyebab paling mungkin? Kunci jawaban: Akumulasi kerak (fouling) internal yang menghambat pelepasan panas ke air.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan pemeliharaan operasional umum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi studi aplikasi boiling.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu pipa bocor terlebih dahulu baru melakukan evaluasi tren tahanan termal kerak.</p>
  </details>

  <details>
  <summary><h3>E. Latihan integrasi desain pemanas air 1 atm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan persamaan Rohsenow dan batas CHF Zuber dalam satu prosedur desain lengkap elemen pemanas air 1 atm berdaya 5 kW (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: tentukan target fluks desain di bawah 50 persen CHF (misalnya 0,5 MW/m^2).</li>
    <li>Langkah 2: hitung luas permukaan minimum A = q / q''_desain.</li>
    <li>Langkah 3: gunakan inversi Rohsenow untuk memperkirakan suhu permukaan T_s.</li>
    <li>Langkah 4: periksa margin DNBR dan kemungkinan fouling ringan.</li>
    <li>Langkah 5: dokumentasikan ukuran akhir dan suhu aman elemen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi dua arah antara kapasitas kalor, batas CHF, dan suhu permukaan dinding menyelesaikan masalah rekayasa pemanas secara utuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>A_min = q / q''_desain; DNBR = q''_CHF / q''_desain.</p>
  <ul>
    <li>Tetapkan margin DNBR aman sebelum menentukan luas permukaan.</li>
    <li>Hitung suhu dinding memakai korelasi Rohsenow.</li>
    <li>Verifikasi bahwa material pemanas kuat menahan suhu kerja plus margin fouling.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pemanas air berdaya q = 5 kW beroperasi pada fluks desain q''_desain = 0,5 MW/m^2 (dengan q''_CHF = 1,26 MW/m^2). Hitung luas permukaan pemanas A dan rasio keamanan DNBR. Kunci jawaban: A = 5000 / 500000 = 0,010 m^2 (100 cm^2); DNBR = 1,26 / 0,5 = 2,52 (sangat aman).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus desain elemen tunggal air jenuh 1 atm.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian pertama buku (Boiling) sebelum masuk ke Kondensasi (Bab 10-16).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih luas pemanas terlalu kecil hanya demi menghemat bahan sehingga q'' melampaui titik CHF.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Mekanisme Kondensasi: Filmwise dan Dropwise</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka pembahasan kondensasi dengan membedakan kondensasi film (lapisan kontinu) dari kondensasi tetes (dropwise) beserta pengaruh keterbasahan permukaan.</p>

  <details>
  <summary><h3>A. Kondensasi filmwise vs dropwise</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan mekanisme, ketahanan termal, dan rentang koefisien perpindahan kalor h pada kondensasi filmwise dan dropwise (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Filmwise: cairan membasahi dinding membentuk lapisan isolasi tipis yang mengalir ke bawah.</li>
    <li>Dropwise: cairan berkumpul menjadi tetesan bola yang cepat bergulir jatuh meninggalkan permukaan telanjang.</li>
    <li>Keunggulan h dropwise: bisa mencapai 5 sampai 10 kali lebih tinggi daripada filmwise.</li>
    <li>Alasan perancangan industri tetap memakai asumsi filmwise (konservatif dan stabil jangka panjang).</li>
    <li>Penggunaan pelapis hidrofobik (PTFE, silan, logam mulia tipis) untuk memicu dropwise.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kondensasi filmwise, lapisan cairan yang mengalir menjadi tahanan konduksi utama; pada dropwise, terkelupasnya tetesan terus membuka permukaan logam langsung ke uap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio tipikal: h_dropwise / h_filmwise sekitar 5 hingga 10.</p>
  <ul>
    <li>Identifikasi keterbasahan permukaan kondensor terhadap fluida kerja.</li>
    <li>Gunakan model filmwise sebagai batas desain aman konservatif.</li>
    <li>Pertimbangkan dropwise hanya pada sistem khusus dengan pelapis terverifikasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa insinyur kondensor pembangkit listrik tetap mendesain luas tabung berdasarkan korelasi filmwise walaupun pelapis dropwise tersedia? Kunci jawaban: Karena pelapis hidrofobik perlahan teroksidasi atau terkontaminasi sehingga sistem kembali ke mode filmwise dalam operasi jangka panjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan fisis dasar tanpa korelasi empiris khusus tiap jenis pelapis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar bagi penurunan teori film kondensasi Nusselt di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai h dropwise yang optimis tanpa mengantisipasi penurunan menjadi filmwise setelah beberapa bulan operasi.</p>
  </details>

  <details>
  <summary><h3>B. Peran gas tak terkondensasi (non-condensable gas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kehadiran sedikit udara atau gas tak terkondensasi di dalam kondensor menurunkan koefisien h secara drastis (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akumulasi gas tak terkondensasi di antarmuka cairan-uap.</li>
    <li>Timbulnya tahanan difusi massa yang harus dilalui uap untuk mencapai permukaan dingin.</li>
    <li>Penurunan tekanan parsial uap lokal sehingga T_sat di antarmuka ikut turun.</li>
    <li>Contoh angka: hanya 1 persen massa udara dapat memangkas laju kondensasi uap air hingga lebih dari 40-50 persen.</li>
    <li>Peran ejector dan pompa vakum untuk membuang udara dari kondensor pembangkit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gas tak terkondensasi bertindak sebagai selimut difusi tak terlihat yang memblokir uap mencapai dinding dingin sehingga laju kondensasi anjlok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tekanan total: P_total = P_v,interface + P_air,interface.</p>
  <ul>
    <li>Periksa kekedapan vakum dan saluran venting gas tak terkondensasi.</li>
    <li>Pantau perbedaan suhu antara uap masuk dan kondensat keluar.</li>
    <li>Bersihkan udara yang terjebak secara berkala selama operasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada kondensor vakum uap air, apa yang terjadi pada suhu kondensasi lokal bila udara bocor masuk dan menempati 20 persen tekanan total? Kunci jawaban: Tekanan parsial uap turun ke 80 persen, menurunkan suhu jenuh lokal dan mengurangi beda temperatur efektif terhadap air pendingin.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan kualitatif dan termodinamika tekanan parsial dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting pada operasi dan pemeliharaan kondensor Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kebocoran udara kecil ke ruang vakum hanya menaikkan tekanan pompa sedikit tanpa mengganggu perpindahan kalor.</p>
  </details>

  <details>
  <summary><h3>C. Uap jenuh vs uap lewat panas (superheated vapor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara menghitung beban kalor dan koreksi kalor laten ketika uap masuk ke kondensor dalam kondisi superheated (T_v > T_sat) (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kondensasi permukaan: selama T_s < T_sat, kondensasi tetap langsung terjadi.</li>
    <li>Tambahan panas sensibel pendinginan uap: c_p,v (T_v - T_sat).</li>
    <li>Modifikasi kalor laten efektif: h_fg* = h_fg + 0,68 c_p,l (T_sat - T_s) + c_p,v (T_v - T_sat).</li>
    <li>Mengapa superheat uap biasanya tidak meningkatkan koefisien h secara besar.</li>
    <li>Penggunaan pada desuperheater sebelum bagian kondensor utama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uap superheated dapat langsung mengembun di dinding dingin asalkan temperatur dinding di bawah T_sat pada tekanan lokal, dengan total pelepasan kalor mencakup bagian sensibel uap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>h_fg* = h_fg + 0,68 c_p,l (T_sat - T_s) + c_p,v (T_v - T_sat).</p>
  <ul>
    <li>Periksa T_s < T_sat(P).</li>
    <li>Tambahkan suku c_p,v (T_v - T_sat) ke kalor laten efektif bila uap superheated.</li>
    <li>Evaluasi laju massa kondensat m_dot = q / h_fg*.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Uap air masuk 1 atm (T_sat = 100 C, h_fg = 2257 kJ/kg, c_p,v = 2,0 kJ/kg K) pada suhu T_v = 150 C. Berapa tambahan energi sensibel uap per kg dibanding uap jenuh? Kunci jawaban: 2,0 * (150 - 100) = 100 kJ/kg (sekitar 4,4 persen dari h_fg).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan praktis Rohsenow untuk uap superheated.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan korelasi Nusselt pada Bab 11 dan 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengasumsikan uap tidak bisa mengembun sebelum seluruh massa uap mendingin rata menjadi 100 C.</p>
  </details>

  <details>
  <summary><h3>D. Kesetimbangan energi kondensat dan aliran pendingin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan laju kondensasi m_dot terhadap laju perpindahan kalor total q dan kenaikan suhu fluida pendingin (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan q = h A_s (T_sat - T_s) = m_dot * h_fg'.</li>
    <li>Sisi pendingin: q = m_dot_cool * c_p_cool * (T_out - T_in).</li>
    <li>Definisi h_fg' = h_fg + 0,68 c_p,l (T_sat - T_s) untuk memperhitungkan subcooling lapisan film.</li>
    <li>Perhitungan laju massa kondensat dalam kg/s atau kg/jam.</li>
    <li>Pengecekan batas konservasi energi kedua sisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kilogram uap yang mengembun melepaskan kalor laten terkoreksi h_fg' yang seluruhnya diserap oleh permukaan dingin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>m_dot = q / h_fg' = h A_s (T_sat - T_s) / h_fg'.</p>
  <ul>
    <li>Hitung kalor laten terkoreksi h_fg' = h_fg + 0,68 c_p,l (T_sat - T_s).</li>
    <li>Tentukan laju kalor q dari h A_s delta T.</li>
    <li>Bagi q dengan h_fg' untuk mendapatkan laju kondensat m_dot.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Kondensor memindahkan kalor q = 115 kW untuk uap air 1 atm dengan h_fg' = 2300 kJ/kg. Hitung laju massa kondensat dalam kg/s dan kg/jam. Kunci jawaban: m_dot = 115 / 2300 = 0,050 kg/s = 180 kg/jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi perpindahan kalor adiabatik ke lingkungan luar.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada seluruh latihan perhitungan Bab 11 sampai Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai h_fg mentah alih-alih h_fg' pada selisih suhu besar sehingga sedikit menaksir lebih laju kondensat.</p>
  </details>

  <details>
  <summary><h3>E. Latihan estimasi kenaikan efisiensi dropwise</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengurangan luas atau beda suhu yang dicapai bila koefisien sisi kondensasi meningkat 6 kali lipat akibat mode dropwise (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan tahanan konveksi sisi uap terhadap tahanan dinding dan sisi air pendingin.</li>
    <li>Mengapa peningkatan 6x pada h_uap tidak otomatis menaikkan U keseluruhan 6x.</li>
    <li>Menghitung koefisien menyeluruh U untuk kasus filmwise dan dropwise.</li>
    <li>Menginterpretasikan nilai tahanan pembatas (bottleneck termal).</li>
    <li>Rekomendasi keputusan investasi pelapisan permukaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Manfaat nyata dropwise condensation pada suatu penukar panas ditentukan oleh seberapa besar porsi tahanan sisi uap dibanding tahanan sisi pendingin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1/U = 1/h_cond + R_wall + 1/h_cool.</p>
  <ul>
    <li>Hitung 1/U untuk kedua kondisi menggunakan tahanan seri penuh.</li>
    <li>Bandingkan rasio U_drop / U_film.</li>
    <li>Identifikasi sisi fluida mana yang kini menjadi pembatas utama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada kondensor diketahui h_cool = 5000 W/m^2 K, R_wall diabaikan. Jika h_cond naik dari 5000 (filmwise) menjadi 30000 W/m^2 K (dropwise), hitung kenaikan U. Kunci jawaban: U_film = 1/(1/5000+1/5000) = 2500 W/m^2 K; U_drop = 1/(1/30000+1/5000) = 4286 W/m^2 K (naik 71 persen, bukan 6 kali lipat).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi satu dimensi tahanan seri bersih tanpa fouling.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung teori kondensasi dengan desain penukar panas Buku 42.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap menaikkan koefisien kondensasi 6 kali lipat pasti memperkecil ukuran kondensor menjadi seperenamnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Teori Film Kondensasi Nusselt: Pelat Vertikal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan solusi klasik Nusselt untuk ketebalan film laminer dan koefisien perpindahan kalor rata-rata pada pelat vertikal.</p>

  <details>
  <summary><h3>A. Asumsi klasik analisis laminer Nusselt</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyebutkan asumsi penyederhanaan yang dipakai Nusselt dalam menurunkan ketebalan lapisan film kondensat laminer di pelat vertikal (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran film cairan bersifat laminer, tunak (steady), dan berkecepatan lambat.</li>
    <li>Gaya geser uap di antarmuka cairan-uap diabaikan (uap diam).</li>
    <li>Profil temperatur di dalam lapisan film bersifat linier (konduksi murni).</li>
    <li>Sifat fisik cairan dianggap konstan pada temperatur film T_f = (T_s + T_sat)/2.</li>
    <li>Permukaan pelat bersih dan halus tanpa gelombang permukaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis klasik Nusselt mengidealkan aliran film sebagai keseimbangan sederhana antara gaya berat gravitasi yang menarik cairan turun dan gaya geser viskos dinding.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Profil kecepatan parabolik: u(y) = [ g (rho_l - rho_v) delta^2 / mu_l ] * [ y/delta - 0,5 (y/delta)^2 ].</p>
  <ul>
    <li>Periksa apakah aliran film masih dalam rezim laminer (Re_delta <= 30).</li>
    <li>Pastikan kecepatan uap tidak terlalu tinggi sehingga geser antarmuka kecil.</li>
    <li>Evaluasi sifat cairan pada T_f = (T_s + T_sat)/2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada asumsi profil temperatur linier di dalam film tipis tebal delta, berapa fluks kalor lokal q''(x)? Kunci jawaban: q''(x) = k_l * (T_sat - T_s) / delta(x).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi ideal berlaku akurat untuk film laminer (Re_delta <= 30).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi analitis bagi seluruh korelasi kondensasi Bab 11 sampai Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran koreksi Rohsenow h_fg' = h_fg + 0,68 c_p,l delta T pada selisih temperatur besar.</p>
  </details>

  <details>
  <summary><h3>B. Ketebalan film delta(x) dan koefisien lokal h_x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ketergantungan ketebalan film delta(x) sebanding x^(1/4) serta koefisien lokal h_x sebanding x^(-1/4) (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi profil kecepatan untuk mendapatkan laju massa film Gamma(x).</li>
    <li>Kesetimbangan energi antara pertambahan dGamma * h_fg dan konduksi k_l delta T / delta.</li>
    <li>Ketebalan film tumbuh dari nol di tepi atas sebanding x^(1/4).</li>
    <li>Alasan koefisien lokal h_x tertinggi di puncak atas dan makin kecil ke bawah.</li>
    <li>Rumus rata-rata h_L = (4/3) * h_x(L).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena lapisan cairan terus menebal akibat akumulasi kondensat dari atas ke bawah, tahanan konduksi makin besar sehingga efisiensi perpindahan kalor lokal menurun sepanjang tinggi pelat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>delta(x) = [ 4 k_l mu_l (T_sat - T_s) x / (g rho_l (rho_l - rho_v) h_fg') ]^(1/4); h_x = k_l / delta(x).</p>
  <ul>
    <li>Tentukan panjang karakteristik vertikal L dari tepi atas.</li>
    <li>Evaluasi ketebalan film maksimum di dasar pelat x = L.</li>
    <li>Ambil h_L = (4/3) * (k_l / delta(L)).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika tinggi pelat vertikal x meningkat dari 0,1 m ke 1,6 m (16 kali lipat), bagaimana perubahan ketebalan film delta(x) dan koefisien lokal h_x? Kunci jawaban: delta naik 16^(1/4) = 2 kali lipat; h_x turun menjadi setengahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pelat vertikal laminer bebas gelombang.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dirata-ratakan untuk menghasilkan persamaan h_L pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap koefisien kondensasi tetap seragam di seluruh tinggi pelat vertikal.</p>
  </details>

  <details>
  <summary><h3>C. Korelasi rata-rata Nusselt pelat vertikal (Re <= 30)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien kondensasi rata-rata h_L untuk pelat vertikal setinggi L pada rezim laminer bebas gelombang (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku konstanta 0,943 untuk rezim laminer murni (Re_delta <= 30).</li>
    <li>Evaluasi sifat rho_l, k_l, mu_l, c_p,l pada T_f; rho_v dan h_fg pada T_sat.</li>
    <li>Penggunaan h_fg' = h_fg + 0,68 c_p,l (T_sat - T_s).</li>
    <li>Hubungan antara laju kalor q, luas L * W, dan bilangan Reynolds film Re_delta.</li>
    <li>Pentingnya memverifikasi Re_delta setelah menghitung h_L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Nusselt dengan konstanta 0,943 adalah titik acuan utama untuk menghitung laju kondensasi pada dinding vertikal pendek atau beda suhu kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>h_L = 0,943 * [ g rho_l (rho_l - rho_v) k_l^3 h_fg' / (mu_l (T_sat - T_s) L) ]^(1/4).</p>
  <ul>
    <li>Hitung h_L memakai konstanta 0,943.</li>
    <li>Hitung q = h_L A (T_sat - T_s) dan m_dot = q / h_fg'.</li>
    <li>Evaluasi Re_delta = 4 m_dot / (W mu_l) dan cocokkan dengan batas 30.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika selisih suhu (T_sat - T_s) dinaikkan menjadi 16 kali lipat pada pelat yang sama, bagaimana perubahan koefisien h_L dan laju kalor q? Kunci jawaban: h_L turun menjadi 16^(-1/4) = 0,5 kali, namun q = h_L A delta T tetap naik 0,5 * 16 = 8 kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Sah hanya bila Re_delta = 4 m_dot / (W mu_l) <= 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat pengecekan rezim gelombang dan turbulen pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi apakah Re_delta benar-benar <= 30 setelah menghitung h_L.</p>
  </details>

  <details>
  <summary><h3>D. Pelat miring dengan sudut theta terhadap vertikal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan korelasi pelat vertikal untuk permukaan miring dengan mengganti gravitasi g menjadi komponen sejajar pelat g cos(theta) (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut theta diukur dari sumbu vertikal (theta = 0 vertikal).</li>
    <li>Gaya gravitasi efektif sejajar permukaan adalah g cos(theta).</li>
    <li>Dampak kemiringan terhadap penurunan h_L sebanding (cos theta)^(1/4).</li>
    <li>Keterbatasan saat sudut mendekati 90 derajat (pelat horizontal).</li>
    <li>Penggunaan pada permukaan atap penukar panas dan kolektor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memiringkan dinding kondensasi melemahkan tarikan gravitasi sepanjang film sehingga ketebalan cairan sedikit bertambah dan koefisien h sedikit menurun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>h_L,miring = h_L,vertikal * (cos theta)^(1/4) untuk 0 <= theta <= 60 derajat.</p>
  <ul>
    <li>Pastikan definisi sudut theta diukur dari garis vertikal.</li>
    <li>Ganti g dengan g cos(theta) di dalam akar pangkat empat.</li>
    <li>Verifikasi bahwa theta tidak terlalu dekat dengan 90 derajat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah pelat vertikal dimiringkan 60 derajat dari sumbu vertikal (cos 60 = 0,5). Berapa persen koefisien h_L turun? Kunci jawaban: (0,5)^(1/4) = 0,841 (turun sekitar 15,9 persen).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku saat pelat tepat horizontal (theta = 90 derajat).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan efisiensi desain kondensor miring.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur sudut theta dari bidang horizontal tetapi tetap memakai fungsi cos(theta) alih-alih sin(theta).</p>
  </details>

  <details>
  <summary><h3>E. Latihan numerik penuh pelat vertikal Nusselt</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan perhitungan lengkap tinggi pelat vertikal 0,5 m untuk uap air 1 atm sampai memperoleh h_L, q, m_dot, dan pemeriksaan Re_delta (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat air pada T_f = 90 C: rho_l = 965 kg/m^3, k_l = 0,675 W/m K, mu_l = 3,15e-4 Pa s, c_p,l = 4206 J/kg K.</li>
    <li>Sifat uap pada T_sat = 100 C: rho_v = 0,6 kg/m^3, h_fg = 2,257e6 J/kg.</li>
    <li>Menghitung h_fg' untuk T_s = 80 C (delta T = 20 K).</li>
    <li>Mengevaluasi h_L dan daya kalor per meter lebar W = 1 m.</li>
    <li>Memeriksa bilangan Reynolds film Re_delta di dasar pelat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu contoh numerik dari sifat hingga cek Re_delta memantapkan seluruh alur kerja perancangan kondensasi film.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek Re_delta = 4 * m_dot / (W * mu_l).</p>
  <ul>
    <li>Hitung h_fg' terlebih dahulu.</li>
    <li>Evaluasi h_L memakai tinggi aliran L = 0,5 m.</li>
    <li>Hitung m_dot dan verifikasi Re_delta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Hitung h_fg' untuk delta T = 20 K dengan data di atas. Kunci jawaban: h_fg' = 2,257e6 + 0,68 * 4206 * 20 = 2,257e6 + 57.202 = 2,314e6 J/kg (2314 kJ/kg).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh standar air 1 atm pada pelat datar bersih.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil Re_delta menentukan apakah harus berpindah ke korelasi gelombang/turbulen Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan W (lebar pelat) pada posisi L (tinggi aliran) di dalam rumus Nusselt.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Rezim Gelombang dan Turbulen pada Film Vertikal</h2></summary>

<p><strong>Catatan:</strong> Bab ini melanjutkan analisis Nusselt ketika film kondensat menebal, muncul gelombang permukaan, hingga menjadi aliran turbulen pada pelat tinggi.</p>

  <details>
  <summary><h3>A. Bilangan Reynolds film dan tiga rezim aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan bilangan Reynolds film Re_delta dan batas transisi antara laminer bebas gelombang, laminer bergelombang, dan turbulen (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Re_delta = 4 m_dot / (P * mu_l), dengan P keliling basah (W untuk pelat datar, pi*D untuk tabung vertikal).</li>
    <li>Rezim 1: Laminer bebas gelombang (Re_delta <= 30).</li>
    <li>Rezim 2: Laminer bergelombang / wavy laminar (30 < Re_delta <= 1800).</li>
    <li>Rezim 3: Turbulen (Re_delta > 1800).</li>
    <li>Mengapa gelombang meningkatkan h sekitar 20 persen dibanding prediksi Nusselt murni.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan cairan yang mengalir panjang di dinding vertikal membentuk riak gelombang yang mengaduk film dan meningkatkan perpindahan kalor di atas prediksi laminer murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Re_delta = 4 * m_dot / (P * mu_l) = 4 * h_L * L * (T_sat - T_s) / (mu_l * h_fg').</p>
  <ul>
    <li>Hitung keliling basah P dengan tepat (W atau pi D).</li>
    <li>Evaluasi Re_delta dari laju kondensat.</li>
    <li>Pilih korelasi sesuai pita Re_delta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Tabung vertikal berdiameter luar D = 0,04 m mengembunkan uap dengan laju m_dot = 0,01 kg/s (mu_l = 3,15e-4 Pa s). Hitung Re_delta dan tentukan rezimnya. Kunci jawaban: P = pi * 0,04 = 0,1257 m; Re_delta = 4*0,01 / (0,1257*3,15e-4) = 1010 (wavy laminar).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Re_delta standar dari Bergman dan Cengel (sekitar 30 dan 1800).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan korelasi mana di subbab B atau C yang sah dipakai.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai diameter dalam pipa padahal uap mengembun di permukaan luar pipa vertikal.</p>
  </details>

  <details>
  <summary><h3>B. Korelasi Kutateladze untuk film bergelombang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien kondensasi rata-rata h_L pada rezim wavy laminar (rentang Re_delta antara 30 hingga 1800) menggunakan persamaan Kutateladze (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk korelasi Kutateladze dalam bentuk bilangan Nusselt kondensasi.</li>
    <li>Penggunaan konstanta panjang karakteristik (nu_l^2 / g)^(1/3).</li>
    <li>Alasan nilai h_L pada rezim bergelombang lebih besar dari prediksi 0,943 Nusselt.</li>
    <li>Bentuk eksplisit atau iteratif bersama Re_delta.</li>
    <li>Transisi mulus pada Re_delta = 30 dan Re_delta = 1800.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi Kutateladze menangkap peningkatan perpindahan kalor akibat riak permukaan pada lapisan kondensat vertikal sedang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>h_L * (nu_l^2 / g)^(1/3) / k_l = Re_delta / [ 1,08 Re_delta^1,22 - 5,2 ].</p>
  <ul>
    <li>Hitung atau asumsikan awal Re_delta dalam rentang 30-1800.</li>
    <li>Evaluasi bilangan tak berdimensi Kutateladze.</li>
    <li>Hitung h_L lalu cek ulang konsistensi Re_delta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika pada suatu kondensor vertikal diperoleh Re_delta = 500, hitung nilai bilangan Nusselt kondensasi tak berdimensi dari Kutateladze. Kunci jawaban: 500^1,22 = 1966; penyebut = 1,08*1966 - 5,2 = 2118; hasil = 500 / 2118 = 0,236.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada 30 < Re_delta <= 1800 untuk fluida diam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani rumus Nusselt laminer (Bab 11) menuju turbulen Labuntsov (subbab C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Kutateladze di luar rentang Re_delta <= 1800.</p>
  </details>

  <details>
  <summary><h3>C. Korelasi Labuntsov untuk film turbulen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien kondensasi rata-rata h_L pada dinding sangat tinggi ketika Re_delta > 1800 menggunakan korelasi Labuntsov (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh bilangan Prandtl cairan Pr_l pada perpindahan kalor turbulen.</li>
    <li>Bentuk persamaan Labuntsov untuk Re_delta > 1800.</li>
    <li>Mengapa pada rezim turbulen h_L justru mulai naik kembali seiring bertambahnya tinggi L.</li>
    <li>Dampak positif turbulensi pada menara pendingin dan evaporator film jatuh tinggi.</li>
    <li>Ketentuan iterasi numerik jika L diketahui dan Re_delta dicari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika film kondensat cukup tebal hingga menjadi turbulen, pusaran aliran mengaduk seluruh ketebalan film sehingga koefisien h tidak lagi turun terhadap tinggi pelat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>h_L * (nu_l^2 / g)^(1/3) / k_l = Re_delta / [ 8750 + 58 Pr_l^(-0,5) (Re_delta^0,75 - 253) ].</p>
  <ul>
    <li>Pastikan Re_delta > 1800.</li>
    <li>Evaluasi Pr_l pada temperatur film T_f.</li>
    <li>Substitusi ke persamaan Labuntsov dan cek ulang Re_delta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada kondensor vertikal turbulen dengan Re_delta = 3000 dan Pr_l = 2,0, hitung penyebut rumus Labuntsov. Kunci jawaban: 3000^0,75 = 405,4; 405,4 - 253 = 152,4; Pr^(-0,5) = 0,7071; penyebut = 8750 + 58*0,7071*152,4 = 8750 + 6250 = 15.000; Nu = 3000/15000 = 0,200.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada Re_delta > 1800.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tiga rezim penuh dinding vertikal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor Pr_l^(-0,5) pada cairan berviskositas tinggi seperti oli atau glikol.</p>
  </details>

  <details>
  <summary><h3>D. Tabung vertikal vs pelat vertikal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan syarat kapan permukaan luar tabung silinder vertikal dapat dihitung memakai persamaan pelat datar vertikal dengan keliling P = pi * D (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kelengkungan diabaikan: diameter tabung D jauh lebih besar daripada ketebalan film delta.</li>
    <li>Kesamaan formula h_L dengan P = pi * D untuk menghitung Re_delta.</li>
    <li>Penggunaan tabung vertikal pada evaporator film jatuh industri kimia.</li>
    <li>Kelebihan drainase cepat pada pipa pendek dibanding pipa tinggi.</li>
    <li>Perbandingan performa tabung vertikal vs tabung horizontal (Bab 13).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama tebal lapisan kondensat jauh lebih tipis dari jari-jari tabung, seluruh korelasi pelat vertikal berlaku langsung pada permukaan luar tabung vertikal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat pendekatan pelat datar: D >> delta(L) (umumnya selalu terpenuhi untuk D > 10 mm).</p>
  <ul>
    <li>Verifikasi bahwa D jauh lebih besar dari tebal film.</li>
    <li>Gunakan tinggi L tabung sebagai panjang karakteristik.</li>
    <li>Gunakan P = pi * D pada rumus Re_delta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah tabung vertikal D = 25 mm memiliki tebal film maksimum 0,15 mm. Apakah pendekatan pelat datar sah dipakai? Kunci jawaban: Ya, rasio delta / (D/2) = 0,15 / 12,5 = 1,2 persen (sangat kecil).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk kondensasi di permukaan luar tabung vertikal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri pelat (Bab 11-12) dengan kondensasi tabung horizontal (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan rumus tabung vertikal (pakai tinggi L) dengan tabung horizontal (pakai diameter D).</p>
  </details>

  <details>
  <summary><h3>E. Latihan iterasi memilih rezim kondensasi vertikal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan prosedur coba-cek (trial-and-error) sistematis untuk menentukan rezim yang tepat bila Re_delta belum diketahui di awal (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: tebak awal rezim laminer (0,943).</li>
    <li>Langkah 2: hitung h_L dan Re_delta hasil.</li>
    <li>Langkah 3: bila Re_delta > 30, beralih ke persamaan Kutateladze (atau Labuntsov bila > 1800).</li>
    <li>Langkah 4: ulangi 2-3 kali hingga nilai Re_delta konvergen.</li>
    <li>Catat nilai akhir h_L, q, dan m_dot.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur berurutan mulai dari asumsi laminer menjamin kita selalu berakhir pada korelasi yang konsisten dengan bilangan Reynolds film sebenarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria berhenti iterasi: Re_delta hasil berada dalam pita rezim rumus yang sama dengan yang dipakai.</p>
  <ul>
    <li>Mulai dengan korelasi 0,943.</li>
    <li>Periksa nilai Re_delta.</li>
    <li>Pindah ke Kutateladze atau Labuntsov sesuai pita hingga konsisten.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Anda menghitung kondensasi memakai rumus Nusselt 0,943 dan mendapatkan Re_delta = 180. Apa langkah selanjutnya? Kunci jawaban: Karena 180 berada di antara 30 dan 1800, beralihlah ke korelasi Kutateladze (wavy laminar) dan hitung ulang h_L serta Re_delta.</p>

  <h4>Batas Cakupan</h4>
  <p>Alur kerja desain standar buku teks.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup analisis dinding vertikal sebelum berpindah ke bank tabung horizontal di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada hasil pertama 0,943 walaupun Re_delta terhitung jauh melewati 30.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kondensasi pada Silinder Horizontal dan Bank Tabung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas konfigurasi kondensor paling umum di pembangkit listrik dan HVAC: uap mengembun di permukaan luar pipa horizontal bertingkat.</p>

  <details>
  <summary><h3>A. Korelasi Nusselt untuk satu tabung horizontal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien kondensasi rata-rata h_D pada permukaan luar satu tabung silinder horizontal berdiameter D (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku korelasi dengan konstanta 0,729 (untuk silinder horizontal) dan 0,815 (untuk bola).</li>
    <li>Perbandingan performa satu tabung horizontal (panjang L) vs satu tabung vertikal (panjang L).</li>
    <li>Alasan tabung horizontal jauh lebih unggul: karena D << L sehingga film tetap sangat tipis.</li>
    <li>Evaluasi sifat cairan pada T_f dan uap/h_fg pada T_sat.</li>
    <li>Asumsi aliran film di sekitar silinder tetap laminer.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meletakkan tabung secara horizontal memangkas jarak alir gravitasi cairan dari panjang tabung L menjadi sekadar setengah keliling diameter D sehingga koefisien h melonjak tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>h_D = 0,729 * [ g rho_l (rho_l - rho_v) k_l^3 h_fg' / (mu_l (T_sat - T_s) D) ]^(1/4).</p>
  <ul>
    <li>Gunakan diameter luar tabung D sebagai panjang karakteristik.</li>
    <li>Hitung h_fg' = h_fg + 0,68 c_p,l (T_sat - T_s).</li>
    <li>Evaluasi h_D memakai konstanta 0,729.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Bandingkan h satu tabung horizontal (D = 0,025 m, C = 0,729) dengan tabung vertikal sama (L = 2,0 m, C = 0,943). Berapa rasio h_horiz / h_vert? Kunci jawaban: (0,729 / 0,943) * (2,0 / 0,025)^(1/4) = 0,773 * (80)^(1/4) = 0,773 * 2,99 = 2,31 kali lebih tinggi!</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada tabung tunggal horizontal bersih di uap diam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan bank tabung bertingkat pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan panjang tabung L alih-alih diameter luar D ke dalam persamaan 0,729.</p>
  </details>

  <details>
  <summary><h3>B. Efek tetesan pada bank tabung vertikal N baris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan koefisien h untuk satu kolom vertikal berisi N tabung horizontal di mana kondensat dari tabung atas menetes membasahi tabung bawah (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Nusselt untuk N baris tabung bertumpuk: h_{D,N} = h_{D,1} * N^(-1/4).</li>
    <li>Mengapa tabung paling atas selalu memindahkan kalor paling tinggi.</li>
    <li>Alasan korelasi N^(-1/4) bersifat konservatif (tetesan nyata menimbulkan percikan yang mengaduk film).</li>
    <li>Pentingnya memisahkan jumlah baris vertikal N dari jumlah kolom horizontal.</li>
    <li>Penggunaan pola segitiga (staggered) untuk mengurangi efek penetesan langsung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika N tabung disusun tepat berurutan vertikal, akumulasi tetesan kondensat menebalkan lapisan cairan pada tabung bawah sehingga koefisien rata-rata turun sebanding N^(-1/4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>h_{D,N} = 0,729 * [ g rho_l (rho_l - rho_v) k_l^3 h_fg' / (N * mu_l (T_sat - T_s) D) ]^(1/4) = h_{D,1} * N^(-1/4).</p>
  <ul>
    <li>Tentukan jumlah baris tabung N yang bertumpuk vertikal.</li>
    <li>Hitung h_{D,1} untuk satu tabung tunggal.</li>
    <li>Kalikan dengan N^(-1/4) untuk mendapatkan h rata-rata.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah bank kondensor memiliki 16 baris vertikal tabung horizontal dengan h tabung tunggal 10.000 W/m^2 K. Hitung h rata-rata bank tabung menurut Nusselt. Kunci jawaban: 10.000 * 16^(-1/4) = 10.000 * 0,5 = 5.000 W/m^2 K.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada susunan tabung tepat sejajar vertikal (in-line) tanpa drainase miring.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menghitung luas total kondensor shell-and-tube Buku 42.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan jumlah total seluruh tabung dalam kondensor ke dalam N alih-alih hanya jumlah baris vertikal per kolom.</p>
  </details>

  <details>
  <summary><h3>C. Susunan sirip rendah dan drainase kondensat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai cara tabung bersirip rendah (low-finned tubes) dan pelat pemiringan membantu menaikkan laju kondensasi pada kondensor kompak (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek tegangan permukaan yang menarik kondensat dari puncak sirip ke lembah.</li>
    <li>Lapisan cairan sangat tipis di ujung sirip menghasilkan h lokal luar biasa besar.</li>
    <li>Risiko penahanan cairan (flooding) di celah sirip yang terlalu rapat untuk fluida ber-sigma tinggi (air).</li>
    <li>Keunggulan utama sirip rendah pada refrigeran bertension permukaan rendah.</li>
    <li>Penggunaan alur drainase agar kondensat tidak menggenangi tabung bawah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabung bersirip rendah sangat efektif meningkatkan kapasitas kondensor refrigeran karena mampu memperluas area sekaligus menipiskan lapisan cairan di puncak sirip.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efektivitas sirip bergantung pada perbandingan jarak antar sirip terhadap panjang kapiler fluida.</p>
  <ul>
    <li>Periksa nilai tegangan permukaan fluida kerja.</li>
    <li>Pastikan jarak antar sirip cukup lebar agar tidak terjadi flooding.</li>
    <li>Rancang jalur drainase bawah yang lancar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa tabung bersirip mikro sangat rapat lebih sukses pada kondensor refrigeran (R-134a) dibanding kondensor uap air bertekanan atmosfer? Kunci jawaban: Karena air memiliki tegangan permukaan tinggi sehingga cairan mudah terjebak (flooding) di antara celah sirip rapat.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep praktis peningkatan performa kondensor.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori tegangan permukaan Bab 1 dengan perangkat industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang celah sirip terlalu sempit pada uap air sehingga seluruh ruang antar sirip terisi air diam.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan jumlah tabung dan panjang kondensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang L dan jumlah total tabung yang dibutuhkan sebuah kondensor horizontal untuk mengembunkan beban uap q tertentu (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas perpindahan kalor total sisi luar: A_s = M_total * pi * D * L.</li>
    <li>Hubungan q = h_{D,N} * A_s * (T_sat - T_s) (bila sisi pendingin diketahui melalui T_s).</li>
    <li>Pemisahan jumlah baris vertikal N dan jumlah tabung per baris.</li>
    <li>Perhitungan laju kondensat total m_dot = q / h_fg'.</li>
    <li>Verifikasi kecepatan aliran air pendingin di dalam tabung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menggabungkan nilai h_{D,N} dari subbab B ke persamaan laju kalor, ukuran fisik bank tabung kondensor dapat ditentukan secara langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>M_total = q / (h_{D,N} * pi * D * L * (T_sat - T_s)).</p>
  <ul>
    <li>Hitung luas satu tabung A_1 = pi * D * L.</li>
    <li>Hitung total luas A_s yang diperlukan dari beban kalor q.</li>
    <li>Bagi A_s dengan A_1 lalu bulatkan ke atas ke susunan baris yang rapi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah kondensor butuh luas total A_s = 15,71 m^2 dengan tabung D = 0,025 m dan panjang L = 2,0 m. Berapa jumlah total tabung yang dibutuhkan? Kunci jawaban: Luas per tabung = pi * 0,025 * 2,0 = 0,1571 m^2; jumlah tabung = 15,71 / 0,1571 = 100 tabung.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi temperatur permukaan luar tabung seragam T_s.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan parameter geometri menuju perhitungan LMTD Buku 42.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan luas penampang dalam pipa alih-alih luas permukaan luar pi * D * L.</p>
  </details>

  <details>
  <summary><h3>E. Latihan desain bank tabung 10 x 10 uap air</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung h rata-rata, daya total, dan laju kondensat untuk sebuah susunan kondensor 10 baris vertikal kali 10 kolom tabung horizontal (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan M_total = 100 tabung dan N = 10 baris vertikal.</li>
    <li>Menghitung h_{D,1} dan h_{D,10} = h_{D,1} * 10^(-1/4).</li>
    <li>Menghitung q_total dan laju kondensat m_dot.</li>
    <li>Membandingkan kapasitas terhadap kasus susunan miring/staggered.</li>
    <li>Menyusun ringkasan data teknis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus bank 10 x 10 membedakan dengan tegas peran jumlah total tabung (untuk luas A_s) dan jumlah baris vertikal N (untuk ketebalan film).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>10^(-1/4) = 0,5623.</p>
  <ul>
    <li>Pisahkan N (jumlah baris vertikal) dari total tabung M.</li>
    <li>Hitung h_{D,N} menggunakan N^(-1/4).</li>
    <li>Hitung daya total menggunakan luas seluruh M tabung.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika satu tabung tunggal memiliki h_{D,1} = 12.000 W/m^2 K, berapa h_{D,10} untuk susunan 10 baris vertikal x 10 kolom? Kunci jawaban: 12.000 * 10^(-1/4) = 12.000 * 0,5623 = 6.748 W/m^2 K (yang dipakai adalah N = 10, bukan 100).</p>

  <h4>Batas Cakupan</h4>
  <p>Konfigurasi susunan lurus in-line.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup analisis kondensasi eksternal sebelum beralih ke kondensasi dalam pipa Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan dengan 100^(-1/4) karena salah mengira N adalah jumlah seluruh tabung.</p>
  </details>

  <details>
  <summary><h3>F. Pengaruh kecepatan uap silang (vapor shear)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana aliran uap berkecepatan tinggi melintang di atas bank tabung horizontal membantu menipiskan film dan menaikkan h (Welty et al., 2019, Bab 21).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya geser uap mendorong cairan mengalir lebih cepat memutari sisi tabung.</li>
    <li>Penurunan ketebalan film di sisi depan dan puncak tabung.</li>
    <li>Peningkatan koefisien h dibanding korelasi uap diam Nusselt.</li>
    <li>Risiko getaran tabung (flow-induced vibration) dan erosi bila kecepatan uap ekstrem.</li>
    <li>Pentingnya distribusi saluran masuk uap yang merata di kondensor besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kondensor pembangkit berkecepatan uap besar, gaya geser antarmuka ikut mempercepat drainase kondensat sehingga hasil nyata sering lebih baik daripada prediksi konservatif uap diam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Korelasi uap diam Nusselt selalu menjadi batas bawah aman bagi kecepatan uap rendah hingga sedang.</p>
  <ul>
    <li>Perkirakan kecepatan uap masuk di antara celah tabung.</li>
    <li>Gunakan korelasi Nusselt uap diam sebagai batas bawah konservatif.</li>
    <li>Pasang pelat impingement pada nosel masuk uap berkecepatan tinggi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa uap berkecepatan tinggi yang menghantam langsung satu sisi bank tabung perlu diberi pelat penyebar (impingement baffle)? Kunci jawaban: Untuk mencegah erosi mekanis dan getaran tabung akibat tumbukan uap berkecepatan tinggi serta meratakan aliran uap.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep fisis kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas berlakunya asumsi uap diam Nusselt.</p>

  <h4>Kesalahan umum</h4>
  <p>Meningkatkan kecepatan masuk uap tanpa batas sehingga memicu getaran lelah dan kebocoran tabung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Kondensasi di Dalam Pipa Horizontal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan pola aliran dan perhitungan praktis ketika uap mengembun di dalam tabung kondensor (seperti pada AC dan pendingin udara).</p>

  <details>
  <summary><h3>A. Pola aliran uap-cair dalam pipa horizontal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan perubahan pola aliran sepanjang pipa kondensor horizontal dari uap jenuh masuk (x = 1) menuju cairan penuh keluar (x = 0) (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju uap tinggi di awal: annular flow (lapisan film seragam di sekeliling dinding).</li>
    <li>Laju uap sedang: stratified-wavy flow (cairan mengumpul di dasar pipa dengan gelombang).</li>
    <li>Laju uap rendah: stratified flow (lapisan kondensat tenang di dasar pipa).</li>
    <li>Transisi menuju slug/plug flow lalu cairan subcooled penuh di ujung keluar.</li>
    <li>Pengaruh gravitasi yang membuat sisi atas pipa lebih tipis filmnya dibanding dasar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari pipa evaporator yang berubah dari basah ke kering, kondensor dalam pipa berubah dari inti uap cepat menjadi kolam cairan yang perlahan memenuhi dasar pipa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bilangan Reynolds uap masuk: Re_{v,i} = 4 m_dot / (pi D mu_v).</p>
  <ul>
    <li>Hitung bilangan Reynolds uap masuk Re_{v,i}.</li>
    <li>Identifikasi apakah dominan geser uap (Re_v tinggi) atau gravitasi (Re_v rendah).</li>
    <li>Pilih korelasi Chato atau Dobson-Chato/Akers yang sesuai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada kondensor AC pipa horizontal, di bagian manakah ketebalan film cairan paling tipis dan koefisien h lokal paling tinggi? Kunci jawaban: Di dekat ujung masuk pipa (kualitas uap x tinggi, pola annular cepat).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan kualitatif pola aliran internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan korelasi mana di subbab B atau C yang sesuai.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh panjang pipa kondensor tetap dalam pola annular walaupun kecepatan uap sudah sangat lambat.</p>
  </details>

  <details>
  <summary><h3>B. Korelasi Chato untuk kecepatan uap rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung koefisien kondensasi rata-rata h_D di dalam tabung horizontal pada laju aliran uap rendah menggunakan persamaan Chato (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keberlakuan Chato: Re_{v,i} < 35.000.</li>
    <li>Kemiripan bentuk dengan persamaan Nusselt luar tabung dengan konstanta 0,555.</li>
    <li>Penggunaan kalor laten terkoreksi khusus Chato: h_fg' = h_fg + (3/8) c_p,l (T_sat - T_s).</li>
    <li>Alasan konstanta 0,555 lebih rendah dari 0,729 (sebagian dasar pipa tergenang kondensat lambat).</li>
    <li>Evaluasi sifat cairan pada T_f = (T_s + T_sat)/2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi Chato memberikan estimasi sederhana dan konservatif untuk kondensasi di dalam pipa ketika gravitasi mendominasi atas gaya geser uap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>h_D = 0,555 * [ g rho_l (rho_l - rho_v) k_l^3 h_fg' / (mu_l (T_sat - T_s) D) ]^(1/4), untuk Re_{v,i} < 35.000.</p>
  <ul>
    <li>Periksa Re_{v,i} = 4 m_dot / (pi D mu_v) < 35.000.</li>
    <li>Hitung h_fg' = h_fg + 0,375 c_p,l (T_sat - T_s).</li>
    <li>Evaluasi h_D menggunakan diameter dalam tabung D.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika tabung luar (0,729) dan dalam (0,555) memiliki diameter D serta sifat sama, berapa persen lebih rendah koefisien kondensasi internal Chato? Kunci jawaban: (0,729 - 0,555) / 0,729 = 23,9 persen lebih rendah karena genangan cairan di dasar pipa.</p>

  <h4>Batas Cakupan</h4>
  <p>Sah hanya untuk kecepatan uap rendah (Re_{v,i} < 35.000).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung teori Nusselt Bab 13 dengan desain kondensor AC.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus Chato pada aliran uap berkecepatan sangat tinggi yang didominasi geser annular.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip kondensasi kecepatan uap tinggi (annular)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pada laju aliran uap tinggi (Re_{v,i} >= 35.000), gaya geser uap mendominasi dan meningkatkan h drastis dibanding Chato (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran inti uap cepat meratakan lapisan film di sekeliling dinding dalam pipa.</li>
    <li>Korelasi geser tinggi tidak lagi banyak bergantung pada gravitasi g.</li>
    <li>Konsep fluks massa total G = m_dot / A_c sebagai variabel kunci.</li>
    <li>Kenaikan serentak koefisien h dan kehilangan tekan gesekan dua fasa.</li>
    <li>Trade-off optimasi diameter tabung pada kondensor berpendingin udara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika kecepatan uap tinggi, perpindahan kalor internal dikendalikan oleh gesekan antarmuka uap-cair yang menipiskan lapisan film di seluruh keliling pipa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fluks massa: G = m_dot / ((pi/4) D^2) (kg/m^2 s).</p>
  <ul>
    <li>Evaluasi fluks massa G dan Re_{v,i}.</li>
    <li>Pilih korelasi berbasis geser uap bila Re_{v,i} >= 35.000.</li>
    <li>Periksa batas penurunan tekanan dua fasa yang diizinkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Bila diameter dalam pipa kondensor diperkecil separuhnya pada laju massa m_dot tetap, berapa kali lipat fluks massa G meningkat? Kunci jawaban: Karena G berbanding terbalik dengan D^2, G naik 4 kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep fisis tanpa penurunan korelasi kompleks Shah atau Cavallini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan optimasi ukuran tabung pada sistem refrigerasi dan Buku 42.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperkecil diameter tabung terlalu ekstrem hanya demi menaikkan h hingga rugi tekan membuat kerja kompresor melonjak.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung panjang pipa kondensor yang diperlukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan panjang total pipa L untuk mengembunkan seluruh uap masuk menjadi cairan jenuh pada temperatur dinding T_s diketahui (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung beban kalor total q = m_dot * h_fg'.</li>
    <li>Menghitung h_D internal memakai Chato (atau korelasi sesuai).</li>
    <li>Menghitung panjang L = q / (h_D * pi * D * (T_sat - T_s)).</li>
    <li>Menambahkan margin panjang untuk zona subcooling cair bila diperlukan.</li>
    <li>Memeriksa kelayakan tata letak pipa melingkar/serpentine.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesetimbangan energi keseluruhan menentukan berapa meter panjang pipa yang harus disediakan agar seluruh aliran uap berubah menjadi cairan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>L = m_dot * h_fg' / (h_D * pi * D * (T_sat - T_s)).</p>
  <ul>
    <li>Hitung beban kalor total q = m_dot * h_fg'.</li>
    <li>Pastikan memakai diameter dalam D.</li>
    <li>Hitung panjang L dan bagi menjadi beberapa jalur (pass) bila terlalu panjang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Refrigeran m_dot = 0,02 kg/s (h_fg' = 180 kJ/kg) mengembun di pipa D = 0,01 m dengan h_D = 1500 W/m^2 K dan delta T = 10 K. Hitung panjang pipa L. Kunci jawaban: q = 3600 W; daya/meter = 1500 * pi * 0,01 * 10 = 471,2 W/m; L = 3600 / 471,2 = 7,64 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan temperatur dinding pipa hampir seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan dalam perancangan koil kondensor.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter luar pipa alih-alih diameter dalam D saat menghitung luas kondensasi internal.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cek syarat Chato dan evaluasi daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah suatu kasus aliran uap di dalam pipa horizontal memenuhi syarat Chato lalu menghitung kapasitas kondensasinya (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung Re_{v,i} = 4 m_dot / (pi D mu_v).</li>
    <li>Membandingkan terhadap batas 35.000.</li>
    <li>Menghitung h_fg' versi Chato.</li>
    <li>Menghitung h_D dan laju kondensasi untuk panjang pipa tertentu.</li>
    <li>Mengecek konsistensi satuan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memeriksa bilangan Reynolds uap masuk mencegah penerapan korelasi aliran gravitasi pada pipa berkecepatan tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas keputusan: Re_{v,i} < 35.000 -> Chato valid.</p>
  <ul>
    <li>Gunakan mu_v saat mengecek Re_{v,i}.</li>
    <li>Gunakan mu_l pada temperatur film saat mengevaluasi h_D.</li>
    <li>Tulis kesimpulan kelayakan korelasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Uap air (mu_v = 1,2e-5 Pa s) mengalir m_dot = 0,005 kg/s di dalam pipa D = 0,02 m. Hitung Re_{v,i} dan tentukan apakah Chato boleh dipakai. Kunci jawaban: Re_{v,i} = 4*0,005 / (pi*0,02*1,2e-5) = 26.526 < 35.000 (ya, boleh dipakai).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh evaluasi syarat rezim.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan aliran internal sebelum beralih ke perpindahan massa campuran uap-gas di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan viskositas uap mu_v (untuk Re_{v,i}) dari viskositas cairan mu_l (untuk rumus h_D Chato).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pengantar Kondensasi dari Campuran Uap dan Gas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan dasar perpindahan massa secara konseptual saat uap mengembun dari campuran udara lembap (aplikasi dehumidifikasi dan pendinginan).</p>

  <details>
  <summary><h3>A. Analogi perpindahan kalor dan massa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan kemiripan hukum Fourier (kalor) dengan hukum Fick (massa) serta hubungan bilangan Lewis pada campuran udara-uap air (Bergman et al., 2018, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya dorong kalor: selisih temperatur (T_inf - T_s).</li>
    <li>Gaya dorong massa: selisih konsentrasi atau tekanan parsial uap.</li>
    <li>Definisi bilangan Lewis Le = alpha / D_AB (untuk udara-uap air Le ≈ 0,85-1,0).</li>
    <li>Hubungan Lewis: h / h_m ≈ rho * c_p.</li>
    <li>Konsep titik embun (dew point) sebagai ambang awal kondensasi udara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika uap bercampur dengan gas tak terkondensasi seperti udara, kondensasi hanya berlangsung bila suhu permukaan di bawah titik embun dan laju alirannya dikendalikan difusi massa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga mekanisme sejajar: q''_total = q''_sensibel + q''_laten = h (T_inf - T_s) + m''_v h_fg.</p>
  <ul>
    <li>Bandingkan T_s terhadap temperatur titik embun (T_dp).</li>
    <li>Jika T_s < T_dp, sertakan suku kalor laten selain kalor sensibel.</li>
    <li>Gunakan rasio kalor sensibel (SHR) untuk merancang koil pendingin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Udara ruangan 28 C memiliki titik embun 19 C. Jika pipa air dingin bersuhu permukaan 22 C, apakah terjadi kondensasi? Kunci jawaban: Tidak terjadi kondensasi karena T_s (22 C) masih di atas titik embun (19 C).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual perpindahan massa untuk sistem udara lembap.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan gas tak terkondensasi pada Bab 10 B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kondensasi air dari udara selalu dimulai begitu T_s sedikit lebih dingin dari suhu ruangan T_inf.</p>
  </details>

  <details>
  <summary><h3>B. Lapisan difusi dan penurunan suhu antarmuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan terbentuknya akumulasi udara di dekat lapisan kondensat yang menekan laju pengembunan uap secara signifikan (Welty et al., 2019, Bab 29).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uap bergerak mendekati permukaan dingin sementara udara tertahan di antarmuka.</li>
    <li>Gradien konsentrasi uap memaksa uap berdifusi melewati selimut udara.</li>
    <li>Penurunan tekanan parsial uap di permukaan menurunkan suhu efektif kondensasi.</li>
    <li>Perbandingan drastis antara uap murni dan campuran 90 persen uap + 10 persen udara.</li>
    <li>Dampak positif kecepatan aliran udara melintang untuk menipiskan lapisan difusi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada campuran uap-gas, sebagian besar selisih temperatur terbuang di lapisan difusi gas sehingga lapisan cairan kondensat tidak lagi menjadi satu-satunya tahanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tekanan parsial uap menurun dari P_{v,bulk} di tengah menuju P_{v,i} di permukaan film.</p>
  <ul>
    <li>Identifikasi apakah sistem berupa uap murni atau campuran uap-gas.</li>
    <li>Sertakan tahanan difusi massa bila terdapat gas tak terkondensasi.</li>
    <li>Pantau drainase air kondensat pada bagian bawah koil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa aliran paksa dengan kipas mempercepat pengembunan pada koil dehumidifier dibanding udara diam? Kunci jawaban: Karena aliran udara menipiskan lapisan batas difusi di dekat koil sehingga uap air lebih mudah mencapai permukaan dingin.</p>

  <h4>Batas Cakupan</h4>
  <p>Gambaran fisis kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan rancangan sistem dehumidifikasi HVAC.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan korelasi Nusselt uap murni pada koil pendingin udara ruangan yang sebagian besar berisi nitrogen dan oksigen.</p>
  </details>

  <details>
  <summary><h3>C. Beban sensibel dan beban laten pada koil pendingin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan komponen kalor sensibel (penurunan suhu kering) dan kalor laten (pengembunan uap air) dalam sistem tata udara (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban sensibel: q_s = m_dot_a c_p (T_in - T_out).</li>
    <li>Beban laten: q_l = m_dot_a (omega_in - omega_out) h_fg.</li>
    <li>Definisi rasio kalor sensibel SHR = q_s / (q_s + q_l).</li>
    <li>Alasan di iklim tropis lembap beban laten sering mencapai 30-50 persen total beban AC.</li>
    <li>Pentingnya menampung dan mengalirkan air tetesan kondensat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendinginan udara lembap memerlukan kapasitas pendingin jauh lebih besar daripada pendinginan udara kering karena adanya pelepasan kalor laten pengembunan uap air.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>SHR = q_sensibel / q_total = q_s / (q_s + q_l).</p>
  <ul>
    <li>Hitung beban sensibel dan beban laten secara terpisah.</li>
    <li>Jumlahkan untuk memperoleh kapasitas total koil.</li>
    <li>Pastikan saluran pembuangan air kondensat dirancang sesuai laju m_dot_w.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah koil AC menyerap 14 kW kalor sensibel dan 6 kW kalor laten dari udara lembap. Hitung beban total dan SHR. Kunci jawaban: q_total = 20 kW; SHR = 14 / 20 = 0,70.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kesetimbangan energi udara lembap dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi harian kondensasi di iklim tropis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kapasitas AC hanya dari penurunan suhu kering m_dot c_p delta T tanpa menghitung kelembapan yang mengembun.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari pembekuan (frosting) pada koil dingin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kondisi ketika uap air langsung mengembun dan membeku menjadi bunga es di permukaan evaporator di bawah 0 C beserta dampaknya (Welty et al., 2019, Bab 21).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Terjadi bila T_s < 0 C dan T_s < T_dp.</li>
    <li>Lapisan es bertindak sebagai isolator termal dan menyumbat celah sirip udara.</li>
    <li>Penurunan drastis efisiensi pendinginan dan kenaikan kerja kipas.</li>
    <li>Kebutuhan siklus pencairan berkala (defrost cycle) pada lemari es dan heat pump.</li>
    <li>Pengaturan jarak sirip yang lebih lebar di evaporator suhu rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika suhu permukaan evaporator turun di bawah titik beku air, perpindahan fasa berubah menjadi deposisi es yang terus menurunkan kinerja hingga dicairkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lapisan es menambah tahanan konduksi R_frost = t_frost / k_frost.</p>
  <ul>
    <li>Periksa apakah T_s berada di bawah 0 C.</li>
    <li>Rancang jarak sirip lebih renggang dan jadwalkan siklus defrost.</li>
    <li>Sediakan jalur drainase air lelehan keluar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa freezer rumah tangga modern dilengkapi pemanas defrost otomatis yang menyala berkala? Kunci jawaban: Untuk mencairkan lapisan bunga es isolatif yang menebal di sirip evaporator agar aliran udara dan perpindahan kalor kembali normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan konseptual fenomena frosting.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek praktis kondensasi udara dingin.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang sirip sangat rapat pada evaporator ruang beku suhu minus sehingga cepat tersumbat penuh oleh es.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung laju air kondensat AC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah liter air kondensat per jam yang dihasilkan sebuah unit pendingin ruangan dari data beban laten (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi beban laten q_l (kW) ke laju air m_dot = q_l / h_fg (kg/s).</li>
    <li>Konversi kg/s ke liter/jam (1 kg air sekitar 1 liter).</li>
    <li>Menentukan ukuran pipa drainase minimum.</li>
    <li>Memeriksa kelayakan angka terhadap pengalaman sehari-hari unit AC.</li>
    <li>Cek kesetimbangan kelembapan spesifik omega.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan cepat dari beban laten memberi nilai praktis untuk mendesain sistem pembuangan air kondensat gedung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>m_dot_air = q_laten / h_fg (dengan h_fg sekitar 2450 kJ/kg pada suhu ruang).</p>
  <ul>
    <li>Ambil hanya komponen beban laten q_l.</li>
    <li>Bagi dengan h_fg pada suhu kondensasi lokal.</li>
    <li>Konversi satuan detik ke jam (x 3600).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Unit AC memiliki beban laten q_l = 2,45 kW (h_fg = 2450 kJ/kg). Berapa liter air kondensat yang terkumpul per jam? Kunci jawaban: m_dot = 2,45 / 2450 = 0,001 kg/s = 3,6 kg/jam ≈ 3,6 liter/jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi praktis satu titik beban.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan kondensasi campuran sebelum masuk ke aplikasi industri Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai q_total (sensibel + laten) saat menghitung laju tetesan air kondensat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi dan Operasi Sistem Kondensasi Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan teori kondensasi pada kondensor pembangkit uap, sistem HVAC, perawatan vacuum, dan diagnosis penurunan performa.</p>

  <details>
  <summary><h3>A. Kondensor permukaan pada pembangkit listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran kondensor vakum uap keluar turbin terhadap efisiensi siklus Rankine dan pentingnya menjaga tekanan serendah mungkin (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengembunan uap pada tekanan vakum (misalnya 0,05-0,10 bar, T_sat sekitar 33-45 C).</li>
    <li>Ratusan hingga ribuan tabung horizontal dengan air pendingin mengalir di dalamnya.</li>
    <li>Pengaruh kenaikan suhu air pendingin sungai/laut terhadap naiknya tekanan kondensor.</li>
    <li>Pembuangan udara terus-menerus menggunakan sistem vacuum ejector.</li>
    <li>Kebutuhan kapasitas aliran air pendingin sangat besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin rendah suhu dan tekanan kondensasi yang dicapai kondensor pembangkit, semakin besar kerja bersih yang bisa dihasilkan turbin uap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efek peningkatan T_sat: setiap kenaikan kecil tekanan buang turbin langsung memangkas efisiensi termal siklus.</p>
  <ul>
    <li>Pantau perbedaan suhu terminal (TTD = T_sat - T_cool,out).</li>
    <li>Jaga kekedapan vakum dan kinerja pompa air pendingin.</li>
    <li>Lakukan pembersihan tabung sisi air pendingin secara berkala.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika suhu air pendingin masuk kondensor naik 5 C saat musim panas, apa dampaknya pada tekanan kondensor dan daya turbin? Kunci jawaban: Suhu dan tekanan jenuh kondensasi ikut naik, sehingga rasio ekspansi turbin mengecil dan daya keluaran turun.</p>

  <h4>Batas Cakupan</h4>
  <p>Gambaran tingkat sistem pembangkit listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung korelasi bank tabung horizontal Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan udara bocor masuk ke kondensor vakum sehingga tekanan belakang turbin merangkak naik.</p>
  </details>

  <details>
  <summary><h3>B. Kondensor berpendingin udara (air-cooled condenser)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kondensor berpendingin udara (sirip + kipas) dengan berpendingin air dari segi ukuran, konsumsi air, dan suhu operasi (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien h sisi udara jauh lebih rendah daripada air sehingga wajib bersirip luas.</li>
    <li>Tidak memerlukan pasokan air pendingin besar atau menara pendingin.</li>
    <li>Suhu kondensasi lebih tinggi (dibatasi suhu bola kering udara lingkungan).</li>
    <li>Pembersihan rutin debu di celah sirip kipas luar.</li>
    <li>Pemakaian umum pada AC rumah tangga, kulkas, dan pembangkit di daerah kering.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kondensor berpendingin udara, tahanan termal terbesar hampir selalu berada di sisi udara luar, sehingga desain sirip menjadi penentu utama ukuran unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bottleneck termal: h_air_cond >> h_udara sehingga perlu perluasan area A_udara >> A_uap.</p>
  <ul>
    <li>Jaga aliran udara bebas masuk dan keluar sirip kondensor.</li>
    <li>Cuci debu dan kotoran yang menyumbat sirip secara rutin.</li>
    <li>Pastikan jarak cukup terhadap dinding penghalang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Mengapa kondensor AC luar ruangan terasa panas dan selalu dipenuhi sirip aluminium tipis rapat? Kunci jawaban: Untuk memperluas area perpindahan kalor ke udara luar guna mengompensasi koefisien konveksi udara yang kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan arsitektural tingkat aplikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kondensasi dalam pipa Bab 14 dengan desain penukar panas Buku 42.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan unit kondensor luar ruangan di ruang tertutup tanpa sirkulasi udara pembuangan panas.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh fouling biologis dan mineral sisi pendingin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai penurunan kinerja keseluruhan kondensor akibat lumut, kerak kapur, dan lumpur yang menempel di sisi air pendingin (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan biofilm pada suhu hangat air kondensor.</li>
    <li>Kenaikan tahanan termal total 1/U dan naiknya tekanan kondensor.</li>
    <li>Kenaikan Terminal Temperature Difference (TTD) sebagai indikator utama fouling.</li>
    <li>Metode pembersihan mekanis (sikat, bola spons kontinu) dan kimiawi (klorinasi terkendali).</li>
    <li>Penurunan tekanan dan kecepatan minimum untuk menahan endapan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun sisi uap bersih, lapisan tipis biofilm di sisi dalam tabung air pendingin sudah cukup menaikkan suhu kondensasi beberapa derajat dan memboroskan bahan bakar pembangkit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>TTD = T_sat - T_cool,out (semakin besar TTD menandakan semakin kotor tabung kondensor).</p>
  <ul>
    <li>Catat nilai TTD baseline saat kondensor baru dibersihkan.</li>
    <li>Bandingkan tren TTD berkala terhadap baseline.</li>
    <li>Jadwalkan pembersihan sebelum kerugian efisiensi menjadi besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada beban tetap, nilai TTD sebuah kondensor pembangkit naik dari 3 C (bersih) menjadi 8 C. Apa diagnosis utamanya? Kunci jawaban: Penurunan drastis koefisien U akibat fouling di sisi air pendingin atau akumulasi gas tak terkondensasi di sisi uap.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnostik pemeliharaan peralatan.</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap pembahasan fouling boiling pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membersihkan permukaan luar tabung uap tanpa memeriksa kerak dan lumut di dalam pipa air pendingin.</p>
  </details>

  <details>
  <summary><h3>D. Subcooling kondensat dan tata letak saluran keluar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan dan batas derajat subcooling cairan kondensat yang meninggalkan kondensor sebelum menuju pompa atau katup ekspansi (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Subcooling pada siklus refrigerasi mencegah flash gas sebelum katup ekspansi.</li>
    <li>Subcooling berlebih pada pembangkit listrik membuang panas secara sia-sia (menurunkan efisiensi).</li>
    <li>Menjaga level kondensat di dasar kondensor (hotwell) untuk mencegah kavitasi pompa.</li>
    <li>Penggunaan kemiringan pipa saluran keluar agar gravitasi menguras cairan lancar.</li>
    <li>Pemisahan zona kondensasi dari zona subcooling.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derajat subcooling optimal berbeda antar aplikasi: diinginkan secukupnya pada refrigerasi, namun dijaga minimal pada kondensor pembangkit listrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Derajat subcooling: delta T_sc = T_sat - T_cond,out.</p>
  <ul>
    <li>Periksa T_cond,out terhadap T_sat pada tekanan operasi.</li>
    <li>Pastikan pipa drainase memiliki kemiringan memadai.</li>
    <li>Jaga tinggi level hotwell stabil sesuai batas pompa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada sistem AC, refrigeran keluar kondensor bersuhu 38 C pada tekanan yang memiliki T_sat = 43 C. Berapa derajat subcoolingnya? Kunci jawaban: delta T_sc = 43 - 38 = 5 C.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip rekayasa operasi siklus.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kondensor terhadap keandalan pompa dan katup ekspansi.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan cairan kondensat menggenangi separuh tinggi tabung bawah sehingga area kondensasi aktif menyusut.</p>
  </details>

  <details>
  <summary><h3>E. Latihan diagnosis gangguan kondensor lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis tiga gejala lapangan umum (tekanan naik, subcooling tinggi, dan TTD lebar) untuk menentukan akar masalah dengan cepat (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala 1: TTD naik tajam + tekanan naik -> gas tak terkondensasi atau fouling air.</li>
    <li>Gejala 2: air pendingin keluar jauh lebih panas dari normal -> laju pompa air kurang.</li>
    <li>Gejala 3: subcooling sangat tinggi + kapasitas turun -> kondensat tertahan (flooding).</li>
    <li>Urutan pengecekan sistematis dari luar (aliran udara/air) ke dalam (vakum/fouling).</li>
    <li>Pencatatan data verifikasi sebelum dan sesudah perbaikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan gejala kenaikan delta T air pendingin dari kenaikan TTD memungkinkan teknisi membedakan masalah aliran pompa dari masalah kotornya permukaan tabung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat: q = m_dot_cool c_p (T_out - T_in); bila (T_out - T_in) normal namun TTD naik -> indikasi fouling/udara.</p>
  <ul>
    <li>Ukur T_in, T_out, dan tekanan uap (untuk memperoleh T_sat).</li>
    <li>Hitung delta T_air dan TTD secara bersamaan.</li>
    <li>Gunakan kombinasi kedua indikator untuk menentukan akar masalah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada beban tetap, kenaikan suhu air pendingin (T_out - T_in) tetap 8 C tetapi TTD melonjak dari 3 C menjadi 10 C. Apakah masalahnya pompa air melemah? Kunci jawaban: Bukan; laju pompa masih normal, masalahnya kemungkinan besar fouling tabung atau udara bocor ke ruang uap.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pemecahan masalah berbasis logika termal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan operasional kondensasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membongkar pompa air pendingin saat masalah sebenarnya hanya katup buang udara tersumbat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Pemodelan Gabungan dan Pendekatan Tahanan Termal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan proses pendidihan atau kondensasi dengan konduksi dinding dan konveksi fluida pasangan ke dalam satu jaringan tahanan termal.</p>

  <details>
  <summary><h3>A. Koefisien perpindahan kalor menyeluruh U</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan tahanan termal seri yang menggabungkan h dua fasa, konduksi dinding silinder, fouling, dan h fluida satu fasa (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan 1/(U_o A_o) = 1/(h_i A_i) + R''_{f,i}/A_i + ln(D_o/D_i)/(2 pi k L) + R''_{f,o}/A_o + 1/(h_o A_o).</li>
    <li>Identifikasi bahwa h dua fasa (boiling/kondensasi) biasanya kecil tahanannya dibanding udara atau fouling.</li>
    <li>Dampak tahanan dominan pada efisiensi modifikasi desain.</li>
    <li>Menentukan suhu dinding perantara T_s dari rasio tahanan.</li>
    <li>Konsistensi basis luas dalam (A_i) vs basis luas luar (A_o).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada alat industri yang bekerja hanya dengan satu sisi perubahan fasa; koefisien menyeluruh U menggabungkan seluruh rintangan panas dari fluida panas ke fluida dingin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R_tot = R_i + R_f,i + R_wall + R_f,o + R_o; q = (T_hot - T_cold) / R_tot.</p>
  <ul>
    <li>Ubah seluruh mekanisme menjadi tahanan R dalam satuan K/W.</li>
    <li>Jumlahkan seluruh tahanan secara seri.</li>
    <li>Evaluasi persentase tiap tahanan untuk mencari bottleneck utama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah kondensor memiliki tahanan sisi uap 0,0001 K/W, dinding 0,0001 K/W, dan sisi udara 0,0048 K/W. Hitung tahanan total dan persentase kontribusi sisi uap. Kunci jawaban: R_tot = 0,0050 K/W; sisi uap hanya 2 persen dari total tahanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada geometri dinding datar dan silinder 1D tunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke metode LMTD dan NTU pada Buku 42.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai h langsung (seolah seri) alih-alih menjumlahkan kebalikannya 1/(h A).</p>
  </details>

  <details>
  <summary><h3>B. Iterasi mencari suhu dinding T_s yang tak diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prosedur iteratif mencari suhu permukaan dinding T_s ketika h dua fasa bergantung kuat pada (T_s - T_sat) atau (T_sat - T_s) (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa masalah menjadi implisit saat h_boil ~ delta T_e^2 atau h_cond ~ delta T_c^(-1/4).</li>
    <li>Langkah 1: tebak awal nilai T_s di antara T_hot dan T_cold.</li>
    <li>Langkah 2: hitung h dua fasa dan tahanan total R_tot.</li>
    <li>Langkah 3: hitung daya q dan perbarui T_s baru dari penurunan suhu melintasi tahanan sisi dua fasa.</li>
    <li>Langkah 4: ulangi hingga selisih |T_s_baru - T_s_lama| < 0,1 C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena koefisien pendidihan dan kondensasi bergantung pada selisih temperatur permukaan terhadap T_sat, penentuan T_s yang tepat dilakukan lewat iterasi singkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_s_baru = T_sat +/- q * R_two_phase (tanda + untuk boiling, - untuk kondensasi).</p>
  <ul>
    <li>Pilih tebakan awal T_s mendekati T_sat (karena h dua fasa umumnya besar).</li>
    <li>Evaluasi h dua fasa, q, lalu perbarui T_s.</li>
    <li>Berhenti bila perubahan suhu T_s sudah sangat kecil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada sistem kondensasi dengan T_sat = 100 C, diperoleh laju kalor q = 5000 W dan tahanan film R_film = 0,003 K/W. Hitung T_s baru. Kunci jawaban: T_s = 100 - 5000 * 0,003 = 85 C.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan numerik 1D sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat sering digunakan pada perhitungan desain kondensor dan reboiler nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi h dua fasa memakai T_fluid sisi pendingin langsung alih-alih suhu permukaan dinding T_s.</p>
  </details>

  <details>
  <summary><h3>C. Ketergantungan sifat dan validasi akhir desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa verifikasi sifat termofisika dan batas rezim setelah iterasi suhu dinding T_s konvergen (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa ulang temperatur film T_f = (T_s + T_sat)/2 bila tebakan awal meleset jauh.</li>
    <li>Verifikasi bahwa q'' hasil untuk boiling masih aman di bawah CHF.</li>
    <li>Verifikasi bahwa Re_delta hasil untuk kondensasi cocok dengan korelasi yang dipakai.</li>
    <li>Bandingkan laju massa perubahan fasa terhadap kapasitas pompa dan pipa.</li>
    <li>Catat margin keamanan fouling yang disertakan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah audit akhir setelah iterasi memastikan solusi konvergen tidak melanggar asumsi fisik atau batas aman yang dipakai di awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist: [Cek T_f -> Cek Re_delta atau DNBR -> Cek Satuan -> Cek Tanda Energi].</p>
  <ul>
    <li>Evaluasi kembali T_f dari T_s konvergen.</li>
    <li>Perbarui sifat fisik bila pergeseran T_f melebihi 5 C.</li>
    <li>Jalankan cek akhir batas CHF atau Re_delta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada awal iterasi kondensasi Anda menebak T_s = 90 C (T_f = 95 C), namun hasil konvergen adalah T_s = 60 C (T_f = 80 C). Apa yang wajib dilakukan? Kunci jawaban: Perbarui seluruh sifat cairan (terutama viskositas mu_l yang berubah cukup besar antara 95 C dan 80 C) lalu ulangi 1 iterasi akhir.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur jaminan kualitas perhitungan termal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi seluruh perhitungan Buku 40.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak memperbarui nilai viskositas cairan ketika T_s berubah jauh dari tebakan awal.</p>
  </details>

  <details>
  <summary><h3>D. Menghubungkan ke metode LMTD dan NTU-Effectiveness</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan penyederhanaan kurva profil temperatur penukar panas saat salah satu fluida mengalami perubahan fasa isotermal (C_r = 0) (Bergman et al., 2018, Bab 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada perubahan fasa murni isotermal, kapasitas laju kalor C_max dianggap tak hingga sehingga C_r = C_min / C_max = 0.</li>
    <li>Persamaan NTU-Effectiveness universal tereduksi menjadi eps = 1 - exp(-NTU).</li>
    <li>Perbedaan suhu rata-rata logaritmik (LMTD) menjadi sederhana tanpa faktor koreksi F geometri.</li>
    <li>Alasan arah aliran (paralel vs counter-flow) memberikan kinerja identik pada perubahan fasa murni.</li>
    <li>Transisi materi ke pembahasan lengkap penukar panas di Buku 42.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena temperatur sisi mendidih atau mengembun konstan pada T_sat, seluruh analisis ukuran penukar panas menjadi jauh lebih sederhana dengan C_r = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>eps = 1 - exp(-NTU), dengan NTU = U A_s / (m_dot c_p)_single_phase.</p>
  <ul>
    <li>Verifikasi fluida dua fasa berada di kondisi jenuh isotermal.</li>
    <li>Gunakan C_r = 0 sehingga eps = 1 - exp(-NTU).</li>
    <li>Terapkan analisis multi-zona bila ada desuperheating atau subcooling besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Sebuah kondensor memiliki nilai NTU = 1,0 pada sisi air pendingin. Berapa efektivitas termalnya eps? Kunci jawaban: eps = 1 - exp(-1,0) = 1 - 0,3679 = 0,632 (63,2 persen).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk perubahan fasa murni isotermal tanpa zona desuperheating/subcooling besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Buku 40 menuju Buku 42 (LMTD dan NTU).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari faktor koreksi F shell-and-tube untuk kasus perubahan fasa murni padahal nilainya selalu F = 1.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari T_s pada siklus boiling-kondensasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan satu langkah perhitungan suhu dinding perantara T_s dan laju kalor q pada evaporator sederhana berpendingin fluida satu fasa (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan T_sat = 100 C dan sisi pemanas oli T_hot = 140 C.</li>
    <li>Menghitung tahanan sisi oli R_oil = 0,002 K/W.</li>
    <li>Memasukkan nilai tebakan h_boil sehingga R_boil = 0,0005 K/W.</li>
    <li>Menghitung q = (140 - 100) / (0,002 + 0,0005) dan memperbarui T_s.</li>
    <li>Membandingkan fluks kalor terhadap batas CHF.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan numerik sederhana memperlihatkan bagaimana tahanan yang lebih besar selalu menyerap porsi beda temperatur terbesar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>delta T_boil = q * R_boil; delta T_oil = q * R_oil.</p>
  <ul>
    <li>Hitung R_tot = R_oil + R_boil.</li>
    <li>Hitung laju kalor q = delta T_total / R_tot.</li>
    <li>Evaluasi T_s = T_sat + q * R_boil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dengan data di atas (T_hot = 140 C, T_sat = 100 C, R_oil = 0,002 K/W, R_boil = 0,0005 K/W), hitung q dan suhu dinding T_s. Kunci jawaban: R_tot = 0,0025 K/W; q = 40 / 0,0025 = 16.000 W; T_s = 100 + 16000*0,0005 = 108 C.</p>

  <h4>Batas Cakupan</h4>
  <p>Satu langkah iterasi ilustratif.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian perhitungan gabungan sebelum ringkasan akhir di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh T_s di tengah-tengah antara 100 C dan 140 C (120 C) walaupun tahanan boiling empat kali lebih kecil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Desain dan Pemilihan Korelasi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan peta keputusan memilih korelasi boiling maupun kondensasi yang tepat beserta daftar audit akhir proyek termal dua fasa.</p>

  <details>
  <summary><h3>A. Peta keputusan pemilihan korelasi boiling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur keputusan cepat memilih korelasi pendidihan yang tepat dari pool boiling hingga flow boiling dan batas keamanan (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diam (pool) vs mengalir dalam pipa (flow boiling).</li>
    <li>Pool boiling delta T_e 5-30 C (air) -> Rohsenow (cek wajib CHF Zuber!).</li>
    <li>Pool boiling batas maksimum -> Zuber (C = 0,149 pelat, 0,116 silinder).</li>
    <li>Pool boiling pasca-Leidenfrost -> Bromley (C = 0,62 silinder, 0,67 bola) + radiasi.</li>
    <li>Flow boiling dalam pipa -> analisis kualitas x, pola annular/mist, dan batas dry-out.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih korelasi di dalam rentang keberlakuannya adalah langkah paling menentukan keakuratan desain peralatan pendidihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur cepat: Pool/Flow -> Hitung delta T_e -> Pilih korelasi -> Cek wajib DNBR = q''_CHF / q''_desain.</p>
  <ul>
    <li>Pastikan rezim pendidihan berdasarkan delta T_e atau kualitas x.</li>
    <li>Evaluasi sifat fluida pada tekanan dan suhu evaluasi yang benar.</li>
    <li>Selalu sertakan verifikasi batas keamanan CHF.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Untuk memprediksi fluks kalor pemanas silinder horizontal yang tercelup air 1 atm pada T_s = 115 C, urutan korelasi apa yang dipakai? Kunci jawaban: Rohsenow (untuk q'' nucleate boiling) diikuti Zuber C = 0,116 (untuk memverifikasi q'' < q''_CHF).</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan atas Bab 2 sampai Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Panduan cepat referensi lapangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan korelasi Rohsenow untuk menghitung daya pendinginan kawat merah membara 800 C.</p>
  </details>

  <details>
  <summary><h3>B. Peta keputusan pemilihan korelasi kondensasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur keputusan cepat memilih korelasi kondensasi untuk pelat vertikal, tabung vertikal, bank tabung horizontal, dan aliran dalam pipa (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksternal pelat/tabung vertikal -> Nusselt 0,943 -> cek Re_delta (Kutateladze 30-1800, Labuntsov > 1800).</li>
    <li>Eksternal tabung horizontal -> Nusselt 0,729 (kali N^(-1/4) untuk N baris vertikal).</li>
    <li>Internal pipa horizontal Re_{v,i} < 35.000 -> Chato 0,555.</li>
    <li>Internal pipa horizontal Re_{v,i} >= 35.000 -> korelasi geser annular.</li>
    <li>Campuran uap-udara -> sertakan tahanan difusi massa dan cek titik embun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan kondensasi memastikan geometri, panjang karakteristik (L vs D), dan rezim film selalu selaras dengan korelasi yang dipilih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semua korelasi film menggunakan T_f = (T_s + T_sat)/2 untuk sifat cairan dan T_sat untuk sifat uap.</p>
  <ul>
    <li>Identifikasi lokasi kondensasi (luar vs dalam) dan orientasi (vertikal vs horizontal).</li>
    <li>Tentukan panjang karakteristik L atau D dan cek Re_delta atau Re_{v,i}.</li>
    <li>Verifikasi apakah ada gas tak terkondensasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Uap air mengembun di permukaan luar 4 baris vertikal tabung horizontal berdiameter 25 mm. Rumus mana yang dipakai? Kunci jawaban: Nusselt silinder horizontal 0,729 dikalikan faktor 4^(-1/4) dengan panjang karakteristik D = 0,025 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan atas Bab 10 sampai Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap simetris peta keputusan boiling di subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar memakai korelasi 0,943 untuk tabung horizontal atau memakai L sebagai ganti D.</p>
  </details>

  <details>
  <summary><h3>C. Daftar periksa audit satuan dan asumsi desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan checklist akhir sebelum meneruskan hasil perhitungan boiling/kondensasi ke tahap konstruksi atau Buku 42 (Welty et al., 2019, Bab 21).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh energi dalam J atau kJ secara konsisten (terutama h_fg vs c_p).</li>
    <li>Seluruh temperatur radiasi (film boiling) dalam Kelvin mutlak.</li>
    <li>Sudut kontak Fritz dalam derajat; sudut kemiringan pelat diukur dari vertikal.</li>
    <li>Periksa T_f untuk kondensasi dan T_sat untuk boiling.</li>
    <li>Margin keamanan DNBR (boiling) dan faktor fouling (keduanya) telah terdokumentasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mayoritas kesalahan desain termal bukan berasal dari teori yang salah, melainkan ketidakkonsistenan satuan, temperatur evaluasi sifat, atau lupa mengecek rezim.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist 5 butir: [Satuan SI | Suhu Evaluasi | Rezim/Re_delta/CHF | Margin Fouling | Gas Tak Terkondensasi].</p>
  <ul>
    <li>Periksa dimensi setiap suku dalam persamaan.</li>
    <li>Tulis satuan eksplisit di samping setiap angka substitusi.</li>
    <li>Minta pemeriksaan silang rekan sebelum rilis gambar kerja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Jika sebuah lembar perhitungan menulis h_fg = 2257 dan c_p = 4217 dalam satu rumus h_fg + 0,68 c_p delta T, kesalahan apa yang terjadi? Kunci jawaban: Pencampuran satuan kJ/kg dengan J/kg K; seharusnya h_fg = 2.257.000 J/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur kendali mutu desain akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian verifikasi Buku 40.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan satuan pada satu konstanta sehingga hasil meleset 1000 kali lipat.</p>
  </details>

  <details>
  <summary><h3>D. Transisi menuju radiasi termal dan penukar panas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan pengetahuan perpindahan kalor perubahan fasa dengan radiasi termal (Buku 41) serta desain penukar panas menyeluruh (Buku 42) (Bergman et al., 2018, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran radiasi pada film boiling suhu tinggi dan dinding ruang bakar boiler (Buku 41).</li>
    <li>Peran h_boil dan h_cond dalam menghitung U keseluruhan untuk penukar panas (Buku 42).</li>
    <li>Konfigurasi khusus evaporator DX, flooded, dan kondensor evaporatif (Buku 52).</li>
    <li>Pemanfaatan perangkat lunak simulasi termal modern untuk iterasi cepat.</li>
    <li>Pentingnya intuisi orde besar manual untuk memeriksa keluaran simulasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 40 menyediakan nilai koefisien h dua fasa dan batas aman yang menjadi bahan masukan langsung bagi analisis radiasi dan perancangan penukar panas pada buku-buku berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan rumpun: Konveksi (Buku 39) -> Boiling & Kondensasi (Buku 40) -> Radiasi (Buku 41) -> Penukar Panas (Buku 42).</p>
  <ul>
    <li>Gunakan hasil Buku 40 sebagai input h dan q''_max.</li>
    <li>Tambahkan kontribusi radiasi suhu tinggi dari Buku 41.</li>
    <li>Integrasikan ke ukuran alat di Buku 42.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Pada boiler pembangkit listrik, buku mana yang menjadi rujukan utama untuk menghitung fluks radiasi api menuju dinding pipa air? Kunci jawaban: Buku 41 (Radiasi: Hukum Stefan-Boltzmann dan Pertukaran Radiatif).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan keterkaitan antar buku rumpun Perpindahan Kalor dan Massa.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 40 dan membuka jalur ke Buku 41 dan 42.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba merancang penuh penukar panas dua fasa hanya dengan melihat satu buku tanpa mengintegrasikan LMTD/NTU dan radiasi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan sintesis akhir: audit skenario industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi satu skenario sistem boiler-kondensor tertutup lengkap untuk memeriksa kelayakan margin CHF, mode kondensasi, dan dampak fouling (Cengel & Ghajar, 2020, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Boiler sisi panas: periksa fluks operasi terhadap CHF Zuber.</li>
    <li>Jalur uap: periksa tekanan jenuh dan kehilangan kalor.</li>
    <li>Kondensor sisi dingin: periksa rezim film Nusselt dan margin udara bocor.</li>
    <li>Dampak penumpukan kerak di boiler maupun biofilm di kondensor.</li>
    <li>Susun tiga rekomendasi prioritas keselamatan dan efisiensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan penutup menyatukan seluruh konsep utama Buku 40 ke dalam penilaian teknis satu siklus tertutup boiler-kondensor yang realistis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga metrik pemantauan utama: DNBR (boiler), TTD (kondensor), dan R''_f (fouling kedua sisi).</p>
  <ul>
    <li>Periksa indikator keselamatan (DNBR) terlebih dahulu.</li>
    <li>Evaluasi indikator efisiensi (TTD dan fouling).</li>
    <li>Susun tindakan perawatan berdasarkan dampak risiko dan biaya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: Dalam satu sistem tertutup berdaya 500 kW, boiler bekerja pada DNBR = 1,6 sedangkan kondensor memiliki TTD naik dari 3 C ke 9 C. Di mana prioritas perbaikan segera harus difokuskan? Kunci jawaban: Prioritas utama adalah kondensor (cek kebocoran udara vakum dan bersihkan fouling sisi air pendingin) karena boiler masih memiliki margin DNBR aman.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus sintesis tingkat sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup menyeluruh Buku 40.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemantauan TTD kondensor padahal penurunannya langsung menggerus efisiensi siklus keseluruhan.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2018). <em>Fundamentals of Heat and Mass Transfer</em> (ed. ke-8). John Wiley &amp; Sons. <a href="https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-heat-and-mass-transfer-8th-edition-p-9781119353881">https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-heat-and-mass-transfer-8th-edition-p-9781119353881</a></li>
  <li>Cengel, Y. A., &amp; Ghajar, A. J. (2020). <em>Heat and Mass Transfer: Fundamentals and Applications</em> (ed. ke-6). McGraw-Hill Education. <a href="https://books.google.com/books/about/Heat_and_Mass_Transfer.html?id=nuRpEQAAQBAJ">https://books.google.com/books/about/Heat_and_Mass_Transfer.html?id=nuRpEQAAQBAJ</a></li>
  <li>Welty, J., Rorrer, G. L., &amp; Foster, D. G. (2019). <em>Fundamentals of Momentum, Heat, and Mass Transfer</em> (ed. ke-7). John Wiley &amp; Sons. <a href="https://www.wiley.com/en-us/shop/general-introductory-chemical-engineering/fundamentals-of-momentum-heat-and-mass-transfer-7th-edition-p-9781119495413">https://www.wiley.com/en-us/shop/general-introductory-chemical-engineering/fundamentals-of-momentum-heat-and-mass-transfer-7th-edition-p-9781119495413</a></li>
</ul>
