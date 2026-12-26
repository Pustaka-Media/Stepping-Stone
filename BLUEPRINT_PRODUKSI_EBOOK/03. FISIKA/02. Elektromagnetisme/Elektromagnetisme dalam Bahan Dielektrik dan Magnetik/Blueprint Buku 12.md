<h1>Blueprint Buku 12 — Ferroelektrik dan Piezoelektrik: Bahan dengan Memori</h1>
<p><strong>Bidang:</strong> 03. FISIKA &nbsp;|&nbsp; <strong>Cabang:</strong> 02. Elektromagnetisme &nbsp;|&nbsp; <strong>Rumpun:</strong> Elektromagnetisme dalam Bahan Dielektrik dan Magnetik</p>
<table border="1" cellpadding="6" cellspacing="0">
<thead><tr><th>Atribut</th><th>Nilai</th></tr></thead>
<tbody>
<tr><td>Nomor Urut / Identitas Berkas</td><td>No. 67 — <code>Blueprint Buku 12.md</code></td></tr>
<tr><td>Judul Kerja</td><td>Ferroelektrik dan Piezoelektrik: Bahan dengan Memori</td></tr>
<tr><td>Sasaran Pembaca</td><td>Mahasiswa fisika, teknik elektro, dan teknik material tingkat sarjana akhir hingga pascasarjana, serta perekayasa sensor, aktuator, dan ultrasonik</td></tr>
<tr><td>Struktur</td><td>18 bab, 92 subbab (16 bab &times; 5 subbab + Bab 4 &amp; Bab 11 &times; 6 subbab)</td></tr>
<tr><td>Standar Satuan &amp; Notasi</td><td>SI dan standar notasi matriks Voigt sesuai ANSI/IEEE Std 176-1987; angka desimal memakai koma baku Bahasa Indonesia</td></tr>
<tr><td>Versi</td><td>Edisi pembangunan penuh (upgraded dari kerangka awal 563.522 B)</td></tr>
</tbody></table>
<h2>Batas Cakupan dan Keterkaitan Lintas Buku</h2>
<p>Buku ini membahas fisika dan rekayasa bahan ferroelektrik serta piezoelektrik: polarisasi permanen, struktur domain, temperatur Curie, histeresis polarisasi versus medan, efek piezoelektrik langsung dan balik, resonansi elektromekanik model BVD, pembatasan termal serta keandalan, perbandingan ferroelektrik terhadap paraelektrik, dan aplikasi utama (sensor, aktuator, sonar, ultrasonografi, filter RF, pemanen energi, serta memori non-volatil FeRAM/FeFET berbasis HfO₂).</p>
<p><strong>Pengecualian eksplisit:</strong> Buku ini <em>tidak</em> menurunkan ulang hukum-hukum dasar elektrostatika maupun sifat dielektrik linear (milik rumpun Elektrostatika serta Buku 10–11), <em>tidak</em> membahas fisika kristal dan difraksi sinar-X secara mendalam (milik cabang Fisika Zat Padat dan Material), serta <em>tidak</em> memasuki bahan magnetik, histeresis inti transformator, maupun superkonduktor (milik Buku 13–17 pada rumpun yang sama).</p>
<h2>Daftar Bab Buku 12</h2>
<ol>
<li><strong>Bab 1: Dari Dielektrik Linear ke Bahan Bermemori</strong> (5 subbab)</li>
<li><strong>Bab 2: Polarisasi Spontan dan Peralihan Fasa Ferroelektrik</strong> (5 subbab)</li>
<li><strong>Bab 3: Termodinamika Landau–Devonshire</strong> (5 subbab)</li>
<li><strong>Bab 4: Domain Ferroelektrik dan Dinding Domain</strong> (6 subbab)</li>
<li><strong>Bab 5: Histeresis Polarisasi–Medan Listrik (P–E)</strong> (5 subbab)</li>
<li><strong>Bab 6: Dinamika Pembalikan Polarisasi dan Kelelahan (Fatigue)</strong> (5 subbab)</li>
<li><strong>Bab 7: Dasar Fisis dan Notasi Piezoelektrik</strong> (5 subbab)</li>
<li><strong>Bab 8: Persamaan Konstitutif Piezoelektrik Linear</strong> (5 subbab)</li>
<li><strong>Bab 9: Proses Poling dan Rekayasa Keramik Piezoelektrik</strong> (5 subbab)</li>
<li><strong>Bab 10: Bahan Piezoelektrik Bebas Timbal dan Polimer</strong> (5 subbab)</li>
<li><strong>Bab 11: Resonansi Elektromekanik dan Model Rangkaian BVD</strong> (6 subbab)</li>
<li><strong>Bab 12: Pembatasan Termal, Depoling, dan Keandalan Operasional</strong> (5 subbab)</li>
<li><strong>Bab 13: Sensor Piezoelektrik dan Pengondisian Sinyal</strong> (5 subbab)</li>
<li><strong>Bab 14: Aktuator Piezoelektrik dan Penggerak Presisi</strong> (5 subbab)</li>
<li><strong>Bab 15: Transduser Sonar dan Pencitraan Ultrasonik</strong> (5 subbab)</li>
<li><strong>Bab 16: Filter Frekuensi RF (SAW/BAW) dan Osilator Kuarsa</strong> (5 subbab)</li>
<li><strong>Bab 17: Pemanenan Energi Piezoelektrik (Energy Harvesting)</strong> (5 subbab)</li>
<li><strong>Bab 18: Memori Ferroelektrik Modern (FeRAM, FeFET, dan HfO₂)</strong> (5 subbab)</li>
</ol>
<details>
<summary><h2>Bab 1: Dari Dielektrik Linear ke Bahan Bermemori</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan kedudukan buku di antara rumpun dielektrik linear (Buku 10–11) dan bahan magnetik (Buku 13–17), menelusuri asal-usul historis piezoelektrik dan ferroelektrik, serta memetakan hierarki simetri makroskopis yang memungkinkan polarisasi spontan.</p>
  <details>
  <summary><h3>A. Kedudukan Buku dan Pembedaan terhadap Dielektrik Linear</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan perilaku dielektrik linear ($P \propto E$) dari bahan bermemori yang mempertahankan polarisasi saat medan listrik luar dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan respons linear dielektrik biasa dari respons non-linear berhisteresis ferroelektrik serta memetakan batas terhadap Buku 10–11.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan hubungan konstitutif $P = \varepsilon_0 \chi_e E$ pada dielektrik linear vs $P(E)$ bercabang ganda pada ferroelektrik</li>
    <li>Pengertian praktis 'memori elektrostatis' melalui polarisasi remanen $P_r \neq 0$ pada $E = 0$</li>
    <li>Perbedaan domain kerja antara kapasitor energi linier (Buku 11) dan transduser/memori aktif (Buku 12)</li>
    <li>Peta rujukan lintas buku menuju rumpun Elektrostatika dan cabang Fisika Zat Padat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Polarisasi listrik $P$ ($\mathrm{C\ m^{-2}}$), medan listrik $E$ ($\mathrm{V\ m^{-1}}$), permitivitas vakum $\varepsilon_0 = 8{,}854 \times 10^{-12}\ \mathrm{F\ m^{-1}}$, polarisasi remanen $P_r$, dan medan koersif $E_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga uji makroskopis: (1) uji apakah $P(E=0) = 0$ setelah eksitasi medan kuat; (2) uji kelinearan permitivitas $\varepsilon_r(E)$ terhadap amplitudo medan; (3) uji apakah regangan $S$ berubah tanda saat arah medan $E$ dibalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat BaTiO₃ tetragonal berketebalan $d = 1\ \mathrm{mm}$ yang telah mengalami polarisasi awal menyimpan $P_r \approx 0{,}15\ \mathrm{C\ m^{-2}}$ saat $E = 0$, jauh melampaui polarisasi terinduksi kaca silika ($\varepsilon_r = 3{,}8$) pada $E = 10\ \mathrm{kV\ mm^{-1}}$ yaitu $P = \varepsilon_0(3{,}8 - 1)(10^7) \approx 2{,}48 \times 10^{-4}\ \mathrm{C\ m^{-2}}$ (lebih kecil sekitar 600 kali). Latihan: Hitung polarisasi terinduksi polietilena ($\varepsilon_r = 2{,}3$) pada $E = 5\ \mathrm{kV\ mm^{-1}}$ lalu bandingkan rasionya terhadap $P_r = 0{,}25\ \mathrm{C\ m^{-2}}$ pada PZT.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ulang hukum Gauss dalam medium dielektrik (Buku 10) maupun kombinasi kapasitor seri–paralel (Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang konseptual sebelum sejarah penemuan di Subbab 1B. Sumber kunci: Lines, M. E., &amp; Glass, A. M. (1977), Principles and Applications of Ferroelectrics and Related Materials (Oxford University Press); Griffiths, D. J. (2017), Introduction to Electrodynamics (4th ed., Cambridge University Press).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai permitivitas tinggi ($\varepsilon_r &gt; 1000$) otomatis dengan sifat ferroelektrik; beberapa dielektrik relaksor dan paraelektrik mendekati $T_C$ memiliki $\varepsilon_r$ tinggi tanpa loop histeresis permanen.</p>
  </details>
  <details>
  <summary><h3>B. Sejarah Penemuan: Curie Bersaudara (1880) hingga Valasek (1921)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri tonggak eksperimen piezoelektrik pada kristal kuarsa oleh Jacques dan Pierre Curie serta penemuan sifat ferroelektrik pertama pada garam Rochelle oleh Joseph Valasek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan bukti eksperimental yang melahirkan konsep piezoelektrik, piroelektrik, dan ferroelektrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksperimen kompresi kristal kuarsa, turmalin, dan garam Rochelle oleh Jacques dan Pierre Curie (1880)</li>
    <li>Prediksi termodinamika efek piezoelektrik balik oleh Gabriel Lippmann (1881) dan verifikasi oleh Curie bersaudara</li>
    <li>Observasi loop histeresis polarisasi pertama pada garam Rochelle oleh Joseph Valasek (1921)</li>
    <li>Lahirnya keramik ferroelektrik polikristalin BaTiO₃ (1940-an) dan PZT (1950-an)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Muatan permukaan bebas terukur $Q$ ($\mathrm{C}$), gaya tekan mekanis $F$ ($\mathrm{N}$), serta koefisien piezoelektrik efektif $d_{\text{eff}} = Q/F$ ($\mathrm{pC\ N^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan pembuktian historis: (1) deteksi muatan listrik proporsional tekanan untuk membuktikan efek langsung; (2) deteksi perubahan dimensi akibat tegangan DC untuk membuktikan efek balik; (3) demonstrasi pembalikan kurva $P$–$E$ di bawah ambang medan tertentu untuk membuktikan ferroelektrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kristal kuarsa ($\alpha$-SiO₂) dengan $d_{11} \approx 2{,}3\ \mathrm{pC\ N^{-1}}$, tekanan aksial $F = 100\ \mathrm{N}$ sepanjang sumbu-$x$ menghasilkan muatan permukaan $Q = d_{11} F = 230\ \mathrm{pC}$. Latihan: Jika elektroda memiliki kapasitansi total $C = 50\ \mathrm{pF}$, hitung tegangan rangkaian terbuka yang terbentuk akibat gaya $100\ \mathrm{N}$ tersebut ($V = Q/C = 4{,}6\ \mathrm{V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kronologi lengkap industri semikonduktor CMOS modern yang disimpan untuk Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pengamatan klasik ke syarat simetri kristal pada Subbab 1C. Sumber kunci: Curie, J., &amp; Curie, P. (1880), Comptes Rendus 91, 294–295; Valasek, J. (1921), Phys. Rev. 17, 475–481.</p>
  <h4>Kesalahan umum</h4><p>Mengira istilah 'ferroelektrik' menandakan keberadaan unsur besi (Fe); kata 'ferro-' hanya analogi fenomenologis terhadap histeresis pada bahan feromagnetik.</p>
  </details>
  <details>
  <summary><h3>C. Hierarki Simetri Makroskopis: Piezoelektrik, Piroelektrik, dan Ferroelektrik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan himpunan bagian di antara 32 golongan titik kristal tanpa memasuki derivasi teori grup fisika zat padat secara mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan mengapa setiap ferroelektrik pasti piroelektrik dan piezoelektrik, tetapi tidak sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>32 golongan titik kristal: 11 sentrosimetrik dan 21 non-sentrosimetrik</li>
    <li>20 golongan piezoelektrik (golongan kubik 432 non-sentrosimetrik tetap tidak piezoelektrik karena simetri tinggi)</li>
    <li>10 golongan polar (piroelektrik) yang memiliki satu sumbu kutub unik</li>
    <li>Syarat tambahan ferroelektrik: arah polarisasi spontan dapat dibalik oleh medan listrik di bawah ambang tembus dielektrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Diagram himpunan bagian: $\text{Ferroelektrik} \subset \text{Piroelektrik (10)} \subset \text{Piezoelektrik (20)} \subset \text{Non-sentrosimetrik (21)} \subset \text{Total (32)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram keputusan tiga tahap: (1) periksa ketiadaan pusat inversi; (2) periksa keberadaan sumbu polar unik; (3) uji keterbalikan $P_s$ oleh medan listrik $E &lt; E_{\text{bd}}$ (kuat tembus dielektrik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kuarsa ($\alpha$-SiO₂, golongan $32$) termasuk piezoelektrik tetapi bukan polar sehingga tidak memiliki $P_s$; sebaliknya AlN ($6mm$) bersifat polar/piroelektrik namun bukan ferroelektrik karena medan koersif teoretisnya melampaui kuat tembusnya. Latihan: Klasifikasikan BaTiO₃ (fase tetragonal $4mm$), Si (kubik $m\bar{3}m$), dan ZnO ($6mm$) dalam diagram hierarki simetri tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan tabel karakter teori grup atau notasi ruang Schoenflies secara rinci (ranah cabang Fisika Zat Padat dan Material).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan syarat simetri di balik peralihan fasa pada Bab 2 dan notasi tensor pada Bab 7. Sumber kunci: Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267–1324; Nye, J. F. (1985), Physical Properties of Crystals (Oxford University Press).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh bahan piezoelektrik juga bersifat ferroelektrik; kuarsa dan AlN membuktikan sebaliknya.</p>
  </details>
  <details>
  <summary><h3>D. Polarisasi Spontan, Polarisasi Remanen, dan Polarisasi Jenuh</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara kuantitatif tiga besaran polarisasi kunci yang sering tertukar saat membaca kurva karakterisasi dan lembar data bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menafsirkan selisih nilai $P_s$, $P_r$, dan $P_{\text{sat}}$ pada kristal tunggal maupun keramik polikristalin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polarisasi spontan $P_s$ sebagai momen dipol per satuan volume dalam satu domain tunggal pada $E = 0$</li>
    <li>Polarisasi remanen $P_r$ sebagai sisa polarisasi makroskopis seluruh sampel pada $E = 0$ setelah pemedanan kuat</li>
    <li>Polarisasi jenuh (ekstrapolasi) $P_{\text{sat}}$ dari perpotongan garis asimtotik cabang linear pada medan tinggi</li>
    <li>Peran faktor proyeksi orientasi butir acak terhadap rasio $P_r / P_s$ pada keramik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Satuan standar SI: $\mathrm{C\ m^{-2}}$ (konversi praktis: $1\ \mu\mathrm{C\ cm^{-2}} = 0{,}01\ \mathrm{C\ m^{-2}}$); perpindahan listrik $D = \varepsilon_0 E + P$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memisahkan kontribusi linear dielektrik pada medan tinggi: tarik garis singgung pada cabang atas kurva $D$–$E$ di daerah jenuh ($D \approx \varepsilon_0 \varepsilon_r E + P_s$); perpotongan dengan sumbu vertikal ($E = 0$) memberi taksiran $P_s$, sedangkan nilai aktual kurva pada $E = 0$ adalah $P_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu kapasitor PZT memiliki $P = 0{,}36\ \mathrm{C\ m^{-2}}$ pada $E = 4\ \mathrm{MV\ m^{-1}}$ dengan kemiringan asimtotik $\varepsilon_0 \varepsilon_r = 0{,}01\ \mathrm{C\ (MV\cdot m)^{-1}}$ ($\varepsilon_r \approx 1.130$), sehingga taksiran $P_s = 0{,}36 - 0{,}04 = 0{,}32\ \mathrm{C\ m^{-2}}$ ($32\ \mu\mathrm{C\ cm^{-2}}$). Latihan: Konversikan $P_r = 26\ \mu\mathrm{C\ cm^{-2}}$ ke satuan $\mathrm{C\ m^{-2}}$ dan hitung muatan total pada elektroda seluas $1{,}5\ \mathrm{cm^2}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis eksperimental rangkaian Sawyer–Tower untuk mengekstrak kurva $D$–$E$ ditunda ke Bab 5D.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar terminologi sebelum analisis transisi fasa Bab 2 dan histeresis Bab 5. Sumber kunci: Jaffe, B., Cook, W. R., &amp; Jaffe, H. (1971), Piezoelectric Ceramics (Academic Press).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $P_r$ selalu sama dengan $P_s$; pada sampel berdomain banyak atau mengalami relaksasi balik, $P_r &lt; P_s$ secara nyata.</p>
  </details>
  <details>
  <summary><h3>E. Analogi dan Perbedaan Fundamental: Ferroelektrik vs Feromagnetik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pasangan besaran konjugat listrik $(E, P)$ dan magnetik $(H, M)$ agar pembaca memahami batas analogi antara dua kelas bahan bermemori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan korespondensi $(E, P, D) \leftrightarrow (H, M, B)$ dan menunjukkan tiga perbedaan fisis utama antara ferroelektrik dan feromagnetik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Korespondensi kurva histeresis $P$–$E$ vs $B$–$H$ beserta energi disipasi $\oint E\,dP$ vs $\oint H\,dB$</li>
    <li>Perbedaan mekanisme mikroskopis: pergeseran/orientasi dipol ionik (kopling kuat dengan kisi) vs interaksi pertukaran spin</li>
    <li>Pengaruh muatan permukaan bebas dan penyaringan elektrostatis (skrining) oleh pembawa muatan bebas</li>
    <li>Ketebalan dinding domain: sangat tipis (~1–2 sel satuan) pada ferroelektrik vs lebar (puluhan–ratusan nm) pada feromagnetik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rapat energi elektrostatis vs magnetostatik: $w_e = \int E\,dP$ ($\mathrm{J\ m^{-3}}$) dan $w_m = \int H\,dB$ ($\mathrm{J\ m^{-3}}$); kopling magnetoelektrik tidak dibahas rinci.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan empat kolom (asal dipol, penyaringan medan depolarisasi/demagnetisasi, ketebalan dinding domain, jenis kerugian energi) untuk mencegah transfer asumsi magnetik yang salah ke desain ferroelektrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Energi per satuan volume dalam satu siklus histeresis ferroelektrik khas ($P_r = 0{,}2\ \mathrm{C\ m^{-2}}$, $E_c = 1\ \mathrm{MV\ m^{-1}}$) sekitar $4 P_r E_c = 8 \times 10^5\ \mathrm{J\ m^{-3}}$, jauh lebih besar daripada ferit lunak tipikal ($B_r = 0{,}3\ \mathrm{T}$, $H_c = 20\ \mathrm{A\ m^{-1}} \implies 4 B_r H_c \approx 24\ \mathrm{J\ m^{-3}}$). Latihan: Bandingkan disipasi daya pada $1\ \mathrm{kHz}$ untuk volume $1\ \mathrm{cm^3}$ dari kedua bahan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam feromagnetisme dan kurva $B$–$H$ menjadi domain Buku 13 dan Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menutup orientasi Bab 1 dan mengantarkan pembaca ke mekanisme transisi fasa Bab 2. Sumber kunci: Kittel, C. (2005), Introduction to Solid State Physics (8th ed., Wiley); Spaldin, N. A. (2010), Magnetic Materials (Cambridge University Press).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dinding domain ferroelektrik memiliki lebar ratusan nanometer seperti dinding Bloch feromagnetik; energi regangan tinggi membuat dinding ferroelektrik jauh lebih tipis.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Polarisasi Spontan dan Peralihan Fasa Ferroelektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perubahan struktur makroskopis yang memunculkan polarisasi spontan di bawah temperatur Curie, hukum Curie–Weiss pada fase paraelektrik, serta spektrum bahan dari ferroelektrik normal hingga antiferroelektrik dan relaksor.</p>
  <details>
  <summary><h3>A. Pergeseran Ion dan Munculnya Dipol pada Perovskit BaTiO₃</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan secara fisis mengapa pemisahan pusat muatan kation dan anion di bawah $T_C$ memunculkan momen dipol permanen tiap sel satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran polarisasi spontan dari pergeseran ionik sederhana dalam sel satuan tetragonal BaTiO₃.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase kubik paraelektrik sentrosimetrik di atas $T_C \approx 120^\circ\mathrm{C}$</li>
    <li>Rangkaian transisi struktur BaTiO₃: kubik $\to$ tetragonal ($120^\circ\mathrm{C}$) $\to$ ortorombik ($5^\circ\mathrm{C}$) $\to$ rombohedral ($-90^\circ\mathrm{C}$)</li>
    <li>Kontribusi pergeseran relatif ion $\mathrm{Ti}^{4+}$, $\mathrm{Ba}^{2+}$, dan oktahedron oksigen $\mathrm{O}^{2-}$ terhadap dipol netto</li>
    <li>Peran rasio aksial $c/a \approx 1{,}01$ sebagai indikator makroskopis distorsi polar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Volume sel satuan $V_{\text{cell}} = a^2 c$ ($\mathrm{m^3}$); momen dipol sel $p = \sum_i q_i \delta_i$ ($\mathrm{C\cdot m}$); polarisasi spontan $P_s = p / V_{\text{cell}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $P_s$ orde pertama dengan menjumlahkan hasil kali muatan efektif (atau muatan Born bila tersedia) dengan simpangan relatif sepanjang sumbu-$c$, lalu bagi dengan volume sel satuan $V_{\text{cell}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada BaTiO₃ tetragonal ($a = 0{,}399\ \mathrm{nm}$, $c = 0{,}404\ \mathrm{nm} \implies V_{\text{cell}} = 6{,}43 \times 10^{-29}\ \mathrm{m^3}$), jika momen dipol efektif sel $p \approx 1{,}67 \times 10^{-29}\ \mathrm{C\cdot m}$, diperoleh $P_s = p / V_{\text{cell}} \approx 0{,}26\ \mathrm{C\ m^{-2}}$ (cocok dengan nilai eksperimen Kittel). Latihan: Hitung selisih volume sel jika $c/a$ naik dari $1{,}00$ menjadi $1{,}02$ pada $a = 0{,}399\ \mathrm{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan struktur pita elektronik atau perhitungan DFT muatan Born secara mendalam (domain Fisika Zat Padat).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan mikroskopis intuitif bagi klasifikasi transisi fasa di Subbab 2B. Sumber kunci: Kittel, C. (2005), Introduction to Solid State Physics (8th ed., Wiley, Bab 16); Acosta, M., et al. (2017), Appl. Phys. Rev. 4, 041305.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hanya ion Ti⁴⁺ yang berpindah sementara seluruh kerangka oksigen dan Ba²⁺ diam mutlak.</p>
  </details>
  <details>
  <summary><h3>B. Transisi Displasif vs Order–Disorder</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua mekanisme dasar hilangnya polarisasi spontan ketika temperatur dinaikkan melewati $T_C$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ciri fisis dan contoh bahan dari transisi displasif dan order–disorder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi displasif: mode getar lunak (<em>soft optic mode</em>) membeku menjadi pergeseran ion permanen di bawah $T_C$ (contoh: BaTiO₃, PbTiO₃)</li>
    <li>Transisi order–disorder: dipol permanen telah ada di atas $T_C$ namun berorientasi acak akibat agitasi termal (contoh: KDP, NaNO₂)</li>
    <li>Perbandingan nilai konstanta Curie $C$ (orde $10^5\ \mathrm{K}$ pada displasif vs $10^3\ \mathrm{K}$ pada order–disorder)</li>
    <li>Bukti koeksistensi parsial komponen displasif dan order–disorder pada pengamatan lokal modern (PDF/EXAFS)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Curie $C$ ($\mathrm{K}$), entropi transisi $\Delta S$ per dipol (orde $\sim k_B \ln 2$ pada order–disorder murni).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tipe transisi dari tiga indikator eksperimen: (1) magnitudo konstanta Curie $C$; (2) besar perubahan entropi $\Delta S$ dari kalorimetri DSC; (3) ada tidaknya pelunakan frekuensi fonon optik melintang ($\omega_{\text{TO}}^2 \propto T - T_C$) pada spektroskopi Raman/IR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: BaTiO₃ memiliki konstanta Curie $C \approx 1{,}5 \times 10^5\ \mathrm{K}$, sedangkan KDP ($\mathrm{KH_2PO_4}$, ikatan hidrogen) memiliki $C \approx 3{,}2 \times 10^3\ \mathrm{K}$ — sekitar 47 kali lebih kecil. Latihan: Jika $\Delta S = k_B \ln 2$ untuk $N = 10^{28}\ \mathrm{m^{-3}}$ dipol pada $T_C = 123\ \mathrm{K}$, hitung kalor laten orde pertama $L = T_C N \Delta S$ dalam $\mathrm{J\ m^{-3}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan dispersi fonon kisi penuh dalam zona Brillouin (domain Fisika Zat Padat).</p>
  <h4>Keterkaitan</h4><p>Memperkuat pembedaan perilaku Curie–Weiss pada Subbab 2C. Sumber kunci: Lines, M. E., &amp; Glass, A. M. (1977), Oxford University Press; Cochran, W. (1960), Adv. Phys. 9, 387–423.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan satu bahan pasti 100% displasif murni; hasil difraksi lokal menunjukkan BaTiO₃ memiliki komponen order–disorder pada skala nanometer.</p>
  </details>
  <details>
  <summary><h3>C. Temperatur Curie dan Hukum Curie–Weiss</h3></summary>
  <p><strong>Catatan:</strong> Memformalkan lonjakan permitivitas listrik di sekitar temperatur transisi dan membedakan temperatur Curie $T_C$ dari temperatur Curie–Weiss $T_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan hukum Curie–Weiss untuk menentukan $T_0$ dan konstanta Curie $C$ dari grafik $1/\varepsilon_r$ terhadap $T$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk hukum Curie–Weiss pada fase paraelektrik: $\varepsilon_r(T) \approx \varepsilon_{\infty} + \frac{C}{T - T_0}$ untuk $T &gt; T_C$</li>
    <li>Perbedaan fisik $T_0 &lt; T_C$ pada transisi orde pertama (BaTiO₃) vs $T_0 = T_C$ pada transisi orde kedua</li>
    <li>Grafik linear $1/(\varepsilon_r - \varepsilon_{\infty})$ vs $T$ sebagai metode ekstraksi standar laboratorium</li>
    <li>Histeresis termal saat pemanasan vs pendinginan melewati $T_C$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Curie $C$ ($\mathrm{K}$), temperatur Curie aktual $T_C$ ($\mathrm{K}$ atau $^\circ\mathrm{C}$), temperatur Curie–Weiss ekstrapolasi $T_0$, dan permitivitas latar $\varepsilon_{\infty}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $\varepsilon_r(T)$ pada frekuensi tetap ($1\text{–}100\ \mathrm{kHz}$) saat pendinginan lambat di atas $T_C$. Plot $1/\varepsilon_r$ vs $T$, lakukan regresi linear pada daerah linier, lalu hitung $C = 1/\text{kemiringan}$ dan $T_0 = \text{titik potong sumbu } T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suatu sampel BaTiO₃ dengan $C = 1{,}5 \times 10^5\ \mathrm{K}$ dan $T_0 = 108^\circ\mathrm{C}$, nilai permitivitas di $T = 138^\circ\mathrm{C}$ ($T - T_0 = 30\ \mathrm{K}$) adalah $\varepsilon_r \approx 1{,}5 \times 10^5 / 30 = 5.000$. Latihan: Jika pada $T = 160^\circ\mathrm{C}$ terukur $\varepsilon_r = 2.885$ dan $T_0 = 108^\circ\mathrm{C}$, taksir nilai $C$ bahan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Penurunan termodinamika selisih $T_C - T_0$ dari suku orde keenam disimpan untuk Bab 3B.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan kalibrasi eksperimen bagi analisis pembatasan termal pada Bab 12. Sumber kunci: Kittel, C. (2005), Bab 16; Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan begitu saja $T_0$ dengan $T_C$ pada BaTiO₃ atau mengasumsikan hukum Curie–Weiss tetap akurat hingga ratusan derajat di bawah $T_C$.</p>
  </details>
  <details>
  <summary><h3>D. Ferroelektrik vs Paraelektrik: Kriteria Operasional</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegas antara fase polar bermemori dan fase non-polar reversibel pada pemakaian suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih bahan ferroelektrik atau paraelektrik untuk kebutuhan kapasitor rugi rendah vs memori/aktuator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase paraelektrik (contoh: SrTiO₃ pada suhu ruang, BaTiO₃ di atas $120^\circ\mathrm{C}$): $\varepsilon_r$ tinggi tetapi $P_r = 0$ dan kurva $P$–$E$ tanpa loop</li>
    <li>Keunggulan paraelektrik pada kapasitor frekuensi tinggi: rugi dielektrik $\tan\delta$ rendah dan bebas penuaan domain</li>
    <li>Keunggulan ferroelektrik pada memori non-volatil dan piezoelektrik: keberadaan $P_r$ dan pergeseran domain aktif</li>
    <li>Konsep <em>tunable dielectric</em> (pengaturan permitivitas oleh bias DC) pada fase paraelektrik dekat $T_C$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Permitivitas relatif diferensial $\varepsilon_r(E_{\text{DC}}) = \frac{1}{\varepsilon_0}\frac{\partial D}{\partial E}\big|_{E_{\text{DC}}}$ dan rasio <em>tunability</em> $n = \varepsilon_r(0)/\varepsilon_r(E_{\max})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji komparatif: (1) rekam kurva $P$–$E$ bipolar; (2) ukur $\tan\delta$ terhadap medan bias DC; (3) periksa ada tidaknya efek piezoelektrik sisa setelah bias DC dilepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ba$_{0{,}6}$Sr$_{0{,}4}$TiO$_3$ (BST) memiliki $T_C$ di bawah suhu ruang sehingga beroperasi paraelektrik pada $25^\circ\mathrm{C}$ dengan $\tan\delta &lt; 0{,}01$ dan <em>tunability</em> tinggi untuk <em>phase shifter</em> RF. Latihan: Jika $\varepsilon_r(0) = 1.800$ turun menjadi $\varepsilon_r(3\ \mathrm{kV\ mm^{-1}}) = 900$, hitung persentase <em>tunability</em> $(1 - \varepsilon_r(E)/\varepsilon_r(0)) \times 100\% = 50\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian <em>varactor</em> atau <em>matching network</em> RF secara detail.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perbandingan kelas bahan lanjutan di Subbab 2E dan Bab 10. Sumber kunci: Rabe, K. M., Ahn, C. H., &amp; Triscone, J.-M. (Eds.) (2007), Physics of Ferroelectrics (Springer).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bahan ferroelektrik keras ber-histeresis pada kapasitor filter linear tanpa memperhitungkan lonjakan rugi daya dan distorsi harmonik.</p>
  </details>
  <details>
  <summary><h3>E. Antiferroelektrik dan Ferroelektrik Relaksor</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua keluarga bahan dielektrik bermemori kerabat dekat ferroelektrik yang penting bagi penyimpanan energi pulsa dan transduser berstabilitas termal tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali loop histeresis ganda (<em>double hysteresis</em>) pada antiferroelektrik dan dispersi frekuensi lebar pada relaksor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antiferroelektrik (contoh: PbZrO₃, Hf$_x$Zr$_{1-x}$O$_2$ kaya Zr): dipol tetangga antiparalel sehingga $P_r = 0$ pada $E = 0$, namun berubah menjadi polar di atas medan ambang $E_F$</li>
    <li>Keunggulan antiferroelektrik untuk kapasitor penyimpan energi densitas tinggi ($w_{\text{rec}}$ besar dan rugi sisa kecil)</li>
    <li>Ferroelektrik relaksor (contoh: PMN-PT): puncak $\varepsilon_r(T)$ lebar dan bergeser ke suhu lebih tinggi saat frekuensi pengukuran naik</li>
    <li>Peran <em>polar nanoregions</em> (PNR) pada perilaku relaksor dan respons piezoelektrik raksasa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Energi tersimpan yang dapat dipulihkan: $w_{\text{rec}} = \int_{P_r}^{P_{\max}} E\,dP$ ($\mathrm{J\ m^{-3}}$ atau $\mathrm{J\ cm^{-3}}$); efisiensi energi $\eta_e = w_{\text{rec}} / (w_{\text{rec}} + w_{\text{loss}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi secara visual dan kuantitatif: plot $P$–$E$ untuk mendeteksi loop tunggal (ferroelektrik) vs loop ganda (antiferroelektrik), serta plot $\varepsilon_r(T)$ pada multi-frekuensi ($100\ \mathrm{Hz}$ hingga $1\ \mathrm{MHz}$) untuk mendeteksi dispersi relaksor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suatu film antiferroelektrik HZO dengan transisi ke fase polar sekitar $E_F \approx 2{,}5\ \mathrm{MV\ cm^{-1}}$ dan $P_{\max} \approx 0{,}30\ \mathrm{C\ m^{-2}}$, energi tersimpan dapat melampaui $w_{\text{rec}} \approx 45\ \mathrm{J\ cm^{-3}}$. Latihan: Jika $w_{\text{rec}} = 30\ \mathrm{J\ cm^{-3}}$ dan $w_{\text{loss}} = 6\ \mathrm{J\ cm^{-3}}$, hitung efisiensi penyimpanan energi $\eta_e = 83{,}3\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme skala atomik PNR dengan teori <em>random field</em> secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 sebelum masuk ke formalisme energi bebas Landau–Devonshire di Bab 3. Sumber kunci: Cross, L. E. (1987), Ferroelectrics 76, 241–267; Böscke, T. S., et al. (2011), Appl. Phys. Lett. 99, 102903.</p>
  <h4>Kesalahan umum</h4><p>Menganggap loop ganda $P$–$E$ selalu berarti cacat instrumen atau kebocoran dielektrik; loop ganda simetris yang disertai regangan <em>butterfly</em> positif murni menandakan transisi antiferroelektrik–ferroelektrik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Termodinamika Landau–Devonshire</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan model fenomenologis standar untuk menghitung polarisasi spontan, permitivitas, orde transisi fasa, serta kopling mekanis tanpa memerlukan pemecahan kuantum banyak-benda.</p>
  <details>
  <summary><h3>A. Ekspansi Energi Bebas Landau untuk Transisi Orde Kedua</h3></summary>
  <p><strong>Catatan:</strong> Membangun potensi termodinamika $F(P, T)$ simetris terhadap pembalikan polarisasi ($P \to -P$) untuk menjelaskan transisi fasa kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $P_s(T)$, suseptibilitas $\chi(T)$, dan loncatan kalor jenis pada transisi orde kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat simetri genap pada ekspansi energi bebas: $F = F_0 + \frac{1}{2}\alpha P^2 + \frac{1}{4}\beta P^4$ dengan $\alpha = \alpha_0(T - T_0)$ dan $\beta &gt; 0$</li>
    <li>Kondisi keseimbangan $\partial F/\partial P = 0$ dan stabilitas $\partial^2 F/\partial P^2 &gt; 0$</li>
    <li>Munculnya dua sumur potensial setara $P_s = \pm\sqrt{\alpha_0(T_0 - T)/\beta}$ untuk $T &lt; T_0$</li>
    <li>Hukum rasio kemiringan $1/\chi$ di bawah dan di atas $T_0$: tepat bernilai $2:1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan energi bebas $F$ ($\mathrm{J\ m^{-3}}$), koefisien kuadratik $\alpha$ ($\mathrm{m\ F^{-1}}$), koefisien kuartik $\beta$ ($\mathrm{m^5\ C^{-2}\ F^{-1}}$), dan medan keseimbangan $E = \partial F/\partial P = \alpha P + \beta P^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan dua kali: (1) tetapkan $E = 0$ untuk mencari $P_s(T)$; (2) hitung $1/\chi = \varepsilon_0 (\partial^2 F/\partial P^2)|_{P_s}$; (3) bandingkan hasil untuk $T &gt; T_0$ ($\alpha_0(T - T_0)$) dan $T &lt; T_0$ ($2\alpha_0(T_0 - T)$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk parameter model dengan $\alpha_0 = 4 \times 10^5\ \mathrm{J\cdot m\ C^{-2}\ K^{-1}}$, $\beta = 8 \times 10^8\ \mathrm{J\cdot m^5\ C^{-4}}$, dan $T_0 = 400\ \mathrm{K}$, pada $T = 380\ \mathrm{K}$ diperoleh $P_s = \sqrt{(4\times 10^5 \cdot 20)/(8\times 10^8)} = \sqrt{0{,}01} = 0{,}10\ \mathrm{C\ m^{-2}}$. Latihan: Hitung tinggi penghalang energi $\Delta F = F(0) - F(P_s) = \beta P_s^4 / 4$ pada temperatur tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh fluktuasi kritis di dekat $T_0$ (kriteria Ginzburg) tidak dihitung secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar sebelum memasukkan suku orde keenam pada Subbab 3B. Sumber kunci: Lines, M. E., &amp; Glass, A. M. (1977), Bab 3; Landau, L. D., &amp; Lifshitz, E. M. (1980), Statistical Physics Part 1.</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda $\beta &lt; 0$ untuk transisi orde kedua; koefisien kuartik negatif membuat energi bebas tak terbatas di $P \to \infty$ tanpa suku orde keenam positif.</p>
  </details>
  <details>
  <summary><h3>B. Suku Orde Keenam dan Transisi Orde Pertama</h3></summary>
  <p><strong>Catatan:</strong> Memperluas model Landau–Devonshire dengan suku $\frac{1}{6}\gamma P^6$ ($\gamma &gt; 0$) ketika $\beta &lt; 0$, sesuai sifat aktual transisi kubik–tetragonal pada BaTiO₃.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan selisih $T_C - T_0$, loncatan polarisasi spontan $P_s(T_C)$, dan medan pembalik teoretis (spinodal).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Potensi energi bebas orde keenam: $F = F_0 + \frac{1}{2}\alpha_0(T-T_0)P^2 + \frac{1}{4}\beta P^4 + \frac{1}{6}\gamma P^6$ ($\beta &lt; 0, \gamma &gt; 0$)</li>
    <li>Munculnya tiga sumur potensial (metastabilitas) di antara $T_0$ dan temperatur metastabil atas $T_1$</li>
    <li>Rumus eksak temperatur transisi $T_C = T_0 + \frac{3\beta^2}{16\alpha_0\gamma}$ dan loncatan $P_s(T_C)^2 = -\frac{3\beta}{4\gamma}$</li>
    <li>Rasio kemiringan $1/\chi$ pada $T_C$ untuk transisi orde pertama: $4:1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Koefisien $\gamma$ ($\mathrm{J\cdot m^9\ C^{-6}}$), temperatur batas supercooling $T_0$, temperatur transisi termodinamika $T_C$, dan temperatur batas superheating $T_1 = T_0 + \frac{\beta^2}{4\alpha_0\gamma}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat koeksistensi fase pada $T_C$: selesaikan serentak $F(P_s, T_C) = F(0, T_C)$ dan $\partial F/\partial P|_{P_s, T_C} = 0$ untuk mengeliminasi $\alpha(T_C)$ dan memperoleh $P_s(T_C)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk BaTiO₃ dengan parameter ilustratif $\alpha_0 = 6{,}6 \times 10^5$, $\beta = -7{,}2 \times 10^8$, dan $\gamma = 1{,}2 \times 10^{10}$ (satuan SI), diperoleh $T_C - T_0 = 3(-7{,}2\times 10^8)^2 / [16(6{,}6\times 10^5)(1{,}2\times 10^{10})] \approx 12{,}3\ \mathrm{K}$ serta $P_s(T_C) = \sqrt{3(7{,}2\times 10^8)/(4\cdot 1{,}2\times 10^{10})} \approx 0{,}212\ \mathrm{C\ m^{-2}}$. Latihan: Hitung temperatur batas superheating $T_1 - T_0$ menggunakan rumus yang sama.</p>
  <h4>Batas Cakupan</h4><p>Transisi multiaxial 3D lengkap ($P_x, P_y, P_z$) untuk fase ortorombik dan rombohedral BaTiO₃ hanya diringkas secara kualitatif.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal-usul histeresis termal yang diperkenalkan di Bab 2C. Sumber kunci: Devonshire, A. F. (1949), Phil. Mag. 40, 1040–1063; Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan medan pembalik aktual sampel sama dengan medan koersif intrinsik $E_{c,\text{int}}$ dari kurva Landau berbentuk huruf S; nukleasi domain menurunkan $E_c$ aktual satu hingga dua orde besaran.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Keadaan $E(P)$ dan Medan Koersif Intrinsik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan turunan pertama energi bebas terhadap $P$ dengan kurva berbentuk huruf S (<em>S-shaped loop</em>) dan batas stabilitas termodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung medan koersif intrinsik Landau $E_{c,\text{LD}}$ dan membandingkannya dengan medan koersif eksperimental.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan keadaan $E = \alpha P + \beta P^3$ (orde kedua) dengan cabang tengah berlereng negatif ($\partial E/\partial P &lt; 0$) yang tak stabil</li>
    <li>Titik balik ekstremum $\partial E/\partial P = 0$ di $P_{\text{sp}} = \pm\sqrt{-\alpha/(3\beta)}$</li>
    <li>Medan koersif intrinsik $E_{c,\text{LD}} = \frac{2}{3\sqrt{3}}\frac{(-\alpha)^{3/2}}{\beta^{1/2}}$</li>
    <li>Mengapa $E_{c,\text{eks}} \ll E_{c,\text{LD}}$ pada kristal curah tetapi mendekati $E_{c,\text{LD}}$ pada film ultra-tipis bebas cacat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Medan pembalik spinodal/intrinsik $E_{c,\text{LD}}$ ($\mathrm{V\ m^{-1}}$); polarisasi pada titik balik $P_{\text{sp}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menemukan $E_{c,\text{LD}}$: (1) turunkan $E(P)$ terhadap $P$ lalu samakan dengan nol; (2) substitusikan $P_{\text{sp}}$ kembali ke $E(P)$; (3) bandingkan nilainya dengan $E_c$ terukur dari loop $P$–$E$ aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model orde kedua dengan $\alpha = -8 \times 10^6\ \mathrm{J\cdot m\ C^{-2}}$ dan $\beta = 8 \times 10^8\ \mathrm{J\cdot m^5\ C^{-4}}$, diperoleh $P_{\text{sp}} = \sqrt{8\times 10^6 / (2{,}4\times 10^9)} \approx 0{,}0577\ \mathrm{C\ m^{-2}}$ dan $E_{c,\text{LD}} \approx 0{,}308\ \mathrm{MV\ m^{-1}}$. Latihan: Jika $T$ turun sehingga $|\alpha|$ meningkat dua kali lipat, berapa faktor kenaikan $E_{c,\text{LD}}$? ($2^{3/2} \approx 2{,}83$ kali.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fenomena kapasitansi negatif (<em>negative capacitance</em>) untuk transistor MOSFET secara teknis (disinggung singkat di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori termodinamika ke mekanisme domain nyata di Bab 4. Sumber kunci: Rabe, K. M., Ahn, C. H., &amp; Triscone, J.-M. (2007), Springer.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan cabang berlereng negatif pada kurva Landau sebagai keadaan stabil yang selalu dapat diukur dengan penguat tegangan kuasi-statis biasa.</p>
  </details>
  <details>
  <summary><h3>D. Kopling Elektromekanis dan Elektrostriksi dalam Model Landau</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan tegangan mekanis $T$ dan regangan $S$ ke dalam energi bebas untuk memperlihatkan bagaimana sifat piezoelektrik lahir dari elektrostriksi yang terbias oleh $P_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan hubungan $d_{33} = 2 Q_{11} \varepsilon_0 \varepsilon_{33}^T P_s$ dari energi bebas Landau–Devonshire terkopel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku kopling elektrostriksi dalam energi bebas: $-Q_{11} T_3 P_3^2 - \frac{1}{2} s_{33}^P T_3^2$</li>
    <li>Regangan spontan $S_3 = -\partial G / \partial T_3 = Q_{11} P_3^2 + s_{33}^P T_3$</li>
    <li>Derivasi linierisasi di sekitar $P_s$: koefisien piezoelektrik $d_{33} = \left(\frac{\partial S_3}{\partial E_3}\right)_T = 2 Q_{11} \varepsilon_0 \varepsilon_{33}^T P_s$</li>
    <li>Pergeseran temperatur Curie $T_C$ di bawah tekanan hidrostatis maupun regangan epitaksial film tipis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Koefisien elektrostriksi $Q_{11}$ ($\mathrm{m^4\ C^{-2}}$), tegangan mekanis $T_3$ ($\mathrm{Pa}$), kelenturan elastis $s_{33}^P$ ($\mathrm{m^2\ N^{-1}}$), permitivitas relatif bebas $\varepsilon_{33}^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diferensialkan energi bebas Gibbs $G(P, T, \sigma)$ terhadap tegangan $\sigma$ untuk memperoleh regangan $S_3$, lalu diferensialkan terhadap $E_3$ dengan menggunakan definisi $\partial P_3 / \partial E_3 = \varepsilon_0 (\varepsilon_{33}^T - 1) \approx \varepsilon_0 \varepsilon_{33}^T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada BaTiO₃ tetragonal dengan $Q_{11} \approx 0{,}10\ \mathrm{m^4\ C^{-2}}$, $P_s \approx 0{,}26\ \mathrm{C\ m^{-2}}$, dan $\varepsilon_{33}^T \approx 160$, taksiran intrinsik adalah $d_{33} \approx 2(0{,}10)(8{,}854 \times 10^{-12})(160)(0{,}26) \approx 74\ \mathrm{pC\ N^{-1}}$. Latihan: Hitung regangan spontan $S_3 = Q_{11} P_s^2$ dan bandingkan dengan rasio $c/a - 1$ BaTiO₃.</p>
  <h4>Batas Cakupan</h4><p>Persamaan konstitutif piezoelektrik matriks $6 \times 6$ lengkap disajikan di Bab 7–8.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari sifat ferroelektrik ke piezoelektrik pada Bab 7. Sumber kunci: Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267; Newnham, R. E. (2005), Properties of Materials (Oxford University Press).</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien piezoelektrik seluruhnya bersifat intrinsik kisi; pada keramik PZT lunak, hingga 50–70% nilai $d_{33}$ terukur justru berasal dari gerak dinding domain non-$180^\circ$ (kontribusi ekstrinsik).</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Teori Medan Rata-Rata dan Fluktuasi</h3></summary>
  <p><strong>Catatan:</strong> Menilai secara kritis di mana pendekatan Landau–Devonshire akurat dan di mana koreksi lokal, cacat, atau efek ukuran menjadi dominan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga situasi desain ketika prediksi Landau–Devonshire menyimpang jauh dari perilaku perangkat nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Abaikan energi permukaan dinding domain dan gradien polarisasi ($\frac{1}{2}g|\nabla P|^2$, ekstensi Ginzburg–Landau)</li>
    <li>Pengaruh medan depolarisasi akibat penyaringan tak sempurna oleh elektroda nyata (<em>dead layer</em>)</li>
    <li>Pergeseran $T_C$ dan penurunan $P_s$ pada nanopartikel/film ultra-tipis (batas skala kritis)</li>
    <li>Kegagalan memprediksi fenomena ekstrinsik seperti <em>fatigue</em>, <em>imprint</em>, dan efek <em>pinning</em> cacat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Panjang korelasi $\xi = \sqrt{g/|\alpha|}$ ($\mathrm{nm}$), koefisien gradien Ginzburg $g$ ($\mathrm{J\cdot m^3\ C^{-2}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan checklist kelayakan model: apakah sampel bersifat domain tunggal, bebas cacat bermuatan, dan cukup tebal ($d \gg \xi$)? Jika tidak, gunakan Landau hanya sebagai parameter batas atas teoretis dan sertakan model domain di Bab 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada film tipis berketebalan $5\ \mathrm{nm}$ yang memiliki lapisan pasif (<em>dead layer</em>) setebal $0{,}5\ \mathrm{nm}$ dengan $\varepsilon_d = 10$ sementara film $\varepsilon_f = 500$, penurunan efektif permitivitas terukur mengikuti kapasitansi seri $\varepsilon_{\text{eff}} \approx d / (d_f/\varepsilon_f + d_d/\varepsilon_d) = 5 / (4{,}5/500 + 0{,}5/10) \approx 85$ (anjlok hampir 6 kali). Latihan: Hitung $\varepsilon_{\text{eff}}$ jika ketebalan film diperbesar menjadi $100\ \mathrm{nm}$ dengan <em>dead layer</em> tetap $0{,}5\ \mathrm{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Simulasi <em>phase-field</em> numerik penuh tidak dibahas secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka kebutuhan pembahasan domain pada Bab 4. Sumber kunci: Dawber, M., Rabe, K. M., &amp; Scott, J. F. (2005), Rev. Mod. Phys. 77, 1083–1130.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan parameter Landau dari kristal tunggal curah langsung ke pemodelan kapasitor film tipis 10 nm tanpa koreksi <em>dead layer</em> dan regangan substrat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Domain Ferroelektrik dan Dinding Domain</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa ferroelektrik terpecah menjadi domain-domain, membedakan dinding 180° dan non-180°, menganalisis penyematan oleh cacat, serta meninjau cara memetakan struktur domain secara eksperimental.</p>
  <details>
  <summary><h3>A. Medan Depolarisasi dan Asal-Usul Pembentukan Domain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kompetisi energi antara energi elektrostatis medan depolarisasi dan energi pembentukan dinding domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat energi medan depolarisasi suatu pelat terpolarisasi bebas tanpa elektroda penyingkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Muatan terikat permukaan $\sigma_b = \mathbf{P} \cdot \hat{\mathbf{n}}$ yang memunculkan medan depolarisasi $\mathbf{E}_{\text{dep}}$ berlawanan dengan $\mathbf{P}$</li>
    <li>Pengurangan energi elektrostatis secara drastis melalui pemecahan menjadi domain-domain antiparalel bergantian</li>
    <li>Hukum skala Kittel–Mitsui–Furuichi: lebar domain $w \propto \sqrt{d}$ terhadap ketebalan sampel $d$</li>
    <li>Peran elektroda logam terhubung singkat dan adsorpsi muatan lingkungan dalam menstabilkan domain tunggal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Medan depolarisasi pelat tipis tanpa skrining: $E_{\text{dep}} = -P_s / (\varepsilon_0 \varepsilon_{\text{bg}})$; rapat energi $u_{\text{dep}} = \frac{1}{2}\varepsilon_0 E_{\text{dep}}^2 = P_s^2 / (2\varepsilon_0)$ (dalam vakum).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi total per satuan luas pelat: $U_{\text{tot}} = U_{\text{dep}}(w) + \sigma_{\text{dw}} (d/w)$, lalu minimalkan terhadap lebar domain $w$ untuk memperoleh relasi $w \propto \sqrt{\sigma_{\text{dw}} d / u_{\text{dep}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk pelat BaTiO₃ ($P_s = 0{,}26\ \mathrm{C\ m^{-2}}$) tanpa elektroda di udara, $E_{\text{dep}} = 0{,}26 / 8{,}854 \times 10^{-12} \approx 2{,}94 \times 10^{10}\ \mathrm{V\ m^{-1}}$ — sekitar 1.000 kali lebih tinggi dari kuat tembus dielektrik udara/kristal! Ini membuktikan sampel harus segera menyaring muatan atau memecah diri menjadi domain. Latihan: Jika permitivitas latar $\varepsilon_{\text{bg}} = 100$, hitung ulang besar $E_{\text{dep}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema <em>domain engineering</em> fotonik non-linear (periodically poled LiNbO₃).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan klasifikasi geometri dinding domain pada Subbab 4B. Sumber kunci: Mitsui, T., &amp; Furuichi, J. (1953), Phys. Rev. 90, 193–202; Lines, M. E., &amp; Glass, A. M. (1977), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suatu ferroelektrik dapat stabil tanpa domain di udara bebas tanpa memperhitungkan skrining muatan permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Dinding Domain 180° dan Non-180° (Feroelastis)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dinding domain yang hanya mengubah orientasi polarisasi listrik (180°) dari dinding yang juga mengubah regangan mekanis kisi (90° pada tetragonal, 71°/109° pada rombohedral).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi apakah suatu jenis dinding domain dapat digerakkan oleh medan listrik saja atau juga oleh tegangan mekanis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dinding $180^\circ$: memisahkan polarisasi antiparalel tanpa perbedaan regangan kisi (murni ferroelektrik)</li>
    <li>Dinding $90^\circ$ pada fase tetragonal (BaTiO₃, PZT tetragonal): sekaligus feroelektrik dan feroelastis</li>
    <li>Syarat bebas muatan pada dinding: proyeksi normal kontinu ($(\mathbf{P}_1 - \mathbf{P}_2) \cdot \hat{\mathbf{n}} = 0$)</li>
    <li>Peran dinding non-$180^\circ$ dalam kontribusi ekstrinsik koefisien piezoelektrik $d_{33}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat dinding netral: sudut orientasi dinding membagi dua sudut antara $\mathbf{P}_1$ dan $\mathbf{P}_2$ (mis. $45^\circ$ untuk dinding $90^\circ$); dinding <em>head-to-head</em> ($\nabla\cdot\mathbf{P} &gt; 0$) dan <em>tail-to-tail</em> ($\nabla\cdot\mathbf{P} &lt; 0$) bermuatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kontinuitas komponen normal $\mathbf{P}$ pada bidang batas: bila $(\mathbf{P}_1 - \mathbf{P}_2) \cdot \hat{\mathbf{n}} \neq 0$, hitung kerapatan muatan terikat $\sigma_{\text{dw}} = (\mathbf{P}_1 - \mathbf{P}_2) \cdot \hat{\mathbf{n}}$ yang memerlukan kompensasi pembawa bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dinding $180^\circ$ bermuatan <em>head-to-head</em> secara tegak lurus pada BaTiO₃ ($P_s = 0{,}26\ \mathrm{C\ m^{-2}}$) membawa rapat muatan $\sigma_{\text{dw}} = 2 P_s = 0{,}52\ \mathrm{C\ m^{-2}}$, setara sekitar $3{,}25 \times 10^{18}\ \mathrm{elektron\ m^{-2}}$ yang harus disaring agar dinding stabil. Latihan: Hitung sudut bidang dinding netral antara dua domain tetragonal berortogonalitas $90^\circ$ dan hitung pula perubahan regangan geser saat dinding itu berpindah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan matriks kompatibilitas mekanis Martensitik penuh (domain mekanika kontinu lanjut).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal-usul respons ekstrinsik saat proses <em>poling</em> keramik di Bab 9. Sumber kunci: Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267; Seidel, J., et al. (2009), Nature Materials 8, 229–234.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan tekan aksial dapat membalik domain $180^\circ$; gaya mekanis simetris inversi hanya mampu menggerakkan dinding non-$180^\circ$ (feroelastis).</p>
  </details>
  <details>
  <summary><h3>C. Nukleasi dan Pertumbuhan Domain di Bawah Medan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tahapan fisik gerak dinding domain: nukleasi benih baru pada cacat/elektroda, pertumbuhan maju (<em>forward growth</em>), dan ekspansi menyamping (<em>sideways motion</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan hukum Merz untuk menghubungkan kecepatan dinding domain dengan kuat medan listrik terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga tahap klasik pembalikan polarisasi: nukleasi, pertumbuhan jarum maju sepanjang sumbu polar, dan pelebaran lateral</li>
    <li>Hukum empiris Merz untuk waktu pembalikan $t_s$ dan kecepatan dinding: $v_{\text{dw}} = v_{\infty} \exp(-E_a / E)$</li>
    <li>Ketergantungan medan aktivasi $E_a$ pada temperatur dan kepadatan cacat</li>
    <li>Perbandingan pembalikan cepat pada film tipis (nanodetik) vs lambat pada kristal curah (mikro–milidetik)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan dinding $v_{\text{dw}}$ ($\mathrm{m\ s^{-1}}$), medan aktivasi $E_a$ ($\mathrm{V\ m^{-1}}$), waktu pembalikan $t_s \propto \exp(\delta_E / E)$ ($\mathrm{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $\ln(t_s)$ terhadap $1/E$ dari serangkaian pulsa listrik berbeda amplitudo; gradien garis lurus memberikan medan aktivasi $\delta_E$ dan intersep menunjukkan waktu intrinsik $t_{\infty}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu kapasitor PZT memiliki $t_{\infty} = 2\ \mathrm{ns}$ dan $\delta_E = 15\ \mathrm{MV\ m^{-1}}$, maka pada $E = 5\ \mathrm{MV\ m^{-1}}$ waktu pembalikan adalah $t_s = 2 \times 10^{-9} e^{15/5} = 2 \times 10^{-9} \cdot 20{,}09 \approx 40{,}2\ \mathrm{ns}$. Latihan: Hitung $t_s$ jika medan dinaikkan menjadi $E = 10\ \mathrm{MV\ m^{-1}}$ ($t_s \approx 8{,}96\ \mathrm{ns}$).</p>
  <h4>Batas Cakupan</h4><p>Model analitik fraksi volume terbalik KAI dan NLS dibahas khusus pada Bab 6A.</p>
  <h4>Keterkaitan</h4><p>Memberi landasan kinetis bagi ketergantungan frekuensi loop $P$–$E$ di Bab 5E. Sumber kunci: Merz, W. J. (1954), Phys. Rev. 95, 690–698; Tybell, T., et al. (2002), Phys. Rev. Lett. 89, 097601.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh volume sampel membalik serentak seperti satu dipol kaku pada $E = E_c$; kecepatan dinding domain sangat sensitif terhadap eksponensial $1/E$.</p>
  </details>
  <details>
  <summary><h3>D. Penyematan (Pinning) Dinding Domain oleh Cacat Titik dan Vakansi Oksigen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana cacat bermuatan seperti pasangan akseptor–vakansi oksigen ($\mathrm{Fe'_{Ti}}$–$V_{\mathrm{O}}^{\bullet\bullet}$) mengunci gerak dinding domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan sifat 'keras' (<em>hard</em>) dan 'lunak' (<em>soft</em>) keramik PZT dengan mobilitas dinding domain akibat <em>doping</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan dipol cacat akibat substitusi akseptor (Fe³⁺, Mn³⁺) dan vakansi oksigen dalam oksida perovskit</li>
    <li>Penguncian (<em>pinning</em>) lokal dinding domain yang menaikkan $E_c$ dan menurunkan rugi mekanis ($Q_m$ naik)</li>
    <li>Efek substitusi donor (La³⁺, Nb⁵⁺) yang mengurangi vakansi oksigen dan mempermudah gerak dinding domain</li>
    <li>Rezim Rayleigh untuk pergerakan dinding domain bolak-balik pada medan rendah ($E &lt; E_c/2$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hukum Rayleigh untuk permitivitas: $\varepsilon_r(E_0) = \varepsilon_{\text{init}} + \alpha_{\varepsilon} E_0$, dengan $\varepsilon_{\text{init}}$ sumbangan reversibel dan $\alpha_{\varepsilon}$ koefisien Rayleigh irreversibel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $\varepsilon_r$ (atau $d_{33}$) terhadap amplitudo medan sub-koersif $E_0$ yang makin besar; kemiringan kurva linear mengukur rasio kontribusi ekstrinsik dinding domain $\alpha_{\varepsilon} E_0 / \varepsilon_{\text{init}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu keramik PZT lunak memiliki $\varepsilon_{\text{init}} = 1.600$ dan $\alpha_{\varepsilon} = 400\ \mathrm{m\ MV^{-1}}$; pada medan $E_0 = 0{,}25\ \mathrm{MV\ m^{-1}}$, permitivitas meningkat menjadi $1.700$ dengan kontribusi gerak dinding irreversibel sebesar $5{,}9\%$. Latihan: Jelaskan mengapa PZT keras memiliki nilai $\alpha_{\varepsilon}$ jauh lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Kimia cacat kesetimbangan Kröger–Vink bersuhu tinggi saat proses <em>sintering</em> tidak dibahas secara kimiawi mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan <em>soft</em> vs <em>hard</em> PZT pada Bab 9D. Sumber kunci: Damjanovic, D., &amp; Demartin, M. (1996), J. Phys. D: Appl. Phys. 29, 2057–2060; Hall, D. A. (2001), J. Mater. Sci. 36, 4575–4601.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh penambahan <em>dopant</em> selalu memperbaiki $d_{33}$; <em>acceptor doping</em> sengaja menurunkan mobilitas domain agar stabil untuk aplikasi daya tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Energi Permukaan dan Lebar Dinding Domain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa dinding domain ferroelektrik sangat tipis dibanding feromagnetik dan bagaimana ketebalan memengaruhi sifat antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan orde besaran energi dan lebar dinding $180^\circ$ dari parameter gradien Ginzburg–Landau.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keseimbangan antara energi gradien ($\frac{1}{2}g|\nabla P|^2$) yang ingin melebarkan dinding dan energi potensial Landau yang ingin menyempitkannya</li>
    <li>Profil hiperbolik tangen: $P(x) = P_s \tanh(x / \xi)$ untuk dinding $180^\circ$ Ising</li>
    <li>Orde besaran lebar dinding: $\sim 0{,}4\text{–}1{,}5\ \mathrm{nm}$ (1–3 sel satuan)</li>
    <li>Konduktivitas listrik anomali pada dinding domain bermuatan (<em>conductive domain walls</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Lebar dinding karakteristik $\xi = \sqrt{g/|\alpha|}$ ($\mathrm{nm}$); energi per satuan luas dinding $\sigma_{\text{dw}} \approx \frac{4}{3} \xi \cdot \Delta F_{\text{barrier}}$ ($\mathrm{J\ m^{-2}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan orde besaran energi dinding BaTiO₃ ($\sim 5\text{–}10\ \mathrm{mJ\ m^{-2}}$) dan profil $\tanh(x/\xi)$ untuk menilai kerapatan energi yang dibutuhkan guna memasukkan satu dinding baru per mikrometer lebar butir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk lebar karakteristik $\xi = 0{,}5\ \mathrm{nm}$ dan energi penghalang $\Delta F = 10^7\ \mathrm{J\ m^{-3}}$, taksiran energi permukaan dinding $180^\circ$ adalah $\sigma_{\text{dw}} \approx \frac{4}{3}(0{,}5\times 10^{-9})(10^7) \approx 6{,}7\ \mathrm{mJ\ m^{-2}}$. Latihan: Hitung energi total dinding seluas $10\ \mu\mathrm{m} \times 10\ \mu\mathrm{m}$ dalam satuan femtojoule ($670\ \mathrm{fJ} (atau $0{,}67\ \mathrm{pJ}$)$).</p>
  <h4>Batas Cakupan</h4><p>Struktur atomik Bloch/Néel kiral di dalam dinding domain hanya disebutkan sebagai riset mutakhir.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman stabilitas domain sebelum metode pencitraan di Subbab 4F. Sumber kunci: Meyer, B., &amp; Vanderbilt, D. (2002), Phys. Rev. B 65, 104111; Catalan, G., et al. (2012), Rev. Mod. Phys. 84, 119–156.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi energi dinding saat merancang perangkat skala nanometer yang rasio luas dinding terhadap volumenya sangat besar.</p>
  </details>
  <details>
  <summary><h3>F. Karakterisasi dan Pencitraan Domain (PFM dan Optik Terpolarisasi)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan metode eksperimen utama untuk melihat orientasi domain secara langsung pada skala mikrometer hingga nanometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih teknik pencitraan domain yang tepat sesuai resolusi spasial dan jenis sampel (transparan vs keramik buram).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mikroskopi optik terpolarisasi (<em>birefringence</em>): membedakan domain $90^\circ$ pada kristal tunggal transparan seperti BaTiO₃</li>
    <li>Etsa kimia selektif (<em>etching</em>): laju etsa berbeda pada ujung $+P$ dan $-P$ untuk domain $180^\circ$</li>
    <li>Piezoresponse Force Microscopy (PFM): pembacaan fase ($180^\circ$ berlawanan) dan amplitudo getaran lokal di bawah ujung AFM konduktif</li>
    <li>Difraksi sinar-X lokal dan TEM in situ sebagai verifikasi tambahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Resolusi lateral PFM $\sim 5\text{–}20\ \mathrm{nm}$; beda fase sinyal <em>lock-in</em> PFM $\Delta\varphi \approx 180^\circ$ antara domain polar antiparalel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur PFM standar: (1) terapkan tegangan AC kecil sub-koersif ($V_{\text{AC}} \ll V_c$) melalui ujung konduktif; (2) baca amplitudo getaran lokal (proporsional $d_{33,\text{eff}}$) dan fase (arah polarisasi); (3) hindari artefak elektrostatis dengan memilih konstanta pegas kantilever yang cukup kaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah ujung PFM menerapkan $V_{\text{AC}} = 1\ \mathrm{V}$ pada film PZT dengan $d_{33,\text{eff}} = 100\ \mathrm{pm\ V^{-1}}$, defleksi permukaan periodik adalah $\Delta z = 100\ \mathrm{pm}$ ($0{,}1\ \mathrm{nm}$), mudah terdeteksi oleh detektor optik AFM dengan deteksi <em>lock-in</em>. Latihan: Sebutkan dua alasan mengapa mikroskopi optik terpolarisasi gagal membedakan dua domain $180^\circ$ tanpa medan bias luar.</p>
  <h4>Batas Cakupan</h4><p>Protokol kalibrasi instrumen AFM komersial tidak diuraikan langkah demi langkah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum analisis kurva makroskopis $P$–$E$ di Bab 5. Sumber kunci: Gruverman, A., &amp; Kalinin, S. V. (2006), J. Mater. Sci. 41, 107–116; Soergel, E. (2011), J. Phys. D: Appl. Phys. 44, 464003.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan kontras amplitudo PFM semata sebagai besar $P_r$ tanpa memeriksa gangguan gaya elektrostatis non-lokal antara kantilever dan permukaan sampel.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Histeresis Polarisasi–Medan Listrik (P–E)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tanda tangan eksperimental utama bahan ferroelektrik yaitu loop histeresis $P$–$E$, kaitannya dengan kurva regangan <em>butterfly</em>, metode pengukuran rangkaian Sawyer–Tower, serta pengaruh frekuensi.</p>
  <details>
  <summary><h3>A. Anatomi Loop Histeresis P–E: Ps, Pr, dan Ec</h3></summary>
  <p><strong>Catatan:</strong> Membedah setiap kuadran pada loop histeresis jenuh dan membedakannya dari loop minor yang belum jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak $P_s$, $P_r$, $E_c$, dan rasio kotakness (<em>squareness</em>) dari kurva $P$–$E$ standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva polarisasi awal (<em>virgin curve</em>) dari kondisi tak terpolarisasi hingga saturasi positif</li>
    <li>Cabang penurunan menuju $P_r^+$ saat $E = 0$ dan perpotongan sumbu medan di $-E_c$</li>
    <li>Simetri loop ideal vs pergeseran horizontal (<em>imprint</em>) akibat medan bias internal</li>
    <li>Faktor kotakness $R_{\text{sq}} = (P_r/P_{\text{sat}}) + (P_{1{,}1E_c}/P_r)$ sebagai ukuran ketajaman pembalikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Medan koersif rata-rata $E_c = (E_c^+ - E_c^-)/2$ ($\mathrm{kV\ mm^{-1}}$ atau $\mathrm{MV\ m^{-1}}$); polarisasi remanen rata-rata $P_r = (P_r^+ - P_r^-)/2$ ($\mathrm{C\ m^{-2}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kejenuhan terlebih dahulu: tingkatkan amplitudo $E_{\max}$ bertahap hingga $P_r$ dan $E_c$ tidak lagi naik tajam. Hanya loop jenuh yang sah dipakai untuk melaporkan parameter bahan baku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah sampel keramik PZT diukur dengan $P_r^+ = +0{,}28\ \mathrm{C\ m^{-2}}$, $P_r^- = -0{,}28\ \mathrm{C\ m^{-2}}$, $E_c^+ = +1{,}25\ \mathrm{kV\ mm^{-1}}$, dan $E_c^- = -1{,}15\ \mathrm{kV\ mm^{-1}}$. Nilai rata-ratanya $E_c = 1{,}20\ \mathrm{kV\ mm^{-1}}$ dengan pergeseran <em>imprint</em> $E_{\text{imp}} = (E_c^+ + E_c^-)/2 = +0{,}05\ \mathrm{kV\ mm^{-1}}$. Latihan: Jelaskan mengapa pembacaan $P_r$ dari loop minor selalu meremehkan nilai $P_r$ sejati.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dekomposisi arus pembalikan metode PUND (dibahas pada Subbab 5D).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi perhitungan energi disipasi di Subbab 5B. Sumber kunci: Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267; Lines, M. E., &amp; Glass, A. M. (1977), Oxford University Press.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kurva berbentuk oval menyerupai pisang sebagai bukti ferroelektrik; resistansi bocor tinggi menghasilkan loop elips palsu (Scott 2008).</p>
  </details>
  <details>
  <summary><h3>B. Luas Loop Histeresis sebagai Disipasi Energi dan Pemanasan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan integral tertutup $\oint E\,dP$ secara langsung ke panas yang dibuang dalam bahan per siklus eksitasi listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat daya panas akibat rugi histeresis dan taksiran laju kenaikan temperatur adiabatik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpretasi kerja listrik per satuan volume: $w_{\text{hyst}} = \oint E\,dP$ ($\mathrm{J\ m^{-3}}$ per siklus)</li>
    <li>Daya disipasi total: $P_{\text{diss}} = f \cdot V \cdot w_{\text{hyst}}$ ($\mathrm{W}$)</li>
    <li>Hubungan kualitatif dengan sudut rugi dielektrik efektif $\tan\delta_{\text{eff}}$ pada medan besar</li>
    <li>Taksiran kenaikan suhu adiabatik $\Delta T / \Delta t = P_{\text{diss}} / (\rho c_p V)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Luas loop $w_{\text{hyst}}$ ($\mathrm{J\ m^{-3}}$), frekuensi $f$ ($\mathrm{Hz}$), volume $V$ ($\mathrm{m^3}$), massa jenis $\rho$ ($\mathrm{kg\ m^{-3}}$), kapasitas panas jenis $c_p$ ($\mathrm{J\ kg^{-1}\ K^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan kurva $P$–$E$ secara numerik (aturan trapesium) sepanjang satu siklus penuh. Kalikan dengan frekuensi operasi dan volume untuk mendapatkan disipasi daya rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop persegi ideal PZT dengan $P_r = 0{,}25\ \mathrm{C\ m^{-2}}$ dan $E_c = 1\ \mathrm{MV\ m^{-1}}$ memiliki luas $w_{\text{hyst}} \approx 4 P_r E_c = 1{,}0 \times 10^6\ \mathrm{J\ m^{-3}}$ per siklus. Jika dioperasikan pada $f = 10\ \mathrm{Hz}$ ($\rho = 7.600\ \mathrm{kg\ m^{-3}}$, $c_p = 350\ \mathrm{J\ kg^{-1}\ K^{-1}}$), laju pemanasan adiabatik adalah $(10 \cdot 10^6) / (7600 \cdot 350) \approx 3{,}76\ \mathrm{K\ s^{-1}}$. Latihan: Hitung daya disipasi panas pada elemen seluas $1\ \mathrm{cm^2}$ setebal $0{,}5\ \mathrm{mm}$ pada $f = 1\ \mathrm{Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan perpindahan panas konduksi–konveksi 3D menuju lingkungan tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar peringatan bahaya pemanasan mandiri (<em>self-heating</em>) pada Bab 11F dan Bab 12. Sumber kunci: Jaffe, Cook, &amp; Jaffe (1971), Academic Press.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi rugi histeresis saat menggerakkan aktuator ferroelektrik secara periodik di medan besar; nilai $\tan\delta$ sinyal kecil tidak cukup mewakili rugi sinyal besar.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Butterfly Regangan–Medan (S–E)</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bagaimana pembalikan polarisasi domain memicu kurva regangan piezoelektrik berbentuk sayap kupu-kupu yang simetris terhadap tanda $E$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan regangan <em>unipolar</em> untuk aktuator presisi dari kurva <em>bipolar</em> penuh yang menampilkan lompatan koersif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal-usul 'ekor' negatif regangan saat medan listrik mendekati $\pm E_c$ dan membalik domain</li>
    <li>Pengukuran regangan total $S_{\max} = (\Delta L / L)_{\max}$ dan koefisien piezoelektrik sinyal besar $d_{33}^* = S_{\max} / E_{\max}$</li>
    <li>Perbandingan kurva <em>butterfly</em> simetris ferroelektrik vs parabola elektrostriksi murni ($S = M E^2$)</li>
    <li>Pengaruh tegangan tekan awal (<em>prestress</em>) pada bentuk kurva regangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Regangan mekanis $S = \Delta L / L$ (tak berdimensi, sering ditulis dalam $\%$ atau ppm); koefisien sinyal besar $d_{33}^* = S_{\max}/E_{\max}$ ($\mathrm{pm\ V^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati tanda regangan: parabola kuadratik positif tanpa lompatan di $E_c$ menandakan elektrostriksi atau antiferroelektrik, sedangkan kurva dengan dua lembah negatif di $\pm E_c$ memastikan pembalikan domain ferroelektrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah batang PZT panjang $L = 10\ \mathrm{mm}$ yang menghasilkan elongasi puncak $\Delta L = 15\ \mu\mathrm{m}$ ($S_{\max} = 0{,}15\%$) pada medan $E_{\max} = 2\ \mathrm{MV\ m^{-1}}$ memiliki $d_{33}^* = 1{,}5\times 10^{-3} / (2\times 10^6) = 750\ \mathrm{pm\ V^{-1}}$. Latihan: Jelaskan mengapa nilai $d_{33}^*$ sinyal besar ini dapat melampaui $d_{33}$ sinyal kecil ($\sim 550\ \mathrm{pm\ V^{-1}}$).</p>
  <h4>Batas Cakupan</h4><p>Histeresis aktuator unipolar dan kontrol kompensasi <em>feedforward</em> dibahas khusus pada Bab 14C.</p>
  <h4>Keterkaitan</h4><p>Memberi verifikasi mekanis langsung bagi loop $P$–$E$ di Subbab 5A dan menyingkirkan artefak arus bocor. Sumber kunci: Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh kurva regangan berbentuk mangkuk sebagai piezoelektrik; hanya bahan non-sentrosimetrik terpolarisasi yang menghasilkan respons linier bolak-balik di sekitar $E = 0$.</p>
  </details>
  <details>
  <summary><h3>D. Rangkaian Sawyer–Tower dan Koreksi Arus Bocor (PUND)</h3></summary>
  <p><strong>Catatan:</strong> Merancang pengukuran $P$–$E$ yang sah secara elektronik sekaligus mengeliminasi jebakan 'loop pisang' akibat konduktivitas bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai kapasitor referensi $C_{\text{ref}}$ rangkaian Sawyer–Tower dan menjelaskan prinsip metode pulsa PUND.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema rangkaian Sawyer–Tower: sampel ferroelektrik seri dengan kapasitor standar linear $C_{\text{ref}} \gg C_s$</li>
    <li>Rumus konversi tegangan terukur ke polarisasi: $P \approx D = Q / A = C_{\text{ref}} V_{\text{ref}} / A$</li>
    <li>Bahaya pembagian tegangan dan kesalahan fase bila $C_{\text{ref}}$ tidak jauh lebih besar dari $C_s$</li>
    <li>Metode <em>Positive-Up Negative-Down</em> (PUND) untuk memisahkan arus pembalikan domain dari arus bocor dan arus pengisian linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kapasitor referensi $C_{\text{ref}}$ ($\mathrm{nF}$–$\mu\mathrm{F}$), luas elektroda $A$ ($\mathrm{m^2}$), tegangan sumber $V_{\text{in}}$, arus bocor $I_{\text{leak}} = V / R_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan desain Sawyer–Tower: pilih $C_{\text{ref}} \ge 100 C_s$ agar tegangan jatuh pada kapasitor referensi $&lt; 1\%$ dari $V_{\text{in}}$, lalu terapkan pulsa PUND (satu pulsa <em>preset</em> diikuti dua pulsa positif $P, U$ dan dua negatif $N, D$); selisih $P - U$ mengisolasi tepat $2 P_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sampel PZT berluas $A = 1\ \mathrm{cm^2}$, tebal $d = 0{,}5\ \mathrm{mm}$, $\varepsilon_r \approx 1.700$ memiliki $C_s = \varepsilon_0\varepsilon_r A/d \approx 3{,}0\ \mathrm{nF}$. Maka $C_{\text{ref}}$ harus dipilih minimal $0{,}3\ \mu\mathrm{F}$ (ideal $1\ \mu\mathrm{F}$, dielektrik film polipropilena rugi sangat rendah). Latihan: Jika $C_{\text{ref}} = 1\ \mu\mathrm{F}$ dan $V_{\text{ref}} = 25\ \mathrm{V}$, hitung nilai $P = C_{\text{ref}} V_{\text{ref}} / A$ ($0{,}25\ \mathrm{C\ m^{-2}}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan sirkuit <em>virtual ground</em> op-amp komersial tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan kendali mutu eksperimen sebelum membahas keandalan pembalikan di Bab 6. Sumber kunci: Sawyer, C. B., &amp; Tower, C. H. (1930), Phys. Rev. 35, 269–273; Scott, J. F. (2008), J. Phys.: Condens. Matter 20, 021001.</p>
  <h4>Kesalahan umum</h4><p>Menguji sampel bocor menggunakan Sawyer–Tower murni lalu mengklaim loop elips tumpul yang muncul sebagai ferroelektrik sejati (<em>banana loop fallacy</em>).</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Frekuensi dan Temperatur terhadap Loop P–E</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana pelebaran $E_c$ terhadap frekuensi dan penyempitan loop mendekati $T_C$ terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan hukum skala daya $E_c \propto f^{\alpha}$ dan membedakan efek pemanasan internal dari respons intrinsik frekuensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan medan koersif $E_c$ saat frekuensi sapuan dinaikkan akibat keterbatasan laju nukleasi/gerak dinding domain</li>
    <li>Hukum skala frekuensi Ishibashi–Orihara: $E_c \propto f^{\alpha}$ dengan $\alpha$ khas $0{,}05\text{–}0{,}20$</li>
    <li>Penyempitan progresif $P_r$ dan $E_c$ menuju nol ketika temperatur mendekati $T_C$</li>
    <li>Pergeseran ke loop tak jenuh saat waktu siklus $1/f$ lebih pendek daripada waktu pembalikan $t_s$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Eksponen skala $\alpha$, frekuensi uji $f$ ($\mathrm{Hz}$), serta area loop terhadap frekuensi $A_{\text{loop}} \propto f^{\beta}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam loop $P$–$E$ pada minimal tiga dekade frekuensi (mis. $1\ \mathrm{Hz}$, $10\ \mathrm{Hz}$, $100\ \mathrm{Hz}$) pada amplitudo tetap sambil memantau suhu permukaan; plot $\ln E_c$ terhadap $\ln f$ untuk menentukan eksponen $\alpha$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $E_c = 1{,}0\ \mathrm{kV\ mm^{-1}}$ pada $f = 1\ \mathrm{Hz}$ dan eksponen $\alpha = 0{,}10$, maka pada $f = 1\ \mathrm{kHz}$ ($10^3$ kali lebih cepat) diperoleh $E_c = 1{,}0 \times (10^3)^{0{,}10} \approx 2{,}00\ \mathrm{kV\ mm^{-1}}$. Latihan: Hitung $E_c$ pada $f = 100\ \mathrm{Hz}$ dengan parameter yang sama ($1{,}58\ \mathrm{kV\ mm^{-1}}$).</p>
  <h4>Batas Cakupan</h4><p>Fenomena <em>fatigue</em> akibat miliaran siklus kumulatif dibahas terpisah pada Bab 6B.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan mengantarkan ke dinamika kinetik penuh pada Bab 6. Sumber kunci: Ishibashi, Y., &amp; Orihara, H. (1995), Integr. Ferroelectr. 9, 57–61.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan nilai $E_c$ dari dua literatur yang berbeda tanpa menyamakan frekuensi sapuan dan bentuk gelombang (sinus vs segitiga).</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Dinamika Pembalikan Polarisasi dan Kelelahan (Fatigue)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kinetika pembalikan polarisasi dalam domain waktu, penurunan polarisasi remanen akibat siklus berulang, fenomena penuaan (<em>aging</em>) serta <em>imprint</em>, dan strategi rekayasa untuk memperpanjang umur memori ferroelektrik.</p>
  <details>
  <summary><h3>A. Model KAI dan Nucleation-Limited Switching (NLS)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua model kinetik utama untuk memprediksi fraksi polarisasi yang berbalik $\Delta P(t)$ akibat pulsa medan listrik konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kapan model KAI cocok (kristal tunggal/epitaksial) dan kapan model NLS lebih tepat (keramik polikristalin/film tipis HZO).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model Kolmogorov–Avrami–Ishibashi (KAI): $p(t) = 1 - \exp[-(t/t_0)^n]$ dengan dimensi pertumbuhan $n = 1, 2, 3$</li>
    <li>Asumsi seragam KAI yang gagal pada skala polikristalin dengan distribusi energi aktivasi lokal</li>
    <li>Model <em>Nucleation-Limited Switching</em> (NLS): distribusi Lorentzian dari $\log t_0$ antar-butir/domain independen</li>
    <li>Uji kurva $\Delta P(t) / (2P_s)$ terhadap $\log t$ lintas lima dekade waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fraksi volume terbalik $p(t) = \Delta P(t) / (2P_s)$, waktu karakteristik $t_0$ ($\mathrm{s}$), eksponen Avrami $n$, serta lebar distribusi Lorentzian $w$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pulsa persegi dengan durasi $t_p$ bervariasi dari $10\ \mathrm{ns}$ hingga $10\ \mathrm{ms}$, ukur muatan terbalik $\Delta P(t_p)$, lalu cocokkan kurva dengan fungsi eksponensial terentang KAI atau integral NLS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model KAI dengan $n = 2$ dan $t_0 = 50\ \mathrm{ns}$, fraksi terbalik pada $t = 50\ \mathrm{ns}$ adalah $1 - e^{-1} \approx 63{,}2\%$, dan mencapai $95\%$ pada $t = 50\sqrt{\ln 20} \approx 86{,}5\ \mathrm{ns}$. Latihan: Hitung waktu untuk mencapai $99\%$ pembalikan jika $n = 2$ dan $t_0 = 50\ \mathrm{ns}$ ($t \approx 107\ \mathrm{ns}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi Monte Carlo atomik pembalikan domain 3D.</p>
  <h4>Keterkaitan</h4><p>Memperluas hukum Merz dari Bab 4C menuju pemodelan kecepatan tulis FeRAM di Bab 18. Sumber kunci: Ishibashi, Y., &amp; Takagi, Y. (1971), J. Phys. Soc. Jpn. 31, 506–510; Tagantsev, A. K., et al. (2002), Phys. Rev. B 66, 214109.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan eksponen Avrami tetap $n = 2$ untuk film tipis polikristalin HfO₂ yang sebenarnya menunjukkan transisi sangat landai sepanjang 3–4 dekade waktu.</p>
  </details>
  <details>
  <summary><h3>B. Kelelahan Polarisasi (Ferroelectric Fatigue)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penurunan sistematis $P_r$ terhadap jumlah siklus bipolar $N$ akibat penguncian dinding domain dan migrasi vakansi oksigen menuju antarmuka elektroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali profil logaritmik kurva <em>fatigue</em> dan menjelaskan mengapa pulsa <em>unipolar</em> menimbulkan kelelahan jauh lebih lambat dibanding bipolar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>fatigue</em>: degradasi fraksi polarisasi terswitchable $P_r(N)/P_r(1)$ setelah $N$ siklus pembalikan bipolar</li>
    <li>Peran vakansi oksigen ($V_{\mathrm{O}}^{\bullet\bullet}$) yang bermigrasi dan terkumpul di batas elektroda logam (mis. Pt/PZT/Pt)</li>
    <li>Perbedaan kerusakan elektroda logam sederhana vs elektroda oksida konduktif</li>
    <li>Pemulihan parsial (<em>rejuvenation</em>) dengan pemanasan termal di atas $T_C$ atau pulsa medan tinggi sesaat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jumlah siklus kelelahan $N$ (tak berdimensi); ambang keandalan industri memori biasanya $P_r(N) \ge 0{,}5 P_r(1)$ hingga $N = 10^{12}$ siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan uji <em>stress</em> bipolar pada frekuensi tetap (mis. $100\ \mathrm{kHz}$–$1\ \mathrm{MHz}$) lalu hentikan berkala setiap dekade ($10^3, 10^4, \dots, 10^{10}$) untuk mengukur $P_r$ menggunakan protokol PUND.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kapasitor Pt/PZT/Pt menunjukkan $P_r(1) = 28\ \mu\mathrm{C\ cm^{-2}}$ namun menyusut ke $12\ \mu\mathrm{C\ cm^{-2}}$ setelah $N = 10^7$ siklus (penurunan $57{,}1\%$, gagal ambang $50\%$). Latihan: Bandingkan implikasi kelelahan ini pada memori DRAM-like ($&gt;10^{14}$ siklus) vs penyimpanan data jarang ditulis ($10^5$ siklus).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan difusi–drift elektro-kimia vakansi oksigen secara numerik penuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan strategi mitigasi di Subbab 6E. Sumber kunci: Scott, J. F., &amp; Paz de Araujo, C. A. (1989), Science 246, 1400–1405; Tagantsev, A. K., et al. (2001), J. Appl. Phys. 90, 1387–1402.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan retak mekanis murni atas setiap penurunan $P_r$; pada film tipis berketebalan $&lt; 200\ \mathrm{nm}$, mekanisme kimiawi–elektrostatis di antarmuka elektroda sering mendominasi sebelum retak muncul.</p>
  </details>
  <details>
  <summary><h3>C. Penuaan (Aging) dan Medan Bias Internal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran bertahap permitivitas, $d_{33}$, dan munculnya loop <em>pinched</em> akibat reorientasi dipol cacat mengikuti arah $\mathbf{P}_s$ lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju penuaan logaritmik terhadap waktu dan membedakan penuaan yang dapat dipulihkan (<em>de-aging</em>) dari kerusakan permanen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum penuaan logaritmik: $X(t) = X_0 - A_{\text{age}} \log_{10}(t / t_0)$ untuk $\varepsilon_r$ dan $d_{33}$</li>
    <li>Mekanisme simetri <em>aging</em> (Ren 2004): penataan ulang cacat titik agar sesuai dengan orientasi polarisasi lokal</li>
    <li>Munculnya loop <em>pinched</em> (terjepit di tengah) pada sampel tua sebelum dilakukan pemanasan ulang</li>
    <li>Pemulihan total sifat awal melalui <em>thermal de-aging</em> (pemanasan melampaui $T_C$ lalu pendinginan cepat)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laju penuaan per dekade waktu $A_{\text{age}}$ (sering ditulis dalam $\%$/dekade); waktu referensi $t_0$ (mis. $24\ \mathrm{jam}$ pasca-<em>poling</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nilai parameter $X(t_1)$ pada $1\ \mathrm{jam}$ dan $X(t_2)$ pada $100\ \mathrm{jam}$ (2 dekade); laju penuaan relatif dihitung sebagai $[(X(t_1) - X(t_2)) / X(t_1)] / \log_{10}(t_2/t_1) \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah keramik PZT keras memiliki $d_{33} = 300\ \mathrm{pC\ N^{-1}}$ pada $1\ \mathrm{jam}$ pasca-<em>poling</em> dengan laju penuaan $2{,}5\%$/dekade. Setelah $10.000\ \mathrm{jam}$ ($\approx 1{,}14\ \mathrm{tahun}$, 4 dekade dari $1\ \mathrm{jam}$), estimasi $d_{33} = 300 \times (1 - 0{,}025 \times 4) = 270\ \mathrm{pC\ N^{-1}}$. Latihan: Hitung perkiraan $d_{33}$ setelah $10\ \mathrm{tahun}$ ($\approx 87.600\ \mathrm{jam}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan interaksi penuaan dengan kelelahan mekanis siklik bertegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa lembar data pabrikan selalu mencantumkan waktu tunggu pasca-<em>poling</em> (biasanya 24 jam). Sumber kunci: Ren, X. (2004), Nature Materials 3, 91–94; Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penuaan logaritmik berhenti setelah satu bulan; secara teoretis ia terus berlanjut meski melambat tajam pada skala dekade waktu.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena Imprint dan Retensi Data Memori</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana penyimpanan satu keadaan polarisasi dalam waktu lama menciptakan preferensi internal yang menggeser loop $P$–$E$ secara horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan <em>imprint</em> $V_{\text{imp}}$ dan menilai risiko kegagalan pembacaan bit '0' atau '1' pada memori ferroelektrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran asimetris $E_c^+$ dan $E_c^-$ akibat penjebakan muatan ruang di antarmuka saat sel disimpan pada satu keadaan logika</li>
    <li>Pengukuran <em>imprint</em> sebagai tegangan bias internal $V_{\text{imp}} = (V_c^+ + V_c^-)/2$</li>
    <li>Uji retensi data yang dipercepat secara termal (<em>accelerated baking test</em> pada $85^\circ\mathrm{C}$–$125^\circ\mathrm{C}$)</li>
    <li>Dampak <em>imprint</em> terhadap penyempitan jendela memori (<em>memory window</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Medan <em>imprint</em> $E_{\text{imp}} = (E_c^+ + E_c^-)/2$ ($\mathrm{V\ m^{-1}}$); energi aktivasi retensi Arrhenius $E_a$ ($\mathrm{eV}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bakar sampel pada temperatur tinggi dalam keadaan $+P_r$ selama selang waktu $t_b$, dinginkan ke suhu ruang, lalu ukur pergeseran pusat loop $P$–$E$ relatif terhadap kondisi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada film tipis HZO setebal $10\ \mathrm{nm}$ yang awalnya simetris ($V_c^+ = +1{,}2\ \mathrm{V}$, $V_c^- = -1{,}2\ \mathrm{V}$), setelah dipanggang pada $125^\circ\mathrm{C}$ selama $1.000\ \mathrm{jam}$ bergeser menjadi $V_c^+ = +1{,}6\ \mathrm{V}$ dan $V_c^- = -0{,}8\ \mathrm{V}$. Besar tegangan <em>imprint</em> adalah $V_{\text{imp}} = (1{,}6 - 0{,}8)/2 = +0{,}4\ \mathrm{V}$. Latihan: Jelaskan mengapa bit kebalikannya menjadi lebih sulit ditulis namun lebih mudah kembali secara spontan.</p>
  <h4>Batas Cakupan</h4><p>Topologi sirkuit <em>sense amplifier</em> pengoreksi <em>imprint</em> tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur keandalan utama untuk memori non-volatil Bab 18. Sumber kunci: Grossmann, M., et al. (2002), J. Appl. Phys. 92, 2680–2687; Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji retensi dengan mengukur $P_r$ sisa tanpa menguji kemudahan penulisan keadaan lawan (<em>opposite-state write failure</em>).</p>
  </details>
  <details>
  <summary><h3>E. Strategi Mitigasi Kelelahan dan Rekayasa Elektroda</h3></summary>
  <p><strong>Catatan:</strong> Merangkum solusi fisika material untuk meningkatkan ketahanan siklus ferroelektrik dari $10^6$ ke $&gt;10^{12}$ siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efektivitas elektroda oksida konduktif, bahan bebas vakansi oksigen (SBT/BLT), dan <em>doping</em> dalam menekan <em>fatigue</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan elektroda oksida konduktif ($\mathrm{SrRuO_3}$, $\mathrm{IrO_2}$, $\mathrm{La_{0.7}Sr_{0.3}MnO_3}$) sebagai 'penyerap' (<em>sink</em>) vakansi oksigen</li>
    <li>Struktur perovskit berlapis bismut seperti SBT ($\mathrm{SrBi_2Ta_2O_9}$) yang secara intrinsik tahan <em>fatigue</em> pada elektroda Pt</li>
    <li>Optimasi <em>doping</em> donor (mis. La/Nb pada PZT) untuk menekan konsentrasi vakansi oksigen awal</li>
    <li>Lapisan penyangga (<em>buffer layer</em>) tipis dan pengendalian atmosfer <em>annealing</em> oksigen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ketahanan siklus (<em>endurance</em>) $N_{\max}$ pada penurunan $P_r$ maksimum yang diizinkan (mis. $20\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat merancang kapasitor bermemori tinggi, pilih pasangan elektroda–dielektrik secara simultan: hindari Pt/PZT/Pt murni untuk $&gt;10^8$ siklus; gunakan $\mathrm{IrO_2}$/PZT/$\mathrm{IrO_2}$ atau beralih ke SBT/HZO.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti elektroda Pt dengan $\mathrm{IrO_2}$ pada film tipis PZT tipikal dapat menaikkan ketahanan <em>fatigue</em> dari $\sim 10^6\text{–}10^7$ siklus menjadi $&gt;10^{11}$ siklus (lonjakan empat hingga lima orde besaran). Latihan: Sebutkan satu kompromi pemrosesan saat memakai elektroda oksida konduktif dibanding Pt murni (mis. resistansi lembar lebih tinggi atau kompatibilitas termal).</p>
  <h4>Batas Cakupan</h4><p>Rincian deposisi ALD/PLD peralatan pabrik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 bagian ferroelektrik murni dan mengantarkan pembaca ke fisika piezoelektrik di Bab 7. Sumber kunci: Paz de Araujo, C. A., et al. (1995), Nature 374, 627–629; Dawber, M., Rabe, K. M., &amp; Scott, J. F. (2005), Rev. Mod. Phys. 77, 1083.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peningkatan ketebalan film selalu memperbaiki ketahanan <em>fatigue</em>; ketahanan terutama dikendalikan oleh kimia antarmuka dan mobilitas cacat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Dasar Fisis dan Notasi Piezoelektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun bahasa baku piezoelektrik menurut standar IEEE Std 176-1987, mulai dari efek langsung dan balik, penyederhanaan notasi Voigt, hingga definisi praktis mode $d_{33}$, $d_{31}$, dan $d_{15}$.</p>
  <details>
  <summary><h3>A. Efek Piezoelektrik Langsung dan Balik (Konvers)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tegangan mekanis dengan polarisasi muatan (sensor) dan medan listrik dengan regangan mekanis (aktuator) melalui satu koefisien termodinamika bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara termodinamika mengapa konstanta $d$ pada efek langsung identik dengan konstanta $d$ pada efek balik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek langsung: $P_i = d_{ijk} T_{jk}$ (tegangan menghasilkan muatan permukaan)</li>
    <li>Efek balik (konvers): $S_{jk} = d_{ijk} E_i$ (medan listrik menghasilkan deformasi mekanis)</li>
    <li>Kesetaraan Maxwell termodinamika: $\left(\frac{\partial D_i}{\partial T_{jk}}\right)_E = \left(\frac{\partial S_{jk}}{\partial E_i}\right)_T = d_{ijk}$</li>
    <li>Penggunaan satuan kembar yang setara: $\mathrm{C\ N^{-1}} \equiv \mathrm{m\ V^{-1}}$ (praktis: $\mathrm{pC\ N^{-1}} \equiv \mathrm{pm\ V^{-1}}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan mekanis $T$ ($\mathrm{Pa}$), regangan $S$ (tak berdimensi), perpindahan listrik $D$ ($\mathrm{C\ m^{-2}}$), medan listrik $E$ ($\mathrm{V\ m^{-1}}$), koefisien muatan piezoelektrik $d$ ($\mathrm{pC\ N^{-1}}$ atau $\mathrm{pm\ V^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kesetaraan dimensi: $1\ \mathrm{C\ N^{-1}} = 1\ (\mathrm{J\ V^{-1}}) / (\mathrm{J\ m^{-1}}) = 1\ \mathrm{m\ V^{-1}}$. Pada sensor hitung $Q = d \cdot F$; pada aktuator bebas hitung $\Delta L = d \cdot V$ (untuk mode longitudinal $33$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah keping PZT-5H ($d_{33} = 550\ \mathrm{pC\ N^{-1}}$) bila ditekan gaya $F = 20\ \mathrm{N}$ menghasilkan muatan $Q = 550 \times 10^{-12} \times 20 = 11\ \mathrm{nC}$. Sebaliknya, bila diberi tegangan DC $V = 20\ \mathrm{V}$ tanpa beban, ketebalannya berubah tepat $\Delta t = 550 \times 10^{-12} \times 20 = 11\ \mathrm{nm}$. Latihan: Buktikan satuan $g_{33} = d_{33}/(\varepsilon_0 \varepsilon_{33}^T)$ setara dengan $\mathrm{V\cdot m\ N^{-1}}$.</p>
  <h4>Batas Cakupan</h4><p>Turunan matriks konstitutif empat bentuk disimpan di Bab 8A.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan notasi wajib untuk seluruh Bab 7–17. Sumber kunci: ANSI/IEEE Std 176-1987 (1988), IEEE Standard on Piezoelectricity; Nye, J. F. (1985), Oxford University Press.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa kesetaraan $d_{\text{langsung}} = d_{\text{balik}}$ berlaku strictly pada rezim linear reversibel; pada medan besar, kontribusi ekstrinsik domain bisa membuat $d^*$ berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Notasi Tereduksi Voigt (Indeks 1–6)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan tensor peringkat ketiga $d_{ijk}$ (27 komponen) dan peringkat keempat $c_{ijkl}$ (81 komponen) menjadi matriks ringkas $3 \times 6$ dan $6 \times 6$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi indeks pasangan tensor simetris $(jk)$ menjadi indeks tunggal Voigt $(p \in \{1,2,3,4,5,6\})$ tanpa salah faktor 2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan standar Voigt: $11\to 1$, $22\to 2$, $33\to 3$, $23\text{ atau }32\to 4$, $13\text{ atau }31\to 5$, $12\text{ atau }21\to 6$</li>
    <li>Konvensi faktor 2 pada regangan geser: $S_4 = 2 S_{23}$, $S_5 = 2 S_{13}$, $S_6 = 2 S_{12}$</li>
    <li>Konvensi faktor 2 pada koefisien piezoelektrik: $d_{i4} = 2 d_{i23}$, $d_{i5} = 2 d_{i13}$, $d_{i6} = 2 d_{i12}$</li>
    <li>Penetapan sumbu-3 sejajar dengan arah polarisasi spontan atau arah <em>poling</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks listrik $i \in \{1,2,3\}$; indeks mekanis Voigt $p, q \in \{1,2,3,4,5,6\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman konversi: tulis terlebih dahulu seluruh tensor normal ($p=1,2,3$) tanpa faktor 2, lalu periksa komponen geser ($p=4,5,6$) dan pastikan faktor 2 hanya dipasang pada regangan rekayasa ($S_p$) dan koefisien $d_{ip}$/$s_{pq}$, bukan pada tegangan ($T_p$) atau kekakuan ($c_{pq}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada keramik PZT terpolarisasi (simetri transversa isotropik $\infty m$, golongan $6mm$), hanya ada 5 komponen tak nol dalam matriks $d_{ip}$: $d_{31} = d_{32}$, $d_{33}$, dan $d_{15} = d_{24}$. Latihan: Tuliskan persamaan ekspansi penuh untuk regangan geser $S_5$ sebagai fungsi medan listrik $E_1$ ($S_5 = d_{15} E_1$).</p>
  <h4>Batas Cakupan</h4><p>Penurunan tabel lengkap seluruh 20 golongan titik piezoelektrik dirujuk ke Nye (1985) dan IEEE Std 176-1987.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa notasi bagi matriks konstitutif di Bab 8. Sumber kunci: ANSI/IEEE Std 176-1987; Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 ketika mengonversi $d_{15}$ ke komponen tensor $d_{113}$, sehingga menyebabkan galat $100\%$ dalam perhitungan regangan geser.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien Piezoelektrik Utama: d, e, g, dan h</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan makna praktis keempat set konstanta piezoelektrik dan kapan masing-masing dipakai dalam sensor, aktuator, atau simulasi FEM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan mengonversi antar-koefisien $d$, $e$, $g$, dan $h$ menggunakan permitivitas atau kelenturan elastis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta muatan $d_{ip}$ ($\mathrm{pC\ N^{-1}}$ atau $\mathrm{pm\ V^{-1}}$): kunci desain aktuator dan penguat muatan</li>
    <li>Konstanta tegangan $g_{ip}$ ($\mathrm{mV\cdot m\ N^{-1}}$): kunci desain sensor tegangan terbuka dan hidrofon</li>
    <li>Konstanta tegangan–medan $e_{ip}$ ($\mathrm{C\ m^{-2}}$): format alami untuk kode elemen hingga (FEM)</li>
    <li>Konstanta $h_{ip}$ ($\mathrm{V\ m^{-1}}$): digunakan pada analisis transduser ultrasonik frekuensi tinggi mode terjepit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hubungan kunci: $g_{ip} = \sum_k (\beta^T)_{ik} d_{kp}$ (sederhana: $g_{33} = d_{33}/(\varepsilon_0 \varepsilon_{33}^T)$); $e_{ip} = \sum_q d_{iq} c_{qp}^E$; $h_{ip} = \sum_q g_{iq} c_{qp}^D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kondisi batas elektrik–mekanis terlebih dahulu (apakah elektroda terhubung singkat $E=0$ atau terbuka $D=0$; bebas $T=0$ atau terjepit $S=0$) sebelum memilih pasangan konstanta yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk PZT-5H ($d_{33} = 550\ \mathrm{pC\ N^{-1}}$, $\varepsilon_{33}^T \approx 3.290$), konstanta tegangan adalah $g_{33} = 550 \times 10^{-12} / (8{,}854 \times 10^{-12} \times 3290) \approx 18{,}9\ \mathrm{mV\cdot m\ N^{-1}}$. Bandingkan dengan PVDF ($d_{33} \approx 25\ \mathrm{pC\ N^{-1}}$, $\varepsilon_{33}^T \approx 12$) yang memiliki $g_{33} \approx 235\ \mathrm{mV\cdot m\ N^{-1}}$ — lebih dari 12 kali lebih sensitif sebagai sensor tegangan terbuka! Latihan: Hitung $g_{33}$ untuk PZT-4 ($d_{33} = 360\ \mathrm{pC\ N^{-1}}$, $\varepsilon_{33}^T = 1.700$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekstraksi seluruh 10 konstanta independen melalui optimasi Levenberg–Marquardt (diringkas di Bab 11E).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi ke pemilihan bahan pemanen energi Bab 17 dan hidrofon Bab 15. Sumber kunci: ANSI/IEEE Std 176-1987; Jaffe, Cook, &amp; Jaffe (1971).</p>
  <h4>Kesalahan umum</h4><p>Memilih bahan hanya berdasarkan nilai $d_{33}$ tertinggi untuk sensor tegangan terbuka; nilai $\varepsilon_r^T$ yang sangat besar justru menjatuhkan sensitivitas tegangan $g_{33}$.</p>
  </details>
  <details>
  <summary><h3>D. Arti Fisis Mode Kerja: d33, d31, dan d15</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan orientasi elektroda, arah polarisasi, dan arah gaya/deformasi pada tiga mode kerja paling umum di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan dimensi atau muatan keluaran untuk mode longitudinal (33), transversal (31), dan geser (15).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode longitudinal $d_{33}$: medan listrik dan regangan keduanya sejajar sumbu polarisasi (sumbu-3); dipakai pada aktuator tumpukan (<em>stack</em>)</li>
    <li>Mode transversal $d_{31}$: medan sepanjang sumbu-3 menimbulkan regangan sepanjang sumbu-1 (umumnya bertanda negatif karena rasio Poisson); dipakai pada <em>bimorph</em> dan kantilever</li>
    <li>Mode geser $d_{15}$: medan tegak lurus sumbu polarisasi menimbulkan regangan geser pada bidang 1–3; dipakai pada akselerometer mode geser</li>
    <li>Faktor penguatan geometri $L/t$ pada mode 31 untuk mendapatkan perpindahan atau muatan besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Mode 33: $Q = d_{33} F$ dan $\Delta t = d_{33} V$; Mode 31: $Q = d_{31} (L/t) F$ dan $\Delta L = d_{31} (L/t) V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar panah polarisasi (sumbu-3), posisi elektroda (menentukan sumbu medan $i$), dan arah gaya/regangan (menentukan indeks $p$) untuk memastikan tidak tertukar antara $d_{33}$ dan $d_{31}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pelat PZT mode 31 panjang $L = 30\ \mathrm{mm}$, tebal $t = 0{,}5\ \mathrm{mm}$, dan $d_{31} = -200\ \mathrm{pC\ N^{-1}}$ diberi tegangan $V = 100\ \mathrm{V}$. Perubahan panjangnya adalah $\Delta L = (-200 \times 10^{-12})(30/0{,}5)(100) = -1{,}2\ \mu\mathrm{m}$ (memendek!). Latihan: Jika gaya tarik $F = 10\ \mathrm{N}$ diberikan sepanjang panjang $L$, hitung muatan $Q$ yang timbul pada elektroda.</p>
  <h4>Batas Cakupan</h4><p>Transduser lentur <em>bimorph</em> dua lapis dibahas kuantitatif di Bab 14B.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan praktis untuk aplikasi sensor Bab 13 dan aktuator Bab 14. Sumber kunci: Uchino, K. (2010), Piezoelectric Actuators and Ultrasonic Motors (Springer); Ikeda, T. (1990), Fundamentals of Piezoelectricity (Oxford University Press).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\Delta L$ mode 31 tanpa mengalikan rasio aspek geometri $L/t$; kesalahan ini bisa meleset puluhan hingga ratusan kali.</p>
  </details>
  <details>
  <summary><h3>E. Piezoelektrik vs Elektrostriksi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan efek linear non-sentrosimetrik dari efek kuadratik universal yang terjadi di semua dielektrik termasuk bahan kubik sentrosimetrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan respons $S \propto E$ dari $S \propto E^2$ serta menjelaskan mengapa bahan elektrostriktif (PMN) unggul untuk aktuator bebas histeresis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Piezoelektrik: $S = d E$ (membalik tanda saat $E$ dibalik), hanya ada pada 20 golongan non-sentrosimetrik</li>
    <li>Elektrostriksi: $S = Q P^2 = M E^2$ (selalu berekspansi/positif terlepas tanda $E$), hadir pada seluruh 32 golongan kristal</li>
    <li>Keunggulan aktuator elektrostriktif berbasis PMN: histeresis dan <em>creep</em> sangat kecil tanpa perlu <em>poling</em></li>
    <li>Kelemahan elektrostriksi: sensitivitas tinggi terhadap temperatur dan ketiadaan efek piezoelektrik langsung tanpa bias DC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Koefisien elektrostriksi tegangan $M$ ($\mathrm{m^2\ V^{-2}}$) dan polarisasi $Q$ ($\mathrm{m^4\ C^{-2}}$), berhubungan melalui $M = Q (\varepsilon_0 \varepsilon_r)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji respons regangan terhadap sinyal sinus bipolar: piezoelektrik bergetar pada frekuensi dasar $f$, sedangkan elektrostriksi murni bergetar pada frekuensi ganda $2f$ (kecuali diberi bias DC $E_{\text{DC}}$ sehingga muncul $d_{\text{eff}} = 2 M E_{\text{DC}}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu keramik elektrostriktif PMN dengan $M = 2 \times 10^{-16}\ \mathrm{m^2\ V^{-2}}$ dioperasikan pada $E = 1\ \mathrm{MV\ m^{-1}}$ menghasilkan regangan $S = 2 \times 10^{-4}$ ($0{,}02\%$). Jika diberi bias DC $E_{\text{DC}} = 0{,}5\ \mathrm{MV\ m^{-1}}$, koefisien piezoelektrik terinduksi efektifnya adalah $d_{\text{eff}} = 2 M E_{\text{DC}} = 200\ \mathrm{pm\ V^{-1}}$. Latihan: Hitung regangan jika medan dinaikkan dua kali lipat menjadi $2\ \mathrm{MV\ m^{-1}}$ ($0{,}08\%$, naik empat kali).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aplikasi elektrostriksi pada polimer elastomer dielektrik tegangan kilovolt.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum merangkai empat bentuk persamaan konstitutif di Bab 8. Sumber kunci: Newnham, R. E., et al. (1991), J. Am. Ceram. Soc. 74, 463–470; Uchino, K. (2010).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh keramik dengan regangan listrik besar bebas <em>poling</em> adalah piezoelektrik linear.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Persamaan Konstitutif Piezoelektrik Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan hubungan tertutup antara variabel mekanis $(T, S)$ dan listrik $(E, D)$, membedakan kondisi batas terjepit vs bebas, serta mendefinisikan faktor kopling elektromekanik $k$.</p>
  <details>
  <summary><h3>A. Empat Bentuk Persamaan Konstitutif IEEE</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan keempat representasi setara piezoelektrik linear bergantung pasangan variabel independen yang paling nyaman untuk masalah tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan menggunakan bentuk <em>strain–charge</em> ($d$), <em>stress–charge</em> ($e$), <em>strain–voltage</em> ($g$), atau <em>stress–voltage</em> ($h$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $d$ (<em>strain–charge</em>, standar analitik/aktuator): $S = s^E T + d^t E$, $D = d T + \varepsilon^T E$</li>
    <li>Bentuk $e$ (<em>stress–charge</em>, standar FEM): $T = c^E S - e^t E$, $D = e S + \varepsilon^S E$</li>
    <li>Bentuk $g$ (<em>strain–voltage</em>, sensor terbuka): $S = s^D T + g^t D$, $E = -g T + \beta^T D$</li>
    <li>Bentuk $h$ (<em>stress–voltage</em>, transduser pulsa): $T = c^D S - h^t D$, $E = -h S + \beta^S D$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Superscript $E$ ($E = 0$, hubung singkat), $D$ ($D = 0$, rangkaian terbuka), $T$ ($T = 0$, bebas mekanis), $S$ ($S = 0$, terjepit mekanis); notasi $d^t$ berarti transpos matriks $d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan variabel mana yang dikendalikan langsung oleh perangkat keras: untuk catu tegangan bebas beban gunakan bentuk $d$; untuk elektroda terbuka tanpa beban gunakan bentuk $g$; untuk simulasi perpindahan mesh di perangkat lunak FEM gunakan bentuk $e$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada aktuator PZT mode 33 yang diberi medan $E_3 = 1\ \mathrm{MV\ m^{-1}}$ sambil ditahan oleh pegas kaku hingga $T_3 = -20\ \mathrm{MPa}$ ($s_{33}^E = 15 \times 10^{-12}\ \mathrm{m^2\ N^{-1}}$, $d_{33} = 500\ \mathrm{pC\ N^{-1}}$), regangan netto adalah $S_3 = (15\times 10^{-12})(-20\times 10^6) + (500\times 10^{-12})(10^6) = -300\ \mathrm{ppm} + 500\ \mathrm{ppm} = +200\ \mathrm{ppm}$. Latihan: Hitung gaya blokade (<em>blocking force</em> saat $S_3 = 0$) pada luas penampang $A = 1\ \mathrm{cm^2}$ ($T_3 = -d_{33}E_3/s_{33}^E = -33{,}3\ \mathrm{MPa}$, $F_{\text{block}} = 3{,}33\ \mathrm{kN}$).</p>
  <h4>Batas Cakupan</h4><p>Turunan Legendre dari potensial energi dalam/Gibbs/Helmholtz disajikan singkat tanpa ekspansi termal lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin hitung utama bagi seluruh Bab 11, 13, 14, 15, dan 17. Sumber kunci: ANSI/IEEE Std 176-1987; Ikeda, T. (1990), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konstanta $\varepsilon^T$ dan $\varepsilon^S$ atau melupakan superskrip kondisi batas saat memasukkan data dari dua tabel berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Permitivitas Bebas (εT) vs Terjepit (εS) dan Kekakuan Elastis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif mengapa bahan piezoelektrik tampak lebih 'kaku' pada rangkaian terbuka ($c^D &gt; c^E$) dan memiliki permitivitas lebih besar saat bebas bergerak ($\varepsilon^T &gt; \varepsilon^S$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\varepsilon_{33}^S$ dari $\varepsilon_{33}^T$ serta $s_{33}^D$ dari $s_{33}^E$ melalui faktor kopling $k$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi permitivitas terjepit dan bebas: $\varepsilon^S = \varepsilon^T - d\, c^E d^t$ (1D: $\varepsilon_{33}^S = \varepsilon_{33}^T (1 - k_{33}^2)$)</li>
    <li>Efek <em>piezoelectric stiffening</em> pada rangkaian terbuka: $s^D = s^E (1 - k^2)$ dan $c^D = c^E / (1 - k^2)$</li>
    <li>Pengukuran praktis: $\varepsilon^T$ diukur jauh di bawah resonansi ($1\ \mathrm{kHz}$), sedangkan $\varepsilon^S$ jauh di atas resonansi</li>
    <li>Dampak terhadap kecepatan suara akustik: $v_a^D = \sqrt{c_{33}^D / \rho} &gt; v_a^E$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kelenturan $s$ ($\mathrm{m^2\ N^{-1}}$), kekakuan $c$ ($\mathrm{Pa}$), permitivitas absolut $\varepsilon = \varepsilon_0 \varepsilon_r$ ($\mathrm{F\ m^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mengukur impedansi kapasitif sampel dengan <em>impedance analyzer</em>, pastikan frekuensi uji berada minimal satu dekade di bawah $f_r$ untuk membaca $\varepsilon^T$ dan minimal beberapa kali di atas $f_a$ untuk membaca $\varepsilon^S$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk PZT-5H dengan $\varepsilon_{33}^T / \varepsilon_0 = 3.290$ dan $k_{33} = 0{,}75$, permitivitas terjepit adalah $\varepsilon_{33}^S / \varepsilon_0 = 3290 \times (1 - 0{,}75^2) = 3290 \times 0{,}4375 \approx 1.439$ (turun lebih dari separuh!). Latihan: Jika $s_{33}^E = 20 \times 10^{-12}\ \mathrm{m^2\ N^{-1}}$ dan $k_{33} = 0{,}70$, hitung kelenturan rangkaian terbuka $s_{33}^D$ ($10{,}2 \times 10^{-12}\ \mathrm{m^2\ N^{-1}}$).</p>
  <h4>Batas Cakupan</h4><p>Anisotropi penuh konstanta elastis 6×6 untuk kristal simetri rendah tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan selisih besar antara frekuensi resonansi $f_r$ dan antiresonansi $f_a$ pada Bab 11A. Sumber kunci: ANSI/IEEE Std 176-1987; Damjanovic, D. (1998).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $\varepsilon^T$ dari datasheet $1\ \mathrm{kHz}$ untuk merancang kapasitansi statis resonator ultrasonik $5\ \mathrm{MHz}$ yang sebenarnya bekerja mendekati rezim terjepit $\varepsilon^S$.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Kopling Elektromekanik: k33, k31, kp, dan kt</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter tak berdimensi terpenting yang mengukur seberapa efisien energi listrik diubah menjadi energi mekanis (dan sebaliknya).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung berbagai faktor kopling ($k_{33}$, $k_{31}$, $k_p$, $k_t$) dan membedakannya dari efisiensi energi total perangkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi energi fundamental: $k^2 = \frac{\text{Energi mekanis tersimpan}}{\text{Energi listrik masuk}}$ (pada kondisi batas bebas)</li>
    <li>Rumus analitik: $k_{33} = \frac{d_{33}}{\sqrt{s_{33}^E \varepsilon_{33}^T}}$, $k_{31} = \frac{|d_{31}|}{\sqrt{s_{11}^E \varepsilon_{33}^T}}$, $k_p = k_{31}\sqrt{\frac{2}{1 - \sigma^E}}$</li>
    <li>Perbedaan $k_t$ (mode tebal pelat tipis, terjepit lateral) vs $k_{33}$ (batang ramping bebas lateral)</li>
    <li>Mengapa $k^2 &lt; 1$ mutlak diperlukan oleh stabilitas termodinamika (energi positif definit)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor kopling $k$ (tak berdimensi, $0 \le k &lt; 1$); rasio Poisson mekanis $\sigma^E = -s_{12}^E / s_{11}^E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan bahan: selalu cocokkan mode geometri ($k_{33}$ hanya sah dibandingkan dengan $k_{33}$, bukan $k_t$ atau $k_p$). Pada PZT khas, urutan besarannya adalah $k_{33} &gt; k_p &gt; k_t &gt; k_{31}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk batang PZT dengan $d_{33} = 400\ \mathrm{pC\ N^{-1}}$, $s_{33}^E = 18 \times 10^{-12}\ \mathrm{m^2\ N^{-1}}$, dan $\varepsilon_{33}^T = 2.000\,\varepsilon_0 = 1{,}771 \times 10^{-8}\ \mathrm{F\ m^{-1}}$, diperoleh $k_{33} = 400\times 10^{-12} / \sqrt{(18\times 10^{-12})(1{,}771\times 10^{-8})} \approx 0{,}709$ ($k_{33}^2 \approx 50{,}2\%$). Latihan: Hitung faktor kopling planar $k_p$ jika $k_{31} = 0{,}35$ dan $\sigma^E = 0{,}31$ ($k_p \approx 0{,}596$).</p>
  <h4>Batas Cakupan</h4><p>Penentuan $k$ dari selisih frekuensi resonansi–antiresonansi dibahas pada Bab 11E.</p>
  <h4>Keterkaitan</h4><p>Menjadi kriteria seleksi bahan pada Bab 9, 10, 16, dan 17. Sumber kunci: ANSI/IEEE Std 176-1987; Jaffe, Cook, &amp; Jaffe (1971).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $k^2$ dengan efisiensi konversi daya ($\eta$); $k^2$ hanya menyatakan fraksi energi yang terkopling dalam satu siklus, sedangkan efisiensi bergantung pada rugi mekanis/dielektrik ($Q_m, \tan\delta$) dan pencocokan beban.</p>
  </details>
  <details>
  <summary><h3>D. Neraca Energi dan Rapat Energi Piezoelektrik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kepadatan energi mekanis, listrik, dan kopling timbal-balik untuk menaksir batas daya aktuator maupun pemanen energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat energi maksimum $u_{\text{max}}$ yang dapat disimpan dan diekstrak dari satu elemen piezoelektrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat energi total: $u = \frac{1}{2} S^t T + \frac{1}{2} E^t D$</li>
    <li>Substitusi bentuk $d$: $u = \frac{1}{2} s^E T^2 + d E T + \frac{1}{2} \varepsilon^T E^2$</li>
    <li>Suku silang $d E T$ sebagai energi interaksi elektromekanis</li>
    <li>Energi keluaran maksimum aktuator terhadap beban pegas cocok (<em>impedance-matched load</em>): $W_{\text{out,max}} = \frac{1}{4} F_{\text{block}} \Delta L_{\text{free}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rapat energi $u$ ($\mathrm{J\ m^{-3}}$), gaya blokade $F_{\text{block}}$ ($\mathrm{N}$), perpindahan bebas $\Delta L_{\text{free}}$ ($\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memaksimalkan energi mekanis yang dipindahkan ke beban eksternal dalam aktuator, samakan kekakuan pegas beban dengan kekakuan aktuator ($K_{\text{load}} = K_{\text{piezo}}$); saat itu tepat separuh gaya blokade dan separuh perpindahan bebas tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu aktuator <em>stack</em> PZT memiliki $F_{\text{block}} = 2.000\ \mathrm{N}$ dan $\Delta L_{\text{free}} = 40\ \mu\mathrm{m}$. Kerja mekanis maksimum yang dapat diberikan ke beban pegas optimal adalah $W_{\text{out,max}} = \frac{1}{4}(2000)(40\times 10^{-6}) = 0{,}020\ \mathrm{J}$ ($20\ \mathrm{mJ}$). Latihan: Jika kekakuan aktuator $K_p = F_{\text{block}}/\Delta L_{\text{free}} = 50\ \mathrm{N\ \mu m^{-1}}$ dibebani pegas sangat kaku $K_L = 500\ \mathrm{N\ \mu m^{-1}}$, hitung penurunan perpindahan dan energi tertransfer.</p>
  <h4>Batas Cakupan</h4><p>Dinamika transien impuls dan gelombang elastis dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar hitungan kapasitas aktuator Bab 14 dan <em>figure of merit</em> Bab 17. Sumber kunci: Uchino, K. (2010), Springer.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung $F_{\text{block}} \times \Delta L_{\text{free}}$ sebagai energi kerja aktuator; faktor geometris segitiga–kotak memberi batas atas $\frac{1}{4}$ pada beban linear.</p>
  </details>
  <details>
  <summary><h3>E. Batas Validitas Domain Linear dan Non-Linearitas Sinyal Besar</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kondisi medan listrik, tegangan mekanis, dan frekuensi ketika persamaan linear IEEE mulai menyimpang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan persentase deviasi non-linear akibat efek Rayleigh dinding domain dan pemanasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang linear khas: medan listrik $&lt; 10\%\ E_c$ dan tegangan mekanis $&lt; 10\text{–}20\ \mathrm{MPa}$</li>
    <li>Kenaikan semu $d_{33}$ dan $\tan\delta$ pada medan AC sedang–tinggi akibat gerak dinding domain irreversibel</li>
    <li>Batas tegangan tarik rendah keramik piezoelektrik (mudah retak tarik dibanding kuat tekan)</li>
    <li>Kebutuhan <em>prestress</em> tekan dalam aktuator dinamis agar keramik tidak pernah mengalami tegangan tarik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kuat tarik khas PZT $\sim 50\text{–}80\ \mathrm{MPa}$ vs kuat tekan $&gt; 500\ \mathrm{MPa}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat merancang sistem dinamis berdaya tinggi: verifikasi $E_{\text{AC}} \ll E_c$, jaga komponen tegangan selalu negatif (tekan) melalui <em>prestress</em> mekanis $15\text{–}30\ \mathrm{MPa}$, dan ukur parameter langsung pada amplitudo kerja sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada aktuator injektor berosilasi dengan percepatan tinggi yang memicu tegangan tarik dinamik $25\ \mathrm{MPa}$, tanpa <em>prestress</em> keramik berisiko retak; pemasangan pegas baja <em>prestress</em> sebesar $40\ \mathrm{MPa}$ memastikan keramik tetap dalam tekanan bersih minimal $15\ \mathrm{MPa}$. Latihan: Jelaskan mengapa bahan piezoelektrik non-ferroelektrik seperti AlN atau kuarsa tetap linear hingga medan jauh lebih tinggi dibanding PZT.</p>
  <h4>Batas Cakupan</h4><p>Model konstitutif non-linear penuh dengan variabel keadaan domain internal di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum membahas proses <em>poling</em> keramik di Bab 9. Sumber kunci: Hall, D. A. (2001), J. Mater. Sci. 36, 4575; Damjanovic, D. (1998).</p>
  <h4>Kesalahan umum</h4><p>Memakai parameter linear IEEE untuk memprediksi regangan pada medan eksitasi $2\ E_c$ tanpa memasukkan histeresis atau risiko depoling.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Proses Poling dan Rekayasa Keramik Piezoelektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana keramik polikristalin isotropik diubah menjadi bahan piezoelektrik aktif melalui <em>poling</em>, serta peran <em>Morphotropic Phase Boundary</em> (MPB) pada sistem PZT lunak vs keras.</p>
  <details>
  <summary><h3>A. Mengapa Keramik Belum Piezoelektrik Sebelum Poling</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembatalan statistik momen dipol antar-butir acak dan bagaimana <em>poling</em> meruntuhkan simetri pusat makroskopis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung polarisasi remanen teoretis maksimum keramik polikristalin dari nilai domain tunggal kristal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri makroskopis keramik <em>as-sintered</em>: isotropik sentrosimetrik ($\infty\infty m$) sehingga $d_{\text{eff}} = 0$</li>
    <li>Arah polarisasi yang diizinkan per kristal: 6 arah pada tetragonal, 8 pada rombohedral, 12 pada ortorombik</li>
    <li>Fraksi polarisasi jenuh maksimum (Baerwald 1957): $83{,}1\%$ untuk tetragonal, $86{,}6\%$ untuk rombohedral, dan $91{,}2\%$ untuk ortorombik</li>
    <li>Transisi simetri makroskopis pasca-<em>poling</em> menjadi kerucut polar $\infty m$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio orientasi remanen $P_r / P_s$ maksimum ideal (untuk pembalikan penuh seluruh dinding $180^\circ$ dan non-$180^\circ$ tanpa kendala antar-butir).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $P_r$ terukur keramik terhadap $P_s$ kristal tunggal untuk menilai efektivitas proses <em>poling</em>; pada keramik nyata, regangan mekanis antar-butir membatasi penyelarasan dinding $90^\circ$ sehingga $P_r/P_s$ tipikal berkisar $0{,}50\text{–}0{,}75$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk BaTiO₃ kristal tunggal ($P_s = 0{,}26\ \mathrm{C\ m^{-2}}$, tetragonal), batas atas teoretis keramik adalah $0{,}831 \times 0{,}26 = 0{,}216\ \mathrm{C\ m^{-2}}$, namun akibat jepitan antar-butir nilai terukur biasanya $\sim 0{,}10\text{–}0{,}14\ \mathrm{C\ m^{-2}}$. Latihan: Hitung batas atas teoretis untuk keramik rombohedral dengan $P_s = 0{,}35\ \mathrm{C\ m^{-2}}$ ($0{,}303\ \mathrm{C\ m^{-2}}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pencetakan <em>tape casting</em> atau <em>sintering</em> tungku keramik.</p>
  <h4>Keterkaitan</h4><p>Mendasari parameter proses <em>poling</em> industri pada Subbab 9B. Sumber kunci: Baerwald, H. G. (1957), Phys. Rev. 105, 480–486; Jaffe, Cook, &amp; Jaffe (1971).</p>
  <h4>Kesalahan umum</h4><p>Mengira keramik PZT yang baru dibeli langsung piezoelektrik hanya karena memiliki komposisi kimia yang benar; tanpa <em>poling</em> responsnya nol.</p>
  </details>
  <details>
  <summary><h3>B. Protokol Poling Termal–Elektrik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur praktis penerapan medan DC, pemanasan terkendali, pendinginan dalam medan, dan keselamatan tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan <em>poling</em> yang diperlukan serta memilih minyak isolasi untuk mencegah loncatan bunga api (<em>flashover</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga parameter proses: kuat medan $E_p$ ($2\text{–}4\ \mathrm{kV\ mm^{-1}}$ untuk PZT), temperatur $T_p$ ($80\text{–}150^\circ\mathrm{C}$ di bawah $T_C$), dan durasi tahan $t_p$ ($10\text{–}30\ \mathrm{menit}$)</li>
    <li>Tujuan pemanasan: menurunkan $E_c$ dan meningkatkan mobilitas dinding domain</li>
    <li>Pendinginan kembali ke suhu ruang <strong>sambil medan DC tetap menyala</strong> untuk mengunci polarisasi</li>
    <li>Peran minyak silikon dielektrik untuk mencegah tembus udara ($E_{\text{bd,udara}} \approx 3\ \mathrm{kV\ mm^{-1}}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan <em>poling</em> $V_p = E_p \cdot d$ ($\mathrm{kV}$); waktu tunggu stabilisasi standar $24\ \mathrm{jam}$ sebelum pengukuran $d_{33}$ resmi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aman <em>poling</em>: (1) bersihkan sampel dan rendam dalam minyak silikon; (2) panaskan perlahan ke $T_p$; (3) naikkan tegangan bertahap hingga $E_p$ sambil memantau arus bocor; (4) tahan selama $t_p$; (5) dinginkan ke suhu ruang dengan tegangan aktif; (6) matikan sumber dan hubungkan singkat elektroda untuk membuang muatan sisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cakram PZT setebal $d = 2\ \mathrm{mm}$ yang di-<em>pole</em> pada $E_p = 3\ \mathrm{kV\ mm^{-1}}$ memerlukan tegangan DC $V_p = 6\ \mathrm{kV}$ di dalam bak minyak silikon pada $120^\circ\mathrm{C}$. Latihan: Sebutkan risiko yang terjadi jika tegangan dimatikan ketika sampel masih bersuhu $120^\circ\mathrm{C}$ (depoling termal instan oleh medan depolarisasi).</p>
  <h4>Batas Cakupan</h4><p>Protokol keselamatan laboratorium tegangan tinggi lengkap merujuk ke standar K3 bidang Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi uji komparatif PZT pada Subbab 9C–9E. Sumber kunci: Jaffe, Cook, &amp; Jaffe (1971), Academic Press.</p>
  <h4>Kesalahan umum</h4><p>Mematikan tegangan DC terlalu dini sebelum suhu turun di bawah $\sim 50^\circ\mathrm{C}$, menyebabkan kehilangan polarisasi remanen yang drastis.</p>
  </details>
  <details>
  <summary><h3>C. Sistem PZT dan Morphotropic Phase Boundary (MPB)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa larutan padat $\mathrm{Pb(Zr_{1-x}Ti_x)O_3}$ di sekitar komposisi $x \approx 0{,}48$ (MPB) mendominasi industri transduser selama lebih dari enam dekade.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan posisi MPB pada diagram fasa PZT dan menjelaskan lonjakan $\varepsilon_r$, $d_{33}$, serta $k_p$ di batas tersebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram fasa biner $\mathrm{PbZrO_3}$ (rombohedral kaya Zr) dan $\mathrm{PbTiO_3}$ (tetragonal kaya Ti)</li>
    <li>Batas fasa hampir vertikal terhadap temperatur di $x \approx 0{,}48$ (<em>Zr/Ti ≈ 52/48</em>)</li>
    <li>Ketersediaan 14 arah polarisasi (6 tetragonal + 8 rombohedral) ditambah fase monoklinik jembatan (Noheda et al. 1999)</li>
    <li>Stabilitas temperatur tinggi $T_C \approx 350\text{–}380^\circ\mathrm{C}$ di sekitar MPB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fraksi mol Ti $x$ dalam $\mathrm{Pb(Zr_{1-x}Ti_x)O_3}$; lonjakan $k_p &gt; 0{,}55$ dan $d_{33} &gt; 250\text{–}600\ \mathrm{pC\ N^{-1}}$ (tergantung <em>doping</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan komposisi di kiri MPB (rombohedral), tepat di MPB (52/48), dan di kanan MPB (tetragonal) untuk melihat mengapa kestabilan vertikal MPB terhadap suhu memberi keunggulan dibanding batas polimorfik BaTiO₃.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PZT murni pada rasio 52/48 memiliki $T_C \approx 386^\circ\mathrm{C}$, jauh melampaui BaTiO₃ ($T_C \approx 120^\circ\mathrm{C}$), sehingga tetap stabil di ruang mesin otomotif maupun perangkat sonar hangat. Latihan: Jelaskan mengapa fase monoklinik mempermudah rotasi polarisasi dan menaikkan respons $d_{33}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis keramik PZT bertekanan tinggi (<em>hot isostatic pressing</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan untuk membedakan varian <em>soft</em> vs <em>hard</em> pada Subbab 9D. Sumber kunci: Jaffe, B., Roth, R. S., &amp; Marzullo, S. (1954), J. Appl. Phys. 25, 809–810; Noheda, B., et al. (1999), Appl. Phys. Lett. 74, 2059–2061.</p>
  <h4>Kesalahan umum</h4><p>Mengira komposisi terbaik untuk suhu ruang selalu memiliki $T_C$ tertinggi; penambahan <em>dopant</em> pelunak menaikkan $d_{33}$ tetapi biasanya menurunkan $T_C$.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Soft PZT (PZT-5A, 5H) vs Hard PZT (PZT-4, 8)</h3></summary>
  <p><strong>Catatan:</strong> Memberi panduan pemilihan berbasis trade-off antara sensitivitas tinggi (<em>soft</em>) dan ketahanan daya/rugi rendah (<em>hard</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kelas PZT yang tepat untuk sensor lemah, aktuator presisi, dan transduser sonar daya tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Soft</em> PZT (donor-<em>doped</em>, mis. PZT-5A, PZT-5H): $d_{33}$ tinggi ($500\text{–}590\ \mathrm{pC\ N^{-1}}$), $\varepsilon_r^T$ besar ($1.700\text{–}3.400$), $Q_m$ rendah ($60\text{–}80$), $\tan\delta$ tinggi ($\sim 2\%$)</li>
    <li><em>Hard</em> PZT (acceptor-<em>doped</em>, mis. PZT-4, PZT-8): $d_{33}$ sedang ($225\text{–}360\ \mathrm{pC\ N^{-1}}$), $Q_m$ tinggi ($500\text{–}1.000$), $\tan\delta$ sangat rendah ($\le 0{,}5\%$), $E_c$ tinggi</li>
    <li>Penggunaan <em>soft</em> PZT: hidrofon penerima, sensor getaran, aktuator nanoposisi tegangan rendah</li>
    <li>Penggunaan <em>hard</em> PZT: pemancar sonar daya tinggi, pembersih ultrasonik, las ultrasonik resonan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor kualitas mekanis $Q_m$ (tak berdimensi), rugi dielektrik $\tan\delta$, angka komposit daya tinggi $d_{33} \cdot Q_m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk aplikasi resonan kontinu berdaya tinggi, evaluasi produk $d \cdot Q_m$ dan batas disipasi panas $\tan\delta$, bukan sekadar $d_{33}$ terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membandingkan data standar khas: PZT-5H ($d_{33} = 550\ \mathrm{pC\ N^{-1}}$, $Q_m = 60$, $\varepsilon_r^T = 3.290$) memiliki $d_{33}Q_m = 33.000\ \mathrm{pC\ N^{-1}}$, sedangkan PZT-4 ($d_{33} = 360\ \mathrm{pC\ N^{-1}}$, $Q_m = 500$, $\varepsilon_r^T = 1.700$) memiliki $d_{33}Q_m = 180.000\ \mathrm{pC\ N^{-1}}$ — lebih dari 5 kali unggul untuk pemancar resonan! Latihan: Tentukan jenis PZT yang tepat untuk pemindai AFM dan untuk pengaduk ultrasonik laboratorium beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Daftar katalog spesifik vendor hanya dipakai sebagai nilai ilustratif representatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan pemilihan material utama pada Bab 14 dan 15. Sumber kunci: Jaffe, Cook, &amp; Jaffe (1971); Damjanovic, D. (1998).</p>
  <h4>Kesalahan umum</h4><p>Memakai PZT-5H pada pemancar ultrasonik berdaya tinggi; nilai $Q_m$ rendah dan $\tan\delta$ tinggi akan memicu <em>self-heating</em> ekstrem dan depoling cepat.</p>
  </details>
  <details>
  <summary><h3>E. Depoling Mekanis dan Elektrik Pasca-Poling</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi ambang medan balik dan tegangan tekan aksial yang mampu merusak polarisasi terpasang secara permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas aman medan listrik AC negatif dan tegangan tekan pada elemen PZT yang telah di-<em>pole</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Depoling elektrik: terjadi bila medan AC berlawanan arah polarisasi mendekati atau melampaui $E_c$ (batas aman praktis $\sim 20\text{–}30\%\ E_c$ untuk <em>soft</em> PZT)</li>
    <li>Depoling mekanis: tegangan tekan besar sejajar sumbu-3 mendorong pembalikan feroelastis $90^\circ$ ke bidang lateral</li>
    <li>Perbedaan kerentanan: PZT lunak lebih mudah mengalami depoling mekanis ($\sim 25\text{–}50\ \mathrm{MPa}$) dibanding PZT keras ($\sim 80\text{–}150\ \mathrm{MPa}$)</li>
    <li>Penggunaan bias DC positif pada aktuator <em>unipolar</em> agar medan tidak pernah berbalik arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Batas aman medan elektrik bipolar $E_{\text{max,AC}} \le E_c / 3$; batas aman tegangan tekan $T_{3,\text{lim}}$ ($\mathrm{MPa}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum mengoperasikan transduser, periksa dua syarat ekstrem: (1) pastikan puncak medan negatif tidak melebihi batas depoling listrik pabrikan; (2) pastikan tegangan tekan puncak dari <em>prestress</em> ditambah beban dinamik tetap di bawah $T_{3,\text{lim}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah aktuator <em>stack</em> PZT lunak ($E_c = 1{,}0\ \mathrm{kV\ mm^{-1}}$, tebal lapisan $100\ \mu\mathrm{m}$) sebaiknya dibatasi pada tegangan negatif maksimum $-20\ \mathrm{V}$ ($-0{,}2\ \mathrm{kV\ mm^{-1}}$) dan dioperasikan secara <em>unipolar</em> dari $0$ hingga $+150\ \mathrm{V}$ ($+1{,}5\ \mathrm{kV\ mm^{-1}}$). Latihan: Mengapa tegangan positif tinggi ($+1{,}5\ E_c$) aman namun tegangan negatif ($-1{,}0\ E_c$) merusak <em>poling</em>?</p>
  <h4>Batas Cakupan</h4><p>Depoling termal di dekat $T_C$ dibahas secara khusus pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum beralih ke alternatif bebas timbal dan polimer pada Bab 10. Sumber kunci: Lynch, C. S. (1996), Acta Mater. 44, 4137–4148.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan tekan aksial selalu memperkuat <em>poling</em> sumbu-3; kenyataannya tekanan searah polarisasi justru mendorong dipol rebah ke arah tegak lurus.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Bahan Piezoelektrik Bebas Timbal dan Polimer</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dorongan regulasi lingkungan menuju bahan bebas timbal, pencapaian keramik KNN/BT/BNT, polimer fleksibel PVDF, film tipis MEMS AlN/ZnO, serta perbandingan lintas kelas material.</p>
  <details>
  <summary><h3>A. Regulasi RoHS dan Alternatif Bebas Timbal (BaTiO₃, KNN, BNT)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi perkembangan sains bahan untuk menggantikan PZT yang mengandung $\sim 60\%$ berat oksida timbal ($\mathrm{PbO}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan dan kelemahan utama BaTiO₃, KNN, dan BNT terhadap PZT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Regulasi Eropa RoHS (<em>Restriction of Hazardous Substances</em>) dan pengecualian bertahap bagi PZT</li>
    <li>BaTiO₃ dan varian BCZT: ramah lingkungan, $d_{33}$ tinggi ($&gt;300\text{–}600\ \mathrm{pC\ N^{-1}}$ pada BCZT), namun $T_C$ rendah ($&lt;100\text{–}120^\circ\mathrm{C}$)</li>
    <li>KNN ($(K,Na)NbO_3$) tertekstur (Saito et al. 2004): $T_C$ tinggi ($\sim 250\text{–}400^\circ\mathrm{C}$) dan $d_{33} \approx 416\ \mathrm{pC\ N^{-1}}$ pada <em>textured</em> LF4T</li>
    <li>BNT ($(Bi_{0.5}Na_{0.5})TiO_3$): suhu depolarisasi $T_d$ lebih rendah dari temperatur puncak permitivitas $T_m$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Temperatur depolarisasi $T_d$ ($^\circ\mathrm{C}$) pada bahan bebas timbal berbasis BNT; kandungan PbO fraksi massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kandidat bebas timbal menggunakan tiga metrik serentak: $d_{33}$, $T_C$ (atau $T_d$ untuk BNT), dan kestabilan proses manufaktur (volatilitas alkali K/Na pada KNN).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Terobosan Saito et al. (2004) pada keramik KNN bebas timbal bertekstur menunjukkan $d_{33} \approx 416\ \mathrm{pC\ N^{-1}}$ dan $k_p \approx 0{,}61$ dengan $T_C \approx 253^\circ\mathrm{C}$, mendekati performa PZT-4 pada aplikasi tertentu. Latihan: Jelaskan mengapa BCZT sulit menggantikan PZT untuk sensor ruang mesin bersuhu $150^\circ\mathrm{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kimia sintesis <em>reactive templated grain growth</em> (RTGG) secara rinci.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks lingkungan mutakhir bagi pemilihan bahan Bab 15 dan 17. Sumber kunci: Saito, Y., et al. (2004), Nature 432, 84–87; Rödel, J., et al. (2015), J. Eur. Ceram. Soc. 35, 1659–1681.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat $T_m$ (puncak $\varepsilon_r$) pada bahan BNT tanpa memeriksa $T_d$; keramik BNT kehilangan sifat piezoelektrik pada $T_d$ yang bisa $100^\circ\mathrm{C}$ lebih rendah dari $T_m$.</p>
  </details>
  <details>
  <summary><h3>B. Polimer Piezoelektrik: PVDF dan Kopolimer P(VDF-TrFE)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur rantai polar fase-$\beta$ pada polivinilidena fluorida dan mengapa polimer ini unggul untuk sensor fleksibel dan hidrofon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kelebihan impedansi akustik PVDF terhadap air dan jaringan tubuh manusia dibanding PZT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konformasi rantai PVDF: fase-$\alpha$ (non-polar, TGTG') vs fase-$\beta$ (polar, <em>all-trans</em> TTTT)</li>
    <li>Proses penarikan mekanis (<em>stretching</em>) dan <em>poling</em> untuk membentuk film piezoelektrik fleksibel</li>
    <li>Keunggulan kopolimer P(VDF-TrFE): mengkristal langsung dalam fase-$\beta$ tanpa perlu penarikan mekanis</li>
    <li>Sifat kunci: $g_{33}$ sangat tinggi ($\sim 200\text{–}300\ \mathrm{mV\cdot m\ N^{-1}}$), impedansi akustik rendah ($Z \approx 2{,}7\text{–}4\ \mathrm{MRayl}$), dan toleransi regangan tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi akustik $Z = \rho c$ ($\mathrm{MRayl} = 10^6\ \mathrm{kg\ m^{-2}\ s^{-1}}$); suhu leleh/maksimum operasi PVDF $\sim 80\text{–}100^\circ\mathrm{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung koefisien refleksi daya akustik di antarmuka bahan–air: $R = [(Z_1 - Z_2)/(Z_1 + Z_2)]^2$ dengan $Z_{\text{air}} \approx 1{,}5\ \mathrm{MRayl}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Film PVDF berorientasi $\beta$ ($g_{33} = -330\ \mathrm{mV\cdot m\ N^{-1}}$, $t = 50\ \mu\mathrm{m}$) menerima tekanan pulsa mekanis sebesar $\sigma_3 = 200\ \mathrm{kPa}$. Tegangan rangkaian terbuka yang dihasilkan adalah $|V_{\text{oc}}| = |g_{33}|\ t\ \sigma_3 = 0{,}330 \times (50 \times 10^{-6}) \times (200 \times 10^3) = 3{,}3\ \mathrm{V}$. Sebagai pembanding, cakram PZT-5H setebal sama ($g_{33} = 18{,}9\ \mathrm{mV\cdot m\ N^{-1}}$) hanya menghasilkan $0{,}19\ \mathrm{V}$ — lebih kecil sekitar 17 kali. Latihan: Hitung tegangan rangkaian terbuka film P(VDF-TrFE) ($g_{33} = -280\ \mathrm{mV\cdot m\ N^{-1}}$) setebal $40\ \mu\mathrm{m}$ ketika dikenai tekanan aksial $500\ \mathrm{kPa}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan elektrospinning serat nano PVDF secara detail.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan sensor fleksibel dan hidrofon Bab 15D. Sumber kunci: Kawai, H. (1969), Jpn. J. Appl. Phys. 8, 975–976; Nalwa, H. S. (Ed.) (1995), Ferroelectric Polymers (Marcel Dekker).</p>
  <h4>Kesalahan umum</h4><p>Memakai film PVDF sebagai aktuator penghasil gaya besar; nilai modulus Young rendah ($\sim 2\text{–}3\ \mathrm{GPa}$) dan $d_{33}$ kecil membuatnya jauh kalah dari PZT untuk aktuasi.</p>
  </details>
  <details>
  <summary><h3>C. Film Tipis Non-Ferroelektrik: AlN dan ZnO untuk MEMS dan RF</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan semikonduktor piezoelektrik berstruktur wurtzit yang kompatibel penuh dengan proses fabrikasi silikon CMOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor kualitas dan kompatibilitas termal AlN/ZnO untuk resonator frekuensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur wurtzit polar ($6mm$): non-ferroelektrik sehingga tidak memerlukan <em>poling</em> dan bebas histeresis</li>
    <li>Keunggulan AlN: kecepatan suara sangat tinggi ($v_L \approx 11.000\ \mathrm{m\ s^{-1}}$), rugi dielektrik sangat rendah, dan kompatibel CMOS</li>
    <li>ZnO: $d_{33}$ sedikit lebih besar dari AlN tetapi ion Zn cepat berdifusi dan kurang stabil secara CMOS</li>
    <li>Pengembangan modern AlScN (doping skandium) untuk melompatkan kopling $k_t^2$ dari $\sim 6\%$ menjadi $&gt;15\text{–}20\%$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan film tipis $t$ ($\mathrm{nm}$–$\mu\mathrm{m}$); frekuensi resonansi ketebalan fundamental $f_0 = v_L / (2t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk merancang resonator BAW/FBAR di pita GHz, hitung ketebalan film AlN menggunakan $t = v_L / (2 f_0)$ dan koreksi sedikit akibat massa elektroda Mo/Pt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Resonator FBAR berbasis AlN ($v_L \approx 11.000\ \mathrm{m\ s^{-1}}$) yang bekerja pada $f_0 = 2{,}4\ \mathrm{GHz}$ membutuhkan ketebalan film sekitar $t = 11000 / (2 \times 2{,}4\times 10^9) \approx 2{,}29\ \mu\mathrm{m}$ (aktual sedikit lebih tipis, $\sim 1{,}5\text{–}1{,}8\ \mu\mathrm{m}$, akibat beban massa elektroda). Latihan: Hitung ketebalan ideal untuk operasi pada $5{,}0\ \mathrm{GHz}$.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain fotolitografi dan <em>etching</em> MEMS dibahas di literatur teknik mikroelektronika.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan teknologi FBAR/BAW di Bab 16C. Sumber kunci: Muralt, P. (2000), J. Micromech. Microeng. 10, 136–146; Akiyama, M., et al. (2009), Adv. Mater. 21, 593–596.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh film tipis piezoelektrik modern wajib berupa bahan ferroelektrik; AlN justru dipilih industri RF karena sifat non-ferroelektriknya yang stabil dan linier.</p>
  </details>
  <details>
  <summary><h3>D. Kristal Tunggal Piezoelektrik: Kuarsa, LiNbO₃, dan PMN-PT</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kristal tunggal bebas batas butir untuk aplikasi presisi ekstrem: kestabilan frekuensi, optik/SAW, dan pencitraan medis generasi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kristal tunggal yang tepat sesuai prioritas ($Q$, kopling $k$, atau kestabilan suhu).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuarsa ($\alpha$-SiO₂): $d_{11}$ sangat kecil ($2{,}3\ \mathrm{pC\ N^{-1}}$), namun $Q$ sangat tinggi ($10^4\text{–}10^6$) dan potongan AT stabil terhadap suhu</li>
    <li>$\mathrm{LiNbO_3}$ dan $\mathrm{LiTaO_3}$: pilihan utama filter SAW dan modulator elektro-optik</li>
    <li>Kristal tunggal relaksor PMN-PT / PIN-PMN-PT: $d_{33}$ raksasa ($1.500\text{–}2.500\ \mathrm{pC\ N^{-1}}$) dan $k_{33} &gt; 0{,}90$</li>
    <li>Kompromi biaya, kerapuhan mekanis, dan batas suhu kerja ($T_{\text{RT}}$ rendah pada PMN-PT)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Temperatur transisi rombohedral–tetragonal $T_{\text{RT}}$ ($\sim 70\text{–}95^\circ\mathrm{C}$ pada PMN-PT biner).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram radar tiga sumbu ($Q_m$, $k$, stabilitas termal) sebelum memilih kristal tunggal; hindari PMN-PT untuk perangkat berdaya tinggi bersuhu $&gt;70^\circ\mathrm{C}$ tanpa beralih ke terner PIN-PMN-PT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemindaian ultrasonografi medis resolusi tinggi, penggantian keramik PZT ($k_{33} \approx 0{,}70$) dengan kristal tunggal PMN-PT ($k_{33} \approx 0{,}90$) dapat memperlebar lebar pita (<em>fractional bandwidth</em>) probe secara drastis hingga $&gt;80\%$. Latihan: Jelaskan mengapa kuarsa potong AT tetap tak tergantikan untuk referensi jam meski $d_{11}$-nya jauh lebih kecil daripada PZT.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik penumbuhan kristal Czochralski atau Bridgman.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan osilator kuarsa dan filter SAW pada Bab 16. Sumber kunci: Park, S.-E., &amp; Shrout, T. R. (1997), J. Appl. Phys. 82, 1804–1811.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan PMN-PT sebagai pemancar ultrasonik panas berdaya besar tanpa memperhatikan batas $T_{\text{RT}}$ yang rendah.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Perbandingan Lintas Kelas Material Piezoelektrik</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis angka referensi standar seluruh keluarga material dalam satu kerangka seleksi kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyaring kandidat material paling tepat dari kuarsa, AlN, PVDF, BaTiO₃, KNN, PZT-4/5H, dan PMN-PT untuk spesifikasi aplikasi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel sintesis parameter: $d_{33}$ ($\mathrm{pC\ N^{-1}}$), $g_{33}$ ($\mathrm{mV\cdot m\ N^{-1}}$), $k_{33}$ (atau $k_t$), $\varepsilon_r^T$, $T_C$, dan $Z$ ($\mathrm{MRayl}$)</li>
    <li>Pengelompokan per domain: sensor tegangan (PVDF), RF/MEMS (AlN), jam presisi (kuarsa), aktuator/sonar (PZT), medis premium (PMN-PT), bebas timbal (KNN/BCZT)</li>
    <li>Kriteria non-fisik: ketersediaan rantai pasok, regulasi RoHS, dan biaya fabrikasi</li>
    <li>Evaluasi multikriteria menggunakan <em>figure of merit</em> spesifik aplikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>FoM sensor tegangan: $g_{33}$; FoM pemanen energi: $d_{33} g_{33}$; FoM transduser resonan: $k^2 Q_m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan eliminasi dua tahap: (1) saring syarat mutlak (temperatur operasi maks, kompatibilitas CMOS, regulasi bebas timbal); (2) urutkan kandidat tersisa berdasarkan <em>figure of merit</em> aplikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghitung <em>figure of merit</em> pemanen energi $d_{33} g_{33}$: untuk PZT-5H ($550\ \mathrm{pC\ N^{-1}} \times 18{,}9\ \mathrm{mV\cdot m\ N^{-1}} \approx 10{,}4\times 10^{-12}\ \mathrm{m^2\ N^{-1}}$) dibanding PVDF ($25 \times 235 \approx 5{,}9\times 10^{-12}\ \mathrm{m^2\ N^{-1}}$) dan kuarsa ($2{,}3 \times 58 \approx 0{,}13\times 10^{-12}\ \mathrm{m^2\ N^{-1}}$). Latihan: Tentukan material terbaik bila syarat mutlaknya adalah: (a) fleksibel menempel di kulit, (b) frekuensi $2{,}5\ \mathrm{GHz}$ terintegrasi silikon, (c) bebas timbal suhu kerja $180^\circ\mathrm{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan data vendor komersial terikat merek dagang tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian bahan (Bab 1–10) dan membuka analisis resonansi serta rekayasa sistem (Bab 11–18). Sumber kunci: Damjanovic, D. (1998); Rödel, J., et al. (2015); ANSI/IEEE Std 176-1987.</p>
  <h4>Kesalahan umum</h4><p>Mencari satu bahan 'terbaik untuk segala aplikasi'; setiap material unggul pada satu sudut <em>trade-off</em> dan lemah di sudut lain.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Resonansi Elektromekanik dan Model Rangkaian BVD</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan perilaku getaran mekanik resonator piezoelektrik ke dalam rangkaian listrik ekuivalen Butterworth–Van Dyke (BVD), membedakan frekuensi resonansi seri dan paralel, menurunkan metode karakterisasi faktor kualitas mekanik serta kopling efektif, dan membahas peredaman kerugian mekanik pada beban nyata.</p>
  <details>
  <summary><h3>A. Persamaan Gelombang Akustik Satu Dimensi pada Pelat Piezoelektrik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kondisi resonansi ketebalan dan resonansi panjang dari persamaan gerak elastis terkopel dengan syarat batas bebas tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan frekuensi resonansi fundamental dan harmonik ganjil pada pelat atau batang piezoelektrik dari kecepatan bunyi efektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan gerak Newton dalam medium elastis: $\rho \ddot{u}_3 = \partial T_3 / \partial x_3$</li>
    <li>Kecepatan bunyi kaku-piezoelektrik $v_3^D = \sqrt{c_{33}^D / \rho}$ vs kondisi hubung singkat $v_3^E = \sqrt{c_{33}^E / \rho}$</li>
    <li>Syarat batas permukaan bebas tegangan ($T_3 = 0$ di $x_3 = \pm t/2$) untuk mode ketebalan (TE)</li>
    <li>Syarat eksitasi harmonik ganjil ($n = 1, 3, 5, \dots$) dan pembatalan muatan pada harmonik genap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Perpindahan mekanik $u_3$ ($\mathrm{m}$), rapat massa $\rho$ ($\mathrm{kg\ m^{-3}}$), konstanta kekakuan pada perpindahan konstan $c_{33}^D$ ($\mathrm{Pa}$), ketebalan pelat $t$ ($\mathrm{m}$), dan frekuensi harmonik ke-$n$, $f_n$ ($\mathrm{Hz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan mode ketebalan dengan langkah: (1) substitusi $D_3$ konstan sepanjang ketebalan pelat tipis karena $\nabla \cdot \mathbf{D} = 0$; (2) integrasikan persamaan gelombang untuk $u_3(x_3,t) = A \sin(\omega x_3 / v_3^D) e^{j\omega t}$; (3) terapkan syarat batas $T_3(\pm t/2) = 0$ yang menghasilkan persamaan transendental $\tan(k_a t/2) = (k_a t/2) / k_t^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat keramik PZT-4 berketebalan $t = 1{,}0\ \mathrm{mm}$ dengan $\rho = 7.500\ \mathrm{kg\ m^{-3}}$ dan $c_{33}^D = 159\ \mathrm{GPa}$ memiliki $v_3^D = \sqrt{159 \times 10^9 / 7.500} \approx 4.604\ \mathrm{m\ s^{-1}}$. Pada pendekatan pelat setengah panjang gelombang, frekuensi anti-resonansi fundamental adalah $f_p \approx v_3^D / (2t) = 2{,}30\ \mathrm{MHz}$. Latihan: Hitung ketebalan pelat kuarsa potong AT ($v = 3.320\ \mathrm{m\ s^{-1}}$) agar beresonansi pada frekuensi fundamental $10\ \mathrm{MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan gelombang akustik dua atau tiga dimensi pada pelat terbatas maupun metode elemen hingga (FEM).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis bagi penurunan impedansi listrik dan model BVD di Subbab 11B–11C. Sumber kunci: ANSI/IEEE Std 176-1987, IEEE Standard on Piezoelectricity (IEEE); Rosen, C. Z., Hiremath, B. V., &amp; Newnham, R. E. (1992), Piezoelectricity (AIP).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan bunyi pada medan listrik konstan ($v^E$) untuk menghitung frekuensi anti-resonansi mode ketebalan; untuk mode ketebalan yang tergerak sepanjang arah polarisasi, kecepatan relevan adalah $v^D$.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi Resonansi Seri ($f_s$) dan Paralel ($f_p$) serta Anti-Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan frekuensi impedansi minimum, impedansi maksimum, resonansi fasa nol, dan anti-resonansi pada kurva spektrum impedansi terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca spektrum $|Z(f)|$ dan sudut fasa $\theta(f)$ untuk mengekstrak $f_m, f_s, f_r, f_a, f_p, f_n$ secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan fisik resonansi mekanik hubung singkat ($f_s$) vs rangkaian terbuka ($f_p$)</li>
    <li>Urutan enam frekuensi karakteristik pada resonator rugi rendah: $f_m &lt; f_s &lt; f_r &lt; f_a &lt; f_p &lt; f_n$</li>
    <li>Pergeseran fasa dari kapasitif ($-90^\circ$) menjadi induktif ($+90^\circ$) di antara $f_s$ dan $f_p$</li>
    <li>Pengaruh faktor kualitas rendah terhadap hilangnya titik fasa nol ($f_r, f_a$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi minimum $f_m$, resonansi motional $f_s$, resonansi fasa nol pertama $f_r$, anti-resonansi fasa nol kedua $f_a$, resonansi paralel $f_p$, dan impedansi maksimum $f_n$ (semuanya dalam $\mathrm{Hz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca data <em>impedance analyzer</em> mengikuti urutan: (1) identifikasi lembah $|Z|$ untuk $f_m$ dan puncak $|Z|$ untuk $f_n$; (2) pada resonator ber-$Q_m &gt; 100$, aproksimasikan $f_s \approx f_m \approx f_r$ dan $f_p \approx f_n \approx f_a$; (3) pada resonator berrugi tinggi, tentukan $f_s$ dari puncak konduktansi $G(f)$ dan $f_p$ dari puncak resistansi $R(f)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah cakram PZT-5A menunjukkan puncak konduktansi $G_{\max}$ pada $f_s = 1{,}000\ \mathrm{MHz}$ dan puncak resistansi $R_{\max}$ pada $f_p = 1{,}085\ \mathrm{MHz}$, dengan $|Z(f_m)| = 12\ \Omega$ dan $|Z(f_n)| = 48\ \mathrm{k\Omega}$. Jarak frekuensi relatifnya $(f_p - f_s)/f_s = 0{,}085$ atau $8{,}5\%$. Latihan: Jika suatu resonator polimer PVDF memiliki $Q_m \approx 12$ sehingga sudut fasa tidak pernah melintasi $0^\circ$, jelaskan metode yang tetap sah untuk menentukan $f_s$ dan $f_p$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik desain jaringan pencocok impedansi RF pita lebar (dibahas ringkas pada Bab 15–16).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemetaan enam frekuensi karakteristik ke parameter komponen RLC pada Subbab 11C. Sumber kunci: ANSI/IEEE Std 176-1987; Ikeda, T. (1990), Fundamentals of Piezoelectricity (Oxford University Press).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $f_m$ dengan $f_s$ pada material rugi tinggi seperti PVDF atau komposit matriks polimer; kerugian dielektrik dan mekanik menggeser $f_m$ menjauh dari puncak konduktansi $f_s$.</p>
  </details>
  <details>
  <summary><h3>C. Model Rangkaian Ekuivalen Butterworth–Van Dyke (BVD) dan BVD Termodifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan sifat elastis, inersia, dan redaman mekanik ke cabang RLC motional paralel dengan kapasitansi terjepit $C_0$, lalu menambahkan kerugian dielektrik dan mekanik (mBVD).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung elemen $C_0, C_m, L_m, R_m$ dari data pengukuran impedansi dan memanfaatkan mBVD untuk simulasi SPICE.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang listrik terjepit $C_0$ dan cabang motional mekanik ($R_m, L_m, C_m$)</li>
    <li>Analogi elektromekanik: massa $\leftrightarrow L_m$, kepatuhan elastis $\leftrightarrow C_m$, redaman viskos $\leftrightarrow R_m$</li>
    <li>Penambahan resistansi dielektrik $R_0$ dan resistansi elektroda $R_s$ pada model <em>modified</em> BVD (mBVD)</li>
    <li>Rasio kapasitansi $r = C_0 / C_m$ sebagai indikator lebar pita resonansi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi statis terjepit $C_0$ ($\mathrm{F}$), induktansi motional $L_m$ ($\mathrm{H}$), kapasitansi motional $C_m$ ($\mathrm{F}$), resistansi motional $R_m$ ($\Omega$), dan resistansi rugi dielektrik $R_0$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak parameter BVD ideal dari spektrum sekitar satu mode terisolasi: (1) ukur $C_0$ jauh di bawah resonansi (atau di atas $f_p$ untuk memisahkan $C_0 + C_m$); (2) hitung $C_m = C_0 [(f_p/f_s)^2 - 1]$; (3) hitung $L_m = 1 / [(2\pi f_s)^2 C_m]$; (4) baca $R_m = 1 / G(f_s)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Resonator PZT memiliki $C_0 = 1{,}00\ \mathrm{nF}$, $f_s = 1{,}000\ \mathrm{MHz}$, $f_p = 1{,}085\ \mathrm{MHz}$, dan $G(f_s) = 0{,}080\ \mathrm{S}$. Diperoleh $C_m = 1{,}00[(1{,}085)^2 - 1] = 0{,}177\ \mathrm{nF}$, $L_m = 1 / [(2\pi \times 10^6)^2 (0{,}177 \times 10^{-9})] \approx 143\ \mu\mathrm{H}$, dan $R_m = 12{,}5\ \Omega$. Latihan: Tentukan rasio kapasitansi $r = C_0 / C_m$ dan bandingkan terhadap kuarsa potong AT yang lazim memiliki $r \approx 250$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model jaringan multi-port Mason atau KLM untuk propagasi gelombang akustik berlapis (diulas pengantarnya pada Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi model simulasi dasar bagi penggerak ultrasonik, osilator kuarsa (Bab 16), dan pemanen energi (Bab 17). Sumber kunci: Larson, J. D., et al. (2000), IEEE Trans. Ultrason. Ferroelectr. Freq. Control 47(6), 1463–1470.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan $R_0$ pada resonator keramik berrugi tinggi atau film tipis AlN; tanpa $R_0$, simulasi mBVD memprediksi puncak impedansi $f_p$ terlalu tajam dibandingkan pengukuran aktual.</p>
  </details>
  <details>
  <summary><h3>D. Ekstraksi Faktor Kopling Efektif ($k_{\text{eff}}$) dan Faktor Kualitas Mekanik ($Q_m$)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi efisiensi pertukaran energi sekitar resonansi dan ketajaman puncak resonansi menggunakan metode lebar pita $-3\ \mathrm{dB}$ serta diagram lingkaran admitansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $k_{\text{eff}}^2$, $k_t^2$, dan $Q_m$ dari data $f_s, f_p$ serta lebar pita konduktansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kopling efektif $k_{\text{eff}}^2 = (f_p^2 - f_s^2)/f_p^2$ vs rumus transendental IEEE untuk mode ketebalan $k_t^2$</li>
    <li>Definisi faktor kualitas mekanik $Q_m = 2\pi f_s L_m / R_m = 1 / (2\pi f_s C_m R_m)$</li>
    <li>Metode lebar pita setengah daya pada kurva konduktansi: $Q_m = f_s / (f_{+1/2} - f_{-1/2})$</li>
    <li>Diagram Nyquist admitansi ($B$ terhadap $G$): diameter lingkaran $1/R_m$ dan titik kuadran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor kopling efektif $k_{\text{eff}}$ (tanpa dimensi), faktor kopling ketebalan $k_t$, faktor kualitas mekanik $Q_m$, frekuensi setengah-konduktansi $f_{\pm 1/2}$ ($\mathrm{Hz}$), konduktansi $G$ ($\mathrm{S}$), dan suseptansi $B$ ($\mathrm{S}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan ekstraksi terverifikasi: (1) hitung $k_{\text{eff}}^2 = (f_p^2 - f_s^2) / f_p^2$; (2) untuk mode ketebalan, terapkan rumus IEEE $k_t^2 = \frac{\pi}{2} \frac{f_s}{f_p} \tan\left(\frac{\pi}{2}\frac{f_p - f_s}{f_p}\right)$; (3) temukan dua titik saat $G(f) = G_{\max}/2$ untuk menghitung $Q_m = f_s / \Delta f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari data resonator Subbab 11C ($f_s = 1{,}000\ \mathrm{MHz}$, $f_p = 1{,}085\ \mathrm{MHz}$, $L_m = 143\ \mu\mathrm{H}$, $R_m = 12{,}5\ \Omega$), diperoleh $k_{\text{eff}}^2 = (1{,}085^2 - 1^2)/1{,}085^2 = 0{,}1505$ ($k_{\text{eff}} = 0{,}388$) dan $Q_m = 2\pi(10^6)(143\times 10^{-6})/12{,}5 \approx 71{,}9$. Latihan: Hitung nilai $k_t$ menggunakan rumus transendental IEEE untuk pasangan $f_s, f_p$ yang sama lalu bandingkan persentase selisihnya terhadap $k_{\text{eff}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekstraksi kopling gelombang akustik permukaan (SAW) dua port menggunakan parameter $S_{21}$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman parameter kualitas material pada Bab 10 dan dipakai dalam perancangan filter pada Bab 16. Sumber kunci: ANSI/IEEE Std 176-1987; Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267–1324.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus pendekatan $k_t^2 \approx k_{\text{eff}}^2$ ketika $f_p - f_s$ besar ($&gt;5\%$); pada kopling tinggi, koreksi tangen IEEE wajib dipakai agar nilai $k_t$ tidak bias ke bawah.</p>
  </details>
  <details>
  <summary><h3>E. Kerugian Mekanik, Dielektrik, dan Piezoelektrik pada Resonansi Berdaya Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme disipasi energi saat resonator beroperasi pada amplitudo regangan besar serta fenomena pembelahan atau pelengkungan kurva resonansi (<em>nonlinear softening</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tiga komponen kerugian ($\tan\delta'$, $\tan\delta_m'$, $\tan\theta'$) dan memperkirakan kenaikan daya disipasi di titik resonansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga konstanta rugi kompleks: dielektrik $\varepsilon^* = \varepsilon'(1 - j\tan\delta')$, elastis $s^* = s'(1 - j\tan\phi')$, piezoelektrik $d^* = d'(1 - j\tan\theta')$</li>
    <li>Perbandingan faktor kualitas resonansi $Q_A$ (seri) dan anti-resonansi $Q_B$ (paralel)</li>
    <li>Efek <em>jumping</em> dan asimetri kurva $|Z(f)|$ akibat ketidaklinieran elastis pada drive tegangan tinggi</li>
    <li>Dampak kecepatan getar maksimum ($v_{\text{rms}}$) terhadap pemanasan diri keramik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tangen rugi dielektrik $\tan\delta'$, rugi elastis $\tan\phi'$, rugi piezoelektrik $\tan\theta'$, kecepatan getaran permukaan rms $v_{\text{rms}}$ ($\mathrm{m\ s^{-1}}$), dan daya panas terdisipasi $P_{\text{diss}}$ ($\mathrm{W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis efisiensi mode daya tinggi: (1) ukur kurva $|Z(f)|$ pada eksitasi tegangan rendah lalu tingkatkan bertahap sambil memantau suhu permukaan; (2) bandingkan $Q_A$ terhadap $Q_B$; jika $Q_B &gt; Q_A$, maka rugi piezoelektrik cukup signifikan sehingga operasi mendekati anti-resonansi lebih efisien secara termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cakram PZT keras berdiameter $25\ \mathrm{mm}$ memiliki $R_m = 4\ \Omega$ pada $f_s = 40\ \mathrm{kHz}$. Ketika dialiri arus motional $I_m = 0{,}8\ \mathrm{A_{rms}}$, daya disipasi internalnya adalah $P_{\text{diss}} = I_m^2 R_m = 0{,}64 \times 4 = 2{,}56\ \mathrm{W}$. Latihan: Jika $Q_B = 900$ dan $Q_A = 650$ pada pemancar ultrasonik daya tinggi, jelaskan keuntungan menggerakkan transduser dekat $f_p$ dibanding $f_s$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi perpindahan panas konveksi dan radiasi selengkapnya (batas termal dibahas pada Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan fisik langsung menuju pembahasan pemanasan mandiri dan depoling pada Bab 12. Sumber kunci: Uchino, K., &amp; Hirose, S. (2001), IEEE Trans. Ultrason. Ferroelectr. Freq. Control 48(1), 307–321.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $Q_m$ terukur pada tegangan kecil $0{,}5\ \mathrm{V}$ tetap konstan saat transduser didorong pada medan tinggi $100\ \mathrm{V\ mm^{-1}}$; gerakan dinding domain ekstra menurunkan $Q_m$ drastis.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh Beban Mekanik, Akustik, dan Kapasitansi Kabel pada Spektrum Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana medium beban (udara, air, jaringan biologis) dan kapasitansi parasitik kabel koaksial menggeser frekuensi resonansi serta menurunkan $Q_m$ efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pergeseran $f_s, f_p$ akibat beban kapasitif paralel $C_{\text{cable}}$ dan meredam sinyal palsu (<em>spurious modes</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Impedansi radiasi akustik $Z_{\text{rad}} = \rho_L c_L A$ yang dipetakan sebagai resistansi tambahan pada cabang motional BVD</li>
    <li>Pengaruh kapasitansi kabel $C_{\text{cable}}$ paralel terhadap $C_0$: $f_p$ bergeser turun mendekati $f_s$</li>
    <li>Penggunaan induktor pencocok seri/paralel untuk meniadakan arus reaktif $C_0$</li>
    <li>Identifikasi mode palsu lateral dan pengurangan rasio aspek diameter/ketebalan ($D/t &gt; 10$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi kabel koaksial $C_{\text{cable}}$ ($\mathrm{pF\ m^{-1}}$), impedansi akustik medium beban $Z_L$ ($\mathrm{MRayl}$), dan faktor kualitas berbeban $Q_L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi instalasi transduser: (1) tambahkan $C_{\text{cable}}$ ke $C_0$ menjadi $C_0' = C_0 + C_{\text{cable}}$; (2) hitung ulang anti-resonansi terbeban $f_p' = f_s \sqrt{1 + C_m / C_0'}$; (3) tambahkan resistansi radiasi akustik ke $R_m$ menjadi $R_m' = R_m + R_{\text{rad}}$ untuk memperkirakan $Q_L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Resonator Subbab 11C ($C_0 = 1{,}00\ \mathrm{nF}$, $C_m = 0{,}177\ \mathrm{nF}$, $f_s = 1{,}000\ \mathrm{MHz}$, $f_p = 1{,}085\ \mathrm{MHz}$) dihubungkan ke kabel koaksial sepanjang $5\ \mathrm{m}$ ($100\ \mathrm{pF\ m^{-1}}$, $C_{\text{cable}} = 0{,}50\ \mathrm{nF}$). Maka $C_0' = 1{,}50\ \mathrm{nF}$ sehingga anti-resonansi turun menjadi $f_p' = 1{,}000 \sqrt{1 + 0{,}177/1{,}50} \approx 1{,}057\ \mathrm{MHz}$ ($k_{\text{eff}}$ turun dari $0{,}388$ menjadi $0{,}325$). Latihan: Hitung nilai induktor paralel $L_{\text{tune}}$ yang diperlukan agar resonansi listrik $L_{\text{tune}}$–$C_0'$ berada tepat di $1{,}000\ \mathrm{MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik desain saluran transmisi RF atau refleksi impedansi kabel panjang $&gt; \lambda/10$ pada frekuensi puluhan megahertz.</p>
  <h4>Keterkaitan</h4><p>Langsung diaplikasikan pada perancangan kabel sensor (Bab 13) dan pencocokan impedansi probe sonar/ultrasound (Bab 15). Sumber kunci: ANSI/IEEE Std 176-1987; Kino, G. S. (1987), Acoustic Waves (Prentice-Hall).</p>
  <h4>Kesalahan umum</h4><p>Mengukur kapasitansi dan $f_p$ transduser menggunakan kabel probe panjang tanpa melakukan kompensasi kalibrasi (<em>open/short/load</em>) pada penganalisis impedansi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Pembatasan Termal, Depoling, dan Keandalan Operasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan batas aman kerja perangkat ferroelektrik dan piezoelektrik di bawah beban suhu tinggi, medan listrik terbalik, tegangan tekan berulang, dan penuaan logaritmik, lengkap dengan metode mitigasi desain.</p>
  <details>
  <summary><h3>A. Batas Suhu Kerja Praktis Relatif terhadap Temperatur Curie ($T_C$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa batas suhu operasi aman jauh di bawah $T_C$ akibat pelonggaran kopling domain dan peningkatan konduktivitas ionik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan margin suhu kerja aman dan memprediksi perubahan parameter dielektrik terhadap kenaikan temperatur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis teknik: batas operasi kontinu $T_{\max} \le 0{,}5 T_C$ (dalam $^\circ\mathrm{C}$)</li>
    <li>Pengaruh suhu tinggi terhadap lonjakan rugi dielektrik ($\tan\delta$) dan kebocoran arus DC</li>
    <li>Konduksi vakansi oksigen aktif secara termal pada keramik perovskit</li>
    <li>Perbandingan material suhu tinggi: $\mathrm{LiNbO_3}$ ($T_C \approx 1.140^\circ\mathrm{C}$), $\mathrm{Bi_4Ti_3O_{12}}$ ($675^\circ\mathrm{C}$), dan PZT-5A ($320^\circ\mathrm{C}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Temperatur Curie $T_C$ ($^\circ\mathrm{C}$), batas suhu operasi kontinu $T_{\max}$ ($^\circ\mathrm{C}$), energi aktivasi konduksi $E_a$ ($\mathrm{eV}$), dan konstanta waktu relaksasi muatan $\tau_{\text{RC}} = \rho_e \varepsilon_0 \varepsilon_r$ ($\mathrm{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan termal: (1) pastikan $T_{\text{op}} + \Delta T_{\text{self-heating}} \le 0{,}5 T_C$ (atau batas vendor); (2) periksa nilai resistivitas listrik $\rho_e(T_{\text{op}})$ menggunakan hukum Arrhenius $\rho_e^{-1} \propto \exp(-E_a / k_B T)$ untuk menjamin $\tau_{\text{RC}} \gg 1/(2\pi f_{\min})$ pada aplikasi sensor statis/kuasi-statis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor akselerometer PZT-5A ($T_C = 320^\circ\mathrm{C}$) secara aman dibatasi pada $T_{\max} \approx 160^\circ\mathrm{C}$ untuk stabilitas jangka panjang. Sebaliknya, pada aplikasi pemantauan getaran turbin gas bersuhu $450^\circ\mathrm{C}$, PZT-5A akan terdepolisasi total sehingga dibutuhkan material $\mathrm{LiNbO_3}$ atau $\mathrm{La_3Ga_5SiO_{14}}$ (langasit). Latihan: Bandingkan risiko kebocoran muatan pada sensor $\mathrm{BaTiO_3}$ ($T_C = 120^\circ\mathrm{C}$) yang bekerja pada $85^\circ\mathrm{C}$ dibandingkan pada $25^\circ\mathrm{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengemasan keramik hermetis atau pemilihan paduan kawat penghantar tahan suhu ekstrem.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan transisi fasa termodinamika (Bab 3) dengan keandalan sistem sensor (Bab 13) dan aktuator industri (Bab 14). Sumber kunci: Damjanovic, D. (1998), Rep. Prog. Phys. 61, 1267–1324; Turner, R. C., et al. (1994), Appl. Acoust. 41, 299–324.</p>
  <h4>Kesalahan umum</h4><p>Mengira komponen aman beroperasi hingga suhu $0{,}95 T_C$; di dekat $T_C$ terjadi perubahan tajam $d_{33}$ serta depoling sebagian yang bersifat permanen meskipun bahan didinginkan kembali.</p>
  </details>
  <details>
  <summary><h3>B. Depoling Listrik, Termal, dan Mekanik serta Prosedur Repoling</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga jalur hilangnya polarisasi remanen bersih serta menentukan batas medan balik dan tegangan tekan kritis sebelum depoling terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas aman medan listrik terbalik dan tekanan aksial serta merancang sirkuit pendorong unipolar yang aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Depoling termal: pengacakan arah domain saat melampaui $T_C$ atau pemanasan lama mendekati $T_C$</li>
    <li>Depoling listrik: medan balik $E_{\text{rev}} &gt; 0{,}3\text{–}0{,}5 E_c$ (terutama tinggi risikonya pada PZT lunak)</li>
    <li>Depoling mekanik: tekanan kompresi aksial memutar domain $90^\circ$ keluar dari sumbu polarisasi (<em>ferroelastic switching</em>)</li>
    <li>Keterbatasan proses repoling ulang setelah terjadi retak mikro atau kerusakan elektroda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Medan koersif $E_c$ ($\mathrm{kV\ mm^{-1}}$), tegangan tekan depoling kritis $\sigma_d$ ($\mathrm{MPa}$), dan fraksi polarisasi tersisa $P_r / P_{r0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang batas eksitasi: (1) untuk aktuator bipolar, batasi amplitudo medan balik maksimal $0{,}3 E_c$ atau gunakan bias DC unipolar positif; (2) pada tumpukan aktuator yang diberi <em>preload</em> pegas, pastikan total beban statis ditambah dinamis $&lt; 0{,}5 \sigma_d$; (3) uji derajat depoling dengan membandingkan $d_{33}$ pasca-uji terhadap nilai awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah cincin transduser sonar berdiameter luar $40\ \mathrm{mm}$ dan dalam $20\ \mathrm{mm}$ (luas penampang $A = 942\ \mathrm{mm^2}$) menerima beban tekan aksial statis $F = 45\ \mathrm{kN}$ ($\sigma_3 \approx 47{,}8\ \mathrm{MPa}$). Tekanan ini melampaui ambang depoling mekanis PZT-5H ($\sigma_d \approx 30\ \mathrm{MPa}$) sehingga menurunkan $d_{33}$ secara permanen, sedangkan PZT-4 keras ($\sigma_d \approx 110\ \mathrm{MPa}$) tetap mempertahankan margin aman $&gt;2\times$. Latihan: Tentukan gaya tekan maksimum aman ($0{,}5\ \sigma_d$) pada cincin PZT-4 berukuran sama dan jelaskan mengapa pemanasan singkat di atas $T_C$ wajib diikuti <em>repoling</em> terkendali untuk memulihkan $P_r$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang contoh batas tegangan unipolar aktuator $100\ \mu\mathrm{m}$ (dibahas pada Bab 9E) maupun prosedur keamanan kilovolt lantai pabrik.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan tegangan kerja tumpukan aktuator di Bab 14 dan beban tekan hidrostatik transduser sonar di Bab 15. Sumber kunci: Krüger, H. H. A. (1967), J. Acoust. Soc. Am. 42, 636–645; Jaffe, B., Cook, W. R., &amp; Jaffe, H. (1971), Piezoelectric Ceramics (Academic Press).</p>
  <h4>Kesalahan umum</h4><p>Menyarankan tegangan simetris $\pm 100\ \mathrm{V}$ pada tumpukan aktuator PZT lunak tipis; setengah siklus negatif akan mendepoling perangkat sekaligus menyebabkan pemanasan hebat.</p>
  </details>
  <details>
  <summary><h3>C. Penuaan Logaritmik (Aging) dan Stabilisasi Pasca-Poling</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan penurunan bertahap permitivitas, $d_{33}$, dan peningkatan $Q_m$ seiring waktu akibat penjangkaran dinding domain oleh pasangan defek dipol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan parameter material dalam rentang dekade waktu dan merancang proses pra-penuaan termal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum penuaan logaritmik: $X(t) = X(t_0)[1 + A \log_{10}(t / t_0)]$</li>
    <li>Mekanisme mikroskopis: migrasi vakansi oksigen menuju dinding domain membentuk medan bias internal ($E_{\text{int}}$)</li>
    <li>Laju penuaan lebih cepat pada keramik keras berdefek akseptor dibanding keramik lunak</li>
    <li>Pengaturan <em>burn-in</em> termal terkendali untuk menstabilkan sensitivitas sensor sebelum kalibrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laju penuaan $A$ ($\%$ per dekade waktu), waktu referensi pasca-poling $t_0$ (biasanya $1$ hari), dan nilai parameter $X(t)$ (misalnya $\varepsilon_r^T$, $d_{33}$, atau $k_p$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Proyeksikan stabilitas jangka panjang: (1) catat parameter terukur $X(t_0)$ tepat 24 jam pasca-poling; (2) ukur kembali pada $t = 10$ hari untuk mengekstrak koefisien $A$ (bertanda negatif untuk $\varepsilon_r$ dan $d_{33}$, positif untuk $Q_m$ dan $f_s$); (3) terapkan <em>burn-in</em> pada $100^\circ\mathrm{C}$ selama beberapa jam untuk mempercepat stabilisasi awal sebelum pengiriman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat PZT-5A memiliki laju penuaan $\varepsilon_r^T$ sebesar $A = -1{,}5\%$ per dekade dan $d_{33}$ sebesar $-1{,}0\%$ per dekade. Jika nilai $d_{33}(1\text{ hari}) = 500\ \mathrm{pC\ N^{-1}}$, maka setelah $1.000$ hari ($3$ dekade) nilainya menjadi $500 \times [1 - 0{,}01 \times 3] = 485\ \mathrm{pC\ N^{-1}}$, dan setelah $10.000$ hari ($\approx 27$ tahun) menjadi $480\ \mathrm{pC\ N^{-1}}$. Latihan: Hitung persentase pergeseran frekuensi resonansi jika $A = +0{,}08\%$ per dekade dari hari ke-1 hingga 10 tahun kemudian ($3.650$ hari).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme mikroskopis migrasi dipol defek dan penurunan awal hukum penuaan logaritmik $X(t)$ dirujuk dari Bab 6C; subbab ini berfokus pada protokol stabilisasi <em>burn-in</em> industri dan tidak membahas penuaan film $\mathrm{HfO_2}$ (Bab 18).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kimia defek perovskit (Bab 6) dengan ketepatan kalibrasi instrumen sensor (Bab 13). Sumber kunci: Schulze, W. A., &amp; Ogino, K. (1988), Ferroelectrics 87, 361–377; Damjanovic, D. (1998).</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi sensor presisi tinggi hanya satu jam setelah proses poling; penurunan sensitivitas paling tajam terjadi dalam 24–72 jam pertama.</p>
  </details>
  <details>
  <summary><h3>D. Kelelahan Siklik (Fatigue), Retak Mikro, dan Degradasi Elektroda</h3></summary>
  <p><strong>Catatan:</strong> Memahami kegagalan mekanis dan listrik setelah jutaan hingga miliaran siklus beban listrik atau mekanik, terutama pada antarmuka elektroda dan sudut konsentrasi tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kelelahan polarisasi (penurunan $P_r$) dari kelelahan mekanis (perambatan retak) serta memilih arsitektur elektroda yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelelahan ferroelektrik akibat penyematan dinding domain oleh injeksi muatan dan pembentukan vakansi oksigen di dekat elektroda</li>
    <li>Keunggulan elektroda oksida konduktif (SRO, LSCO, $\mathrm{IrO_2}$) dibanding logam murni (Pt) terhadap kelelahan film tipis</li>
    <li>Konsentrasi tegangan di ujung elektroda internal yang tidak aktif (<em>inactive margin</em>) pada tumpukan aktuator</li>
    <li>Pengaruh kelembapan terhadap pertumbuhan dendrit perak (<em>silver migration</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jumlah siklus pembebanan $N$, tegangan intensitas kritis $K_{Ic}$ ($\mathrm{MPa\ m^{1/2}}$), dan fraksi retensi polarisasi $P_r(N)/P_r(0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi risiko kegagalan siklik: (1) terapkan <em>compressive preload</em> agar keramik tidak pernah menerima tegangan tarik bersih yang melampaui $\sim 30\ \mathrm{MPa}$; (2) gunakan elektroda perak–paladium (Ag/Pd) atau nikel pada lingkungan lembap untuk mencegah migrasi ion; (3) batasi siklus pada medan $&lt; 0{,}5 E_c$ untuk operasi aktuator non-switching.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada film tipis PZT dengan elektroda Pt murni yang di-<em>switch</em> penuh pada $10^7$ siklus, $P_r$ dapat turun lebih dari $40\%$. Pergantian ke elektroda oksida $\mathrm{SrRuO_3}$ atau penggunaan material bebas kelelahan seperti $\mathrm{SrBi_2Ta_2O_9}$ (SBT) mempertahankan $P_r$ stabil hingga $&gt;10^{10}$ siklus. Latihan: Mengapa desain elektroda penuh (<em>full-active-area</em>) pada aktuator tumpuk lebih tahan retak dibanding desain <em>interdigitated</em> dengan tepi elektroda terhenti di tengah keramik?</p>
  <h4>Batas Cakupan</h4><p>Kelelahan polarisasi akibat vakansi oksigen di elektroda Pt serta solusinya dengan elektroda oksida ($\mathrm{SrRuO_3}$, $\mathrm{IrO_2}$, SBT) telah dibahas pada Bab 6B; subbab ini berfokus pada kelelahan mekanis keramik masif ($K_{Ic}$, retak tarik, margin inaktif tumpukan, dan migrasi perak) tanpa merinci uji ASTM.</p>
  <h4>Keterkaitan</h4><p>Sangat menentukan umur pakai aktuator injektor bahan bakar (Bab 14) serta ketahanan siklus baca/tulis FeRAM (Bab 18). Sumber kunci: Scott, J. F. (2000), Ferroelectric Memories (Springer); Lupascu, D. C. (2004), Fatigue in Ferroelectric Ceramics and Related Issues (Springer).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kekuatan tarik keramik piezoelektrik dengan kekuatan tekannya; keramik PZT mampu menahan tekanan $&gt;500\ \mathrm{MPa}$, tetapi mudah patah pada tegangan tarik $\sim 35\text{–}80\ \mathrm{MPa}$.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Pemanasan Mandiri (Self-Heating) dan Keamanan Termal Transduser</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kesetimbangan antara daya rugi internal dengan laju pembuangan panas ke lingkungan guna mencegah lonjakan suhu tak terkendali (<em>thermal runaway</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan kenaikan suhu tunak $\Delta T$ dan merancang siklus tugas (<em>duty cycle</em>) atau pendinginan paksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panas volumetrik internal dari rugi dielektrik dan mekanik: $q_v = \pi f \varepsilon_0 \varepsilon_r E^2 \tan\delta$ (kondisi non-resonan)</li>
    <li>Model termal tergumpal: $C_{\text{th}} dT/dt = P_{\text{loss}} - (T - T_{\text{amb}}) / R_{\text{th}}$</li>
    <li>Umpan balik positif (<em>thermal runaway</em>) akibat $\tan\delta$ yang meningkat tajam terhadap suhu</li>
    <li>Strategi manajemen: operasi pulsa (<em>duty cycle</em> rendah), <em>heatsink</em> logam, dan pendinginan minyak dielektrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Resistansi termal ke lingkungan $R_{\text{th}}$ ($\mathrm{K\ W^{-1}}$), kapasitas panas $C_{\text{th}}$ ($\mathrm{J\ K^{-1}}$), suhu lingkungan $T_{\text{amb}}$ ($^\circ\mathrm{C}$), dan siklus tugas $D$ ($0 &lt; D \le 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas daya aman: (1) hitung daya rugi rata-rata $P_{\text{avg}} = D \cdot P_{\text{peak}}$; (2) tentukan kenaikan suhu tunak $\Delta T = P_{\text{avg}} R_{\text{th}}$; (3) periksa apakah $T_{\text{amb}} + \Delta T$ masih menyisakan margin aman di bawah suhu di mana $\tan\delta$ mulai melonjak eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah aktuator tumpuk PZT berkapasitansi $C = 2{,}0\ \mu\mathrm{F}$ dan $\tan\delta = 0{,}02$ digerakkan secara kontinu dengan gelombang sinus $V_{\text{pk}} = 50\ \mathrm{V}$ ($V_{\text{rms}} = 35{,}4\ \mathrm{V}$) pada frekuensi $f = 200\ \mathrm{Hz}$. Daya rugi dielektriknya $P_{\text{loss}} = 2\pi f C V_{\text{rms}}^2 \tan\delta = 2\pi(200)(2\times 10^{-6})(1.250)(0{,}02) \approx 0{,}063\ \mathrm{W}$. Jika frekuensi dinaikkan menjadi $2\ \mathrm{kHz}$ dengan $R_{\text{th}} = 40\ \mathrm{K\ W^{-1}}$, maka $P_{\text{loss}} = 0{,}63\ \mathrm{W}$ dan suhu naik $\Delta T = 25{,}1^\circ\mathrm{C}$. Latihan: Tentukan <em>duty cycle</em> maksimum yang diizinkan bila kenaikan suhu tidak boleh melampaui $15^\circ\mathrm{C}$ pada frekuensi $2\ \mathrm{kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi CFD fluida pendingin tiga dimensi.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis keandalan (Bab 12) dan langsung mendasari batasan daya pada aplikasi sensor, aktuator, dan sonar (Bab 13–15). Sumber kunci: Uchino, K., &amp; Hirose, S. (2001); Damjanovic, D. (1998).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan rugi dielektrik saat suhu naik; perhitungan linier pada $25^\circ\mathrm{C}$ dapat meremehkan pemanasan akhir ketika $\tan\delta$ berlipat dua pada $100^\circ\mathrm{C}$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Sensor Piezoelektrik dan Pengondisian Sinyal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prinsip kerja, struktur mekanis, dan rangkaian antarmuka elektronik untuk sensor gaya, tekanan, dan akselerometer piezoelektrik dengan penekanan pada keterbatasan respons DC, gangguan triboelektrik kabel, dan analisis derau termal.</p>
  <details>
  <summary><h3>A. Mode Operasi Sensor: Kompresi, Geser (Shear), dan Lentur (Bending)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga konfigurasi mekanis elemen pengindera berdasarkan sensitivitas, frekuensi resonansi, dan ketebalan kekebalan terhadap perubahan suhu (<em>pyroelectric drift</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih geometri elemen sensor yang tepat untuk memaksimalkan kekebalan terhadap gangguan termal dan regangan dasar (<em>base strain</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode kompresi: kekakuan tinggi dan konstruksi sederhana, namun rentan terhadap <em>base strain</em> dan transien termal</li>
    <li>Mode geser (<em>shear</em>): sensitivitas paling stabil, tahan gangguan termal karena muatan piroelektrik tegak lurus elektroda pengumpul</li>
    <li>Mode lentur (<em>bimorph/unimorph</em>): sensitivitas tinggi untuk getaran frekuensi rendah, namun frekuensi resonansi rendah</li>
    <li>Pemilihan kuarsa ($d_{11}$ atau $d_{14}$) vs keramik PZT-5A untuk presisi dan rentang dinamis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas muatan $S_q$ ($\mathrm{pC\ N^{-1}}$ atau $\mathrm{pC\ g^{-1}}$), sensitivitas tegangan $S_v$ ($\mathrm{mV\ g^{-1}}$), dan frekuensi resonansi terpasang $f_{\text{mount}}$ ($\mathrm{Hz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih konfigurasi sensor: (1) gunakan mode kompresi dengan isolasi termal bila biaya rendah dan kekakuan tinggi menjadi prioritas; (2) pilih mode geser (<em>delta-shear</em> atau <em>ring-shear</em>) untuk akselerometer presisi di lingkungan bersuhu fluktuatif; (3) terapkan balok kantilever lentur untuk deteksi gaya mikro atau benturan halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Akselerometer mode geser bermassa seismik $m = 10\ \mathrm{g}$ yang memanfaatkan elemen PZT dengan $d_{15} = 580\ \mathrm{pC\ N^{-1}}$ menghasilkan sensitivitas muatan ideal $S_q = m \cdot g_0 \cdot d_{15} = 0{,}010 \times 9{,}81 \times 580 \approx 56{,}9\ \mathrm{pC\ g^{-1}}$. Latihan: Jelaskan mengapa mode geser tidak menghasilkan muatan kesalahan berarti ketika suhu kristal berubah seragam ($\Delta T$ merata).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi mikro-mesin silikon MEMS akselerometer kapasitif (bukan piezoelektrik).</p>
  <h4>Keterkaitan</h4><p>Menjembatani pemahaman koefisien $d_{ij}$ (Bab 7–8) dengan perancangan rangkaian penguat muatan (Subbab 13B). Sumber kunci: Gautschi, G. (2002), Piezoelectric Sensorics (Springer); ANSI/IEEE Std 176-1987.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengaruh torsi pemasangan sekrup dan kekasaran permukaan terhadap respons frekuensi tinggi akselerometer; dudukan magnet mengurangi batas frekuensi atas drastis dibanding pemasangan baut (<em>stud mount</em>).</p>
  </details>
  <details>
  <summary><h3>B. Penguat Muatan (Charge Amplifier) vs Penguat Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keunggulan penguat muatan dalam meniadakan ketergantungan sensitivitas terhadap panjang kabel koaksial dan menentukan batas frekuensi potong bawah ($f_L$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan, konstanta waktu pembuangan muatan, dan frekuensi potong bawah untuk rangkaian penguat muatan serta mode tegangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguat tegangan (pengikut tegangan impedansi tinggi): $V_{\text{out}} = Q / (C_p + C_{\text{cable}} + C_{\text{in}})$ — peka terhadap panjang kabel</li>
    <li>Penguat muatan (op-amp pengintegrasi pembalik): $V_{\text{out}} = -Q / C_f$ — kebal terhadap $C_{\text{cable}}$</li>
    <li>Resistor umpan balik $R_f$ untuk mencegah saturasi tegangan akibat arus bias DC op-amp</li>
    <li>Frekuensi potong bawah $f_L = 1 / (2\pi R_f C_f)$ dan implikasinya terhadap pengukuran kuasi-statis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi umpan balik $C_f$ ($\mathrm{pF}$ atau $\mathrm{nF}$), resistansi umpan balik $R_f$ ($\mathrm{M\Omega}$ atau $\mathrm{G\Omega}$), kapasitansi kabel $C_{\text{cable}}$, dan frekuensi potong bawah $f_L$ ($\mathrm{Hz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang penguat muatan standar: (1) pilih $C_f = |Q_{\max}| / V_{\text{out,max}}$ untuk menetapkan sensitivitas $\mathrm{mV\ pC^{-1}}$; (2) pilih $R_f$ sangat besar (misalnya $10\ \mathrm{G\Omega}$) agar $f_L$ cukup rendah untuk sinyal yang diukur; (3) pastikan op-amp memiliki arus bias sangat kecil (tipe JFET/CMOS, $I_b &lt; 1\ \mathrm{pA}$) agar <em>offset</em> DC $I_b R_f$ tidak menjenuhkan keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor gaya menghasilkan $Q_{\max} = 5.000\ \mathrm{pC}$ dan ditargetkan $V_{\text{out,max}} = -5{,}0\ \mathrm{V}$. Maka dipilih $C_f = 1{,}0\ \mathrm{nF}$ ($1\ \mathrm{mV\ pC^{-1}}$). Dengan $R_f = 10\ \mathrm{G\Omega}$, frekuensi potong bawahnya $f_L = 1 / [2\pi (10^{10})(10^{-9})] \approx 0{,}016\ \mathrm{Hz}$ ($\tau = 10\ \mathrm{s}$). Jika arus bias op-amp $I_b = 5\ \mathrm{pA}$, tegangan galat DC statisnya adalah $I_b R_f = 50\ \mathrm{mV}$. Latihan: Hitung kesalahan amplitudo pada sinyal sinus $0{,}1\ \mathrm{Hz}$ untuk $f_L = 0{,}016\ \mathrm{Hz}$ dan bandingkan jika $R_f$ diturunkan menjadi $100\ \mathrm{M\Omega}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian pencacah muatan digital atau desain papan PCB <em>guard ring</em> lapis dalam secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk membaca sinyal sensor gaya dan tekanan pada Subbab 13C–13E. Sumber kunci: Gautschi, G. (2002); Kistler Group Technical Handbook on Charge Amplifiers.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sensor piezoelektrik mampu mengukur gaya DC statis selama berjam-jam tanpa penurunan sinyal; arus bocor sekecil apa pun akan meluruhkan tegangan menurut $\exp(-t / R_f C_f)$.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur IEPE / ICP (Elektronika Terintegrasi Dua Kabel)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana penyatuan sensor dan penguat impedansi mikro di dalam satu kemasan logam memungkinkan transmisi tegangan impedansi rendah lewat kabel dua kawat biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus eksitasi konstan, memisahkan bias DC dari sinyal AC, serta menentukan batas arus/jarak kabel IEPE.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi MOSFET/JFET sumber pengikut di dalam rumah sensor</li>
    <li>Penggerak arus konstan ($2\text{–}20\ \mathrm{mA}$ dari catu daya $18\text{–}30\ \mathrm{V\ DC}$)</li>
    <li>Kapasitor kopling AC untuk memisahkan tegangan bias (biasanya $8\text{–}12\ \mathrm{V}$) dari sinyal getaran</li>
    <li>Kelebihan: murah, kebal derau kabel, tidak butuh kabel <em>low-noise</em> mahal; kekurangan: suhu kerja terbatas ($\le 125\text{–}175^\circ\mathrm{C}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arus eksitasi $I_s$ ($\mathrm{mA}$), tegangan bias DC $V_{\text{bias}}$ ($\mathrm{V}$), tegangan kepatuhan catu $V_{\text{comp}}$ ($\mathrm{V}$), dan impedansi keluaran $Z_{\text{out}}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi instalasi IEPE: (1) pastikan tegangan puncak sinyal $V_{\text{bias}} \pm V_{\text{pk}}$ berada di dalam jendela kerja ($2\ \mathrm{V}$ hingga $V_{\text{comp}} - 2\ \mathrm{V}$); (2) hitung batas frekuensi tinggi akibat pembebanan kabel: $f_{\max} \approx I_s / (2\pi C_{\text{cable}} V_{\text{pk}})$ agar arus konstan sanggup mengisi dan mengosongkan kapasitansi kabel panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah akselerometer IEPE diberi arus eksitasi $I_s = 4\ \mathrm{mA}$ dan terhubung melalui kabel koaksial sepanjang $50\ \mathrm{m}$ ($C_{\text{cable}} = 5{,}0\ \mathrm{nF}$). Untuk sinyal puncak $V_{\text{pk}} = 5{,}0\ \mathrm{V}$, batas frekuensi bebas distorsi laju perubahan (<em>slew rate</em>) adalah $f_{\max} = 0{,}004 / [2\pi(5\times 10^{-9})(5{,}0)] \approx 25{,}5\ \mathrm{kHz}$. Latihan: Jika panjang kabel diperpanjang menjadi $200\ \mathrm{m}$, hitung arus eksitasi minimum yang diperlukan agar sinyal $5\ \mathrm{V_{pk}}$ tetap bersih pada $10\ \mathrm{kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol komunikasi digital sensor pintar seperti IEEE 1451.4 (TEDS).</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan praktis langsung terhadap penguat muatan eksternal di Subbab 13B. Sumber kunci: Gautschi, G. (2002), Piezoelectric Sensorics (Springer); Levinzon, F. (2015), Piezoelectric Accelerometers with Integral Electronics (Springer).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan sensor IEPE langsung ke masukan osiloskop berimpedansi $1\ \mathrm{M\Omega}$ tanpa sumber arus konstan; sensor sama sekali tidak akan bekerja dan tidak mengeluarkan sinyal.</p>
  </details>
  <details>
  <summary><h3>D. Sensor Tekanan Dinamis, Hidrofon, dan Pengukuran Kejut (Shock)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan elemen piezoelektrik pada pengukuran gelombang tekanan cepat di ruang bakar mesin, gelombang ledakan, dan tekanan akustik bawah air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan spesifikasi diafragma sensor tekanan tinggi dari hidrofon broadband serta menghitung sensitivitas penerimaan ($M_v$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi sensor tekanan ruang bakar: diafragma baja tahan karat berlapis isolasi termal dan kompensasi percepatan (<em>acceleration-compensated</em>)</li>
    <li>Hidrofon piezoelektrik: silinder/bola keramik PZT-5A atau film PVDF untuk respons omnidireksional</li>
    <li>Penggunaan satuan logaritmik sensitivitas penerimaan hidrofon ($\mathrm{dB\ re\ 1\ V/\mu Pa}$)</li>
    <li>Penanganan <em>ringing</em> resonansi saat mengukur gelombang kejut berwaktu naik mikrodetik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas penerimaan hidrofon $M_v$ ($\mathrm{V\ Pa^{-1}}$ atau $\mathrm{dB\ re\ 1\ V/\mu Pa}$), konstanta tegangan $g_{33}$ ($\mathrm{mV\cdot m\ N^{-1}}$), dan waktu naik (<em>rise time</em>) $t_r$ ($\mathrm{\mu s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi sensitivitas hidrofon: (1) hitung $M_v = g_{33} t$ (dalam $\mathrm{V\ Pa^{-1}}$) untuk penerima mode ketebalan bebas atau gunakan geometri silinder; (2) ubah ke desibel menggunakan $M_{v,\mathrm{dB}} = 20 \log_{10}(M_v / 10^{-6})$; (3) pastikan frekuensi potong atas filter lolos-rendah $&lt; 0{,}2 f_{\text{mount}}$ untuk mencegah <em>overshoot</em> akibat resonansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah cakram hidrofon PVDF ($g_{33} = 235\ \mathrm{mV\cdot m\ N^{-1}}$) setebal $t = 110\ \mu\mathrm{m}$ dalam mode ketebalan ideal menghasilkan sensitivitas tegangan rangkaian terbuka $M_v = 0{,}235 \times 110 \times 10^{-6} = 25{,}85\ \mathrm{\mu V\ Pa^{-1}}$. Karena $1\ \mathrm{Pa} = 10^6\ \mathrm{\mu Pa}$, nilai tersebut setara $M_v = 2{,}585 \times 10^{-11}\ \mathrm{V/\mu Pa}$, atau dalam skala desibel $M_{v,\mathrm{dB}} = 20\log_{10}(2{,}585 \times 10^{-11}) \approx -211{,}8\ \mathrm{dB\ re\ 1\ V/\mu Pa}$. Latihan: Ulangi perhitungan tersebut untuk ketebalan $200\ \mu\mathrm{m}$ dan bandingkan hasilnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pencitraan array sonar maupun <em>beamforming</em> akustik bawah air (dibahas lengkap pada Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat $g_{33}$ tinggi PVDF (Bab 10) dengan penerimaan sinyal akustik lemah di Bab 15. Sumber kunci: Sherman, C. H., &amp; Butler, J. L. (2007), Transducers and Arrays for Underwater Sound (Springer).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konversi satuan $\mathrm{Pa}$ ke $\mathrm{\mu Pa}$ (faktor $10^{-6}$, setara $-120\ \mathrm{dB}$) saat menginterpretasikan lembar data hidrofon kelautan.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Derau Termal, Triboelektrik Kabel, dan Perisai EMI</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi batas bawah deteksi sensor piezoelektrik akibat derau Johnson–Nyquist, pergesekan dielektrik kabel, dan kopling kapasitif jala-jala listrik $50/60\ \mathrm{Hz}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat tegangan derau dasar dan menerapkan perlindungan perisai serta kabel <em>low-noise</em> berpelapis grafit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derau termal kapasitor rugi (Johnson–Nyquist): $v_n^2(f) = 4 k_B T \tan\delta / (2\pi f C)$</li>
    <li>Derau tegangan dan arus pada op-amp penguat muatan: peran faktor penguatan derau $(1 + C_{\text{in}} / C_f)$</li>
    <li>Efek triboelektrik akibat pelenturan kabel koaksial biasa (dilatasi/gesekan antara konduktor dan isolasi PTFE)</li>
    <li>Penggunaan kabel <em>low-noise</em> berlapis grafit semikonduktif dan pencegahan <em>ground loop</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Boltzmann $k_B = 1{,}381 \times 10^{-23}\ \mathrm{J\ K^{-1}}$, suhu mutlak $T$ ($\mathrm{K}$), rapat derau tegangan $e_n$ ($\mathrm{nV/\sqrt{Hz}}$), dan <em>noise gain</em> $G_n = 1 + (C_p + C_{\text{cable}})/C_f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Optimasi rasio sinyal terhadap derau (SNR): (1) gunakan $G_n$ serendah mungkin dengan meminimalkan panjang kabel antara sensor dan penguat muatan; (2) pilih sensor ber-$\tan\delta$ sangat rendah (seperti kuarsa) untuk sinyal frekuensi sub-hertz; (3) terapkan kabel <em>low-noise</em> berpelapis karbon dan titik pentanahan tunggal (<em>star grounding</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah sensor PZT ($C_p = 1{,}0\ \mathrm{nF}$, $\tan\delta = 0{,}015$) bekerja pada $T = 300\ \mathrm{K}$ dan $f = 10\ \mathrm{Hz}$. Rapat derau termalnya $v_n = \sqrt{4(1{,}381\times 10^{-23})(300)(0{,}015) / [2\pi(10)(10^{-9})]} \approx 62{,}9\ \mathrm{nV/\sqrt{Hz}}$. Jika diganti kuarsa ($C_p = 20\ \mathrm{pF}$, $\tan\delta = 0{,}0002$), derau intrinsiknya juga berbeda karena kombinasi $C_p$ dan $\tan\delta$. Latihan: Hitung <em>noise gain</em> penguat muatan bila $C_p = 500\ \mathrm{pF}$, $C_{\text{cable}} = 1{,}5\ \mathrm{nF}$, dan $C_f = 100\ \mathrm{pF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik penyaringan digital adaptif maupun FFT pemrosesan sinyal di perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian pembahasan sistem sensor (Bab 13) dan membuka pembahasan perangkat bertenaga besar yaitu aktuator (Bab 14). Sumber kunci: Levinzon, F. (2015), Piezoelectric Accelerometers with Integral Electronics (Springer).</p>
  <h4>Kesalahan umum</h4><p>Menambah panjang kabel di depan penguat muatan dengan anggapan tidak berdampak apa pun; meskipun penguatan sinyal $Q/C_f$ tetap konstan, penambahan $C_{\text{cable}}$ tetap menaikkan <em>noise gain</em> op-amp secara proporsional.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Aktuator Piezoelektrik dan Penggerak Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur fisik aktuator piezoelektrik mulai dari tumpukan multilapis (<em>stack</em>), penguat lentur (<em>bimorph</em>), hingga penggerak jalan mikro (<em>inchworm</em>/piezo-motor), lengkap dengan pemodelan gaya terblokir, kurva beban-perpindahan, dan kendali <em>loop</em> tertutup.</p>
  <details>
  <summary><h3>A. Aktuator Tumpuk Multilapis (Multilayer Stack): Perpindahan dan Tegangan Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan penumpukan $N$ lapisan keramik tipis berpolaritas bergantian untuk mencapai perpindahan puluhan mikrometer pada tegangan rendah ($100\text{–}150\ \mathrm{V}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perpindahan bebas $\Delta L_0$, kapasitansi total, dan arus puncak pengisian untuk aktuator tumpuk multilapis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri <em>interdigitated</em> atau <em>full-electrode</em>: mekanik seri (perpindahan menjumlah), listrik paralel (kapasitansi menjumlah)</li>
    <li>Rumus perpindahan bebas: $\Delta L_0 \approx N d_{33} V$ (dengan pendekatan tanpa histeresis)</li>
    <li>Kapasitansi total $C_{\text{tot}} = N \varepsilon_0 \varepsilon_r A / t = N^2 \varepsilon_0 \varepsilon_r A / L$</li>
    <li>Perbedaan konstruksi <em>co-fired</em> (tegangan rendah $60\text{–}150\ \mathrm{V}$) vs <em>bonded stack</em> (tegangan tinggi $500\text{–}1.000\ \mathrm{V}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jumlah lapisan aktif $N$, ketebalan tiap lapisan $t$ ($\mu\mathrm{m}$), panjang aktif total $L = Nt$ ($\mathrm{mm}$), perpindahan bebas $\Delta L_0$ ($\mu\mathrm{m}$), dan kapasitansi total $C_{\text{tot}}$ ($\mu\mathrm{F}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang spesifikasi tumpukan: (1) tetapkan regangan target maksimum $S_{\max} \approx 0{,}10\text{–}0{,}15\%$ untuk menentukan panjang aktif $L = \Delta L_0 / S_{\max}$; (2) pilih tegangan kerja $V_{\max}$ untuk mendapatkan ketebalan lapisan $t = V_{\max} / E_{\max}$ (biasanya $E_{\max} \approx 2\ \mathrm{kV\ mm^{-1}}$); (3) hitung jumlah lapisan $N = L / t$ dan $C_{\text{tot}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aktuator tumpuk PZT-5H ($d_{33} = 550\ \mathrm{pC\ N^{-1}}$, $\varepsilon_r^T = 3.290$) memiliki $N = 200$ lapisan berketebalan $t = 100\ \mu\mathrm{m}$ ($L = 20\ \mathrm{mm}$) dan luas $A = 5 \times 5\ \mathrm{mm^2}$. Pada $V = 150\ \mathrm{V}$, perpindahan idealnya $\Delta L_0 = 200 \times (550 \times 10^{-12}) \times 150 = 16{,}5\ \mu\mathrm{m}$ (aktual dapat mencapai $\sim 20\text{–}25\ \mu\mathrm{m}$ karena kontribusi ekstrinsik domain), dengan kapasitansi total $C_{\text{tot}} = 200 \times (8{,}854 \times 10^{-12})(3.290)(25\times 10^{-6})/(100\times 10^{-6}) \approx 1{,}46\ \mu\mathrm{F}$. Latihan: Hitung arus puncak yang diperlukan penguat daya jika aktuator tersebut digerakkan sinus $150\ \mathrm{V_{pp}}$ ($75\ \mathrm{V_{pk}}$) pada frekuensi $1\ \mathrm{kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik sintering <em>co-firing</em> keramik dan kontrol ketebalan pita hijau (<em>tape casting</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi basis mekanik bagi kurva gaya–perpindahan (Subbab 14B) serta kontrol presisi (Subbab 14E). Sumber kunci: Uchino, K. (2010), Ferroelectric Devices (2nd ed., CRC Press); Niezrecki, C., et al. (2001), Shock Vib. Dig. 33(4), 269–280.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sifat beban kapasitif murni saat memilih driver tegangan; aktuator $1{,}5\ \mu\mathrm{F}$ membutuhkan arus reaktif besar pada frekuensi tinggi meski daya mekanik keluaran kecil.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Terblokir (Blocking Force), Kekakuan Aktuator, dan Efisiensi Transfer Energi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan perpindahan bebas terhadap beban pegas eksternal menggunakan garis beban mekanik untuk memaksimalkan energi mekanik yang dapat ditransfer ke struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya terblokir $F_b$, perpindahan berbeban $\Delta L$, dan kondisi pencocokan kekakuan optimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya terblokir: $F_b = k_p \Delta L_0$, dengan kekakuan aktuator $k_p = A / (s_{33}^E L)$</li>
    <li>Garis beban linier: $\Delta L(F) = \Delta L_0 (1 - F / F_b)$</li>
    <li>Transfer kerja mekanik ke beban pegas eksternal $k_L$: $\Delta L_{\text{load}} = \Delta L_0 \frac{k_p}{k_p + k_L}$</li>
    <li>Teorema pencocokan kekakuan: kerja mekanik puncak tercapai tepat saat $k_L = k_p$ (setengah $\Delta L_0$ dan setengah $F_b$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya terblokir $F_b$ ($\mathrm{N}$), kekakuan internal aktuator $k_p$ ($\mathrm{N\ \mu m^{-1}}$), kekakuan beban $k_L$ ($\mathrm{N\ \mu m^{-1}}$), dan energi mekanik maksimum $W_{\max}$ ($\mathrm{mJ}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi antarmuka mekanik: (1) hitung $k_p = A / (s_{33}^E L)$ dan $F_b = k_p \Delta L_0$; (2) jika beban berupa pegas atau rangka dengan kekakuan $k_L$, hitung perpindahan efektif $\Delta L_{\text{load}}$ dan gaya $F = k_L \Delta L_{\text{load}}$; (3) periksa apakah $W = \frac{1}{2} k_L \Delta L_{\text{load}}^2$ sudah mendekati nilai optimal $W_{\max} = \frac{1}{8} F_b \Delta L_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tumpukan Subbab 14A ($A = 25\ \mathrm{mm^2}$, $L = 20\ \mathrm{mm}$, $s_{33}^E = 20{,}7 \times 10^{-12}\ \mathrm{m^2\ N^{-1}}$) memiliki kekakuan $k_p = 25\times 10^{-6} / (20{,}7\times 10^{-12} \times 0{,}020) \approx 60{,}4\ \mathrm{N\ \mu m^{-1}}$. Dengan $\Delta L_0 = 20\ \mu\mathrm{m}$, gaya terblokirnya $F_b = 1.208\ \mathrm{N}$. Bila digunakan menggerakkan pegas $k_L = 60\ \mathrm{N\ \mu m^{-1}}$, diperoleh $\Delta L_{\text{load}} \approx 10\ \mu\mathrm{m}$, $F \approx 600\ \mathrm{N}$, dan kerja mekanik $W = 3{,}0\ \mathrm{mJ}$. Latihan: Hitung perpindahan akhir bila aktuator tersebut mendorong rangka sangat kaku dengan $k_L = 240\ \mathrm{N\ \mu m^{-1}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika perambatan gelombang kejut internal aktuator pada pulsa pengisian sub-mikrodetik.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan penguat mekanik <em>flexure</em> di Subbab 14C dan spesifikasi aktuator katup presisi. Sumber kunci: Uchino, K. (2010); Physik Instrumente (PI) Piezo Nanopositioning Tutorial.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan satu aktuator menghasilkan perpindahan bebas penuh ($\Delta L_0$) dan gaya terblokir penuh ($F_b$) pada saat bersamaan; kedua nilai tersebut berada di dua ujung berlawanan dari garis beban.</p>
  </details>
  <details>
  <summary><h3>C. Penguat Mekanik: Bimorph, Unimorph, dan Rangka Flexure Pengali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi memperbesar perpindahan dari skala mikrometer menjadi milimeter dengan mengorbankan sebagian gaya terblokir dan kecepatan respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung defleksi ujung bebas pada balok <em>bimorph</em> kantilever serta kompromi gaya–perpindahan pada penguat <em>flexure</em> belah ketupat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi <em>bimorph</em> seri (tegangan tinggi, kapasitansi rendah) vs paralel (tegangan rendah, kapasitansi tinggi)</li>
    <li>Rumus defleksi ujung bebas <em>bimorph</em> kantilever (ketebalan lapisan sama): $\delta = \frac{3}{2} d_{31} \frac{L^2}{t^2} V$ untuk koneksi seri ($E=V/t$) dan $\delta = 3 d_{31} \frac{L^2}{t^2} V$ untuk koneksi paralel ($E=2V/t$)</li>
    <li>Mekanisme penguat <em>flexure</em> logam (tipe <em>rhombic/bridge</em>): faktor penguatan $M = 3\text{–}10$ kali dengan penurunan kekakuan $\propto 1/M^2$</li>
    <li>Perbandingan terhadap aktuator khusus melengkung (MOONIE, CYMBAL, dan THUNDER)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Defleksi ujung $\delta$ ($\mathrm{mm}$), panjang kantilever $L$ ($\mathrm{mm}$), tebal total balok $t$ ($\mathrm{mm}$), dan rasio penguatan mekanik $M$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kompromi penguatan: (1) pada rangka <em>flexure</em> pengali ideal tanpa kerugian elastis, kalikan perpindahan menjadi $\Delta L' = M \Delta L_0$ dan bagi gaya terblokir menjadi $F_b' = F_b / M$; (2) evaluasi penurunan frekuensi resonansi dasar akibat $k' \approx k_p / M^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah <em>bimorph</em> kantilever PZT-5H ($d_{31} = -274\ \mathrm{pC\ N^{-1}}$) memiliki panjang $L = 30\ \mathrm{mm}$ dan ketebalan total $t = 0{,}6\ \mathrm{mm}$ (dua lapisan $0{,}3\ \mathrm{mm}$ dihubungkan seri). Pada tegangan $V = 60\ \mathrm{V}$, besar defleksi ujung idealnya $|\delta| = 1{,}5 \times (274 \times 10^{-12}) \times (0{,}030 / 0{,}0006)^2 \times 60 \approx 61{,}7\ \mu\mathrm{m}$. Latihan: Bandingkan gaya terblokir dan perpindahan bila tumpukan $20\ \mu\mathrm{m} / 1.200\ \mathrm{N}$ di Subbab 14B dipasang pada penguat <em>flexure</em> $M = 5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis elemen hingga tegangan lentur di sekitar engsel <em>flexure</em> (<em>notch hinge</em>).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan cara mengatasi batas regangan intrinsik rendah perovskit ($\sim 0{,}1\%$) tanpa beralih ke aktuator elektromagnetik. Sumber kunci: Smits, J. G., Dalke, S. I., &amp; Cooney, T. K. (1991), Sens. Actuators A 28, 41–61; Uchino, K. (2010).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa memperbesar perpindahan sebesar $M$ kali menggunakan engsel <em>flexure</em> memangkas kekakuan efektif sebesar $M^2$ kali sehingga jauh lebih lambat merespons getaran.</p>
  </details>
  <details>
  <summary><h3>D. Motor Piezoelektrik: Stick-Slip, Inchworm, dan Motor Ultrasonik (USM)</h3></summary>
  <p><strong>Catatan:</strong> Melampaui batas langkah tunggal melalui pengulangan siklus langkah mikro pada kecepatan tinggi untuk menghasilkan gerak linier maupun rotasi tanpa batas jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan prinsip penggerak <em>inchworm</em>, <em>inertial stick-slip</em>, dan gelombang berjalan ultrasonik beserta keunggulan torsi serta resolusinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme <em>inchworm</em> (dua penjepit + satu pemanjang): gaya dorong tinggi dan penguncian otomatis tanpa daya (<em>zero-power holding</em>)</li>
    <li>Penggerak <em>stick-slip</em> inersia: gelombang gigi gergaji asimetris (lambat membawa beban, cepat meluncur)</li>
    <li>Motor ultrasonik gelombang berjalan (USM): perpaduan dua mode lentur tegak lurus ($90^\circ$ fasa) membentuk lintasan elips di permukaan stator</li>
    <li>Keunggulan umum: tanpa medan magnet, torsi tinggi pada putaran rendah, respons mulai/henti cepat ($&lt;1\ \mathrm{ms}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi langkah $f_{\text{step}}$ ($\mathrm{Hz}$), panjang langkah rata-rata $\Delta x$ ($\mathrm{nm}$ atau $\mu\mathrm{m}$), kecepatan maksimum $v = f_{\text{step}} \Delta x$ ($\mathrm{mm\ s^{-1}}$), dan torsi tahan (<em>holding torque</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih topologi motor piezo: (1) gunakan <em>inchworm</em> untuk posisi statis sangat presisi tanpa <em>creep</em> di dalam ruang vakum atau MRI; (2) pilih <em>stick-slip</em> untuk kesederhanaan rangkaian penggerak dengan ukuran kompak; (3) pilih USM gelombang berjalan untuk lensa kamera autofokus dan robotika kompak bertorsi besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panggung posisi <em>stick-slip</em> beroperasi dengan ukuran langkah rata-rata $\Delta x = 250\ \mathrm{nm}$ pada frekuensi pulsa $f_{\text{step}} = 4\ \mathrm{kHz}$. Kecepatan linier maksimumnya adalah $v = 4.000 \times 250 \times 10^{-9} = 1{,}0\ \mathrm{mm\ s^{-1}}$, sementara pada mode pemosisian halus sub-langkah ia mampu menginterpolasi posisi hingga $&lt;1\ \mathrm{nm}$. Latihan: Jelaskan mengapa motor ultrasonik tidak dapat bekerja dengan baik jika koefisien gesekan antara stator dan rotor mendekati nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik kendali mikrokontroler PWM berkecepatan tinggi atau tribologi lapisan tahan aus rotor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan mode getaran resonansi (Bab 11) dengan penggerak makroskopis tanpa batas langkah. Sumber kunci: Uchino, K. (2010); Sashida, T., &amp; Kenjo, T. (1993), An Introduction to Ultrasonic Motors (Oxford University Press).</p>
  <h4>Kesalahan umum</h4><p>Menganggap motor piezoelektrik cocok untuk putaran bebas kontinu ribuan RPM selama bertahun-tahun; keausan gesekan antarmuka membatasi jam operasi dibandingkan motor DC tanpa sikat (BLDC).</p>
  </details>
  <details>
  <summary><h3>E. Kendali Presisi Loop Tertutup: Kompensasi Histeresis, Creep, dan Sensor Posisi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi ketiga ketidaklinieran utama aktuator (<em>hysteresis</em>, <em>creep</em>, dan pergeseran termal) untuk mencapai ketepatan pemosisian skala nanometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi pengendali kendali muatan (<em>charge drive</em>), model umpan maju, dan sensor umpan balik kapasitif/SGS.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi penggerak muatan (<em>charge drive</em>): menurunkan histeresis hingga $&lt;2\%$ karena regangan jauh lebih linier terhadap $Q$ dibanding $V$</li>
    <li>Kompensasi <em>feedforward</em> menggunakan model Preisach atau Prandtl–Ishlinskii</li>
    <li>Penggunaan sensor umpan balik terintegrasi: <em>strain gauge</em> (SGS), LVDT, sensor kapasitif (resolusi sub-nm), atau interferometer laser</li>
    <li>Integrasi pengendali PID dengan filter <em>notch</em> tepat di frekuensi resonansi panggung mekanik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Galat histeresis relatif ($\%$), koefisien <em>creep</em> $\gamma$ ($\Delta L(t) = \Delta L(t_0)[1 + \gamma \log_{10}(t/t_0)]$), dan lebar pita kendali (<em>control bandwidth</em>) $f_{\text{BW}}$ ($\mathrm{Hz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun arsitektur kendali nano-posisi: (1) jika tidak ada ruang untuk sensor, gunakan <em>charge drive</em> atau model inversi histeresis <em>feedforward</em>; (2) untuk akurasi berulang $&lt;0{,}05\%$, tutup loop menggunakan sensor kapasitif beresolusi sub-nanometer dan pengendali PID dengan <em>notch filter</em> untuk menekan osilasi pada $f_0$ panggung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aktuator tumpuk memiliki $12\%$ histeresis dan <em>creep</em> $\gamma = 0{,}015$ pada kendali tegangan <em>open-loop</em>. Bila diarahkan pada langkah $10{,}0\ \mu\mathrm{m}$, posisi dapat melayang sebesar $10{,}0 \times 0{,}015 \times 2 = 0{,}30\ \mu\mathrm{m}$ dalam 100 detik (dari $t_0 = 0{,}1\ \mathrm{s}$ ke $t = 10\ \mathrm{s}$). Penambahan umpan balik sensor kapasitif menurunkan galat statis hingga $&lt;2\ \mathrm{nm}$. Latihan: Jelaskan mengapa penempatan filter <em>notch</em> pada frekuensi resonansi mekanik memperbolehkan penguatan proporsional $K_p$ yang lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan algoritma identifikasi parameter Preisach maupun teori kendali ruang keadaan modern.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian aktuator (Bab 14) dengan mengaitkan kembali fenomena histeresis (Bab 5) dan <em>creep</em> terhadap kebutuhan praktis pemosisian presisi. Sumber kunci: Fleming, A. J., &amp; Leang, K. K. (2014), Design, Modeling and Control of Nanopositioning Systems (Springer).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kendali PID <em>high-gain</em> pada panggung aktuator tanpa filter <em>notch</em> atau pembatasan lebar pita; lonjakan fasa $-180^\circ$ di frekuensi resonansi mekanik segera memicu osilasi tak teredam.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Transduser Sonar dan Pencitraan Ultrasonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan akustik transduser piezoelektrik untuk propagasi gelombang di air dan jaringan tubuh, mulai dari pencocokan impedansi lapisan seperempat panjang gelombang, transduser Langevin bertenaga tinggi, hingga probe <em>array</em> pencitraan medis.</p>
  <details>
  <summary><h3>A. Impedansi Akustik, Refleksi, dan Transmisi Gelombang Antar-Medium</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koefisien refleksi energi akibat perbedaan impedansi akustik ekstrem antara keramik PZT ($\sim 30\ \mathrm{MRayl}$), air atau jaringan biologis ($\sim 1{,}5\ \mathrm{MRayl}$), dan udara ($\sim 0{,}0004\ \mathrm{MRayl}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi intensitas akustik yang terpantul dan ditransmisikan pada antarmuka dua medium tanpa lapisan pencocok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Impedansi akustik karakteristik $Z = \rho c$ (dalam satuan $\mathrm{Rayl} = \mathrm{kg\ m^{-2}\ s^{-1}}$, atau $\mathrm{MRayl}$)</li>
    <li>Koefisien refleksi intensitas $R_I = [(Z_2 - Z_1)/(Z_2 + Z_1)]^2$ dan transmisi $T_I = 1 - R_I$</li>
    <li>Alasan fisika mengapa pemeriksaan USG medis membutuhkan gel <em>couplant</em> untuk menyingkirkan kantong udara</li>
    <li>Keunggulan impedansi rendah PVDF ($Z \approx 4\ \mathrm{MRayl}$) dibanding PZT ($Z \approx 30\ \mathrm{MRayl}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi akustik $Z_1, Z_2$ ($\mathrm{MRayl}$), rapat massa $\rho$ ($\mathrm{kg\ m^{-3}}$), kecepatan gelombang longitudinal $c$ ($\mathrm{m\ s^{-1}}$), koefisien refleksi intensitas $R_I$, dan koefisien transmisi $T_I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi antarmuka gelombang datar normal: (1) hitung $Z = \rho c$ untuk tiap lapisan; (2) hitung $R_I = [(Z_2 - Z_1)/(Z_2 + Z_1)]^2$; (3) nyatakan rugi pantulan dalam desibel menggunakan $IL = -10 \log_{10}(1 - R_I)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa lapisan pencocok, gelombang dari keramik PZT ($Z_1 = 30\ \mathrm{MRayl}$) langsung ke air ($Z_2 = 1{,}5\ \mathrm{MRayl}$) menghasilkan $R_I = [(1{,}5 - 30)/(1{,}5 + 30)]^2 = (-28{,}5/31{,}5)^2 \approx 0{,}819$ (sekitar $81{,}9\%$ energi terpantul dan hanya $18{,}1\%$ yang masuk ke air). Untuk PZT ke udara ($Z_2 = 0{,}0004\ \mathrm{MRayl}$), $R_I \approx 0{,}99995$ (hampir $100\%$ terpantul). Latihan: Hitung persentase energi yang berhasil masuk ke jaringan lunak ($Z = 1{,}6\ \mathrm{MRayl}$) jika memakai film PVDF ($Z = 4{,}0\ \mathrm{MRayl}$) tanpa lapisan pencocok.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembiasan gelombang oblik atau konversi mode longitudinal ke gelombang geser (hukum Snell akustik).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kebutuhan lapisan pencocok seperempat panjang gelombang di Subbab 15B. Sumber kunci: Kino, G. S. (1987), Acoustic Waves (Prentice-Hall); Szabo, T. L. (2014), Diagnostic Ultrasound Imaging (2nd ed., Academic Press).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan celah udara setipis $10\ \mu\mathrm{m}$ di antara probe USG dan kulit; pada frekuensi beberapa megahertz, celah mikro ini memantulkan hampir seluruh sinyal akustik.</p>
  </details>
  <details>
  <summary><h3>B. Lapisan Pencocok Seperempat Panjang Gelombang (Matching Layer) dan Backing</h3></summary>
  <p><strong>Catatan:</strong> Merancang lapisan perantara berketebalan $\lambda/4$ untuk meminimalkan pantulan energi sekaligus menggunakan blok peredam belakang (<em>backing</em>) guna memperpendek durasi pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung impedansi akustik dan ketebalan ideal lapisan pencocok tunggal serta memahami <em>trade-off</em> sensitivitas terhadap resolusi aksial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Impedansi optimal lapisan pencocok tunggal: $Z_m = \sqrt{Z_{\text{PZT}} Z_L}$</li>
    <li>Ketebalan resonansi transmisi penuh: $t_m = \lambda_m / 4 = c_m / (4 f_0)$</li>
    <li>Pencocokan multi-lapis (dua lapisan dengan pendekatan Desilets/KLM) untuk memperlebar pita frekuensi</li>
    <li>Peran blok <em>backing</em> tungsten–epoksi berimpedansi tinggi dalam menyerap gelombang belakang dan memperpendek panjang pulsa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi lapisan pencocok $Z_m$ ($\mathrm{MRayl}$), kecepatan bunyi lapisan $c_m$ ($\mathrm{m\ s^{-1}}$), panjang gelombang akustik $\lambda_m$, dan resolusi aksial $\Delta z = c \cdot \mathrm{SPL} / 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Desain lapisan pencocok tunggal: (1) hitung $Z_m = \sqrt{Z_1 Z_2}$; (2) pilih komposit epoksi–serbuk oksida/tungsten yang memiliki $Z_m$ mendekati target; (3) tentukan ketebalan $t_m = c_m / (4 f_0)$; (4) sesuaikan impedansi blok <em>backing</em> (tinggi untuk pencitraan pulsa pendek, rendah/udara untuk sonar CW efisien).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menyambungkan PZT ($Z_1 = 30\ \mathrm{MRayl}$) ke air/jaringan lunak ($Z_2 = 1{,}5\ \mathrm{MRayl}$) pada frekuensi pusat $f_0 = 5{,}0\ \mathrm{MHz}$, diperlukan lapisan pencocok $Z_m = \sqrt{30 \times 1{,}5} \approx 6{,}71\ \mathrm{MRayl}$. Bila komposit epoksi–alumina tersebut memiliki $c_m = 2.680\ \mathrm{m\ s^{-1}}$, ketebalannya adalah $t_m = 2.680 / (4 \times 5 \times 10^6) = 134\ \mu\mathrm{m}$. Latihan: Jelaskan mengapa transduser pembersih ultrasonik berdaya tinggi lebih memilih udara di belakang keramik (<em>air-backed</em>) dibandingkan blok epoksi peredam.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan matriks transmisi KLM empat-kutub untuk pemodelan respons impuls transien.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada konstruksi transduser Langevin (Subbab 15C) dan probe <em>array</em> medis (Subbab 15D). Sumber kunci: Desilets, C. S., Fraser, J. D., &amp; Kino, G. S. (1978), IEEE Trans. Sonics Ultrason. 25(3), 115–125.</p>
  <h4>Kesalahan umum</h4><p>Mengira lapisan pencocok $\lambda/4$ memberikan transmisi sempurna di semua frekuensi; transmisi $100\%$ hanya terjadi tepat pada frekuensi pusat $f_0$ dan kelipatan ganjilnya.</p>
  </details>
  <details>
  <summary><h3>C. Transduser Langevin (Tonpilz) untuk Sonar Daya Tinggi dan Ultrasonik Industri</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan desain sandwich akustik dua massa logam (<em>head mass</em> ringan dan <em>tail mass</em> berat) yang menjepit cincin PZT keras di bawah tekanan baut pratekan (<em>prestress</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi baut pratekan untuk mencegah retak tarik serta alasan pemilihan PZT-4/PZT-8 dibandingkan PZT-5H.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur klasik Tonpilz/Langevin: <em>tail mass</em> baja/kuningan, tumpukan cincin PZT keras, <em>head mass</em> aluminium/titanium, dan baut pratekan tengah</li>
    <li>Prinsip simpul getaran (<em>nodal plane</em>): posisi keramik ditempatkan pada simpul regangan maksimum untuk efisiensi transfer energi</li>
    <li>Fungsi baut pratekan ($30\text{–}50\ \mathrm{MPa}$ kompresi) agar keramik tidak pernah mengalami tegangan tarik selama siklus negatif</li>
    <li>Pemilihan PZT-4 atau PZT-8 ($Q_m &gt; 500$, $\tan\delta$ sangat kecil) untuk menekan pemanasan diri pada daya akustik ratusan watt</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan pratekan kompresi $\sigma_{\text{pre}}$ ($\mathrm{MPa}$), kecepatan getar kepala radiasi $v_h$ ($\mathrm{m\ s^{-1}}$), dan daya akustik teradiasi $P_a$ ($\mathrm{W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun konsep transduser Langevin: (1) pastikan rasio massa $m_{\text{tail}} / m_{\text{head}} &gt; 1$ agar amplitudo getaran terkonsentrasi di kepala pemancar; (2) kencangkan baut tengah hingga memberikan pratekan statis $\sigma_{\text{pre}}$ lebih besar dari amplitudo tegangan tarik dinamis maksimum; (3) periksa batas kavitasi pada permukaan air ($\sim 0{,}3\text{–}1\ \mathrm{W\ cm^{-2}}$ pada $20\text{–}40\ \mathrm{kHz}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pembersih ultrasonik $40\ \mathrm{kHz}$ berdaya $60\ \mathrm{W}$ dengan luas muka pemancar $A = 20\ \mathrm{cm^2}$, intensitas akustik permukaannya mencapai $I = 60 / 20 = 3{,}0\ \mathrm{W\ cm^{-2}}$, cukup kuat untuk melampaui ambang kavitasi air. Latihan: Mengapa baut pratekan pada transduser Langevin lazimnya diisolasi secara elektrik atau dihubungkan ke elektroda massa, dan apa dampaknya jika pratekan terlalu longgar?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan mekanis tanduk penguat akustik (<em>ultrasonic horn/sonotrode</em>) eksponensial.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung konsep kekuatan tarik rendah keramik (Bab 12) dan PZT keras (Bab 9D) pada sistem akustik daya tinggi. Sumber kunci: Sherman, C. H., &amp; Butler, J. L. (2007), Transducers and Arrays for Underwater Sound (Springer).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan PZT-5H lunak pada transduser Langevin berdaya tinggi; meski $d_{33}$-nya besar, nilai $Q_m$ rendah ($\approx 60$) dan $\tan\delta$ tinggi segera menyebabkan <em>thermal runaway</em> dan retak.</p>
  </details>
  <details>
  <summary><h3>D. Probe Ultrasonografi Medis: Array Linier, Phased Array, dan Komposit 1–3</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana ratusan elemen piezoelektrik mikro dikendalikan dengan jeda waktu elektronik (<em>beamforming</em>) untuk membentuk serta memfokuskan berkas suara secara dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak antar-elemen (<em>pitch</em>) untuk menghindari <em>grating lobe</em> serta menjelaskan keunggulan komposit PZT–epoksi 1–3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan komposit piezoelektrik 1–3 (tiang PZT di dalam matriks polimer epoksi): menurunkan impedansi akustik ($Z \approx 10\text{–}15\ \mathrm{MRayl}$) sekaligus menaikkan kopling ketebalan $k_t$ mendekati $k_{33}$</li>
    <li>Arsitektur <em>linear array</em>, <em>convex array</em>, dan <em>phased array</em> untuk bidang pandang berbeda</li>
    <li>Syarat <em>pitch</em> elemen $p \le \lambda / 2$ pada <em>phased array</em> guna mencegah terbentuknya <em>grating lobe</em></li>
    <li>Integrasi pemindaian harmonik jaringan (<em>tissue harmonic imaging</em>) yang menuntut lebar pita pecahan (<em>fractional bandwidth</em>) $&gt;70\%$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jarak pusat antar-elemen (<em>pitch</em>) $p$ ($\mathrm{mm}$), panjang gelombang jaringan $\lambda = c/f_0$ ($\mathrm{mm}$), dan sudut pembelokan berkas $\theta_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung aturan <em>array</em> medis: (1) tentukan panjang gelombang $\lambda$ pada kecepatan rata-rata jaringan lunak $c = 1.540\ \mathrm{m\ s^{-1}}$; (2) untuk <em>phased array</em> yang membelokkan berkas hingga sudut besar, batasi $p \le \lambda / 2$; (3) atur penundaan waktu antar-elemen $\Delta t_n = (n p \sin\theta_s) / c$ untuk mengarahkan fokus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Probe kardiologi <em>phased array</em> bekerja pada $f_0 = 2{,}5\ \mathrm{MHz}$ dalam jaringan lunak ($c = 1.540\ \mathrm{m\ s^{-1}}$). Panjang gelombangnya $\lambda = 1.540 / (2{,}5 \times 10^6) = 616\ \mu\mathrm{m}$, sehingga jarak <em>pitch</em> maksimum untuk menghindari <em>grating lobe</em> adalah $p \le 308\ \mu\mathrm{m}$. Untuk membelokkan berkas sejauh $\theta_s = 30^\circ$, jeda waktu antar-elemen bersebelahan adalah $\Delta t = (308\times 10^{-6} \times 0{,}5)/1.540 = 100\ \mathrm{ns}$. Latihan: Hitung resolusi aksial ideal probe $10\ \mathrm{MHz}$ jika satu pulsa mencakup $2$ panjang gelombang ($\mathrm{SPL} = 2\lambda$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma rekonstruksi citra <em>doppler</em> berwarna maupun regulasi keselamatan termal indeks mekanik (MI/TI) FDA.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan sifat kristal tunggal PMN-PT dan komposit (Bab 10) dengan sistem pencitraan resolusi tinggi. Sumber kunci: Szabo, T. L. (2014); Smith, W. A. (1990), IEEE Trans. Ultrason. Ferroelectr. Freq. Control 36(6), 608–618.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu pelat lebar tanpa pemotongan alur (<em>dicing</em>); tanpa pemisahan elemen menjadi tiang tipis (rasio aspek tinggi), gelombang mode lateral mengaburkan resolusi citra.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Transduser Ultrasonik Mikromesin Kapasitif (CMUT) vs Piezoelektrik (PMUT)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan teknologi konvensional berbasis PZT dengan transduser ultrasonik berbasis film tipis (AlN/ScAlN/PZT) pada wafer silikon untuk probe portabel (<em>handheld</em>) berbiaya rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kelebihan integrasi CMOS, lebar pita, dan keterbatasan daya keluaran antara PMUT, CMUT, dan probe piezokeramik klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip PMUT: membran tipis piezoelektrik (AlN, ScAlN, atau PZT) bergetar dalam mode lentur (<em>flexural</em>)</li>
    <li>Prinsip CMUT: kapasitor vakum berdiafragma tipis yang ditarik gaya elektrostatis (membutuhkan bias tegangan DC tinggi)</li>
    <li>Keunggulan fabrikasi CMOS: biaya massal rendah, ribuan elemen <em>array</em> 2D mudah diintegrasikan dengan ASIC di satu chip</li>
    <li>Perbandingan kepadatan daya akustik dan <em>trade-off</em> terhadap PZT tradisional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan bias DC $V_{\text{DC}}$ ($\mathrm{V}$), ketebalan film tipis aktif $t_f$ ($\mu\mathrm{m}$), dan frekuensi kerja $f_0$ ($\mathrm{MHz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan komparasi desain: (1) pilih PZT/PMN-PT konvensional ketika sensitivitas SNR ekstrem dan daya penetrasi dalam diperlukan; (2) pilih CMUT/PMUT ketika miniaturisasi <em>array</em> 2D, lebar pita sangat lebar, dan integrasi elektronik CMOS menjadi syarat utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada perangkat <em>point-of-care ultrasound</em> (POCUS) genggam yang menggunakan <em>array</em> CMUT, lebar pita pecahan dapat melampaui $100\%$ sehingga satu probe cukup menggantikan dua hingga tiga frekuensi probe PZT tradisional, meski membutuhkan manajemen tegangan bias DC hingga $60\text{–}100\ \mathrm{V}$. Latihan: Jelaskan mengapa penambahan skandium ($\mathrm{Sc}$) ke dalam film tipis $\mathrm{AlN}$ ($\mathrm{Sc_x Al_{1-x} N}$) sangat penting untuk meningkatkan efisiensi PMUT.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas resep etsa kimia mikromesin silikon (DRIE) atau desain penguat <em>transimpedance</em> (TIA) ASIC.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi jembatan menuju teknologi resonator RF film tipis AlN pada Bab 16. Sumber kunci: Qiu, Y., et al. (2015), Sensors 15(4), 8020–8041; Oralkan, Ö., et al. (2002), IEEE Trans. Ultrason. Ferroelectr. Freq. Control 49(11), 1596–1610.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan PMUT berbasis AlN dengan probe PZT daya tinggi; PMUT lebih unggul untuk sensor jarak pendek/biometrik sidik jari ultrasonik dan probe <em>array</em> 2D berintegrasi rapat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Filter Frekuensi RF (SAW/BAW) dan Osilator Kuarsa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aplikasi frekuensi presisi piezoelektrik berrugi rendah, mulai dari osilator kuarsa potong AT sebagai detak jantung elektronik digital hingga filter gelombang akustik permukaan (SAW) dan massal (BAW/FBAR) pada komunikasi nirkabel modern.</p>
  <details>
  <summary><h3>A. Kuarsa Potong AT (AT-Cut Quartz): Koefisien Suhu Nol dan Stabilitas Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa orientasi potongan kristal kuarsa ($\alpha$-$\mathrm{SiO_2}$) pada sudut $35^\circ 15'$ menghasilkan kurva suhu kubik datar di sekitar suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pergeseran frekuensi dalam satuan $\mathrm{ppm}$ dan membedakan stabilitas osilator XO, TCXO, serta OCXO.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode getaran <em>thickness-shear</em> pada kuarsa potong AT ($\theta \approx 35^\circ 15'$ dari sumbu-$z$)</li>
    <li>Karakteristik suhu kubik: $\Delta f / f_0 \approx a_1 (T - T_0) + a_2 (T - T_0)^2 + a_3 (T - T_0)^3$ dengan koefisien linier mendekati nol di $25^\circ\mathrm{C}$</li>
    <li>Faktor kualitas luar biasa tinggi ($Q_m \approx 10^4\text{–}10^6$) berkat ketidakadaan dinding domain</li>
    <li>Perbandingan osilator terkompensasi: XO ($\pm 20\text{–}50\ \mathrm{ppm}$), TCXO ($\pm 0{,}5\ \mathrm{ppm}$), dan OCXO ($\pm 0{,}01\ \mathrm{ppm}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran frekuensi relatif $\Delta f / f_0$ ($\mathrm{ppm}$), suhu titik balik $T_0$ ($^\circ\mathrm{C}$), dan konstanta frekuensi ketebalan $N_{\text{AT}} \approx 1.661\ \mathrm{kHz\cdot mm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dimensi dan stabilitas kuarsa: (1) tentukan ketebalan pelat $t = N_{\text{AT}} / f_0$; (2) konversikan batas toleransi frekuensi dalam $\mathrm{ppm}$ menjadi $\Delta f = f_0 \times (\mathrm{ppm} \times 10^{-6})$; (3) pilih topologi TCXO atau OCXO bila anggaran waktu aplikasi menuntut galat $&lt;1\ \mathrm{s}$ per bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Resonator kuarsa potong AT fundamental $f_0 = 20{,}0\ \mathrm{MHz}$ memiliki ketebalan $t = 1{,}661 / 20{,}0 \approx 83{,}1\ \mu\mathrm{m}$. Jika sebuah XO memiliki stabilitas $\pm 25\ \mathrm{ppm}$, maka pergeseran frekuensi maksimumnya adalah $\pm 20\times 10^6 \times 25 \times 10^{-6} = \pm 500\ \mathrm{Hz}$. Dalam sistem jam dinding selama 1 hari ($86.400\ \mathrm{s}$), galat $25\ \mathrm{ppm}$ setara penyimpangan maksimum $2{,}16\ \mathrm{s/hari}$. Latihan: Hitung ketebalan pelat kuarsa potong AT untuk frekuensi fundamental $40\ \mathrm{MHz}$ dan jelaskan mengapa frekuensi di atas $50\ \mathrm{MHz}$ biasanya memakai mode <em>overtone</em> ke-3 atau ke-5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian listrik osilator Pierce atau Colpitts berbasis transistor secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan model BVD ber-$Q$ tinggi (Bab 11) dan sifat non-ferroelektrik kuarsa (Bab 10) ke sistem referensi waktu modern. Sumber kunci: Vig, J. R. (1999), Quartz Crystal Resonators and Oscillators (US Army Communications-Electronics Command); ANSI/IEEE Std 176-1987.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kuarsa jam tangan ($32{,}768\ \mathrm{kHz}$) menggunakan potongan AT mode ketebalan; kristal $32{,}768\ \mathrm{kHz}$ berbentuk garpu tala (<em>tuning fork</em>) potong XY yang bergetar lentur.</p>
  </details>
  <details>
  <summary><h3>B. Transduser Interdigital (IDT) dan Filter Gelombang Akustik Permukaan (SAW)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana elektroda logam berbentuk sisir (<em>interdigital transducer</em>) pada substrat $\mathrm{LiNbO_3}$ atau $\mathrm{LiTaO_3}$ membangkitkan gelombang Rayleigh permukaan untuk menyaring frekuensi RF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi pusat filter SAW dari jarak periodik jari elektroda IDT dan memahami batas frekuensi atas litografi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri IDT: lebar jari $w$ dan jarak periodik $\lambda_{\text{SAW}} = 4 w$ (untuk rasio metalisasi $50\%$)</li>
    <li>Hubungan frekuensi pusat: $f_0 = v_{\text{SAW}} / \lambda_{\text{SAW}}$</li>
    <li>Keunggulan kecepatan gelombang akustik ($\sim 3.500\text{–}4.000\ \mathrm{m\ s^{-1}}$) yang lima orde lebih lambat dari cahaya sehingga memperkecil ukuran filter $10^5$ kali</li>
    <li>Pemilihan substrat: kuarsa ST (stabil suhu), $\mathrm{LiTaO_3}$ ($k^2 \approx 5\%$, <em>duplexer</em> ponsel), dan $\mathrm{LiNbO_3}$ (pita lebar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan gelombang permukaan $v_{\text{SAW}}$ ($\mathrm{m\ s^{-1}}$), periode IDT $\lambda_{\text{SAW}}$ ($\mu\mathrm{m}$), dan lebar jari elektroda $w$ ($\mu\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dimensi dasar filter SAW: (1) peroleh $v_{\text{SAW}}$ untuk arah potong kristal tertentu; (2) hitung $\lambda_{\text{SAW}} = v_{\text{SAW}} / f_0$; (3) hitung lebar jari minimum $w = \lambda_{\text{SAW}} / 4$ guna mengevaluasi batas kemampuan fotolitografi dan ketahanan daya RF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Filter SAW pada substrat $\mathrm{LiTaO_3}$ ($v_{\text{SAW}} = 4.000\ \mathrm{m\ s^{-1}}$) yang dirancang pada frekuensi $f_0 = 2{,}0\ \mathrm{GHz}$ memerlukan panjang gelombang $\lambda_{\text{SAW}} = 4.000 / (2{,}0 \times 10^9) = 2{,}0\ \mu\mathrm{m}$, sehingga lebar jari logamnya hanya $w = 0{,}50\ \mu\mathrm{m}$. Pada $5{,}0\ \mathrm{GHz}$, $w$ turun menjadi $0{,}20\ \mu\mathrm{m}$ sehingga rawan putus akibat pemanasan daya RF (<em>electromigration</em>). Latihan: Hitung lebar jari IDT untuk filter $900\ \mathrm{MHz}$ pada substrat $\mathrm{LiNbO_3}$ ($v_{\text{SAW}} = 3.980\ \mathrm{m\ s^{-1}}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik <em>apodization</em> bobot jari IDT untuk menekan <em>sidelobe</em> fungsi transfer filter.</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan langsung terhadap arsitektur gelombang massal (BAW/FBAR) di Subbab 16C. Sumber kunci: Morgan, D. (2007), Surface Acoustic Wave Filters (2nd ed., Academic Press); Hashimoto, K.-y. (2009), RF Bulk Acoustic Wave Filters for Communications (Artech House).</p>
  <h4>Kesalahan umum</h4><p>Mencoba merancang filter SAW biasa untuk pita komunikasi $5\text{–}6\ \mathrm{GHz}$ berdaya tinggi; penyempitan jari logam menurunkan daya tahan elektromigrasi dan menaikkan rugi resistif secara tajam.</p>
  </details>
  <details>
  <summary><h3>C. Filter Gelombang Akustik Massal: FBAR dan SMR Berbasis Film Tipis AlN/ScAlN</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi batas frekuensi dan daya filter SAW dengan mengurung gelombang akustik longitudinal di dalam film tipis piezoelektrik $\mathrm{AlN}$ yang diisolasi dari substrat silikon oleh rongga udara atau cermin Bragg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan arsitektur FBAR (rongga udara) dan SMR (reflektor Bragg) serta menghitung ketebalan film $\mathrm{AlN}$ pada pita frekuensi GHz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur <em>Film Bulk Acoustic Resonator</em> (FBAR): film $\mathrm{AlN}$ ($t \approx 0{,}5\text{–}2\ \mu\mathrm{m}$) di atas rongga udara teretsa</li>
    <li>Arsitektur <em>Solidly Mounted Resonator</em> (SMR): isolasi menggunakan tumpukan lapisan reflektor Bragg $\lambda/4$ bergantian (tinggi/rendah $Z$, mis. $\mathrm{W}$ dan $\mathrm{SiO_2}$)</li>
    <li>Penggunaan elektroda molibdenum (Mo) atau ruthenium (Ru) berimpedansi tinggi dan rugi rendah</li>
    <li>Keunggulan atas SAW pada pita $&gt;2\ \mathrm{GHz}$: $Q$ tinggi ($&gt;2.000$), daya tahan lebih tinggi, dan kompatibel penuh proses CMOS</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan film aktif $t_{\text{AlN}}$ ($\mu\mathrm{m}$), kecepatan longitudinal $\mathrm{AlN}$ $v_L \approx 11.000\ \mathrm{m\ s^{-1}}$, dan lebar pita fraksional <em>ladder filter</em> ($\Delta f / f_0 \approx 0{,}4 k_{\text{eff}}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dimensi dasar resonator FBAR: (1) estimasi ketebalan awal film piezoelektrik $t \approx v_L / (2 f_0)$ (dikoreksi terhadap <em>mass loading</em> elektroda Mo); (2) pastikan $k_{\text{eff}}^2$ memadai untuk lebar pita saluran RF yang diinginkan — jika kurang, lakukan doping $\mathrm{Sc}$ ke dalam $\mathrm{AlN}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Resonator FBAR $\mathrm{AlN}$ murni ($v_L = 11.000\ \mathrm{m\ s^{-1}}$) untuk pita Wi-Fi/5G $f_0 = 2{,}45\ \mathrm{GHz}$ membutuhkan ketebalan film efektif mendekati $t = 11.000 / (2 \times 2{,}45 \times 10^9) \approx 2{,}24\ \mu\mathrm{m}$ (ketebalan aktual $\mathrm{AlN}$ sedikit lebih tipis, sekitar $1{,}2\text{–}1{,}5\ \mu\mathrm{m}$, akibat beban massa elektroda logam di kedua sisi). Latihan: Bandingkan ketebalan film $\mathrm{AlN}$ murni yang diperlukan pada $5{,}5\ \mathrm{GHz}$ dibanding pada $2{,}45\ \mathrm{GHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis parameter $S$ dalam desain topologi <em>ladder filter</em> (<em>series/shunt resonators</em>) RF.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan evolusi praktis dari model BVD satu dimensi (Bab 11) menuju komponen penyaring nirkabel ponsel pintar modern. Sumber kunci: Ruby, R. (2007), IEEE Ultrason. Symp. Proc., 1029–1040; Hashimoto, K.-y. (2009).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh rongga udara FBAR sama kokohnya secara termal dengan SMR; SMR lebih mudah membuang panas ke substrat silikon meski berisiko kebocoran energi ke gelombang geser.</p>
  </details>
  <details>
  <summary><h3>D. Topologi Filter Ladder dan Evaluasi Insertion Loss vs Selektivitas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perpaduan resonator seri dan paralel yang memiliki sedikit pergeseran frekuensi ($f_{s,\text{series}} \approx f_{p,\text{shunt}}$) menciptakan pita lolos tajam dengan redaman pita henti tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi resonansi relatif antara cabang seri dan paralel serta membaca trade-off lebar pita terhadap redaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip filter <em>ladder</em>: resonator seri memiliki $f_s$ di pusat pita lolos, sedangkan resonator paralel (<em>shunt</em>) memiliki $f_p$ di pusat pita lolos</li>
    <li>Penggunaan lapisan <em>mass-loading</em> tipis untuk menurunkan frekuensi resonator <em>shunt</em> sebesar $\sim 2\text{–}4\%$</li>
    <li>Ketergantungan <em>insertion loss</em> pada $Q$ resonator dan lebar pita pada $k_{\text{eff}}^2$</li>
    <li>Evaluasi <em>out-of-band rejection</em> sebagai fungsi rasio kapasitansi $C_{\text{shunt}} / C_{\text{series}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rugi penyisipan (<em>insertion loss</em>) $IL$ ($\mathrm{dB}$), peredaman pita henti (<em>rejection</em>) ($\mathrm{dB}$), serta rasio kapasitansi cabang $C_p / C_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi desain filter <em>ladder</em>: (1) atur $f_{p,\text{shunt}} \approx f_{s,\text{series}} = f_0$; (2) perhatikan bahwa menaikkan jumlah tingkat ($N$-stage) memperbaiki penolakan pita henti namun menaikkan <em>insertion loss</em>; (3) pastikan selisih frekuensi antara takik bawah ($f_{s,\text{shunt}}$) dan takik atas ($f_{p,\text{series}}$) sesuai spesifikasi kanal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah resonator FBAR dengan $k_{\text{eff}}^2 = 6{,}5\%$ ($\mathrm{AlN}$ murni) memberikan jarak $(f_p - f_s)/f_s \approx 2{,}8\%$, sehingga cocok untuk kanal pita sempit seperti PCS $1{,}9\ \mathrm{GHz}$ (lebar pita $60\ \mathrm{MHz}$, atau $\sim 3{,}1\%$). Untuk pita lebar 5G n77/n79 ($&gt;10\%$ fraksional), dibutuhkan doping tinggi $\mathrm{Sc}_{0{,}3}\mathrm{Al}_{0{,}7}\mathrm{N}$ atau $\mathrm{LiNbO_3}$ film tipis yang memiliki $k_{\text{eff}}^2 &gt; 15\%$. Latihan: Jelaskan bagaimana perubahan suhu yang menggeser kedua cabang seragam tetap mempertahankan bentuk pita lolos filter <em>ladder</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik sintesis filter elektromagnetik <em>coupled-line</em> atau <em>cavity filter</em>.</p>
  <h4>Keterkaitan</h4><p>Menutup integrasi perangkat frekuensi tinggi SAW/BAW dengan menghubungkan $k_{\text{eff}}^2$ (Bab 11) langsung pada spesifikasi bandwidth komunikasi nirkabel. Sumber kunci: Hashimoto, K.-y. (2009); Ruby, R. (2007).</p>
  <h4>Kesalahan umum</h4><p>Mencoba membentuk filter <em>ladder</em> pita lebar hanya dengan menambah tingkat resonator pada bahan ber-$k_{\text{eff}}^2$ rendah; lebar pita maksimum secara fisik dikunci oleh jarak $f_p - f_s$.</p>
  </details>
  <details>
  <summary><h3>E. Tren Kompensasi Suhu dan Integrasi Heterogen Filter 5G/6G</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji strategi kompensasi <em>Temperature Coefficient of Frequency</em> (TCF) memakai lapisan $\mathrm{SiO_2}$ bernilai positif serta pemanfaatan film tipis feroelektrik tertransfer (<em>XBAR/I.H.P. SAW</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ketebalan lapisan kompensator $\mathrm{SiO_2}$ secara kualitatif dan membandingkan TCF AlN terhadap $\mathrm{LiTaO_3}$ dan kuarsa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi koefisien suhu frekuensi: $\mathrm{TCF} = (1/f_0)(df_0/dT)$ (dalam $\mathrm{ppm/K}$)</li>
    <li>Penggunaan lapisan $\mathrm{SiO_2}$ amorf ($\mathrm{TCF} &gt; 0$, $+85\ \mathrm{ppm/K}$) untuk menetralkan $\mathrm{TCF}$ negatif $\mathrm{AlN}$ ($-25\ \mathrm{ppm/K}$) dan $\mathrm{LiTaO_3}$ ($-40\ \mathrm{ppm/K}$)</li>
    <li>Teknologi <em>Incredible High-Performance</em> (I.H.P.) SAW yang menggabungkan film tipis $\mathrm{LiTaO_3}$ di atas substrat silikon berkonduktivitas termal tinggi</li>
    <li>Tantangan frekuensi milimeter-bawah ($6\text{–}15\ \mathrm{GHz}$) pada perangkat seluler generasi berikutnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Koefisien suhu frekuensi $\mathrm{TCF}$ ($\mathrm{ppm\ K^{-1}}$) dan konduktivitas termal substrat $\kappa$ ($\mathrm{W\ m^{-1}\ K^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang kompensasi termal sederhana: (1) pastikan bahan kompensator memiliki tanda $\mathrm{TCF}$ berlawanan terhadap bahan piezoelektrik utama; (2) seimbangkan fraksi ketebalan $\mathrm{SiO_2}$ agar $\mathrm{TCF}$ mendekati nol tanpa menjatuhkan $k_{\text{eff}}^2$ terlalu dalam akibat energi akustik berpindah ke lapisan pasif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada resonator $\mathrm{AlN}$ ber-$\mathrm{TCF} = -25\ \mathrm{ppm\ K^{-1}}$, rentang suhu $-40^\circ\mathrm{C}$ hingga $+85^\circ\mathrm{C}$ ($\Delta T = 125\ \mathrm{K}$) menggeser frekuensi sebesar $3.125\ \mathrm{ppm}$ ($\sim 7{,}7\ \mathrm{MHz}$ pada $2{,}45\ \mathrm{GHz}$). Penambahan lapisan tipis $\mathrm{SiO_2}$ berhasil menekan $\mathrm{TCF}$ mendekati $0\ \mathrm{ppm\ K^{-1}}$ namun mengurangi $k_{\text{eff}}^2$ sebesar $\sim 10\text{–}20\%$. Latihan: Jelaskan mengapa penempelan film $\mathrm{LiTaO_3}$ ke substrat silikon (I.H.P. SAW) memperbaiki pembuangan panas filter dibanding wafer $\mathrm{LiTaO_3}$ tebal biasa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik <em>smart-cut</em> implantasi ion hidrogen untuk pemisahan film tipis kristal tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 16 ke arah rekayasa skala mikro dan pemanenan energi berbasis film tipis di Bab 17–18. Sumber kunci: Takai, T., et al. (2017), IEEE Trans. Ultrason. Ferroelectr. Freq. Control 64(9), 1386–1396.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan $k_{\text{eff}}^2$ saat menebalkan lapisan $\mathrm{SiO_2}$ kompensasi suhu; setiap tambahan lapisan pasif menyimpan energi elastis yang tidak lagi terkopel ke medan listrik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Pemanenan Energi Piezoelektrik (Energy Harvesting)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konversi getaran mekanik ambient menjadi daya listrik mandiri untuk simpul sensor nirkabel (IoT), mencakup pemodelan daya listrik maksimum balok kantilever, pencocokan impedansi beban resistif, dan rangkaian penyearah berdaya rugi sangat rendah.</p>
  <details>
  <summary><h3>A. Sumber Getaran Lingkungan dan Arsitektur Balok Kantilever Bermassa Ujung</h3></summary>
  <p><strong>Catatan:</strong> Memetakan spektrum frekuensi dan percepatan getaran nyata (mesin industri, jembatan, langkah kaki) serta merancang frekuensi resonansi balok kantilever bermassa ujung (<em>tip mass</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi resonansi dasar kantilever bimodal serta menjelaskan mengapa sistem non-resonan jauh kurang efisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik sumber getaran ambient: pompa/motor ($50/60/100/120\ \mathrm{Hz}$, $0{,}2\text{–}2\ g$), jembatan ($1\text{–}10\ \mathrm{Hz}$), langkah manusia ($1\text{–}3\ \mathrm{Hz}$)</li>
    <li>Penggunaan massa ujung (<em>proof mass</em>) untuk menurunkan frekuensi resonansi balok silikon/logam agar cocok dengan getaran lingkungan rendah</li>
    <li>Arsitektur <em>unimorph</em> dan <em>bimorph</em> dalam mode lentur $d_{31}$</li>
    <li>Sensitivitas tajam keluaran daya terhadap ketidaksesuaian frekuensi (<em>frequency mismatch</em>): daya anjlok saat $\omega \neq \omega_n$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Percepatan dasar $a_0$ ($\mathrm{m\ s^{-2}}$ atau $g$), massa ujung $M_t$ ($\mathrm{g}$), kekakuan lentur balok $k$ ($\mathrm{N\ m^{-1}}$), dan frekuensi resonansi alami $f_n = \frac{1}{2\pi}\sqrt{k / m_{\text{eff}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang titik resonansi pemanen: (1) ukur spektrum FFT getaran sumber untuk menetapkan frekuensi dominan $f_{\text{dom}}$; (2) sesuaikan panjang balok dan massa ujung sehingga $f_n = f_{\text{dom}}$; (3) perhitungkan batas tegangan lentur maksimum agar lapisan keramik PZT tidak patah pada eksitasi kejut puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah balok kantilever pemanen energi berdimensi mikro memiliki kekakuan efektif $k = 180\ \mathrm{N\ m^{-1}}$ dan massa ujung $M_t = 4{,}5\ \mathrm{g}$ ($m_{\text{eff}} \approx 4{,}56\ \mathrm{g}$). Frekuensi resonansi dasarnya adalah $f_n = \frac{1}{2\pi}\sqrt{180 / 0{,}00456} \approx 31{,}6\ \mathrm{Hz}$. Untuk menargetkan getaran harmonik jala-jala $100\ \mathrm{Hz}$, kekakuan harus dinaikkan sekitar $10$ kali lipat atau massa ujung dikurangi menjadi $\sim 0{,}45\ \mathrm{g}$. Latihan: Jelaskan mengapa perangkat pemanen ber-Q mekanik terlalu tinggi ($Q_m = 200$) berisiko gagal saat frekuensi putaran mesin bergeser hanya $2\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan diferensial balok Euler–Bernoulli secara penuh dengan distribusi regangan sepanjang sumbu-$x$.</p>
  <h4>Keterkaitan</h4><p>Menjembatani struktur <em>bimorph</em> (Bab 14) dengan optimasi pencocokan beban dan konversi AC–DC di Subbab 17B–17D. Sumber kunci: Roundy, S., Wright, P. K., &amp; Rabaey, J. (2003), Comput. Commun. 26(11), 1131–1144.</p>
  <h4>Kesalahan umum</h4><p>Mengeklaim daya puncak keluaran pemanen energi dari datasheet tanpa menyebutkan nilai percepatan ($g$) dan frekuensi eksitasi; daya mekanik yang tersedia sebanding dengan $a_0^2 / \omega_n$.</p>
  </details>
  <details>
  <summary><h3>B. Model Daya Keluaran Maksimum dan Pencocokan Impedansi Beban</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas atas daya terpanen berdasarkan teori redaman mekanik dan listrik, serta menghitung nilai beban resistif optimal $R_{\text{opt}}$ pada pendekatan sumber arus paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung beban resistif optimal $R_{\text{opt}} \approx 1/(\omega C_p)$ dan daya keluaran pada sistem terkopel lemah maupun kuat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan sistem terkopel lemah: sumber arus $I_p(t)$ paralel dengan kapasitansi terjepit $C_p$ dan beban $R_L$</li>
    <li>Rumus hambatan beban optimal: $R_{\text{opt}} = 1 / (\omega_n C_p)$ (untuk kopling lemah, memaksimalkan daya $P = \frac{1}{2} I_p^2 R_L / (1 + (\omega C_p R_L)^2)$)</li>
    <li>Batas daya puncak Williams–Yates ketika redaman listrik sama dengan redaman mekanik ($\zeta_e = \zeta_m$): $P_{\max} = m a_0^2 / (8 \omega_n \zeta_m)$</li>
    <li>Pergeseran frekuensi optimum dan puncak daya ganda pada sistem berkopling sangat kuat ($k_{\text{eff}}^2 Q_m \gg 1$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi internal pemanen $C_p$ ($\mathrm{nF}$), arus hubung singkat puncak $I_p$ ($\mu\mathrm{A}$), rasio redaman mekanik $\zeta_m$, dan resistansi beban optimal $R_{\text{opt}}$ ($\mathrm{k\Omega}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung estimasi daya: (1) ukur $C_p$ dan $I_p$ pada frekuensi resonansi; (2) hitung $R_{\text{opt}} = 1 / (2\pi f_n C_p)$; (3) hitung daya optimal pendekatan lemah $P_{\text{opt}} = I_p^2 / (4 \omega_n C_p)$; (4) bandingkan terhadap batas teoretis Williams–Yates sebagai uji kewajaran energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemanen PZT bekerja pada $f_n = 100\ \mathrm{Hz}$ memiliki $C_p = 40\ \mathrm{nF}$ dan menghasilkan arus puncak $I_p = 50\ \mu\mathrm{A}$. Impedansi beban resistif optimalnya adalah $R_{\text{opt}} = 1 / [2\pi(100)(40\times 10^{-9})] \approx 39{,}8\ \mathrm{k\Omega}$. Pada beban tersebut, daya rata-rata yang ditransfer adalah $P_{\text{opt}} = (50\times 10^{-6})^2 \times 39.800 / 4 \approx 24{,}9\ \mu\mathrm{W}$. Latihan: Hitung batas daya mekanik Williams–Yates bila $m = 5\ \mathrm{g}$, $a_0 = 2\ \mathrm{m\ s^{-2}}$, $f_n = 100\ \mathrm{Hz}$, dan $\zeta_m = 0{,}02$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan matriks solusi harmonik sistem terkopel penuh (Erturk &amp; Inman) untuk pita frekuensi kontinu.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali faktor <em>figure of merit</em> $d_{33} g_{33}$ (Bab 10) dengan ekstraksi energi aktual ke beban listrik. Sumber kunci: Erturk, A., &amp; Inman, D. J. (2011), Piezoelectric Energy Harvesting (Wiley); Williams, C. B., &amp; Yates, R. B. (1996), Sens. Actuators A 52, 8–11.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pemanen piezoelektrik langsung ke beban resistansi rendah (misalnya LED atau resistor $100\ \Omega$); ketidaksesuaian ekstrem terhadap $R_{\text{opt}}$ puluhan $\mathrm{k\Omega}$ membuat daya jatuh mendekati nol.</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian Penyearah (Standard Energy Harvesting) dan Teknik SSHI</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi rugi tegangan maju dioda (<em>diode drop</em>) dan efek pengosongan kapasitansi internal $C_p$ setiap setengah siklus menggunakan teknik pembalikan muatan sinkron (<em>SSHI</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efisiensi penyearah jembatan standar (SEH) terhadap skema <em>Synchronized Switch Harvesting on Inductor</em> (SSHI).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan penyearah jembatan standar (SEH): tegangan puncak harus melebihi $V_{\text{DC}} + 2 V_d$; hilangnya sebagian muatan untuk membalik polaritas $C_p$</li>
    <li>Rumus daya maksimum SEH: $P_{\text{SEH,max}} = f_n I_p^2 / (2 C_p \omega_n^2)$ pada $V_{\text{DC}} = I_p / (2 \omega_n C_p)$</li>
    <li>Prinsip SSHI paralel/seri: menutup sakelar induktor sesaat tepat di puncak simpangan mekanik untuk membalik tegangan $C_p$ secara resonan dengan faktor kualitas $Q_I$</li>
    <li>Potensi peningkatan daya terpanen hingga $3\text{–}8$ kali lipat dibanding SEH pada sistem berkopling lemah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan maju dioda $V_d$ ($\mathrm{V}$), tegangan penyimpanan DC $V_{\text{DC}}$ ($\mathrm{V}$), dan faktor efisiensi pembalikan tegangan $\gamma = -\exp(-\pi / (2 Q_I))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang antarmuka penyearah: (1) jika $V_{\text{oc}} &lt; 2\ \mathrm{V}$, gunakan dioda Schottky ber-$V_d$ rendah atau penyearah aktif berbasis MOSFET; (2) untuk efisiensi tinggi dari getaran lemah, gunakan IC khusus manajemen daya piezo berbasis SSHI atau SECE (<em>Synchronous Electric Charge Extraction</em>) agar tak bergantung pada nilai $R_{\text{load}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemanen Subbab 17B ($f_n = 100\ \mathrm{Hz}$, $C_p = 40\ \mathrm{nF}$, $I_p = 50\ \mu\mathrm{A}$), tegangan rangkaian terbuka puncaknya $V_{\text{oc}} = I_p / (\omega_n C_p) \approx 1{,}99\ \mathrm{V}$. Jika menggunakan jembatan dioda silikon standar ($2 V_d \approx 1{,}4\ \mathrm{V}$), sebagian besar tegangan langsung terbuang. Mengganti dengan dioda Schottky ($2 V_d \approx 0{,}4\ \mathrm{V}$) atau penyearah aktif MOSFET mutlak diperlukan agar daya dapat diekstrak ke kapasitor penyimpanan $3{,}3\ \mathrm{V}$. Latihan: Jelaskan mengapa proses pembalikan cepat melalui induktor kecil pada SSHI tidak menyedot energi langsung dari getaran mekanik secara drastis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak transistor IC <em>cold-start</em> tegangan ultra-rendah ($&lt;0{,}2\ \mathrm{V}$).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana elektronika daya skala mikro mengatasi sifat kapasitif murni keramik piezoelektrik. Sumber kunci: Guyomar, D., et al. (2005), IEEE Trans. Ultrason. Ferroelectr. Freq. Control 52(4), 584–595.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jembatan dioda penyearah 1N4007 biasa ($V_d \approx 0{,}7\ \mathrm{V}$, arus bocor tinggi) pada pemanen mikrowatt; seluruh daya terpanen habis terdisipasi sebagai panas di persimpangan p–n.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Pemanenan Pita Lebar (Broadband): Bistabilitas dan Penyetelan Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kelemahan terbesar pemanen linier ber-Q tinggi (pita kerja sangat sempit) melalui sistem mekanik non-linier pegas magnetik atau <em>array</em> kantilever multi-frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan strategi <em>array</em> multi-kantilever, pembatasan mekanis (<em>frequency up-conversion</em>), dan osilator bistabil Duffing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi <em>array</em> beberapa kantilever berbeda panjang untuk menutupi beberapa puncak frekuensi sekaligus</li>
    <li>Konversi naik frekuensi (<em>frequency up-conversion</em>): memetik balok berfrekuensi tinggi menggunakan benturan mekanis berfrekuensi sangat rendah (cocok untuk gerak manusia $1\ \mathrm{Hz}$)</li>
    <li>Osilator bistabil (potensial sumur ganda <em>Duffing</em>) menggunakan magnet tolak-menolak guna merentangkan kurva respons frekuensi</li>
    <li>Kompromi ukuran, keandalan kelelahan impak, dan kepadatan daya rata-rata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita daya setengah ($\Delta f_{3\mathrm{dB}}$), rasio redaman, dan potensi elastis non-linier $U(x) = -\frac{1}{2} a x^2 + \frac{1}{4} b x^4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pendekatan pita lebar: (1) jika frekuensi sumber stabil (motor listrik), pakai resonator tunggal; (2) jika frekuensi bergeser lambat dalam kisaran $\pm 20\%$, pakai <em>array</em> 3–5 balok atau bistabilitas; (3) jika sumber berupa hentakan lambat $&lt;5\ \mathrm{Hz}$, gunakan <em>frequency up-conversion</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemanen alas sepatu memanfaatkan langkah kaki $f \approx 1\ \mathrm{Hz}$ dengan pemicu mekanis yang membengkokkan lalu melepaskan strip PZT berfrekuensi alami $150\ \mathrm{Hz}$. Setiap langkah menghasilkan pulsa getaran bebas teredam $150\ \mathrm{Hz}$ yang jauh lebih efisien dikonversi ke listrik dibanding pembengkokan kuasi-statis $1\ \mathrm{Hz}$. Latihan: Jelaskan mengapa pada osilator bistabil magnetik terdapat ambang percepatan minimum sebelum sistem sanggup melompat antar-sumur potensial.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan analisis kestabilan Lyapunov atau peta Poincaré chaos mekanik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas desain pemanen linier di Subbab 17A–17B. Sumber kunci: Harne, R. L., &amp; Wang, K. W. (2013), Smart Mater. Struct. 22, 023001; Erturk, A., &amp; Inman, D. J. (2011).</p>
  <h4>Kesalahan umum</h4><p>Menganggap osilator bistabil selalu menghasilkan daya lebih besar daripada pemanen linier; pada amplitudo getaran sangat lemah (di bawah ambang lompatan), sistem justru terjebak dalam satu sumur potensial dengan simpangan kecil.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran Energi Sistem IoT Mandiri dan Evaluasi Siklus Hidup</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keluaran mikrowatt pemanen piezoelektrik dengan kapasitas superkapasitor, siklus tidur/bangun mikrokontroler nirkabel, serta keandalan kelelahan material dalam jangka waktu tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu pengisian awal (<em>startup time</em>) dan interval transmisi paket data maksimum berdasarkan daya rata-rata terpanen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi tersimpan pada kapasitor/superkapasitor: $E = \frac{1}{2} C_{\text{stor}} (V_{\max}^2 - V_{\min}^2)$</li>
    <li>Keseimbangan daya: $P_{\text{harvest}} \ge P_{\text{sleep}} + E_{\text{tx}} / T_{\text{interval}}$</li>
    <li>Peran kelelahan siklik PZT (pada $100\ \mathrm{Hz}$, $1$ tahun operasi kontinu = $3{,}15 \times 10^9$ siklus!)</li>
    <li>Penggunaan komposit fleksibel (MFC/PVDF) untuk ketahanan regangan besar dalam jangka panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi penyimpan $C_{\text{stor}}$ ($\mu\mathrm{F}$ atau $\mathrm{mF}$), daya tidur $P_{\text{sleep}}$ ($\mu\mathrm{W}$), energi satu kali kirim paket radio $E_{\text{tx}}$ ($\mu\mathrm{J}$), dan periode kirim $T_{\text{interval}}$ ($\mathrm{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit anggaran energi: (1) pastikan arus bocor superkapasitor jauh lebih kecil dari $P_{\text{harvest}} / V_{\text{DC}}$; (2) hitung energi bersih per siklus kerja $E_{\text{net}} = (P_{\text{harvest}} - P_{\text{sleep}}) T_{\text{interval}}$; (3) pastikan $E_{\text{net}} &gt; E_{\text{tx}}$ dengan faktor keamanan $2\times$ dan periksa batas regangan siklik agar bertahan $&gt;10^9$ siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemanen menghasilkan daya rata-rata $P_{\text{harvest}} = 40\ \mu\mathrm{W}$ setelah penyearah. Sensor nirkabel BLE mengonsumsi daya tidur $P_{\text{sleep}} = 5\ \mu\mathrm{W}$ dan energi per pengiriman paket $E_{\text{tx}} = 350\ \mu\mathrm{J}$. Daya surplusnya adalah $35\ \mu\mathrm{W}$, sehingga interval pengiriman data tercepat yang berkelanjutan adalah $T_{\text{interval}} = 350\ \mu\mathrm{J} / 35\ \mu\mathrm{W} = 10\ \mathrm{s}$. Latihan: Hitung berapa lama waktu pengisian awal kapasitor $C_{\text{stor}} = 470\ \mu\mathrm{F}$ dari $0\ \mathrm{V}$ hingga $3{,}3\ \mathrm{V}$ dengan daya masuk rata-rata $40\ \mu\mathrm{W}$ (asumsi tanpa beban selama pengisian).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol komunikasi BLE/LoRaWAN atau teknologi pemanen energi hibrida (surya/termoelektrik).</p>
  <h4>Keterkaitan</h4><p>Menutup bab pemanen energi (Bab 17) dengan menggabungkan pertimbangan kelelahan siklik (Bab 12) dan elektronika daya mikro. Sumber kunci: Roundy, S., et al. (2003); Erturk, A., &amp; Inman, D. J. (2011).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jumlah siklus getaran ekstrem pada umur perangkat; pada frekuensi kerja $100\ \mathrm{Hz}$, desain keramik yang tidak memperhitungkan batas kelelahan dapat patah sebelum setahun beroperasi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Memori Ferroelektrik Modern (FeRAM, FeFET, dan HfO₂)</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengembalikan bahasan ke gagasan inti buku: <em>bahan dengan memori</em>. Fokus diberikan pada mekanisme penyimpanan bit non-volatil berbasis pembalikan polarisasi $P_r$, transisi dari perovskit PZT ke oksida hafnium ($\mathrm{HfO_2}$) yang kompatibel CMOS, serta prospek komputasi neuromorfik.</p>
  <details>
  <summary><h3>A. Sel Memori FeRAM 1T-1C: Pembacaan Destruktif dan Pulsa Write-Back</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana keadaan polarisasi remanen ($+P_r$ dan $-P_r$) disimpan sebagai bit logika '0' dan '1' pada kapasitor ferroelektrik dan mengapa pembacaan arus membalik bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan muatan pembalikan ($Q_{\text{sw}}$) dari muatan non-pembalikan ($Q_{\text{ns}}$) serta menghitung tegangan selisih pada <em>bitline</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur sel 1T-1C (mirip DRAM, tetapi kapasitor dielektrik diganti kapasitor ferroelektrik)</li>
    <li>Pengkodean biner melalui dua keadaan stabil: $+P_r$ dan $-P_r$ pada $E = 0$</li>
    <li>Mekanisme pembacaan destruktif (<em>destructive readout</em>): penerapan pulsa medan baca $+V_{\text{read}}$ pada <em>plateline</em></li>
    <li>Keharusan siklus tulis balik otomatis (<em>restore/write-back</em>) setiap kali data dibaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Muatan pembalikan $Q_{\text{sw}} = 2 P_r A + C_{\text{lin}} V$, muatan non-pembalikan $Q_{\text{ns}} = C_{\text{lin}} V$, kapasitansi <em>bitline</em> $C_{\text{BL}}$ ($\mathrm{fF}$), dan jendela tegangan sinyal $\Delta V_{\text{BL}} = 2 P_r A / C_{\text{BL}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi margin pembacaan FeRAM: (1) hitung muatan diferensial $\Delta Q = Q_{\text{sw}} - Q_{\text{ns}} \approx 2 P_r A$; (2) bagi dengan kapasitansi total <em>bitline</em> $C_{\text{BL}}$ untuk mendapatkan ayunan tegangan yang dibaca <em>sense amplifier</em>; (3) pastikan $\Delta V_{\text{BL}}$ tetap di atas ambang deteksi ($\ge 50\text{–}100\ \mathrm{mV}$) pada akhir masa pakai (<em>end-of-life</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kapasitor FeRAM memiliki luas elektroda $A = 0{,}25\ \mu\mathrm{m^2}$ dan $P_r = 20\ \mu\mathrm{C\ cm^{-2}}$ ($0{,}20\ \mathrm{C\ m^{-2}}$). Muatan diferensial pembalikannya adalah $\Delta Q = 2 \times 0{,}20 \times (0{,}25\times 10^{-12}) = 100\ \mathrm{fC}$. Jika terhubung ke <em>bitline</em> berkapasitansi $C_{\text{BL}} = 500\ \mathrm{fF}$, jendela sinyal yang terbaca adalah $\Delta V_{\text{BL}} = 100 / 500 = 200\ \mathrm{mV}$. Latihan: Jelaskan mengapa sifat pembacaan destruktif mengharuskan spesifikasi ketahanan siklus (<em>endurance</em>) FeRAM mencapai $&gt;10^{12}\text{–}10^{14}$ siklus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema pengalamatan <em>array</em> baris/kolom atau topologi <em>sense amplifier</em> CMOS skala transistor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung kurva histeresis $P$–$E$ (Bab 5) dengan arsitektur memori digital modern. Sumber kunci: Scott, J. F. (2000), Ferroelectric Memories (Springer); Ishiwara, H., Okuyama, M., &amp; Arimoto, Y. (2004), Ferroelectric Random Access Memories (Springer).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pembacaan FeRAM dengan pembacaan Flash atau RRAM; karena FeRAM memakai pulsa medan yang membalik polarisasi, setiap siklus <em>read</em> juga memakan satu siklus <em>write-back</em> sehingga menghitung ke dalam kelelahan siklik.</p>
  </details>
  <details>
  <summary><h3>B. Batasan Penskalaan Perovskit (PZT/SBT) dan Terobosan $\mathrm{HfO_2}$ Ferroelektrik (2011)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan hambatan integrasi keramik perovskit pada node CMOS di bawah $130\ \mathrm{nm}$ serta penemuan historis ferroelektrik pada film tipis $\mathrm{HfO_2}$ terdoping oleh Böscke et al. (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa fasa ortorombik non-sentrosimetris ($Pca2_1$) pada $\mathrm{HfO_2}$ memungkinkan ketebalan film sub-$10\ \mathrm{nm}$ yang kompatibel penuh CMOS.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala PZT/SBT: tebal kritis $&gt;50\ \mathrm{nm}$, suhu kristalisasi tinggi, kontaminasi timbal/bismut, dan sensitif terhadap atmosfer hidrogen (<em>forming gas</em>)</li>
    <li>Penemuan Böscke et al. (2011): $\mathrm{Si:HfO_2}$ (dan kemudian $\mathrm{Hf_{0{,}5}Zr_{0{,}5}O_2}$ / HZO) berketebalan $\sim 10\ \mathrm{nm}$ menunjukkan loop histeresis jelas</li>
    <li>Asal-usul fasa polar: stabilisasi fasa ortorombik metastabil ($Pca2_1$) melalui <em>capping</em> mekanis elektroda TiN dan doping</li>
    <li>Keunggulan mutlak HZO: teknik deposisi <em>Atomic Layer Deposition</em> (ALD) suhu rendah ($\sim 250\text{–}450^\circ\mathrm{C}$), kompatibel <em>Back-End-of-Line</em> (BEOL), dan celah pita lebar ($&gt;5\ \mathrm{eV}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Celah pita energi $E_g$ ($\mathrm{eV}$), medan koersif $E_c$ ($\mathrm{MV\ cm^{-1}}$), dan polarisasi remanen $P_r$ ($\mathrm{\mu C\ cm^{-2}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan parameter skala mikro: (1) periksa ketebalan minimum tanpa hilangnya $P_r$ (efek <em>depolarization field</em>); (2) evaluasi tegangan operasi $V_{\text{sw}} = E_c \cdot t$; (3) nilai kompatibilitas proses terhadap suhu termal silikon CMOS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Film tipis HZO setebal $t = 10\ \mathrm{nm}$ memiliki medan koersif $E_c \approx 1{,}0\ \mathrm{MV\ cm^{-1}}$ ($100\ \mathrm{kV\ mm^{-1}}$) dan $P_r \approx 15\text{–}20\ \mathrm{\mu C\ cm^{-2}}$. Tegangan <em>switching</em>-nya hanya $V_{\text{sw}} \approx 1{,}0\text{–}2{,}0\ \mathrm{V}$, sangat cocok dengan catu daya logika CMOS modern. Sebaliknya, PZT dengan $E_c$ jauh lebih rendah ($\sim 0{,}05\ \mathrm{MV\ cm^{-1}}$) sulit diskalakan di bawah $\sim 70\ \mathrm{nm}$ tanpa kehilangan kestabilan retensi akibat medan depolarisasi. Latihan: Mengapa celah pita lebar $\mathrm{HfO_2}$ ($\sim 5{,}7\ \mathrm{eV}$) jauh lebih menguntungkan dibanding PZT ($\sim 3{,}4\ \mathrm{eV}$) untuk mencegah kebocoran arus <em>tunneling</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia prekursor ALD atau perhitungan DFT (<em>density functional theory</em>) stabilitas fasa ortorombik.</p>
  <h4>Keterkaitan</h4><p>Memutakhirkan klasifikasi material klasik (Bab 2 &amp; Bab 6) dengan bahan ferroelektrik generasi terbaru berstandar industri semikonduktor. Sumber kunci: Böscke, T. S., et al. (2011), Appl. Phys. Lett. 99, 102903, DOI:10.1063/1.3634052; Müller, J., et al. (2012), Nano Lett. 12(8), 4318–4323.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathrm{HfO_2}$ tebal (massal) otomatis bersifat ferroelektrik; fasa polar $Pca2_1$ hanya stabil pada film sangat tipis ($&lt;20\ \mathrm{nm}$) berkat kombinasi energi permukaan, doping, dan regangan jepitan elektroda.</p>
  </details>
  <details>
  <summary><h3>C. Transistor Ferroelektrik (FeFET): Pembacaan Non-Destruktif dan Tantangan Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arsitektur 1T FeFET di mana lapisan ferroelektrik ditempatkan langsung di tumpukan gerbang MOSFET untuk menggeser tegangan ambang ($V_{\text{th}}$) secara non-volatil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jendela memori teoritis ($\Delta V_{\text{th}} = 2 E_c t_{\text{FE}}$) dan mengidentifikasi penyebab utama penurunan ketahanan siklus (<em>endurance</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip operasi 1T FeFET: arah polarisasi gerbang mengatur konsentrasi pembawa di kanal silikon, menggeser $V_{\text{th}}$ ke tinggi atau rendah</li>
    <li>Keunggulan mutlak atas FeRAM: pembacaan <em>non-destructive</em> (cukup mengukur arus drain $I_D$) dan densitas sel jauh lebih rapat (1 transistor per bit)</li>
    <li>Jendela memori ideal: $\Delta V_{\text{th}} = 2 \alpha E_c t_{\text{FE}}$</li>
    <li>Hambatan utama: lapisan antarmuka tipis $\mathrm{SiO_2}$ ($IL$, $\varepsilon_r \approx 3{,}9$) menerima medan listrik sangat tinggi yang memicu <em>charge trapping</em> dan memperpendek umur siklus ($10^4\text{–}10^7$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan ambang $V_{\text{th}}$ ($\mathrm{V}$), jendela memori $\Delta V_{\text{th}}$ ($\mathrm{V}$), ketebalan film ferroelektrik $t_{\text{FE}}$ ($\mathrm{nm}$), dan medan listrik lapisan antarmuka $E_{\text{IL}}$ ($\mathrm{MV\ cm^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis pembagian medan gerbang: (1) gunakan kontinuitas perpindahan listrik $D = \varepsilon_0 \varepsilon_{\text{IL}} E_{\text{IL}} = \varepsilon_0 \varepsilon_{\text{FE}} E_{\text{FE}} + P$; (2) perhatikan bahwa karena $\varepsilon_{\text{IL}} \approx 3{,}9$ jauh lebih kecil daripada $\varepsilon_{\text{FE}} \approx 30$, sebagian besar tegangan jatuh atau terkonsentrasi di lapisan antarmuka $\mathrm{SiO_2}$ saat terjadi pembalikan $P$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah FeFET memakai film HZO setebal $t_{\text{FE}} = 10\ \mathrm{nm}$ dengan $E_c = 1{,}0\ \mathrm{MV\ cm^{-1}}$. Jendela memori ideal maksimumnya adalah $\Delta V_{\text{th}} \approx 2 \times 1{,}0\times 10^8\ \mathrm{V\ m^{-1}} \times 10\times 10^{-9}\ \mathrm{m} = 2{,}0\ \mathrm{V}$ (aktual terukur sekitar $0{,}8\text{–}1{,}5\ \mathrm{V}$ akibat <em>charge trapping</em> yang berlawanan tanda). Latihan: Jelaskan mengapa penyisipan elektroda logam mengambang (struktur MFMIS) dapat membantu menurunkan tegangan pada lapisan antarmuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan arus drain sub-ambang atau desain memori <em>3D NAND</em> berbasis FeFET.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dampak nyata hukum kontinuitas $D_n$ (Bab 1) pada perangkat transistor memori skala nanometer. Sumber kunci: Schroeder, U., Park, M. H., Mikolajick, T., &amp; Hwang, C. S. (2022), Nat. Rev. Mater. 7, 653–669; Mikolajick, T., et al. (2018), MRS Bull. 43, 340–346.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh <em>charge trapping</em> di lapisan antarmuka selalu merusak tanpa melihat dinamikanya; penjebakan muatan dapat mempersempit jendela memori bahkan terlihat seperti membalik polarisasi jika pulsa uji terlalu lambat.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitansi Negatif (NCFET), Wake-Up Effect, dan Imprint pada Oksida Tipis</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji tiga fenomena lanjutan yang khas pada perangkat $\mathrm{HfO_2}$ ultra-tipis: efek bangun awal (<em>wake-up</em>), pergeseran kurva akibat penuaan (<em>imprint</em>), serta prospek pengurangan <em>subthreshold swing</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan <em>wake-up</em> dengan kelelahan siklik dan memahami batas stabilisasi kapasitansi negatif (NCFET) di wilayah kuasi-statis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek <em>wake-up</em>: peningkatan awal $P_r$ pada $10^2\text{–}10^4$ siklus pertama akibat redistribusi vakansi oksigen dan transisi fasa tetragonal ke ortorombik</li>
    <li>Fenomena <em>imprint</em>: pergeseran asimetris $E_c^+$ dan $E_c^-$ ketika perangkat menyimpan satu keadaan bit pada suhu tinggi dalam waktu lama</li>
    <li>Konsep kapasitansi negatif (NCFET): pengoperasian pada kemiringan negatif kurva $S$-shaped energi bebas Landau untuk menembus batas Boltzmann ($60\ \mathrm{mV\ dec^{-1}}$ pada $300\ \mathrm{K}$)</li>
    <li>Kontroversi eksperimental dan syarat pencocokan kapasitansi untuk menghindari histeresis pada NCFET</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan sub-ambang (<em>subthreshold swing</em>) $SS$ ($\mathrm{mV\ dec^{-1}}$), pergeseran tegangan koersif $\Delta V_{\text{imprint}}$ ($\mathrm{V}$), dan kapasitansi negatif $C_{\text{FE}} = dQ/dV &lt; 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keandalan $\mathrm{HfO_2}$: (1) lakukan pra-siklus (<em>wake-up cycling</em>) sebelum mengukur nilai $P_r$ stabil; (2) lakukan uji retensi panggang suhu tinggi ($125^\circ\mathrm{C}$, $10^3$ jam) guna mengukur pergeseran <em>imprint</em> dan memastikan pulsa tulis masih sanggup membalik kedua arah polarisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Film tipis HZO yang baru dibuat mungkin hanya menunjukkan $P_r = 8\ \mathrm{\mu C\ cm^{-2}}$ dengan loop sedikit terjepit (<em>pinched loop</em>). Setelah diberi $1.000$ siklus pulsa bipolar $\pm 2{,}5\ \mathrm{V}$, <em>pinching</em> menghilang dan $P_r$ melonjak menjadi $18\ \mathrm{\mu C\ cm^{-2}}$ (<em>wake-up</em>). Setelah melampaui $10^7$ siklus, barulah kelelahan (<em>fatigue</em>) menurunkan $P_r$ kembali. Latihan: Jelaskan hubungan antara penuaan logaritmik keramik massal (Bab 12) dengan fenomena <em>imprint</em> pada sel FeRAM.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi <em>phase-field</em> multi-domain NCFET dalam perangkat FinFET atau <em>Gate-All-Around</em> (GAA).</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran pembahasan termodinamika Landau (Bab 3) dan keandalan (Bab 12) ke tantangan paling mutakhir di fisika piranti nano. Sumber kunci: Salahuddin, S., &amp; Datta, S. (2008), Nano Lett. 8(2), 405–410; Pešić, M., et al. (2016), Adv. Funct. Mater. 26, 4601–4612.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitansi negatif bisa berdiri sendiri sebagai kapasitor terpisah tanpa penstabilan seri; kondisi $C_{\text{FE}} &lt; 0$ secara termodinamika tidak stabil kecuali dirangkai seri dengan kapasitor dielektrik positif yang lebih kecil ($|C_{\text{FE}}| &gt; C_{\text{DE}}$).</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Masa Depan: Sinapsis Neuromorfik, Compute-in-Memory, dan Ringkasan Lintas Buku</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan memperlihatkan pemanfaatan peralihan polarisasi parsial secara analog untuk komputasi kecerdasan buatan hemat energi serta menyintesis peta konseptual utuh buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara FeFET/FTJ menyimpan bobot sinapsis multi-level serta merangkum hubungan sifat ferroelektrik dan piezoelektrik dari skala atomik hingga sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peralihan domain parsial pada HZO polikristalin untuk menghasilkan keadaan konduktansi multi-level (<em>analog states</em>)</li>
    <li>Penggunaan <em>Ferroelectric Tunnel Junction</em> (FTJ) dan FeFET sebagai elemen bobot sinapsis dalam arsitektur <em>Compute-in-Memory</em> (CiM)</li>
    <li>Keunggulan energi tulis sangat rendah (berbasis medan listrik, bukan arus panas besar seperti RRAM atau PCM)</li>
    <li>Sintesis akhir perjalanan buku: simetri kristal (Bab 1–2) $\rightarrow$ termodinamika &amp; domain (Bab 3–5) $\rightarrow$ bahan (Bab 6–10) $\rightarrow$ resonansi &amp; keandalan (Bab 11–12) $\rightarrow$ aplikasi sistem (Bab 13–18)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio arus ON/OFF, jumlah tingkat konduktansi analog ($N_{\text{levels}}$), dan energi per operasi pembaruan bobot ($\mathrm{fJ}$ atau $\mathrm{pJ}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi potensi sinapsis ferroelektrik: (1) pastikan kurva potensiasi dan depresi terhadap jumlah pulsa cukup simetris dan linier; (2) periksa rasio ON/OFF ($&gt;10$ untuk akurasi inferensi jaringan saraf tinggi); (3) bandingkan energi tulis berbasis medan terhadap teknologi memori resistif lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jaringan saraf tiruan yang dipetakan ke <em>array</em> crossbar FTJ/FeFET, satu operasi perkalian-akumulasi (<em>MAC</em>) dijalankan langsung melalui hukum Ohm dan Kirchhoff pada sel memori dengan konsumsi energi puluhan kali lebih rendah dibanding perpindahan data berulang antara CPU dan DRAM terpisah. Latihan: Susun satu diagram peta konsep ringkas yang menghubungkan <em>non-centrosymmetry</em>, <em>polar axis</em>, <em>switchable polarization</em>, dan tiga keluarga aplikasi utama buku (sensor/aktuator, sonar/RF, dan memori non-volatil).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pelatihan <em>backpropagation</em> jaringan saraf tiruan atau kerangka perangkat lunak AI.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 12 dan mengarahkan pembaca menuju rumpun berikutnya di cabang Elektromagnetisme (Buku 13: Bahan Magnetik). Sumber kunci: Schroeder, U., et al. (2022); Oh, S., et al. (2017), IEEE Electron Device Lett. 38(6), 732–735.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh material ferroelektrik cocok untuk bobot analog murni; ketidakteraturan domain (<em>stochastic switching</em>) saat ukuran sel menyusut di bawah $100\ \mathrm{nm}$ membuat jumlah keadaan diskret makin terbatas.</p>
  </details>
</details>
<h2>Daftar Pustaka Kunci</h2>
<ol>
  <li>ANSI/IEEE Std 176-1987 (1988). <em>IEEE Standard on Piezoelectricity</em>. New York: IEEE. ISBN 0-7381-2411-7. <a href="https://onesearch.library.northeastern.edu/discovery/fulldisplay/alma9951476633901401/01NEU_INST:NUL">https://onesearch.library.northeastern.edu/discovery/fulldisplay/alma9951476633901401/01NEU_INST:NUL</a></li>
  <li>Böscke, T. S., Müller, J., Bräuhaus, D., Schröder, U., &amp; Böttger, U. (2011). Ferroelectricity in hafnium oxide thin films. <em>Applied Physics Letters</em>, 99, 102903. DOI: 10.1063/1.3634052. <a href="https://pubs.aip.org/aip/apl/article/99/10/102903/121850/Ferroelectricity-in-hafnium-oxide-thin-films">https://pubs.aip.org/aip/apl/article/99/10/102903/121850/Ferroelectricity-in-hafnium-oxide-thin-films</a></li>
  <li>Damjanovic, D. (1998). Ferroelectric, dielectric and piezoelectric properties of ferroelectric thin films and ceramics. <em>Reports on Progress in Physics</em>, 61(9), 1267–1324. DOI: 10.1088/0034-4885/61/9/002.</li>
  <li>Desilets, C. S., Fraser, J. D., &amp; Kino, G. S. (1978). The design of efficient broad-band piezoelectric transducers. <em>IEEE Transactions on Sonics and Ultrasonics</em>, 25(3), 115–125.</li>
  <li>Erturk, A., &amp; Inman, D. J. (2011). <em>Piezoelectric Energy Harvesting</em>. Chichester: John Wiley &amp; Sons.</li>
  <li>Fleming, A. J., &amp; Leang, K. K. (2014). <em>Design, Modeling and Control of Nanopositioning Systems</em>. Cham: Springer.</li>
  <li>Gautschi, G. (2002). <em>Piezoelectric Sensorics: Force, Strain, Pressure, Acceleration and Acoustic Emission Sensors, Materials and Amplifiers</em>. Berlin: Springer.</li>
  <li>Griffiths, D. J. (2017). <em>Introduction to Electrodynamics</em> (4th ed.). Cambridge: Cambridge University Press.</li>
  <li>Guyomar, D., Badel, A., Lefeuvre, E., &amp; Richard, C. (2005). Toward energy harvesting using active materials and conversion improvement by nonlinear processing. <em>IEEE Transactions on Ultrasonics, Ferroelectrics, and Frequency Control</em>, 52(4), 584–595.</li>
  <li>Harne, R. L., &amp; Wang, K. W. (2013). A review of the recent research on vibration energy harvesting via bistable systems. <em>Smart Materials and Structures</em>, 22, 023001.</li>
  <li>Hashimoto, K.-y. (2009). <em>RF Bulk Acoustic Wave Filters for Communications</em>. Boston: Artech House.</li>
  <li>Ikeda, T. (1990). <em>Fundamentals of Piezoelectricity</em>. Oxford: Oxford University Press.</li>
  <li>Ishiwara, H., Okuyama, M., &amp; Arimoto, Y. (2004). <em>Ferroelectric Random Access Memories: Fundamentals and Applications</em>. Berlin: Springer.</li>
  <li>Jaffe, B., Cook, W. R., &amp; Jaffe, H. (1971). <em>Piezoelectric Ceramics</em>. London: Academic Press.</li>
  <li>Kino, G. S. (1987). <em>Acoustic Waves: Devices, Imaging, and Analog Signal Processing</em>. Englewood Cliffs: Prentice-Hall.</li>
  <li>Kittel, C. (2005). <em>Introduction to Solid State Physics</em> (8th ed.). Hoboken: John Wiley &amp; Sons.</li>
  <li>Krüger, H. H. A. (1967). Stress sensitivity of piezoelectric ceramics: Part 1. Sensitivity to compressive stress parallel to the polar axis. <em>Journal of the Acoustical Society of America</em>, 42, 636–645.</li>
  <li>Larson, J. D., Bradley, P. D., Wartenberg, S., &amp; Ruby, R. C. (2000). Modified Butterworth–Van Dyke circuit for FBAR resonators and automated measurement system. <em>IEEE Transactions on Ultrasonics, Ferroelectrics, and Frequency Control</em>, 47(6), 1463–1470.</li>
  <li>Levinzon, F. (2015). <em>Piezoelectric Accelerometers with Integral Electronics</em>. Cham: Springer.</li>
  <li>Lines, M. E., &amp; Glass, A. M. (1977/2001). <em>Principles and Applications of Ferroelectrics and Related Materials</em>. Oxford: Oxford University Press. ISBN 9780198507789. <a href="https://global.oup.com/academic/product/principles-and-applications-of-ferroelectrics-and-related-materials-9780198507789">https://global.oup.com/academic/product/principles-and-applications-of-ferroelectrics-and-related-materials-9780198507789</a></li>
  <li>Lupascu, D. C. (2004). <em>Fatigue in Ferroelectric Ceramics and Related Issues</em>. Berlin: Springer.</li>
  <li>Morgan, D. (2007). <em>Surface Acoustic Wave Filters</em> (2nd ed.). London: Academic Press.</li>
  <li>Müller, J., Böscke, T. S., Schröder, U., Mueller, S., Bräuhaus, D., Böttger, U., Frey, L., &amp; Mikolajick, T. (2012). Ferroelectricity in simple binary ZrO₂ and HfO₂. <em>Nano Letters</em>, 12(8), 4318–4323.</li>
  <li>Niezrecki, C., Brei, D., Balakrishnan, S., &amp; Moskalik, A. (2001). Piezoelectric actuation: State of the art. <em>Shock and Vibration Digest</em>, 33(4), 269–280.</li>
  <li>Nye, J. F. (1985). <em>Physical Properties of Crystals</em>. Oxford: Oxford University Press.</li>
  <li>Oh, S., Kim, T., Kwak, M., Song, J., Woo, J., Jeon, S., Yoo, I. K., &amp; Hwang, H. (2017). HfZrOₓ-based ferroelectric synapse device with 32 levels of conductance states for neuromorphic applications. <em>IEEE Electron Device Letters</em>, 38(6), 732–735.</li>
  <li>Oralkan, Ö., Ergun, A. S., Johnson, J. A., Karaman, M., Demirci, U., Kaviani, K., Lee, T. H., &amp; Khuri-Yakub, B. T. (2002). Capacitive micromachined ultrasonic transducers: Next-generation arrays for acoustic imaging? <em>IEEE Transactions on Ultrasonics, Ferroelectrics, and Frequency Control</em>, 49(11), 1596–1610.</li>
  <li>Park, S.-E., &amp; Shrout, T. R. (1997). Ultrahigh strain and piezoelectric behavior in relaxor based ferroelectric single crystals. <em>Journal of Applied Physics</em>, 82(4), 1804–1811.</li>
  <li>Pešić, M., Fengler, F. P. G., Larcher, L., Padovani, A., Schenk, T., Grimley, E. D., Sang, X., LeBeau, J. M., Slesazeck, S., Schroeder, U., &amp; Mikolajick, T. (2016). Physical mechanisms behind the field-cycling behavior of HfO₂-based ferroelectric capacitors. <em>Advanced Functional Materials</em>, 26(25), 4601–4612.</li>
  <li>Qiu, Y., Gigliotti, J. V., Wallace, M., Griggio, F., Demore, C. E. M., Cochran, S., &amp; Trolier-McKinstry, S. (2015). Piezoelectric micromachined ultrasound transducer (PMUT) arrays for integrated sensing, actuation and imaging. <em>Sensors</em>, 15(4), 8020–8041.</li>
  <li>Rödel, J., Webber, K. G., Dittmer, R., Jo, W., Kimura, M., &amp; Damjanovic, D. (2015). Transferring lead-free piezoelectric ceramics into application. <em>Journal of the European Ceramic Society</em>, 35(6), 1659–1681.</li>
  <li>Rosen, C. Z., Hiremath, B. V., &amp; Newnham, R. E. (1992). <em>Piezoelectricity</em>. New York: American Institute of Physics.</li>
  <li>Roundy, S., Wright, P. K., &amp; Rabaey, J. (2003). A study of low level vibrations as a power source for wireless sensor nodes. <em>Computer Communications</em>, 26(11), 1131–1144.</li>
  <li>Ruby, R. (2007). Review and comparison of bulk acoustic wave FBAR, SMR technology. <em>IEEE Ultrasonics Symposium Proceedings</em>, 1029–1040.</li>
  <li>Saito, Y., Takao, H., Tani, T., Nonoyama, T., Takatori, K., Homma, T., Nagaya, T., &amp; Nakamura, M. (2004). Lead-free piezoceramics. <em>Nature</em>, 432(7013), 84–87. DOI: 10.1038/nature03028. <a href="https://pubmed.ncbi.nlm.nih.gov/15516921/">https://pubmed.ncbi.nlm.nih.gov/15516921/</a></li>
  <li>Salahuddin, S., &amp; Datta, S. (2008). Use of negative capacitance to provide voltage amplification for low power nanoscale devices. <em>Nano Letters</em>, 8(2), 405–410.</li>
  <li>Sashida, T., &amp; Kenjo, T. (1993). <em>An Introduction to Ultrasonic Motors</em>. Oxford: Oxford University Press.</li>
  <li>Schroeder, U., Park, M. H., Mikolajick, T., &amp; Hwang, C. S. (2022). The fundamentals and applications of ferroelectric HfO₂. <em>Nature Reviews Materials</em>, 7, 653–669.</li>
  <li>Schulze, W. A., &amp; Ogino, K. (1988). Review of literature on aging of dielectrics. <em>Ferroelectrics</em>, 87, 361–377.</li>
  <li>Scott, J. F. (2000). <em>Ferroelectric Memories</em>. Berlin: Springer.</li>
  <li>Sherman, C. H., &amp; Butler, J. L. (2007). <em>Transducers and Arrays for Underwater Sound</em>. New York: Springer.</li>
  <li>Smith, W. A. (1990). The role of piezocomposites in ultrasonic transducers. <em>IEEE Transactions on Ultrasonics, Ferroelectrics, and Frequency Control</em>, 36(6), 608–618.</li>
  <li>Smits, J. G., Dalke, S. I., &amp; Cooney, T. K. (1991). The constituent equations of piezoelectric bimorphs. <em>Sensors and Actuators A</em>, 28(1), 41–61.</li>
  <li>Szabo, T. L. (2014). <em>Diagnostic Ultrasound Imaging: Inside Out</em> (2nd ed.). Amsterdam: Academic Press.</li>
  <li>Takai, T., Iwamoto, H., Takamine, Y., Yamazaki, H., Fuyutsume, T., Kyoya, H., Nakao, T., Kando, H., Hiramoto, M., Toi, T., Koshino, M., &amp; Nakajima, N. (2017). Incredible high performance SAW resonator on layered substrate. <em>IEEE Transactions on Ultrasonics, Ferroelectrics, and Frequency Control</em>, 64(9), 1386–1396.</li>
  <li>Turner, R. C., Fuierer, P. A., Newnham, R. E., &amp; Shrout, T. R. (1994). Materials for high temperature acoustic and vibration sensors: A review. <em>Applied Acoustics</em>, 41(4), 299–324.</li>
  <li>Uchino, K. (2010). <em>Ferroelectric Devices</em> (2nd ed.). Boca Raton: CRC Press.</li>
  <li>Uchino, K., &amp; Hirose, S. (2001). Loss mechanisms in piezoelectrics: How to measure different losses separately. <em>IEEE Transactions on Ultrasonics, Ferroelectrics, and Frequency Control</em>, 48(1), 307–321.</li>
  <li>Vig, J. R. (1999). <em>Quartz Crystal Resonators and Oscillators for Frequency Control and Timing Applications — A Tutorial</em>. US Army Communications-Electronics Command.</li>
  <li>Williams, C. B., &amp; Yates, R. B. (1996). Analysis of a micro-electric generator for microsystems. <em>Sensors and Actuators A</em>, 52(1–3), 8–11.</li>
</ol>
