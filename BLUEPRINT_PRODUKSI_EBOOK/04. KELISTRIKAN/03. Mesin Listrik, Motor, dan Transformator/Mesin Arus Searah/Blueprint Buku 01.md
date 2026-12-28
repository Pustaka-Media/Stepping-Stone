<h1>Prinsip Mesin DC: Generator vs Motor</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Identitas:</strong> Bidang 04 (Kelistrikan) · Cabang: Mesin Listrik, Motor, dan Transformator · Rumpun: Mesin Arus Searah · Buku 01 · 19 Bab · 98 Subbab.</p>
<p><strong>Batas Cakupan:</strong> Hukum Faraday dan Lenz; prinsip generator (hukum tangan kanan Fleming); prinsip motor (hukum tangan kiri Fleming); EMF induksi; torsi elektromagnetik; kesetaraan daya elektromekanik; perbandingan mode generator vs motor; belitan lap/wave tingkat prinsip; reaksi jangkar dasar; rugi-rugi, efisiensi, rangkaian ekivalen dasar, transisi regeneratif, serta pengujian parameter dasar. <strong>TIDAK</strong> membahas karakteristik beban generator seri/shunt/kompon (Buku 02), kurva torsi-kecepatan &amp; regulasi kecepatan motor (Buku 03), konstruksi/pemeliharaan komutator dan sikat karbon (Buku 04), motor penguat terpisah/magnet permanen khusus (Buku 05), maupun aplikasi katrol, derek, dan industri (Buku 06).</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
  <li>Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (ed. 5). McGraw-Hill.</li>
  <li>Fitzgerald, A. E., Kingsley, C., &amp; Umans, S. D. (2014). <em>Electric Machinery</em> (ed. 7). McGraw-Hill.</li>
  <li>Sen, P. C. (2014). <em>Principles of Electric Machines and Power Electronics</em> (ed. 3). Wiley.</li>
  <li>Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives: Fundamentals, Types and Applications</em> (ed. 5). Newnes.</li>
  <li>Krause, P., Wasynczuk, O., Sudhoff, S., &amp; Pekarek, S. (2013). <em>Analysis of Electric Machinery and Drive Systems</em> (ed. 3). IEEE Press / Wiley.</li>
  <li>Pyrhönen, J., Jokinen, T., &amp; Hrabovcová, V. (2014). <em>Design of Rotating Electrical Machines</em> (ed. 2). Wiley.</li>
  <li>Griffiths, D. J. (2017). <em>Introduction to Electrodynamics</em> (ed. 4). Cambridge University Press.</li>
  <li>Sadiku, M. N. O. (2018). <em>Elements of Electromagnetics</em> (ed. 7). Oxford University Press.</li>
  <li>Halliday, D., Resnick, R., &amp; Walker, J. (2018). <em>Fundamentals of Physics</em> (ed. 11). Wiley.</li>
  <li>Feynman, R. P., Leighton, R. B., &amp; Sands, M. (2013). <em>The Feynman Lectures on Physics, Vol. II</em>. Basic Books.</li>
  <li>Karnopp, D. C., Margolis, D. L., &amp; Rosenberg, R. C. (2012). <em>System Dynamics</em> (ed. 5). Wiley.</li>
  <li>IEEE Std 113-1985 — <em>IEEE Guide: Test Procedures for Direct-Current Machines</em>.</li>
  <li>IEEE Std 43-2013 — <em>IEEE Recommended Practice for Testing Insulation Resistance of Electric Machinery</em>.</li>
  <li>IEC 60034-1:2022 — <em>Rotating electrical machines — Part 1: Rating and performance</em>.</li>
  <li>IEC 60034-2-1:2014 — <em>Rotating electrical machines — Part 2-1: Standard methods for determining losses and efficiency from tests</em>.</li>
  <li>IEC 60404-2 — <em>Magnetic materials — Part 2: Methods of measurement of the magnetic properties of electrical steel strip and sheet</em>.</li>
  <li>BIPM (2019). <em>The International System of Units (SI)</em> (ed. 9).</li>
  <li>NFPA 70E — <em>Standard for Electrical Safety in the Workplace</em>.</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan Mesin Arus Searah dan Prinsip Reversibilitas Konversi Energi</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini meletakkan kerangka konseptual mesin arus searah sebagai konverter energi elektromekanik reversibel, membedakan peran stator-rotor-celah udara, serta mengunci batas cakupan buku terhadap buku lain dalam rumpun Mesin Arus Searah.</p>

  <details>
  <summary><h3>A. Konversi energi elektromekanik sebagai proses bolak-balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana satu unit mesin DC yang identik secara fisik dapat berfungsi sebagai generator listrik maupun motor mekanik bergantung pada arah aliran daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi energi mekanik menjadi listrik pada mode generator dan sebaliknya pada mode motor</li>
    <li>Peran medan magnet celah udara sebagai media kopling energi tanpa kontak mekanik</li>
    <li>Syarat fisik agar mesin DC beroperasi reversibel tanpa perubahan konstruksi inti</li>
    <li>Posisi buku ini terhadap Buku 02 (generator), Buku 03 (motor), dan Buku 04 (komutator)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konverter elektromekanik adalah sistem yang mempertukarkan daya listrik P_e = V·I (W) dengan daya mekanik P_m = T·ω (W) melalui fluks magnetik Φ (Wb).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kesetimbangan daya ideal memenuhi P_e = P_m sehingga arah aliran daya neto menentukan mode operasi: P_m masuk menghasilkan P_e keluar (generator), sedangkan P_e masuk menghasilkan P_m keluar (motor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin DC berdaya nominal 12 kW pada 240 V dan 50 A dapat digerakkan turbin pada 1.200 rpm sebagai generator, atau diberi suplai 240 V untuk memutar beban pompa sebagai motor. Latihan: identifikasi arah daya listrik, daya mekanik, dan peran penggerak awal ketika mesin memutar kompresor udara.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada konsep kopling energi tingkat prinsip; dinamika transien elektromagnetik dan pemeliharaan sikat-komutator tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual bagi Bab 2 (hukum Faraday) dan Bab 9 (kesetaraan daya elektromekanik).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira generator DC dan motor DC selalu memiliki struktur inti magnetik dan jangkar yang sama sekali berbeda.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 1 & 7; Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 3.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi stator, rotor (jangkar), dan celah udara dalam prinsip kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan fungsi elektromagnetik tiap bagian utama mesin DC tanpa memasuki detail manufaktur atau geometri segmen komutator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran kutub medan stator dalam menghasilkan fluks utama Φ yang stasioner</li>
    <li>Peran konduktor jangkar rotor sebagai lokasi pembangkitan GGL dan gaya tangensial</li>
    <li>Fungsi celah udara radial sebagai jalur penyeberangan fluks dengan reluktansi terkendali</li>
    <li>Peran rangka (yoke) sebagai jalur balik fluks magnetik berreluktansi rendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stator adalah bagian diam pembangkit fluks magnetik Φ (Wb); rotor atau jangkar adalah silinder beralur tempat konduktor berarus I_a (A) bergerak; celah udara δ (m) adalah jarak radial antara permukaan kutub dan inti jangkar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reluktansi celah udara dihitung dari ℛ_g = δ / (μ_0 · A_g) dengan μ_0 = 4π×10⁻⁷ H/m dan A_g luas penampang kutub efektif (m²); karena μ_r besi jauh melampaui udara, sebagian besar gaya gerak magnet (GGM) jatuh di celah udara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika δ = 2 mm dan A_g = 0,024 m², maka ℛ_g = 0,002 / (1,2566×10⁻⁶ × 0,024) = 6,63×10⁴ A·lilitan/Wb. Latihan: hitung perubahan reluktansi celah udara bila δ diperbesar menjadi 3 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain mekanis bantalan, pendinginan kipas, maupun material sikat karbon (dibahas pada Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan definisi fisik untuk Bab 4 (fluks dan kerapatan fluks) dan Bab 7 (penurunan GGL).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan celah udara sekecil mungkin selalu bebas masalah; celah terlalu sempit memperbesar reaksi jangkar dan risiko gesekan mekanik.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 1; IEC 60034-1:2022.</p>

  </details>

  <details>
  <summary><h3>C. Besaran dan satuan SI utama pada analisis mesin DC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sistem satuan SI secara konsisten untuk besaran magnetik, listrik, dan mekanik dalam seluruh perhitungan mesin DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan fluks magnetik (Wb), kerapatan fluks (T), dan gaya gerak magnet (A·lilitan)</li>
    <li>Satuan tegangan (V), arus (A), daya (W), dan resistansi jangkar (Ω)</li>
    <li>Konversi kecepatan putar antara rpm (N) dan kecepatan sudut (ω dalam rad/s)</li>
    <li>Pembedaan nilai sesaat terhadap nilai rata-rata DC pada jangkar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan putar N (rpm) berhubungan dengan kecepatan sudut ω (rad/s) dan torsi T (N·m); kerapatan fluks B (T) sama dengan Wb/m².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi kecepatan: ω = (2π · N) / 60 rad/s. Daya mekanik poros: P_m = T · ω = (2π · N · T) / 60 W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N = 1.200 rpm, ω = 2π × 1.200 / 60 = 125,66 rad/s; torsi 95,49 N·m menghasilkan daya 12.000 W (12 kW). Latihan: konversikan kecepatan 1.800 rpm ke rad/s dan hitung daya jika torsi 40 N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup besaran dasar mesin DC kondisi tunak; satuan termal transien dan isolasi berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar notasi bagi Bab 2 hingga Bab 19 di seluruh blueprint ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan kecepatan N dalam rpm langsung ke rumus P = T · ω sehingga hasil daya meleset sebesar faktor 60/(2π) ≈ 9,55.</p>

  <p><strong>Sumber:</strong> BIPM SI Brochure, ed. 9 (2019); Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 1.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi mesin listrik dan posisi khusus mesin arus searah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mesin DC dari mesin induksi dan mesin sinkron berdasarkan mekanisme pembangkitan fluks dan sifat arus terminalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus searah pada terminal jangkar versus arus bolak-balik internal di dalam kumparan rotor</li>
    <li>Perbandingan ringkas dengan mesin AC sinkron dan induksi pada aspek kopling medan</li>
    <li>Alasan historis dan teknis mengapa mesin DC mudah dimodelkan untuk pemahaman dasar</li>
    <li>Keterkaitan konsep dengan standar identifikasi mesin berputar IEC 60034-1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus jangkar terminal I_a (A) bernilai searah, sedangkan arus pada satu konduktor jangkar tunggal i_c(t) berganti tanda setiap setengah putaran listrik melewati zona netral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi listrik internal pada konduktor jangkar memenuhi f_e = (P · N) / 120 Hz, dengan P jumlah kutub magnetik dan N kecepatan putar (rpm).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin DC 4-kutub yang berputar pada 1.200 rpm memiliki frekuensi bolak-balik internal f_e = (4 × 1.200) / 120 = 40 Hz di dalam konduktornya. Latihan: tentukan f_e untuk mesin 6-kutub pada 1.000 rpm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan persamaan mesin AC tiga fasa, fluks putar stator, maupun teknik kendali vektor FOC.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan konteks lintas cabang sebelum masuk ke hukum Faraday (Bab 2) dan belitan jangkar (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus di dalam setiap kawat jangkar mesin DC selalu searah tanpa pernah berbalik arah selama rotor berputar.</p>

  <p><strong>Sumber:</strong> IEC 60034-1:2022; Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7.</p>

  </details>

  <details>
  <summary><h3>E. Peta batas cakupan dalam rumpun Mesin Arus Searah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan secara eksplisit topik yang diselesaikan di Buku 01 dari topik yang didelegasikan ke Buku 02 sampai Buku 06.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan inti Buku 01: Faraday, Lenz, Fleming kanan-kiri, GGL induksi, torsi, dan perbandingan mode</li>
    <li>Pendelegasian topik generator seri/shunt/kompon ke Buku 02 dan karakteristik kecepatan motor ke Buku 03</li>
    <li>Pendelegasian konstruksi komutator, sikat karbon, dan pemeliharaan permukaan kontak ke Buku 04</li>
    <li>Pendelegasian mesin penguat terpisah/PMDC ke Buku 05 serta aplikasi industri derek/katrol ke Buku 06</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan adalah garis pembagian materi yang mencegah pengulangan rumus, analisis, atau studi kasus antar-buku dalam satu rumpun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi cakupan: setiap topik yang melibatkan jenis eksitasi majemuk, regulasi kecepatan beban, atau keausan sikat mekanik dicatat sebagai rujukan eksternal, bukan diturunkan ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembahasan bagaimana segmen tembaga dan mika dibersihkan serta di-undercut hanya dirujuk ke Buku 04 tanpa gambar mekanis detail di buku ini. Latihan: kelompokkan 5 pertanyaan uji mesin DC ke nomor buku yang paling tepat (01–06).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfungsi sebagai panduan navigasi rumpun dan tidak memuat penurunan matematis baru.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh struktur Bab 2–19 agar selaras dengan dokumen acuan rumpun Mesin Arus Searah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan analisis rangkaian generator kompon dan pemeliharaan sikat ke dalam buku prinsip dasar.</p>

  <p><strong>Sumber:</strong> Peta Kurikulum Rumpun Mesin Arus Searah (Buku 01–06), Bidang 04 Kelistrikan; IEEE Std 113-1985.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Hukum Induksi Faraday dalam Konduktor Bergerak dan Kumparan Jangkar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme fisik timbulnya tegangan induksi akibat perubahan tautan fluks magnetik maupun gerakan konduktor memotong garis gaya medan di celah udara.</p>

  <details>
  <summary><h3>A. Bentuk integral hukum Faraday dan laju perubahan tautan fluks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan hubungan antara tegangan induksi pada satu kumparan jangkar dan laju perubahan tautan fluks magnetik terhadap waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep fluks magnetik Φ melalui permukaan kumparan dan tautan fluks λ = N_t · Φ</li>
    <li>Perbedaan laju perubahan fluks akibat variasi arus medan vs gerakan sudut rotor</li>
    <li>Makna fisik tegangan induksi dalam volt sebagai joule per coulomb yang terinduksi</li>
    <li>Kaitan orientasi vektor normal permukaan kumparan terhadap vektor kerapatan fluks B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tautan fluks λ = N_t · Φ (Wb·lilitan) merupakan hasil kali jumlah lilitan N_t dan fluks Φ (Wb); GGL induksi e(t) dinyatakan dalam volt (V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum Faraday: e(t) = −dλ/dt = −N_t · (dΦ/dt). Besar nilai magnitudo GGL rata-rata selama selang Δt adalah |E_avg| = N_t · |ΔΦ/Δt|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kumparan 100 lilitan memotong perubahan fluks 0,012 Wb dalam 0,02 s sehingga menghasilkan |E_avg| = 100 × 0,012 / 0,02 = 60 V. Latihan: hitung besar GGL rata-rata jika ΔΦ = 0,008 Wb berlangsung selama 0,016 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan rugi-rugi resistansi kawat maupun induktansi bocor kumparan.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun dasar langsung untuk GGL gerak (Subbab 2.B) dan hukum Lenz (Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jumlah lilitan N_t ketika menghitung tautan fluks sehingga hasil GGL lebih kecil sebesar faktor N_t.</p>

  <p><strong>Sumber:</strong> Griffiths (2017), Introduction to Electrodynamics, ed. 4, Bab 7; Chapman (2012), Bab 1.</p>

  </details>

  <details>
  <summary><h3>B. GGL gerak (motional EMF) pada konduktor lurus memotong medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menerapkan persamaan e = B·l·v untuk konduktor jangkar lurus yang bergerak melintasi celah udara seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal-usul GGL gerak dari gaya Lorentz q(v × B) pada elektron bebas dalam konduktor</li>
    <li>Syarat ketegaklurusan antara arah medan B, panjang aktif konduktor l, dan kecepatan v</li>
    <li>Modifikasi faktor sin(θ) apabila arah gerak membentuk sudut θ terhadap garis fluks</li>
    <li>Interpretasi konduktor lurus sebagai elemen dasar slot jangkar mesin DC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B adalah kerapatan fluks magnetik (T), l adalah panjang efektif konduktor di dalam medan (m), v adalah kecepatan tangensial konduktor (m/s), dan θ sudut antara v dan B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan vektor: e = (v × B) · l. Untuk konduktor tegak lurus terhadap garis fluks: e = B · l · v · sin(θ); pada posisi puncak bawah kutub (θ = 90°), e_max = B · l · v.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konduktor aktif l = 0,4 m bergerak pada v = 15 m/s melintasi medan B = 0,8 T secara tegak lurus menghasilkan e = 0,8 × 0,4 × 15 = 4,80 V. Latihan: hitung e ketika konduktor membentuk sudut θ = 30° terhadap arah fluks.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada panjang aktif konduktor di bawah kutub; bagian kepala lilitan (end-winding) di luar celah udara tidak menghasilkan GGL utama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan fisik antara hukum Faraday dan kaidah tangan kanan Fleming (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai panjang total satu lilitan (termasuk sisi ujung belitan) untuk variabel l dalam e = B·l·v.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 1; Sadiku (2018), Elements of Electromagnetics, ed. 7, Bab 9.</p>

  </details>

  <details>
  <summary><h3>C. Pemisahan GGL transformator vs GGL rotasi pada mesin DC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tegangan yang timbul karena perubahan medan terhadap waktu dari tegangan akibat pergerakan rotor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum e = −∫(∂B/∂t)·dS + ∮(v × B)·dl</li>
    <li>Dominasi suku rotasi (v × B)·dl saat mesin DC bekerja pada arus eksitasi tunak</li>
    <li>Kondisi munculnya suku transformator saat arus medan berubah mendadak</li>
    <li>Konsekuensi bagi model persamaan GGL kondisi tunak mesin DC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>GGL transformator (e_tr) sebanding dengan ∂B/∂t pada kumparan diam, sedangkan GGL gerak/rotasi (e_rot) sebanding dengan kecepatan rotor ω pada medan stasioner.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat eksitasi medan konstan (∂B/∂t = 0), e_total = e_rot = B · l · v, sehingga tegangan jangkar bergantung langsung pada kecepatan putar N dan fluks Φ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada generator dengan eksitasi tetap, jika kecepatan putar diturunkan dari 1.200 rpm ke 600 rpm, GGL rotasi turun tepat setengahnya, sementara e_tr tetap nol. Latihan: sebutkan kondisi kerja transien di mana e_tr tidak bernilai nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis transien eksitasi penuh (seperti pelepasan beban mendadak) dibahas sebagai konsep, bukan diselesaikan dengan persamaan diferensial lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa persamaan GGL di Bab 7 cukup menggunakan suku kecepatan N dan fluks Φ.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tegangan induksi pada kumparan diam yang berada di dekat kutub selalu sama dengan nol saat sakelar medan dibuka.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 3; Krause et al. (2013), Analysis of Electric Machinery, ed. 3, Bab 2.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk gelombang GGL sesaat pada satu lilitan berputar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri variasi tegangan sesaat selama satu putaran penuh lilitan kawat sederhana di dalam medan magnet homogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi fluks maksimum saat bidang lilitan tegak lurus medan (GGL sesaat nol)</li>
    <li>Kondisi GGL puncak saat bidang lilitan sejajar medan magnet (sudut 90° dan 270°)</li>
    <li>Perubahan polaritas tegangan setiap melewati sumbu netral magnetik</li>
    <li>Hubungan kecepatan sudut rotor ω dengan frekuensi sinyal internal f_e</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut listrik θ_e = (P/2) · θ_m menyatakan posisi sudut relatif terhadap pasangan kutub; Φ_m adalah fluks puncak yang dilingkupi lilitan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika λ(t) = N_t · Φ_m · cos(ω_e · t), maka e(t) = −dλ/dt = N_t · Φ_m · ω_e · sin(ω_e · t) = E_m · sin(ω_e · t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N_t = 1 lilitan, Φ_m = 0,02 Wb, dan ω_e = 125,66 rad/s (1.200 rpm, 2 kutub), E_m = 0,02 × 125,66 = 2,51 V puncak. Latihan: hitung nilai e(t) pada posisi θ_e = 60° dan 180°.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan bagaimana segmen tembaga membalik sinyal sinusoidal tersebut menjadi pulsa searah secara mekanis (dibahas di Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemahaman gelombang bolak-balik internal sebelum membahas peran arah arus (Bab 10) dan belitan jangkar (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira GGL bernilai maksimum tepat ketika fluks yang dilingkupi kumparan bernilai maksimum.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; Hughes & Drury (2019), Electric Motors and Drives, ed. 5, Bab 3.</p>

  </details>

  <details>
  <summary><h3>E. Efek distribusi kutub non-sinusoidal pada profil GGL aktual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan gelombang GGL sinusoidal ideal terhadap gelombang trapesium berujung datar akibat geometri sepatu kutub mesin DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerapatan fluks B yang mendekati konstan di bawah busur sepatu kutub mesin DC</li>
    <li>Penurunan cepat B pada celah antar-kutub (zona interpolar)</li>
    <li>Terbentuknya profil GGL puncak datar yang mempertinggi tegangan rata-rata</li>
    <li>Keterkaitan luas sepatu kutub efektif dengan faktor pemanfaatan fluks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio busur kutub terhadap kisar kutub (pole-arc-to-pole-pitch ratio, ψ_p) umumnya berkisar 0,65–0,75 pada mesin DC praktis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fluks per kutub diperoleh dari integral kerapatan fluks: Φ = ∫ B(θ) · l · r · dθ ≈ B_avg · τ_p · l, dengan τ_p kisar kutub (m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan B di bawah kutub 0,85 T dan luas efektif sepatu kutub 0,024 m², fluks per kutub Φ = 0,85 × 0,024 = 0,0204 Wb. Latihan: hitung ulang Φ bila rasio busur kutub dipersempit sehingga luas efektif menjadi 0,020 m².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pemotongan alur serong (skewing) maupun desain sepatu kutub terhadap riak torsi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke Bab 4 tentang pemodelan kerapatan fluks dan celah udara.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan distribusi kerapatan fluks B selalu sinusoidal murni seperti pada alternator sinkron kutub silindris.</p>

  <p><strong>Sumber:</strong> Sen (2014), Principles of Electric Machines and Power Electronics, ed. 3, Bab 4; Pyrhönen et al. (2014), Design of Rotating Electrical Machines, ed. 2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Hukum Lenz, Kekekalan Energi, dan Penentuan Polaritas Induksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah arti fisis tanda negatif pada hukum Faraday, membuktikan kepatuhannya pada prinsip kekekalan energi, dan menerapkannya pada pengereman magnetik serta polaritas GGL jangkar.</p>

  <details>
  <summary><h3>A. Arti fisis tanda negatif dan perlawanan terhadap perubahan fluks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara tepat bahwa arus induksi menentang penyebab perubahannya, bukan menentang keberadaan medan magnet itu sendiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga langkah penentuan arah arus induksi menurut hukum Lenz</li>
    <li>Perbedaan fluks penguat (ketika fluks menurun) vs fluks pelemah (ketika fluks bertambah)</li>
    <li>Pembentukan kutub magnet bayangan di sisi kumparan yang bergerak</li>
    <li>Aplikasi praktis untuk menentukan polaritas tegangan induksi pada kumparan DC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluks penyebab Φ_sumber (Wb) berbeda dengan fluks reaksi/induksi Φ_ind (Wb) yang dibangkitkan oleh arus induksi i_ind (A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tanda: jika dΦ_sumber/dt > 0, maka Φ_ind berlawanan arah dengan Φ_sumber; jika dΦ_sumber/dt < 0, maka Φ_ind searah dengan Φ_sumber untuk menghambat penurunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika sisi kumparan bergerak menjauhi kutub utara sehingga fluks masuk berkurang, arus induksi mengalir searah jarum jam (dilihat dari kutub utara) untuk mempertahankan fluks ke dalam. Latihan: tentukan arah arus induksi saat kutub selatan mendekati kumparan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan persamaan Maxwell-Ampère dalam bentuk diferensial vektor penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib untuk memahami asal gaya lawan pada generator (Bab 5) dan GGL lawan pada motor (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan hukum Lenz seolah arus induksi selalu menciptakan medan yang berlawanan dengan medan utama dalam segala situasi.</p>

  <p><strong>Sumber:</strong> Griffiths (2017), Introduction to Electrodynamics, ed. 4, Bab 7; Halliday, Resnick & Walker (2018), Fundamentals of Physics, ed. 11, Bab 30.</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian keselarasan hukum Lenz dengan kekekalan energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan melalui uji kontradiksi bahwa ketiadaan tanda negatif akan melahirkan energi listrik cuma-cuma yang melanggar hukum termodinamika pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario kontradiksi jika arus induksi justru memperkuat gerakan rotor</li>
    <li>Analisis usaha mekanik yang harus diberikan penggerak awal untuk melawan gaya hambat magnetik</li>
    <li>Konversi usaha mekanik tersebut menjadi energi listrik I²·R·t ditambah daya beban</li>
    <li>Keterkaitan langsung antara besar arus beban generator dan beratnya torsi penggerak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Usaha mekanik W_m = ∫ F_lawan · dx (J) yang dilakukan penggerak awal harus lebih besar atau sama dengan energi listrik W_e = ∫ e · i · dt (J).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada generator ideal tanpa rugi: F_lawan · v = B · I · l · v = (B · l · v) · I = e · I, memastikan laju kerja mekanik tepat sama dengan daya listrik yang dibangkitkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konduktor l = 0,4 m di medan 0,8 T bergerak pada 15 m/s (e = 4,80 V). Jika dihubungkan ke beban sehingga I = 10 A, timbul gaya hambat F = 0,8 × 10 × 0,4 = 3,20 N, dan F·v = 48,0 W = e·I. Latihan: hitung kenaikan F_lawan jika arus beban naik menjadi 25 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Arah gesekan bantalan dan hambatan udara dipisahkan dari analisis gaya elektromagnetik murni ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan pondasi fisik sebelum penurunan kesetaraan daya E·I_a = T·ω di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira generator yang berputar tanpa beban listrik tetap memerlukan torsi mekanik penuh sama besar seperti saat dibebani arus nominal.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 1; Feynman Lectures on Physics, Vol. II, Bab 17.</p>

  </details>

  <details>
  <summary><h3>C. Gaya hambat elektromagnetik (counter-torque) pada generator berbeban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana arus jangkar yang mengalir pada generator seketika menciptakan torsi magnetik yang melawan arah putar penggerak awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan torsi hambat T_em berlawanan arah ω pada setiap kenaikan arus beban I_a</li>
    <li>Respons kecepatan penggerak awal ketika torsi beban meningkat tiba-tiba</li>
    <li>Pembedaan kondisi generator tanpa beban (I_a ≈ 0) versus berbeban penuh</li>
    <li>Hubungan proporsional antara T_em dan arus jangkar pada fluks konstan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Torsi penggerak awal T_in (N·m) dan torsi lawan elektromagnetik T_em (N·m) saling meniadakan pada kecepatan putar tunak (dω/dt = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan gerak poros generator: J · (dω/dt) = T_in − T_em − T_rugi, di mana J momen inersia total (kg·m²) dan T_em = K_a · Φ · I_a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada generator ideal dengan K_a · Φ = 1,91 N·m/A dan kecepatan konstan, kenaikan arus beban dari 0 A menjadi 50 A menuntut penggerak awal memasok tambahan torsi 1,91 × 50 = 95,5 N·m. Latihan: jelaskan apa yang terjadi pada kecepatan rotor jika I_a tiba-tiba melonjak namun T_in belum dinaikkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme gubernur kecepatan turbin maupun sistem kendali eksitasi otomatis AVR.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 langsung ke analisis prinsip generator (Bab 5) dan neraca daya (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tegangan terminal generator ditentukan oleh energi mekanik tanpa memperhitungkan gaya balik saat arus mulai mengalir.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 3; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>D. Arus eddy sebagai manifestasi hukum Lenz dalam inti besi jangkar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kemunculan arus pusar (eddy current) dalam inti feromagnetik jangkar yang berputar di bawah kutub dan dampak rugi dayanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme pembentukan lintasan arus tertutup di dalam inti besi padat</li>
    <li>Arah arus eddy yang melawan perubahan fluks dan menghasilkan pemanasan Joule</li>
    <li>Prinsip laminasi pelat baja silikon berlapis isolasi tipis untuk menaikkan resistansi lintasan</li>
    <li>Pengaruh frekuensi putar f_e dan ketebalan laminasi t terhadap besar rugi arus eddy</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi arus eddy P_e (W) terjadi dalam volume inti V_inti (m³) dengan ketebalan pelat laminasi t (m) dan kerapatan fluks puncak B_m (T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan Steinmetz empiris untuk arus eddy: P_e = K_e · B_m² · f_e² · t² · V_inti. Memotong ketebalan pelat menjadi setengahnya menurunkan rugi arus eddy menjadi seperempatnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu inti memiliki P_e = 160 W pada ketebalan laminasi 1,0 mm, menggantinya dengan laminasi 0,5 mm pada B_m dan f_e yang sama menurunkan rugi menjadi 160 × (0,5/1,0)² = 40 W. Latihan: hitung perubahan P_e jika kecepatan putar (dan f_e) naik 1,5 kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Formula terperinci untuk desain inti baja silikon berorientasi butir tidak dibahas di luar prinsip dasar rugi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan langsung saat memetakan rugi-rugi besi pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira inti besi jangkar mesin DC dapat dibuat dari satu balok baja pejal karena arus terminalnya searah.</p>

  <p><strong>Sumber:</strong> IEC 60404-2; Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 1.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan polaritas terminal berdasarkan arah putar dan kutub medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan tanda Faraday-Lenz untuk memprediksi polaritas positif-negatif terminal jangkar saat arah putar atau kutub medan dibalik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek membalik arah putaran rotor terhadap polaritas GGL terinduksi</li>
    <li>Efek membalik arah arus eksitasi (menukar kutub N-S) terhadap polaritas GGL</li>
    <li>Efek membalik keduanya secara serentak yang mempertahankan polaritas asli</li>
    <li>Pentingnya menjaga polaritas konsisten saat menghubungkan instrumen ukur DC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda polaritas terminal jangkar (A1–A2) mengikuti tanda perkalian arah fluks (+Φ atau −Φ) dengan arah kecepatan (+ω atau −ω).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tanda: sgn(E_g) = sgn(Φ) · sgn(ω). Perubahan satu faktor membalik tanda E_g, sedangkan perubahan dua faktor meniadakan pembalikan tanda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika generator berputar searah jarum jam dengan kutub utara di kiri menghasilkan A1 positif terhadap A2, maka membalik arah putaran menjadi berlawanan jarum jam membuat A2 positif terhadap A1. Latihan: tentukan polaritas A1–A2 jika putaran dibalik sekaligus kutub magnet N-S ditukar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan prosedur sinkronisasi paralel dua generator DC (topik lanjutan di Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan orientasi ruang tiga dimensi bagi kaidah tangan kanan dan kiri Fleming pada Bab 5–6.</p>

  <h4>Kesalahan umum</h4>
  <p>Membingungkan pengaruh pembalikan arah putar dengan pengaruh perubahan besarnya kecepatan putar terhadap polaritas.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; IEEE Std 113-1985.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Fluks Magnetik, Kerapatan Fluks, dan Geometri Celah Udara Mesin DC</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan analisis kuantitatif pada medan magnet celah udara mesin DC—mulai dari hubungan fluks dan kerapatan fluks, kurva saturasi inti, hingga jumlah kutub magnetik.</p>

  <details>
  <summary><h3>A. Hubungan fluks magnetik per kutub dan kerapatan fluks celah udara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fluks magnetik per kutub dari kerapatan fluks rata-rata serta luas penampang aktif sepatu kutub.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan fluks per kutub Φ dengan fluks total yang keluar dari seluruh kutub utara</li>
    <li>Pengaruh jari-jari jangkar r dan panjang aksial inti l terhadap luas pole face</li>
    <li>Distribusi fluks merata di bawah sepatu kutub vs fluks bocor (fringing)</li>
    <li>Cara membaca nilai B_g tipikal pada mesin DC skala kecil dan menengah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluks per kutub Φ (Wb), kerapatan fluks celah udara B_g (T), kisar kutub τ_p = (2π·r)/P (m), dan faktor rasio busur kutub ψ_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus dasar: Φ = B_g · A_p = B_g · ψ_p · τ_p · l. Untuk mesin silindris 4-kutub dengan diameter 0,20 m, τ_p = π·0,20/4 = 0,1571 m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan D = 0,20 m, P = 4, l = 0,22 m, ψ_p = 0,70, dan B_g = 0,85 T, maka A_p = 0,70 × 0,1571 × 0,22 = 0,0242 m² dan Φ = 0,85 × 0,0242 = 0,0206 Wb. Latihan: hitung B_g yang diperlukan agar Φ = 0,025 Wb pada geometri sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan kerapatan fluks celah alur (slot opening) yang dimodelkan melalui faktor Carter dalam desain lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan nilai numerik Φ yang akan dipakai langsung pada perhitungan E_g (Bab 7) dan torsi (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan B_g dengan seluruh luas permukaan tabung rotor tanpa membaginya dengan jumlah kutub P.</p>

  <p><strong>Sumber:</strong> Pyrhönen et al. (2014), Design of Rotating Electrical Machines, ed. 2, Bab 3; Chapman (2012), Bab 1.</p>

  </details>

  <details>
  <summary><h3>B. Rangkaian magnetik seri-paralel dan jalur balik rangka mesin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan lintasan fluks tertutup dari kutub utara melewati celah udara, inti jangkar, kutub selatan, hingga kembali lewat rangka stator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep percabangan fluks menjadi Φ/2 pada inti jangkar dan rangka (yoke)</li>
    <li>Analogi hukum Ohm magnetik: MMF = Φ · ℛ terhadap V = I · R</li>
    <li>Perbandingan dominasi reluktansi celah udara terhadap reluktansi inti besi</li>
    <li>Dampak ketidaksamaan celah udara terhadap ketidakseimbangan fluks antar-kutub</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya gerak magnet ℱ = N_f · I_f (A·lilitan) mendorong fluks Φ (Wb) melewati reluktansi total ℛ_tot (A·lilitan/Wb).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum Hopkinson: ℱ = Φ · (ℛ_g + ℛ_inti). Pada celah udara ganda per pasangan kutub, ℛ_g = 2δ / (μ_0 · A_g).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk celah udara δ = 1,5 mm pada tiap kutub (total 3 mm per pasangan kutub) dengan A_g = 0,024 m² dan Φ = 0,020 Wb, MMF celah udara adalah ℱ_g = 0,020 × 0,003 / (1,2566×10⁻⁶ × 0,024) = 1.989 A·lilitan. Latihan: hitung arus eksitasi I_f jika belitan medan memiliki 500 lilitan per pasang kutub (abaikan inti).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis non-linear elemen hingga (FEA) 2D/3D tidak dibahas dalam buku pengantar prinsip ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal fisik fluks Φ sebelum membahas karakteristik saturasi (Subbab 4.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya satu celah udara padahal jalur magnetik tertutup selalu melintasi celah udara dua kali (keluar utara dan masuk selatan).</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 1; Sen (2014), Bab 1.</p>

  </details>

  <details>
  <summary><h3>C. Kurva magnetisasi B–H dan efek saturasi feromagnetik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menginterpretasikan kurva magnetisasi inti mesin DC dan menjelaskan mengapa GGL tidak lagi naik linear saat arus medan dinaikkan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga daerah kurva B–H: linear, lutut saturasi (knee), dan jenuh dalam</li>
    <li>Hubungan langsung antara kurva B–H material dan kurva tegangan terbuka (OCC) mesin DC</li>
    <li>Alasan praktis operasi mesin DC tepat di sekitar lutut kurva saturasi</li>
    <li>Fenomena histeresis magnetik dan munculnya fluks sisa (remanen)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Permeabilitas relatif μ_r = B / (μ_0 · H) menurun tajam melewati titik lutut saturasi; B_r (T) adalah rapat fluks sisa saat H = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaitan langsung pada kecepatan konstan N_0: E_0(I_f) = K_e · N_0 · Φ(I_f), sehingga bentuk kurva E_0 vs I_f merupakan bayangan berskala dari kurva magnetisasi Φ vs I_f.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika peningkatan I_f dari 0 A ke 1,0 A menaikkan E_0 dari 10 V (residu) ke 160 V, namun kenaikan dari 1,0 A ke 2,0 A hanya menaikkan E_0 ke 235 V, mesin jelas telah masuk ke daerah saturasi. Latihan: tentukan kemiringan ΔE_0/ΔI_f di daerah linear dan saturasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail perancangan eksitasi generator shunt yang memanfaatkan fluks sisa dijelaskan penuh di Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca menghindari asumsi keliru bahwa Φ selalu berbanding lurus dengan I_f di Bab 7 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan tegangan GGL dapat dilipatgandakan dua kali hanya dengan menggandakan arus medan pada mesin yang sudah jenuh.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 1 & 7; IEC 60404-2.</p>

  </details>

  <details>
  <summary><h3>D. Fluks bocor (leakage flux) dan koefisien kebocoran magnetik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan fluks berguna yang memotong konduktor jangkar dari fluks bocor yang melompat langsung antar-kutub bersebelahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan fluks bocor melalui ruang antar-sepatu kutub tanpa memasuki inti jangkar</li>
    <li>Definisi faktor kebocoran Hopkinson σ_l = Φ_kutub / Φ_berguna</li>
    <li>Pengaruh geometri kutub ramping vs pendek terhadap persentase fluks bocor</li>
    <li>Dampak fluks bocor pada kebutuhan GGM kumparan medan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluks berguna Φ (Wb) melintasi celah udara ke jangkar; fluks total kutub Φ_t = Φ + Φ_bocor; koefisien kebocoran σ_l ≥ 1 (lazimnya 1,10–1,25).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan fluks total kutub: Φ_t = σ_l · Φ. Hanya komponen Φ (bukan Φ_t) yang dimasukkan ke persamaan GGL E_g dan torsi T_em.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin dengan fluks celah udara Φ = 0,020 Wb dan σ_l = 1,18 membutuhkan kutub dan rangka yang mampu menampung Φ_t = 1,18 × 0,020 = 0,0236 Wb tanpa jenuh dini. Latihan: hitung fraksi fluks bocor dalam persen terhadap Φ_t.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan formula empiris Pohl atau Roters untuk estimasi permeansi ruang antar-kutub.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemodelan celah udara sebelum analisis GGL induksi Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan fluks total kutub (termasuk bocor) ke rumus GGL sehingga prediksi tegangan selalu meleset terlalu tinggi.</p>

  <p><strong>Sumber:</strong> Pyrhönen et al. (2014), Design of Rotating Electrical Machines, ed. 2, Bab 3; Sen (2014), Bab 1.</p>

  </details>

  <details>
  <summary><h3>E. Jumlah kutub magnetik genap (P) dan simetri medan melingkar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa mesin DC selalu mempunyai jumlah kutub genap serta pengaruh P terhadap kerapatan belitan dan frekuensi internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan topologi bahwa setiap kutub utara memerlukan kutub selatan sebagai jalur balik</li>
    <li>Konfigurasi dasar 2-kutub, 4-kutub, dan 6-kutub pada rotor berdiameter berbeda</li>
    <li>Hubungan antara sudut mekanik θ_m dan sudut listrik θ_e = (P/2) · θ_m</li>
    <li>Kaitan jumlah kutub dengan penurunan volume besi rangka (yoke)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P adalah bilangan genap positif (2, 4, 6, ...); sudut kisar kutub dalam derajat mekanik adalah 360° / P, setara tepat 180° listrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi sudut: θ_e = (P / 2) · θ_m. Satu putaran penuh mekanik (360°) mencakup P/2 siklus penuh gelombang GGL internal di dalam sebuah konduktor jangkar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin DC 4-kutub, satu putaran mekanik menghasilkan 2 siklus listrik penuh (720° listrik); posisi mekanik 45° setara dengan 90° listrik (puncak GGL di bawah kutub). Latihan: tentukan posisi mekanik puncak GGL kedua pada mesin 6-kutub.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaruh P terhadap jumlah sikat dan desain mekanis pemegang sikat tidak dibahas di buku ini (lihat Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi faktor P/A pada Bab 7 (GGL), Bab 8 (torsi), dan Bab 12 (belitan lap vs wave).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memperbanyak jumlah kutub pada mesin selalu berarti menaikkan kecepatan putar rotor seperti pada rumus terbalik mesin AC.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; Chapman (2012), Bab 7.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Prinsip Generator DC dan Kaidah Tangan Kanan Fleming</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada prinsip pembangkitan tegangan gerak di dalam generator DC menggunakan kaidah tangan kanan Fleming serta pengamatan posisi sikat netral ideal.</p>

  <details>
  <summary><h3>A. Geometri tiga sumbu kaidah tangan kanan Fleming</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kaidah tangan kanan Fleming secara benar untuk memetakan arah medan magnet, gerakan konduktor, dan arah arus induksi generator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan jari telunjuk (medan B dari utara ke selatan), ibu jari (arah gerak v), dan jari tengah (arus induksi I)</li>
    <li>Syarat ketiga jari saling tegak lurus membentuk koordinat tangan kanan</li>
    <li>Pembedaan tegas bahwa kaidah tangan kanan berlaku khusus untuk pembangkit (generator)</li>
    <li>Keterkaitan kaidah tangan kanan dengan perkalian silang v × B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah arus konvensional I mengalir searah gaya per satuan muatan positif E_ind = v × B (N/C atau V/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji vektor ortogonal: jika B mengarah ke kanan (+x) dan v mengarah ke atas (+y), maka v × B mengarah keluar bidang (+z) pada sistem tangan kanan—cocok dengan jari tengah tangan kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konduktor jangkar di bawah kutub utara (B ke kanan) bergerak ke atas: jari telunjuk ke kanan, ibu jari ke atas, maka jari tengah menunjuk keluar bidang (tanda titik). Latihan: tentukan arah arus konduktor yang bergerak ke bawah di bawah kutub selatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menentukan arah arus konvensional; aliran elektron bergerak berlawanan arah dengan jari tengah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan langsung dari kaidah tangan kiri Fleming untuk motor pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tangan kiri saat menganalisis generator sehingga arah arus yang diperoleh terbalik 180°.</p>

  <p><strong>Sumber:</strong> Hughes & Drury (2019), Electric Motors and Drives, ed. 5, Bab 3; Chapman (2012), Bab 1 & 7.</p>

  </details>

  <details>
  <summary><h3>B. Simulasi satu lilitan berputar pada generator DC dua kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri arah arus pada kedua sisi konduktor (AB dan CD) dalam empat kuadran sudut putar 0°, 90°, 180°, dan 270°.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi nol induksi saat bidang lilitan berada pada bidang netral (tegak lurus fluks)</li>
    <li>Arah arus di sisi AB saat berada di bawah kutub utara vs saat berpindah ke kutub selatan</li>
    <li>Penjumlahan seri GGL sisi AB dan sisi CD karena arah arusnya berlawanan dalam ruang tetapi searah sepanjang keliling lilitan</li>
    <li>Bukti bahwa satu putaran menghasilkan dua puncak GGL berlawanan polaritas pada sisi kawat yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisi lilitan AB dan CD terpisah tepat satu kisar kutub (180° listrik); arah arus masuk (silang ⊗) dan keluar (titik ⊙) selalu berpasangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada posisi sudut maksimum (θ_e = 90°), kedua sisi kawat menyumbang tegangan sama besar: e_lilitan = 2 · B · l · v.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu sisi kawat panjang 0,30 m di medan 0,75 T bergerak dengan v = 10 m/s, tegangan satu sisi adalah 2,25 V dan total satu lilitan penuh mencapai 4,50 V puncak. Latihan: hitung sudut saat e_lilitan turun menjadi tepat 2,25 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyearahan mekanis menggunakan cincin belah hanya disinggung sebatas fungsi pembalikan koneksi eksternal; konstruksi komutator dirujuk ke Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip GGL gerak (Bab 2) ke pembentukan tegangan terminal searah (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua sisi kawat saling meniadakan tegangan karena keduanya berada di dalam medan magnet yang sama.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan polaritas GGL internal terhadap arah arus keluar beban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sifat sumber tegangan aktif di mana arus konvensional keluar dari terminal positif pada mode generator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran jangkar generator sebagai sumber tegangan dengan E_g > V_t saat berbeban</li>
    <li>Penentuan kutub positif dan negatif pada gambar penampang melintang jangkar</li>
    <li>Pergeseran distribusi titik dan silang di seluruh keliling alur rotor</li>
    <li>Pemeriksaan konsistensi dengan persamaan sirkuit jangkar V_t = E_g − I_a · R_a</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus keluar positif meninggalkan kutub terminal positif generator; drop tegangan internal I_a · R_a (V) mengurangi tegangan terminal V_t (V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan tegangan mode generator: V_t = E_g − I_a · R_a. Karena R_a > 0 dan I_a > 0 saat berbeban, selalu berlaku E_g > V_t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Generator dengan V_t = 220 V, I_a = 50 A, dan R_a = 0,4 Ω wajib membangkitkan E_g = 220 + (50 × 0,4) = 240 V. Latihan: berapa nilai V_t jika arus beban turun menjadi 20 A pada E_g tetap?</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan jatuh tegangan sikat tetap (sekitar 2 V) yang dirinci khusus pada Bab 16 dan Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur pembeda langsung terhadap persamaan motor V_t = E_b + I_a · R_a pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis V_t = E_g + I_a · R_a untuk generator sehingga tegangan terminal terlihat lebih besar dari GGL internalnya.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>D. Energi mekanik penggerak awal dan peran frekuensi putar minimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis hubungan antara torsi penggerak awal (prime mover), kecepatan putar, dan daya keluaran listrik generator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenis penggerak awal umum: turbin air, turbin uap, mesin diesel, atau motor uji</li>
    <li>Ketergantungan linear tegangan GGL tanpa beban terhadap kecepatan putar</li>
    <li>Peningkatan kebutuhan torsi poros seiring penambahan beban resistif</li>
    <li>Batas kecepatan mekanik aman berdasarkan tegangan dan inersia rotor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya mekanik poros P_in = T_in · ω (W); daya listrik internal P_em = E_g · I_a (W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada generator tanpa rugi besi/gesekan: T_in = P_em / ω = (E_g · I_a) / ω. Penurunan kecepatan 20% saat beban konstan memaksa kenaikan arus atau penurunan daya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Generator dengan E_g = 240 V dan I_a = 50 A pada 1.200 rpm (ω = 125,66 rad/s) menyerap daya elektromagnetik 12.000 W dan menuntut torsi 95,49 N·m dari penggerak awal. Latihan: hitung torsi jika kecepatan turun menjadi 1.000 rpm tetapi P_em dijaga 12 kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan kurva efisiensi mesin penggerak awal atau regulator bahan bakar diesel.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip generator ke analisis neraca daya lengkap di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tegangan keluaran generator akan tetap konstan walau kecepatan penggerak awal anjlok saat beban penuh.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; IEC 60034-1:2022.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan uji diagnostik arah arus dan torsi pada mode generator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa verifikasi cepat untuk memastikan analisis generator konsisten secara arah vektor dan keseimbangan daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi arah B dari kutub utara ke kutub selatan melintasi celah udara</li>
    <li>Verifikasi arah gerak v sesuai putaran rotor pada titik konduktor yang ditinjau</li>
    <li>Verifikasi arah arus I dengan kaidah tangan kanan Fleming</li>
    <li>Verifikasi balik: masukkan arah I tersebut ke kaidah tangan kiri untuk membuktikan timbul torsi hambat berlawanan v</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji silang kanan-kiri adalah prosedur membuktikan konsistensi hukum Lenz pada titik kerja generator yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika tangan kanan memberi arah arus I pada kecepatan v, maka menerapkan tangan kiri pada arah I dan B yang sama wajib menghasilkan gaya F yang tepat berlawanan arah dengan v (F · v < 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di bawah kutub utara (B ke kanan), konduktor bergerak ke atas → tangan kanan memberi I keluar bidang → tangan kiri pada I keluar bidang dan B ke kanan memberi gaya F ke bawah (melawan gerak). Latihan: lakukan uji silang yang sama untuk sisi konduktor di bawah kutub selatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi fluks celah udara belum terdistorsi berat oleh reaksi jangkar (dibahas dasar di Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup Bab 5 menuju prinsip motor DC pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan uji silang arah torsi sehingga tidak menyadari adanya kesalahan tanda saat menggambar diagram penampang.</p>

  <p><strong>Sumber:</strong> Hughes & Drury (2019), Electric Motors and Drives, ed. 5, Bab 3; Sadiku (2018), Bab 9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Prinsip Motor DC, Gaya Lorentz, dan Kaidah Tangan Kiri Fleming</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana konduktor berarus di dalam medan magnet celah udara mengalami gaya Lorentz tangensial yang disintesis menjadi torsi putar motor melalui kaidah tangan kiri Fleming.</p>

  <details>
  <summary><h3>A. Gaya Lorentz pada konduktor berarus dalam medan magnet seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besar dan arah gaya elektromagnetik pada satu kawat jangkar lurus berarus I di bawah sepatu kutub magnet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan gaya makroskopik F = B·I·l dari gaya Lorentz pada muatan pembawa arus</li>
    <li>Faktor sin(θ) bila kawat membentuk sudut miring terhadap garis gaya medan</li>
    <li>Proporsionalitas langsung gaya terhadap rapat fluks B, arus konduktor I, dan panjang aktif l</li>
    <li>Arah vektor gaya tegak lurus terhadap bidang yang memuat vektor I dan B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya F (N), kerapatan fluks B (T), arus satu konduktor I_c (A), dan panjang efektif konduktor di bawah kutub l (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk vektor: F = I_c · (l × B). Besarnya: F = B · I_c · l · sin(θ); pada kondisi ortogonal di bawah sepatu kutub, F = B · I_c · l.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konduktor aktif sepanjang 0,4 m dialiri arus 40 A di dalam medan celah udara 0,8 T secara tegak lurus mengalami gaya F = 0,8 × 40 × 0,4 = 12,80 N. Latihan: tentukan arus yang diperlukan agar menghasilkan gaya 20 N pada medan dan panjang yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan gaya tarik radial antar-besi kutub dan gigi rotor akibat energi reluktansi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar fisik untuk torsi total rotor (Bab 8) dan kaidah tangan kiri (Subbab 6.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan arus total terminal jangkar I_a sebagai arus satu konduktor tanpa membaginya dengan jumlah jalur paralel A.</p>

  <p><strong>Sumber:</strong> Griffiths (2017), Introduction to Electrodynamics, ed. 4, Bab 5; Chapman (2012), Bab 1.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan kaidah tangan kiri Fleming untuk penentuan arah putar motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ketiga jari tangan kiri secara ortogonal untuk meramalkan arah dorongan tangensial pada rotor motor DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Telunjuk menunjuk arah medan B (U → S), jari tengah menunjuk arah arus I, ibu jari menunjuk arah gaya/putar F</li>
    <li>Pembuktian kesetaraan orientasi tangan kiri dengan perkalian vektor I·(l × B)</li>
    <li>Penerapan terpisah pada sisi konduktor di bawah kutub utara dan kutub selatan</li>
    <li>Alasan timbulnya kopel putar (dua gaya sejajar berlawanan arah) pada satu lilitan rotor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kopel torsi dibentuk oleh sepasang gaya F bernilai sama yang bekerja pada jarak diameter rotor 2r (m) dengan arah tangensial berlawanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika B ke kanan (+x) dan arus masuk bidang (−z), maka l × B mengarah ke atas (+y), sesuai arah ibu jari tangan kiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konduktor kiri di bawah kutub utara (B ke kanan) dialiri arus masuk bidang → tangan kiri memberi gaya ke atas. Konduktor kanan di bawah kutub selatan dialiri arus keluar bidang → gaya ke bawah, menghasilkan kopel putar searah jarum jam. Latihan: ramalkan arah putar jika arus jangkar dibalik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme penukaran arus mekanis di sikat pada garis netral (dibahas di Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan simetris dengan kaidah tangan kanan Fleming pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar memakai tangan kanan saat menebak arah putar motor sehingga prediksi rotasi terbalik.</p>

  <p><strong>Sumber:</strong> Hughes & Drury (2019), Electric Motors and Drives, ed. 5, Bab 3; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>C. Pembalikan arah putar motor DC melalui kutub medan atau arus jangkar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara analitis syarat fisik membalik arah putaran motor DC tanpa menimbulkan kegagalan kopling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membalik arah arus jangkar saja menghasilkan pembalikan arah torsi dan putaran</li>
    <li>Membalik arah arus medan (menukar kutub N-S) saja juga membalik arah putaran</li>
    <li>Membalik polaritas sumber suplai utama secara serentak pada motor self-excited mempertahankan arah putaran semula</li>
    <li>Implikasi keselamatan saat melakukan pembalikan arah putar pada rotor berinersia tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah torsi elektromagnetik mengikuti sgn(T_em) = sgn(Φ) · sgn(I_a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Logika tanda: (−Φ)(+I_a) = −T_em; (+Φ)(−I_a) = −T_em; (−Φ)(−I_a) = +T_em.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah motor yang berputar searah jarum jam pada (+Φ, +I_a) tetap berputar searah jarum jam bila kedua kabel suplai utama (+ dan −) ditukar secara serentak karena baik Φ maupun I_a berubah tanda bersama-sama. Latihan: sebutkan modifikasi sambungan tunggal agar arah putarnya berbalik.</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkaian kontaktor forward-reverse industri dan prosedur pengereman plugging tidak dibahas rinci (rujuk Buku 03 & Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan dasar pemahaman transisi kuadran operasi pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar kedua kutub baterai suplai utama lalu heran mengapa motor tetap berputar ke arah yang sama.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 8; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>D. Timbulnya tegangan balik segera setelah rotor motor mulai berputar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan aksi motor dan aksi generator yang muncul bersamaan saat konduktor jangkar berarus ikut memotong fluks medan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat rotor berputar akibat gaya Lorentz, konduktor yang sama otomatis memotong garis gaya fluks</li>
    <li>Arah tegangan balik yang ditentukan tangan kanan selalu berlawanan dengan arus suplai</li>
    <li>Mekanisme inilah yang membuktikan generator dan motor selalu hadir bersama di dalam satu mesin DC</li>
    <li>Pengurangan arus jangkar dari nilai puncak awal ke nilai kerja tunak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan balik atau GGL lawan E_b (V) adalah tegangan induksi rotasi yang muncul pada jangkar saat motor berputar dengan kecepatan ω (rad/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan arus jangkar motor: I_a = (V_t − E_b) / R_a. Karena E_b sebanding dengan N, kenaikan kecepatan menurunkan I_a hingga T_em seimbang dengan torsi beban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V_t = 220 V dan R_a = 0,4 Ω, saat rotor diam (E_b = 0) arus awal mencapai 220 / 0,4 = 550 A; ketika rotor berputar dan E_b mencapai 200 V, arus kerja tunak turun menjadi (220 − 200) / 0,4 = 50 A. Latihan: hitung arus bila beban memperlambat motor sehingga E_b turun menjadi 188 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendalaman kurva pengaturan arus otomatis dan proteksi starting dipisahkan ke Bab 11 dan Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke Bab 10 (perbandingan mode) dan Bab 11 (back-EMF).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira motor DC hanya berupa beban resistansi murni R_a ketika berputar pada kecepatan nominal.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; Chapman (2012), Bab 8.</p>

  </details>

  <details>
  <summary><h3>E. Distribusi kontribusi gaya tangensial seluruh konduktor aktif di rotor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa hanya sebagian konduktor di bawah busur kutub yang aktif menyumbang torsi pada satu saat tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontribusi torsi maksimum pada konduktor yang tepat berada di tengah sepatu kutub</li>
    <li>Kontribusi nol pada konduktor yang sedang melintasi zona netral antar-kutub</li>
    <li>Penggunaan faktor rasio busur kutub dalam merata-ratakan kerapatan fluks</li>
    <li>Alasan penyebaran konduktor merata di sekeliling alur memperhalus riak torsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konduktor aktif total Z dibagi menjadi Z · ψ_p konduktor di bawah pengaruh kutub efektif pada setiap saat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Torsi rata-rata dihasilkan oleh penjumlahan torsi semua Z konduktor menggunakan kerapatan fluks rata-rata B_avg = Φ / (τ_p · l).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika mesin 4-kutub memiliki Z = 600 konduktor dengan rasio busur kutub 0,70, pada setiap saat sekitar 420 konduktor berada aktif di bawah kutub dan 180 konduktor berada di zona interpolar. Latihan: jelaskan efek memperbanyak jumlah slot rotor terhadap kemulusan torsi sesaat.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis harmonik slot dan cogging torque tidak menjadi bagian dari buku prinsip ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi penjumlahan konduktor bagi derivasi torsi total di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh konduktor yang ada di alur rotor mengalami gaya Lorentz maksimum yang sama besarnya setiap saat.</p>

  <p><strong>Sumber:</strong> Pyrhönen et al. (2014), Design of Rotating Electrical Machines, ed. 2, Bab 3; Sen (2014), Bab 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Penurunan Rumus GGL Induksi Jangkar (E_g dan E_b)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus baku tegangan induksi jangkar E = (Φ·Z·N·P)/(60·A) dari hukum Faraday secara bertahap dan menganalisis sensitivitas setiap parameternya.</p>

  <details>
  <summary><h3>A. Derivasi E = (Φ·Z·N·P) / (60·A) dari hukum Faraday</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan GGL rata-rata mesin DC mulai dari fluks yang dipotong satu konduktor selama satu putaran penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fluks total yang dipotong satu konduktor dalam satu putaran adalah P · Φ</li>
    <li>Waktu untuk satu putaran penuh adalah 60 / N detik</li>
    <li>GGL rata-rata satu konduktor menjadi (P · Φ · N) / 60 volt</li>
    <li>Perkalian dengan jumlah konduktor seri per jalur paralel (Z / A) menghasilkan rumus akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P = jumlah kutub, Φ = fluks per kutub (Wb), Z = total konduktor aktif jangkar, N = kecepatan putar (rpm), dan A = jumlah jalur paralel jangkar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>E = (P · Φ · Z · N) / (60 · A) = K_e · Φ · N, dengan K_e = (P · Z) / (60 · A) (V·min/Wb).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin 4-kutub dengan Φ = 0,02 Wb, Z = 600, N = 1.200 rpm, dan belitan lap (A = 4) menghasilkan E = (4 × 0,02 × 600 × 1.200) / (60 × 4) = 240,0 V. Latihan: hitung ulang E apabila kecepatan dinaikkan menjadi 1.500 rpm.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus mengasumsikan simetri semua jalur paralel dan kondisi kecepatan tunak tanpa lonjakan transien.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus inti yang digunakan kembali pada Bab 8–19 dan seluruh seri Mesin Arus Searah.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah lilitan (turns) alih-alih jumlah konduktor aktif Z sehingga hasil GGL hanya setengah dari nilai sebenarnya (1 lilitan = 2 konduktor).</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>B. Konstanta tegangan K_e dalam basis kecepatan rpm vs rad/s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan dua bentuk konstanta mesin (berbasis rpm N dan berbasis kecepatan sudut ω) agar tidak terjadi kesalahan faktor konversi 2π/60.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi K_e = (P·Z)/(60·A) untuk persamaan E = K_e · Φ · N</li>
    <li>Definisi K_a = (P·Z)/(2π·A) untuk persamaan E = K_a · Φ · ω</li>
    <li>Rasio eksak antara K_e dan K_a adalah 2π/60 ≈ 0,10472</li>
    <li>Kesamaan nilai numerik K_a (V·s/rad) dengan konstanta torsi (N·m/A) dalam satuan SI</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>K_a = (P · Z) / (2π · A) (tanpa dimensi jika ditulis Wb⁻¹·V·s/rad), sedangkan K_e = (2π/60) · K_a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan: E = K_a · Φ · ω = K_e · Φ · N. Pada ω dalam rad/s: E / ω = T / I_a = K_a · Φ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk P = 4, Z = 600, dan A = 4: K_a = (4 × 600) / (2π × 4) = 95,493 dan K_e = (4 × 600) / (60 × 4) = 10 (sehingga pada Φ = 0,02 Wb diperoleh K_e · Φ = 0,20 V/rpm). Cek pada Φ = 0,02 Wb dan ω = 125,66 rad/s: E = 95,493 × 0,02 × 125,66 = 240,0 V. Latihan: hitung K_a dan K_e jika A diubah menjadi 2 (gelombang).</p>

  <h4>Batas Cakupan</h4>
  <p>Dalam literatur Amerika lama, satuan kecepatan sering memakai rpm dan torsi dalam lb·ft sehingga faktor konversi berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan identitas penting K_a · Φ pada pembuktian kesetaraan daya (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan konstanta K_a (basis rad/s) dengan kecepatan N dalam satuan rpm.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; IEEE Std 113-1985.</p>

  </details>

  <details>
  <summary><h3>C. Analisis sensitivitas E terhadap variasi N, Φ, Z, dan P/A</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur secara kuantitatif persentase perubahan tegangan induksi apabila salah satu parameter desain atau operasi diubah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan linear E terhadap N pada fluks tetap (dE/dN = K_e · Φ)</li>
    <li>Hubungan linear E terhadap Φ pada kecepatan tetap, dibatasi kejenuhan magnetik</li>
    <li>Pengaruh jumlah jalur paralel A terhadap tegangan dan kapasitas arus</li>
    <li>Konsekuensi rasio P/A = 1 pada belitan lap dibanding P/2 pada belitan wave</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas ternormalisasi (elastisitas) didefinisikan sebagai (ΔE/E) / (Δx/x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam daerah tak jenuh dan A konstan: ΔE/E ≈ ΔΦ/Φ + ΔN/N (untuk perubahan kecil). Menggandakan Z atau membagi dua A menggandakan tegangan E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kecepatan turun 5% dan fluks dinaikkan 5% secara serentak, tegangan induksi tetap nyaris konstan: 0,95 × 1,05 = 0,9975 (−0,25%). Latihan: hitung perubahan persentase E bila kecepatan naik 10% sedangkan fluks melemah 8%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan pengaruh perubahan suhu terhadap resistansi belitan yang menurunkan V_t (dibahas pada Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori rumus dengan praktik regulasi tegangan dasar dan transisi mode (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan persentase perubahan besar tanpa memperhatikan efek suku silang saat variasi melampaui 20%.</p>

  <p><strong>Sumber:</strong> Sen (2014), Principles of Electric Machines and Power Electronics, ed. 3, Bab 4; Chapman (2012), Bab 7.</p>

  </details>

  <details>
  <summary><h3>D. Kesamaan rumus E_g pada generator dan E_b pada motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa rumus pembangkitan tegangan internal generator (E_g) dan GGL lawan motor (E_b) identik secara matematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan mekanisme fisis pemotongan garis gaya magnet oleh rotor berputar</li>
    <li>Perbedaan makna fungsional: E_g sebagai sumber keluaran vs E_b sebagai pembatas arus masukan</li>
    <li>Perbedaan nilai relatif terhadap tegangan terminal V_t (E_g > V_t, E_b < V_t)</li>
    <li>Kesederhanaan analisis ketika satu persamaan E = K_a · Φ · ω dipakai untuk kedua mode</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi E_g dipakai pada mode generator dan E_b pada mode motor; keduanya sama-sama menyatakan tegangan internal jangkar dalam volt (V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio tegangan internal terhadap kecepatan selalu memenuhi E_g/ω = E_b/ω = K_a · Φ selama fluks magnetik sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu mesin DC yang sama saat dijalankan sebagai generator pada 1.200 rpm menghasilkan E_g = 240 V. Jika dijalankan sebagai motor pada fluks sama dan 1.000 rpm, maka E_b = 240 × (1.000/1.200) = 200 V. Latihan: tentukan kecepatan motor agar E_b = 220 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbedaan kecil akibat distorsi reaksi jangkar antara mode generator dan motor dibahas dasar di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual perbandingan berdampingan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ada dua rumus berbeda konstanta untuk menghitung GGL generator dan back-EMF motor.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7 & 8; Hughes & Drury (2019), Bab 3.</p>

  </details>

  <details>
  <summary><h3>E. Contoh terstruktur perhitungan GGL untuk variasi geometri belitan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembaca menggunakan persamaan E secara utuh dari data jumlah slot, konduktor per slot, jumlah kutub, dan jenis belitan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara menghitung total konduktor aktif Z = jumlah slot × konduktor per slot</li>
    <li>Pembedaan jumlah lilitan (coil) dan jumlah konduktor aktif (2 × lilitan)</li>
    <li>Pemilihan A = P untuk belitan lap simplex dan A = 2 untuk wave simplex</li>
    <li>Verifikasi kewajaran hasil tegangan terhadap rentang tegangan kerja mesin DC umum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Slot S_slot adalah jumlah alur pada rotor; n_c adalah jumlah konduktor (sisi lilitan) di dalam setiap slot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) Z = S_slot · n_c; (2) tetapkan A; (3) hitung E = (P · Φ · Z · N) / (60 · A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rotor 4-kutub memiliki 30 slot dengan 20 konduktor per slot (Z = 600), Φ = 0,02 Wb, dan N = 1.200 rpm. Untuk belitan lap (A = 4), E = 240 V; untuk belitan wave (A = 2), E = 480 V. Latihan: hitung E untuk mesin 6-kutub dengan 48 slot, 12 konduktor/slot, Φ = 0,015 Wb, 900 rpm, belitan wave.</p>

  <h4>Batas Cakupan</h4>
  <p>Belitan duplex/multiplex tingkat tinggi tidak dihitung rinci di sini (diringkas konsep dasarnya pada Bab 12).</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci keterampilan hitung kuantitatif sebelum masuk ke torsi elektromagnetik (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan jumlah slot dengan jumlah konduktor per slot sehingga memasukkan nilai S_slot langsung sebagai Z.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>F. Pengaruh faktor suhu dan toleransi celah udara terhadap prediksi GGL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai ketidakpastian praktis hasil perhitungan GGL E akibat variasi suhu magnetik dan toleransi mekanis celah udara pada mesin nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi pemasangan sepatu kutub sebesar ±0,1 mm terhadap variasi kerapatan fluks B_g</li>
    <li>Efek perubahan kecil jarak udara terhadap reluktansi dominan ℛ_g</li>
    <li>Stabilitas tegangan E pada mesin eksitasi lilitan tembaga vs penurunan fluks pada suhu tinggi</li>
    <li>Rentang deviasi wajar antara hitungan teoritis dan pembacaan voltmeter laboratorium</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deviasi relatif fluks δΦ/Φ pada celah udara seragam mendekati −δ_tol / δ_nom bila reluktansi inti besi kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Propagasi ketidakpastian linear: ΔE / E ≈ √[(ΔΦ/Φ)² + (ΔN/N)²].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika toleransi celah udara menimbulkan ketidakpastian fluks ±2% dan variasi kecepatan penggerak ±1%, maka ketidakpastian gabungan GGL adalah √(0,02² + 0,01²) = ±2,24%. Pada E = 240 V, rentang normal berada di 234,6 V hingga 245,4 V. Latihan: hitung deviasi tegangan bila ΔΦ/Φ = ±3% dan ΔN/N = ±0,5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan koefisien suhu magnet neodymium/ferit khusus (dibahas pada Buku 05 untuk mesin magnet permanen).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi akurasi praktis perhitungan Bab 7 sebelum digunakan dalam verifikasi uji OCC (Bab 18.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuntut hasil pembacaan voltmeter laboratorium sama persis hingga dua desimal dengan perhitungan ideal tanpa toleransi.</p>

  <p><strong>Sumber:</strong> IEC 60034-1:2022; Pyrhönen et al. (2014), Bab 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Torsi Elektromagnetik, Gaya Tangensial, dan Konstanta Mesin</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus torsi elektromagnetik internal jangkar T_em = (P·Φ·Z·I_a)/(2π·A) dari gaya Lorentz serta membedakannya dari torsi poros berguna.</p>

  <details>
  <summary><h3>A. Penurunan torsi total dari gaya tangensial F = B·I_c·l</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan torsi jangkar T_em secara langsung dari jumlah gaya Lorentz seluruh konduktor dikalikan jari-jari jangkar r.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus tiap konduktor aktif adalah I_c = I_a / A akibat pembagian jalur paralel</li>
    <li>Gaya tangensial satu konduktor rata-rata adalah F_c = B_avg · (I_a/A) · l</li>
    <li>Hubungan B_avg = (P · Φ) / (2π · r · l) meniadakan variabel jari-jari r dan panjang l</li>
    <li>Hasil akhir torsi jangkar murni bergantung pada P, Φ, Z, I_a, dan A</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Torsi internal (developed torque) T_em (N·m) bekerja pada jangkar; r adalah jari-jari inti rotor (m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T_em = Z · F_c · r = Z · [P·Φ / (2π·r·l)] · (I_a/A) · l · r = (P · Φ · Z · I_a) / (2π · A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan P = 4, Φ = 0,02 Wb, Z = 600, I_a = 50 A, dan A = 4: T_em = (4 × 0,02 × 600 × 50) / (2π × 4) = 95,493 N·m. Latihan: hitung T_em bila belitan diubah ke wave (A = 2) dengan arus jangkar I_a tetap 50 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan kontribusi kecil riak torsi alur dan gaya gesekan bantalan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan pasangan persamaan torsi terhadap persamaan GGL pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jari-jari rotor tidak berpengaruh pada desain torsi mesin; padahal r membatasi luas ruang slot untuk Φ dan Z.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>B. Konstanta torsi K_t dan identiknya nilai numerik dengan K_a dalam SI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dalam satuan SI murni, rasio torsi terhadap arus (T/I_a) selalu tepat sama dengan rasio GGL terhadap kecepatan sudut (E/ω).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi konstanta torsi mesin K_t = K_a · Φ (N·m/A)</li>
    <li>Definisi konstanta GGL sudut K_v = K_a · Φ (V·s/rad)</li>
    <li>Bukti dimensional bahwa 1 N·m/A setara persis dengan 1 V·s/rad</li>
    <li>Pemanfaatan sifat ini untuk estimasi cepat torsi hanya dari data uji tegangan terbuka</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan: (N·m)/A = (J)/A = (C·V)/A = (A·s·V)/A = V·s (setara V·s/rad karena radian tak berdimensi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identitas SI: K_t = T_em / I_a = K_a · Φ = E / ω = K_v. Jika konstanta ditulis dalam V/krpm, konversi wajib dilakukan dulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pada contoh Bab 7 memiliki K_a·Φ = 95,493 × 0,02 = 1,9099 V·s/rad. Saat I_a = 50 A, T_em langsung didapat 1,9099 × 50 = 95,493 N·m tanpa perlu mengulang rumus geometri. Latihan: jika uji tanpa beban menunjukkan 180 V pada 1.000 rpm, tentukan torsi internal pada I_a = 25 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku tepat untuk satuan SI; katalog motor yang memakai oz·in/A atau V/krpm membutuhkan faktor konversi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan pembuktian kesetaraan daya elektromekanik pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai konstanta tegangan dalam satuan V/rpm langsung sebagai torsi dalam N·m/A.</p>

  <p><strong>Sumber:</strong> IEEE Std 113-1985; Hughes & Drury (2019), Electric Motors and Drives, ed. 5, Bab 3.</p>

  </details>

  <details>
  <summary><h3>C. Ketidaktergantungan torsi jangkar terhadap kecepatan pada I_a dan Φ tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa rumus torsi internal tidak memuat variabel kecepatan N maupun ω secara eksplisit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Torsi ditentukan langsung oleh interaksi fluks Φ dan arus jangkar I_a</li>
    <li>Peran kecepatan N dalam mengendalikan I_a melalui GGL lawan E_b pada motor</li>
    <li>Perbandingan kondisi rotor terkunci (N = 0) dengan torsi tinggi vs kecepatan nominal</li>
    <li>Batas termal pembatasan arus saat rotor diam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Torsi elektromagnetik T_em = K_a · Φ · I_a bersifat independen terhadap ω selama Φ dan I_a tidak berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila Φ dijaga konstan oleh eksitasi luar, kurva T_em terhadap I_a berupa garis lurus melalui titik asal dengan kemiringan K_a · Φ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baik saat baru start (N = 0) maupun berputar pada 1.200 rpm, jika arus jangkar dijaga tepat 50 A pada Φ = 0,02 Wb dan K_a = 95,493, torsi internal tetap tepat 95,493 N·m. Latihan: jelaskan mengapa motor tidak boleh dibiarkan stall dengan I_a terlalu besar meski torsi yang dihasilkan tampak aman secara mekanik.</p>

  <h4>Batas Cakupan</h4>
  <p>Kurva torsi-kecepatan spesifik untuk motor seri, shunt, dan kompon dikhususkan pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu membedakan perilaku sumber torsi internal dari efek regulasi kecepatan mekanik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira torsi motor DC selalu berbanding lurus dengan kecepatan putarnya.</p>

  <p><strong>Sumber:</strong> Sen (2014), Principles of Electric Machines and Power Electronics, ed. 3, Bab 4; Chapman (2012), Bab 8.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan torsi internal (T_em) terhadap torsi poros keluaran (T_shaft)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan torsi elektromagnetik total yang lahir di rotor dari torsi bersih yang benar-benar memutar beban eksternal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Torsi rugi rotasi T_rot akibat gesekan bantalan, hambatan udara, dan rugi inti besi</li>
    <li>Pada mode motor: T_shaft = T_em − T_rot</li>
    <li>Pada mode generator: T_in = T_em + T_rot (penggerak awal harus memasok keduanya)</li>
    <li>Besar relatif T_rot terhadap torsi nominal pada mesin kecil vs besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_rot = P_rot / ω (N·m) menyatakan torsi rugi rotasi tanpa beban (no-load rotational loss torque).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mode motor: T_shaft = T_em − T_rot. Mode generator: T_in = T_em + T_rot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada motor dengan T_em = 95,49 N·m dan rugi rotasi 520 W pada 1.200 rpm (ω = 125,66 rad/s), maka T_rot = 520 / 125,66 = 4,14 N·m sehingga T_shaft = 95,49 − 4,14 = 91,35 N·m. Latihan: hitung T_in yang wajib dipasok turbin jika mesin yang sama bekerja sebagai generator pada T_em sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi P_rot konstan pada kecepatan nominal; koreksi kecepatan lanjut dibahas pada Bab 14–15.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis efisiensi mekanik dan listrik di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan torsi poros keluaran dengan torsi elektromagnetik sehingga efisiensi motor terlihat lebih tinggi dari kenyataan.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; IEC 60034-2-1.</p>

  </details>

  <details>
  <summary><h3>E. Dampak pelemahan fluks terhadap torsi pada arus jangkar konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis konsekuensi fisis bila kerapatan fluks celah udara diturunkan ketika beban arus jangkar dipertahankan tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan proporsional torsi internal saat fluks Φ diperlemah pada I_a tetap</li>
    <li>Kebutuhan kenaikan arus jangkar agar torsi beban tetap terpenuhi</li>
    <li>Batas aman arus terhadap pemanasan isolasi kawat I²·R_a</li>
    <li>Penerapan konsep ini secara teoretis untuk memahami daerah daya konstan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pelemahan medan didefinisikan sebagai α_f = Φ_baru / Φ_nominal (0 < α_f < 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk torsi konstan: I_a,baru = I_a,nom / α_f. Daya rugi tembaga jangkar naik menjadi P_cu,baru = P_cu,nom / α_f².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika fluks diperlemah menjadi 80% (α_f = 0,8) sedangkan torsi beban dijaga tetap, arus jangkar harus naik menjadi 1/0,8 = 1,25 kali semula, dan rugi tembaga melonjak 1,25² = 1,5625 kali (+56,25%). Latihan: hitung kenaikan persentase arus dan rugi tembaga bila Φ turun ke 70%.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik kendali field weakening untuk motor kecepatan tinggi dibahas penuh pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sensitivitas parameter Bab 7 dengan analisis batas termal Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pelemahan fluks dapat dilakukan terus-menerus tanpa menaikkan rugi tembaga dan suhu belitan.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 8; Hughes & Drury (2019), Bab 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kesetaraan Daya Elektromekanik dan Bukti Reversibilitas Ideal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan secara aljabar bahwa daya listrik internal E·I_a tepat sama dengan daya mekanik internal T_em·ω baik pada mode generator maupun motor.</p>

  <details>
  <summary><h3>A. Pembuktian aljabar kesamaan E·I_a = T_em·ω</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalikan persamaan GGL dengan I_a dan persamaan torsi dengan ω untuk membuktikan kesetaraan identik kedua sisi daya internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi listrik internal: P_e,int = [(P·Φ·Z·N)/(60·A)] · I_a</li>
    <li>Sisi mekanik internal: P_m,int = [(P·Φ·Z·I_a)/(2π·A)] · [(2π·N)/60]</li>
    <li>Penghapusan faktor 2π menghasilkan bentuk matematis yang identik</li>
    <li>Implikasi fisis bahwa celah udara bertindak sebagai kopel energi tanpa rugi penyimpanan tunak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_em (W) adalah daya elektromekanik terkonversi (converted power) yang melintasi celah udara antara sisi listrik dan sisi mekanik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: T_em · ω = (K_a · Φ · I_a) · ω = (K_a · Φ · ω) · I_a = E · I_a = P_em.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data mesin 4-kutub sebelumnya: E·I_a = 240,0 × 50 = 12.000,0 W dan T_em·ω = 95,493 × 125,6637 = 12.000,0 W. Selisih nol membuktikan konsistensi rumus. Latihan: verifikasi identitas ini untuk A = 2, I_a = 25 A, dan N = 1.500 rpm.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada komponen daya terkonversi internal; rugi I²·R_a berada di sisi listrik sedangkan rugi gesekan berada di sisi mekanik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi poros konseptual yang menyatukan Bab 7 (GGL), Bab 8 (torsi), dan Bab 15 (neraca daya).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kesetaraan P_em berlaku antara daya terminal V_t·I_a dan daya poros T_shaft·ω (mengabaikan rugi-rugi).</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 3 & 7; Chapman (2012), Bab 7.</p>

  </details>

  <details>
  <summary><h3>B. Interpretasi energi tersimpan pada medan magnet celah udara kondisi tunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa daya listrik masuk tepat sama dengan daya mekanik keluar tanpa penumpukan energi di celah udara saat kondisi tunak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerapatan energi magnetik celah udara w_f = B_g² / (2·μ_0)</li>
    <li>Pada eksitasi medan konstan dan kecepatan tunak, energi medan magnet total W_f bersifat konstan</li>
    <li>Turunan waktu energi tersimpan dW_f/dt = 0 pada kondisi tunak</li>
    <li>Konsekuensi bahwa celah udara murni menjadi jalur lewat daya P_em</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan energi magnetik w_f (J/m³) pada celah udara bermaterial permeabilitas μ_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan energi: dW_elec = dW_mech + dW_field. Pada kondisi tunak: dW_field/dt = 0 ⇒ P_elec,int = P_mech,int.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B_g = 0,85 T di udara, w_f = 0,85² / (2 × 4π×10⁻⁷) = 287.474 J/m³. Walau rapat energi ini besar, nilainya tetap konstan sehingga laju perubahan energi neto celah udara tetap nol. Latihan: hitung kerapatan energi jika B_g dinaikkan ke 1,0 T.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis gaya virtual-work dari turunan energi medan dW_f/dθ dipelajari lebih lanjut di tingkat lanjut elektro-mekanika.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perspektif fisika di balik hukum kekekalan energi (Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap fluks celah udara 'habis terpakai' ketika generator memasok daya listrik besar ke beban.</p>

  <p><strong>Sumber:</strong> Krause et al. (2013), Analysis of Electric Machinery, ed. 3, Bab 1; Griffiths (2017), Bab 7.</p>

  </details>

  <details>
  <summary><h3>C. Uji simetri bolak-balik pada satu mesin DC ideal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengilustrasikan dua skenario kerja identik pada mesin yang sama ketika daya dibalik arahnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: input poros 12 kW pada 1.200 rpm menghasilkan E_g = 240 V dan I_a = 50 A</li>
    <li>Skenario 2: input listrik E_b = 240 V dan I_a = 50 A menghasilkan output poros 12 kW pada 1.200 rpm</li>
    <li>Arah arus jangkar berbalik, sedangkan polaritas GGL dan arah putar tidak perlu berubah</li>
    <li>Makna praktis reversibilitas bagi pengereman regeneratif dan penyimpanan energi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi daya: P_em > 0 menunjukkan aksi motor (daya masuk listrik → mekanik), sedangkan P_em < 0 menunjukkan aksi generator (mekanik → listrik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada polaritas V_t tetap positif: mode generator ketika E_g > V_t (I_a mengalir keluar); mode motor ketika E_b < V_t (I_a mengalir masuk).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin terhubung ke rel DC 220 V dengan R_a = 0,4 Ω. Bila E = 240 V, daya mengalir ke rel (generator, I_a = 50 A). Bila E = 200 V, daya mengalir ke rotor (motor, I_a = 50 A). Latihan: sebutkan kondisi operasi tepat ketika E = 220 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan peralihan dinamis antar-mode beserta keamanannya dibahas terfokus di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pijakan kuat bagi Bab 10 (perbandingan generator vs motor).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengubah mesin dari mode motor menjadi generator selalu mengharuskan membalik arah putaran rotornya.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7 & 8; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan model konversi ideal akibat rugi resistansi dan besi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dua sumber perbedaan utama antara daya terminal, daya terkonversi P_em, dan daya poros pada mesin nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi tembaga jangkar I_a²·R_a memisahkan daya terminal dari P_em</li>
    <li>Rugi inti besi (histeresis & arus eddy) dan rugi mekanis memisahkan P_em dari daya poros</li>
    <li>Arah pengurangan rugi yang selalu membuat efisiensi nyata di bawah 100%</li>
    <li>Perbedaan posisi pengurangan rugi antara diagram aliran daya generator dan motor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya terminal P_t = V_t · I_a (W), daya konversi P_em = E · I_a (W), daya poros P_s = T_shaft · ω (W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Generator: P_in > P_em > P_t. Motor: P_t > P_em > P_s. Selisih tiap tingkat merupakan rugi daya setempat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila generator menyalurkan P_t = 11.000 W dengan rugi I_a²·R_a = 1.000 W dan rugi rotasi 1.500 W, maka P_em = 12.000 W dan P_in = 13.500 W (efisiensi 81,48%). Latihan: hitung efisiensi motor apabila P_t = 13.500 W dan rugi-rugi sama persis.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian fisik masing-masing jenis rugi dan cara meminimalkannya dibahas mendalam pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka transisi dari idealitas Bab 9 menuju perhitungan neraca daya Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan rugi tembaga ke daya poros motor sehingga efisiensi yang dihitung melampaui 100%.</p>

  <p><strong>Sumber:</strong> IEC 60034-2-1:2014; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>E. Analogi transformator mekanik-listrik untuk pemahaman cepat GGL–torsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan hubungan dualitas tegangan-arus terhadap kecepatan-torsi untuk memperkuat intuisi insinyur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analogi tegangan (E) dengan kecepatan sudut (ω) sebagai variabel usaha/effort</li>
    <li>Analogi arus (I_a) dengan torsi (T_em) sebagai variabel aliran/flow</li>
    <li>Peran K_a·Φ sebagai rasio girasi (gyrator modulus) yang menukar usaha dan aliran</li>
    <li>Penggunaan matriks dua-port untuk memeriksa tanda daya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain SI, K_g = K_a · Φ (V·s/rad = N·m/A) menghubungkan variabel listrik (E, I_a) dan variabel mekanik (ω, T_em).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan girator ideal: E = K_g · ω dan T_em = K_g · I_a. Hasil kali E·I_a otomatis sama dengan ω·T_em.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin DC dengan K_g = 2,0 V·s/rad dan beban mekanik kaku yang memutar pada 100 rad/s langsung mengunci tegangan E = 200 V; kenaikan arus beban ke 30 A langsung menciptakan torsi 60 N·m. Latihan: nyatakan model ini dalam bentuk persamaan saat ω dan I_a berbalik tanda.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berupa alat bantu pemodelan makroskopik; tidak menggantikan analisis elektromagnetik ruang celah udara.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 7–9 dalam satu struktur dualitas yang mudah diingat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar pasangan analogi sehingga menyamakan tegangan dengan torsi tanpa alasan fisik.</p>

  <p><strong>Sumber:</strong> Krause et al. (2013), Analysis of Electric Machinery, ed. 3, Bab 1; Karnopp et al. (2012), System Dynamics.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Perbedaan Mode Generator vs Motor: Arah Arus, Tegangan Terminal, dan Daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun perbandingan komprehensif berdampingan antara operasi generator dan motor pada mesin DC yang sama, meliputi arah arus, persamaan tegangan, torsi, serta konvensi tanda.</p>

  <details>
  <summary><h3>A. Matriks perbandingan langsung: input, output, kaidah, dan aliran daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan perbedaan esensial generator vs motor DC secara terstruktur dalam satu kerangka analitis yang jernih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan input energi (mekanik vs listrik) dan output energi (listrik vs mekanik)</li>
    <li>Kaidah tangan yang dipakai (Fleming kanan untuk generator, kiri untuk motor)</li>
    <li>Perbandingan hubungan E terhadap V_t (E_g > V_t vs E_b < V_t)</li>
    <li>Peran torsi elektromagnetik (melawan putaran vs mendorong putaran)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Generator menghasilkan daya listrik aktif (P_t keluar positif), sedangkan motor menyerap daya listrik aktif (P_t masuk positif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat klasifikasi: hitung ΔV = E − V_t. Bila ΔV > 0 maka mode generator; bila ΔV < 0 maka mode motor; bila ΔV = 0 maka kondisi mengambang (floating, I_a = 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bus DC V_t = 220 V: jika E = 240 V (ΔV = +20 V), mesin menjadi generator; jika E = 200 V (ΔV = −20 V), mesin menjadi motor. Latihan: klasifikasikan mode saat E = 220 V dan saat E = 212 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan perbedaan jenis eksitasi seri/shunt/kompon (Buku 02 dan Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan isi Bab 5 dan Bab 6 ke dalam satu acuan diagnostik cepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengidentifikasi mode mesin hanya dari besar tegangan terminal V_t tanpa membandingkannya dengan nilai E.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7 & 8; Hughes & Drury (2019), Bab 3.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi tanda arus jangkar I_a dan persamaan tegangan terminal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan persamaan KVL loop jangkar untuk kedua mode dan menunjukkan kapan nilai I_a bernilai negatif pada satu sistem persamaan tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan generator (konvensi arus keluar positif): V_t = E_g − I_a · R_a</li>
    <li>Persamaan motor (konvensi arus masuk positif): V_t = E_b + I_a · R_a</li>
    <li>Konvensi tunggal (generator-reference vs motor-reference) pada perangkat lunak simulasi</li>
    <li>Cara menafsirkan tanda negatif I_a sebagai pembalikan mode operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_a (Ω) adalah resistansi total lintasan jangkar; I_a (A) adalah arus jangkar terukur pada terminal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada konvensi motor tetap (I_a masuk = positif): I_a = (V_t − E) / R_a. Bila E > V_t, hasil I_a bernilai negatif yang menandakan arus berbalik keluar menuju sumber (generator).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan V_t = 220 V dan R_a = 0,4 Ω: pada E = 200 V didapat I_a = +50 A (motor); pada E = 236 V didapat I_a = −40 A (generator/regeneratif). Latihan: hitung I_a memakai konvensi motor bila V_t = 220 V dan E = 244 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan jatuh tegangan sikat konstan diabaikan sementara (dimasukkan pada Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis untuk transisi pengereman regeneratif di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti rumus tengah jalan saat menganalisis simulasi sehingga tanda arus dan tanda daya bertentangan.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; IEEE Std 113-1985.</p>

  </details>

  <details>
  <summary><h3>C. Arah arus pada konduktor di bawah kutub yang sama pada kedua mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvisualisasikan perbedaan arah tanda titik (⊙) dan silang (⊗) di bawah kutub utara-selatan ketika arah putar rotor tetap sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada arah putar ω dan medan B identik, generator dan motor memiliki arah arus I_a berlawanan</li>
    <li>Bukti melalui perbandingan Fleming kanan (generator) dan Fleming kiri (motor)</li>
    <li>Konsekuensi pembalikan arah gaya elektromagnetik T_em terhadap putaran</li>
    <li>Dampak pergeseran medan reaksi jangkar yang berlawanan arah (pratinjau Bab 13)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah kutub utara dengan putaran searah jarum jam: tanda arah arus generator berlawanan tanda terhadap motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan konsistensi: untuk B dan ω tetap, I_a(motor) = −I_a(generator) ⇒ T_em(motor) = −T_em(generator).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada motor yang berputar searah jarum jam konduktor di bawah kutub utara membawa arus masuk (⊗) agar terdorong maju, maka saat mesin yang sama dipaksa menjadi generator dengan putaran searah jarum jam, arus konduktor berbalik menjadi keluar (⊙) dan menciptakan torsi hambat. Latihan: gambarkan perbandingan tanda ⊙/⊗ untuk sisi bawah kutub selatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan konstruksi kumparan bantu (interpole) untuk mengatasi percikan api sikat (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara geometris Bab 5, Bab 6, dan Bab 13 (reaksi jangkar).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arah arus di dalam konduktor bawah kutub tidak berubah saat motor beralih menjadi generator.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7 & 8; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan kecepatan putar terhadap perubahan beban mekanik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan respon kecepatan alamiah generator dan motor saat beban pada poros atau terminal bertambah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada generator berbeban naik: torsi lawan naik sehingga kecepatan penggerak cenderung turun bila tanpa gubernur</li>
    <li>Pada motor berbeban naik: kecepatan turun sedikit → E_b turun → I_a naik → T_em naik mengejar torsi beban</li>
    <li>Konsep kestabilan diri (self-regulation) titik kerja pada motor DC fluks tetap</li>
    <li>Perbandingan penyebab perubahan V_t di kedua mode</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik keseimbangan mekanik tercapai saat T_em = T_beban + T_rot sehingga percepatan sudut α = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan kesetimbangan: pada motor dω/dt = (T_em − T_beban − T_rot)/J; pada generator dω/dt = (T_in − T_em − T_rot)/J.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat beban mekanik motor DC naik mendadak dari 50 N·m ke 70 N·m, rotor melambat sejenak sehingga E_b turun beberapa volt, memicu kenaikan arus I_a agar torsi elektromagnetik mencapai 70 N·m kembali. Latihan: uraikan urutan sebab-akibat saat beban listrik generator dinaikkan tiba-tiba.</p>

  <h4>Batas Cakupan</h4>
  <p>Kurva lengkap regulasi kecepatan vs torsi untuk tiap tipe eksitasi motor dibahas khusus pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi fisis sebelum membedah fungsi back-EMF pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira motor DC selalu berputar lebih cepat saat bebannya diperberat agar mampu menarik beban.</p>

  <p><strong>Sumber:</strong> Hughes & Drury (2019), Electric Motors and Drives, ed. 5, Bab 3; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria pemilihan sudut pandang analisis (sumber vs beban) di lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca memilih model ekivalen yang paling ringkas untuk pengujian dan pemecahan masalah mesin DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran arah arus menggunakan amperemeter center-zero pada rel DC</li>
    <li>Pembacaan wattmeter DC dua arah untuk mengetahui ekspor vs impor daya</li>
    <li>Identifikasi kasus khusus mesin mengambang (no-load bus float)</li>
    <li>Daftar periksa singkat sebelum melakukan pengujian perubahan mode</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wattmeter bertanda positif (+P) pada konvensi motor berarti daya diserap mesin; tanda negatif (−P) berarti daya disuplai ke sistem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya terminal: P_t = V_t · I_a. Pada V_t > 0, tanda P_t ditentukan sepenuhnya oleh arah arus I_a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Amperemeter center-zero menunjukkan −15 A pada sistem baterai 120 V; maka mesin sedang beroperasi sebagai generator yang mengisi baterai dengan daya 120 × 15 = 1.800 W. Latihan: tentukan mode dan daya saat alat ukur menunjukkan +22 A pada 120 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain konverter DC-DC empat kuadran maupun proteksi relai arus balik (reverse current relay).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup paruh pertama buku dan menjadi pijakan langsung ke Bab 11–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang amperemeter searah satu arah sehingga tidak mendeteksi pembalikan arus ketika mesin berubah menjadi generator.</p>

  <p><strong>Sumber:</strong> IEEE Std 113-1985; IEC 60034-1:2022.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan respon kesalahan sambungan dan bahaya arus balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dampak praktis jika generator DC salah dihubungkan ke rel aktif bertegangan atau jika polaritas sumber motor tertukar saat berbeban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi generator disambung ke bus DC aktif ketika E_g jauh lebih rendah daripada V_bus</li>
    <li>Transformasi seketika generator menjadi motor dengan arus balik destruktif (motoring)</li>
    <li>Pengaruh polaritas terbalik saat pengasutan mesin eksitasi terpisah</li>
    <li>Alasan penyetaraan tegangan (E_g ≈ V_bus) sebelum menutup pemutus sirkuit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus balik I_balik = (V_bus − E_g) / R_a mengalir ke dalam generator saat E_g < V_bus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika V_bus = 220 V, E_g = 120 V, dan R_a = 0,4 Ω, arus motoring yang menyambar mencapai (220 − 120)/0,4 = 250 A seketika saat pemutus ditutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator menutup sakelar penghubung generator ke rel 220 V saat tegangan generator baru 196 V (R_a = 0,4 Ω); bukannya menyuplai beban, generator malah menyedot arus 60 A dari rel sebagai motor. Latihan: hitung selisih tegangan maksimum yang aman agar arus masuk awal tidak melebihi 10 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Skema relai arus balik (ANSI 32) tidak dirinci karena dibahas pada cabang Sistem Proteksi dan Relai.</p>

  <h4>Keterkaitan</h4>
  <p>Mempertegas implikasi praktis kesetaraan mode Bab 10.A–B pada instalasi kelistrikan nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup pemutus paralel generator DC hanya karena lampu indikator menyala tanpa memeriksa selisih tegangan dan polaritas.</p>

  <p><strong>Sumber:</strong> IEEE Std 113-1985; Chapman (2012), Bab 7.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: GGL Lawan (Back-EMF) dan Mekanisme Pengaturan Arus Otomatis pada Motor DC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah peran sentral back-EMF (E_b) sebagai regulator alami arus jangkar motor DC, bahaya arus awal tinggi saat E_b = 0, serta batas efisiensi pada E_b/V_t.</p>

  <details>
  <summary><h3>A. Mekanisme umpan balik negatif alami E_b terhadap arus jangkar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan rantai sebab-akibat kecepatan → back-EMF → arus jangkar → torsi sebagai sistem kendali otomatis di dalam motor DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan sesaat kecepatan rotor saat beban torsi bertambah</li>
    <li>Penurunan linear E_b = K_e · Φ · N akibat melambatnya rotor</li>
    <li>Pelebaran selisih (V_t − E_b) yang otomatis menarik arus jangkar lebih besar</li>
    <li>Pemulihan keseimbangan ketika torsi elektromagnetik menyamai beban baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih tegangan aktif ΔV_m = V_t − E_b (V) mengendalikan arus jangkar I_a melalui resistansi kecil R_a (Ω).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sensitivitas arus terhadap perubahan kecil E_b: ΔI_a = −ΔE_b / R_a. Karena R_a sangat kecil, penurunan E_b beberapa volt saja sudah meningkatkan I_a secara tajam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V_t = 220 V, R_a = 0,4 Ω, dan E_b = 200 V (I_a = 50 A), bila beban menurunkan E_b hanya 4% menjadi 192 V, arus melonjak menjadi (220 − 192)/0,4 = 70 A (+40%). Latihan: hitung perubahan persentase I_a jika E_b turun dari 200 V ke 196 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kendali loop tertutup elektronik PID maupun penggerak thyristor (rujuk Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penjelasan kualitatif Bab 10.D menjadi model kuantitatif.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus motor dinaikkan secara sadar oleh sumber tegangan eksternal ketika beban mekanik diperberat.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 8; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>B. Arus awal (starting current) saat rotor diam (E_b = 0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besar lonjakan arus jangkar pada momen start ketika rotor belum berputar dan belum menghasilkan back-EMF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi N = 0 menghasilkan E_b = 0 sehingga hanya R_a yang membatasi arus</li>
    <li>Rasio arus start terhadap arus nominal yang dapat mencapai 8–15 kali lipat</li>
    <li>Risiko pemanasan adiabatik I²·R_a·t serta kerusakan isolasi belitan jangkar</li>
    <li>Prinsip umum mengapa tegangan start atau resistansi awal harus dikendalikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus rotor terkunci (locked-rotor / starting current) I_start = V_t / R_a (A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan arus start: I_start = V_t / R_a. Untuk membatasi arus puncak ke batas I_max, diperlukan resistansi seri sementara R_ext = (V_t / I_max) − R_a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 220 V dengan R_a = 0,4 Ω dan arus nominal 50 A akan menarik I_start = 220 / 0,4 = 550 A (11× nominal) bila langsung disambung penuh. Jika arus start dibatasi 100 A, perlu tambahan resistansi R_ext = (220/100) − 0,4 = 1,8 Ω. Latihan: hitung R_ext bila batas arus start ditetapkan 75 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain bertingkat starter 3-titik, 4-titik, atau soft-starter elektronik dibahas pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan alasan keselamatan listrik yang lahir langsung dari persamaan back-EMF.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung arus start dengan memasukkan nilai arus nominal dari pelat nama seolah tidak pernah terjadi lonjakan saat N = 0.</p>

  <p><strong>Sumber:</strong> IEC 60034-1:2022; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>C. Kondisi daya mekanik internal maksimum pada E_b = V_t / 2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara kalkulus bahwa daya mekanik terkonversi mencapai puncak teoretis saat back-EMF tepat setengah tegangan terminal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspresi P_em = E_b · I_a = E_b · (V_t − E_b) / R_a = (V_t·E_b − E_b²)/R_a</li>
    <li>Turunan pertama dP_em/dE_b = 0 memberikan titik stasioner E_b = V_t / 2</li>
    <li>Uji turunan kedua d²P_em/dE_b² = −2/R_a < 0 memastikan nilai maksimum</li>
    <li>Bukti bahwa efisiensi jangkar saat P_em maksimum hanya tepat 50%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi elektrik jangkar (mengabaikan rugi besi & mekanis) didefinisikan η_a = P_em / P_in = E_b / V_t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada E_b = V_t / 2: P_em,max = V_t² / (4 · R_a) dan η_a = (V_t/2)/V_t = 0,50 (50%), sehingga setengah daya terbuang menjadi panas I_a²·R_a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 220 V dengan R_a = 0,4 Ω memiliki puncak teoretis P_em,max = 220² / (4 × 0,4) = 30.250 W pada E_b = 110 V, tetapi arus saat itu mencapai 275 A dengan rugi panas sama besar (30.250 W). Latihan: hitung efisiensi jangkar η_a bila motor bekerja normal pada E_b = 200 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Titik E_b = V_t/2 hanya konsep teoretis; motor industri kontinu tidak dioperasikan di sana karena kegagalan termal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis mengapa motor DC praktis dirancang dengan rasio E_b/V_t mendekati 0,90–0,97.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik daya maksimum sekaligus merupakan titik efisiensi tertinggi motor DC.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 8; Hughes & Drury (2019), Bab 3.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan rasio E_b / V_t terhadap efisiensi elektrik jangkar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi hubungan langsung antara kecilnya jatuh tegangan I_a·R_a dan tingginya efisiensi elektrik internal motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan fraksi rugi tembaga I_a²·R_a / (V_t·I_a) = 1 − (E_b/V_t)</li>
    <li>Pengaruh resistansi R_a yang kecil terhadap tingginya rasio E_b/V_t pada motor daya besar</li>
    <li>Perbedaan rasio tipikal motor mikro (< 100 W) dibanding motor industri (> 10 kW)</li>
    <li>Batas atas η_a karena keberadaan rugi inti besi dan mekanis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi rugi tembaga jangkar: p_cu = (I_a · R_a) / V_t = 1 − (E_b / V_t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi elektrik jangkar: η_a = E_b / V_t = 1 − (I_a · R_a / V_t). Makin kecil jatuh tegangan resistif relatif terhadap V_t, makin tinggi η_a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika V_t = 220 V dan E_b = 209 V, maka η_a = 209/220 = 95,0% (rugi tembaga jangkar 5%). Sebaliknya motor kecil 12 V dengan E_b = 8,4 V hanya memiliki η_a = 70%. Latihan: hitung jatuh tegangan I_a·R_a maksimum yang diperbolehkan agar η_a ≥ 94% pada motor 240 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum mencakup rugi tembaga eksitasi, histeresis, arus eddy, maupun gesekan mekanik (dirinci pada Bab 14–15).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan back-EMF dengan analisis efisiensi motor menyeluruh di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan efisiensi jangkar η_a dengan efisiensi total poros motor η_total.</p>

  <p><strong>Sumber:</strong> IEC 60034-2-1:2014; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>E. Dampak kehilangan fluks medan terhadap bahaya kecepatan berlebih (runaway)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara analitis dari persamaan N ∝ E_b / Φ mengapa hilangnya fluks medan pada motor bertegangan tetap memicu percepatan berbahaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kecepatan ideal N = (V_t − I_a · R_a) / (K_e · Φ)</li>
    <li>Saat Φ mendekati nol (mis. putus rangkaian medan), E_b mendadak merosot tajam</li>
    <li>Arus jangkar melonjak tinggi menghasilkan torsi berlebih sementara kecepatan terus mengejar Φ yang kecil</li>
    <li>Peran fluks sisa kecil yang tetap mampu mempercepat rotor melampaui batas mekanik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan tanpa beban teoritis mendekati N_0 ≈ V_t / (K_e · Φ) selama rugi rotasi kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila Φ turun menjadi 10% dari nilai nominal (Φ_r), kecepatan kesetimbangan tanpa beban cenderung mendekati 10 × N_nom (dibatasi kekuatan sentrifugal rotor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 1.200 rpm kehilangan eksitasi sehingga hanya tersisa fluks sisa 5%; secara teoretis kecepatan mengejar keseimbangan baru sekitar 1.200 / 0,05 = 24.000 rpm—jauh melampaui batas mekanik rotor. Latihan: sebutkan dua parameter fisis yang harus dipantau proteksi untuk mencegah kondisi runaway.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan skema relai kehilangan medan (underfield relay) dan rangkaian starter industri (lihat Buku 03 dan cabang Proteksi).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung Bab 4 (fluks), Bab 7 (E_b), dan prinsip keselamatan kerja mesin DC.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira motor akan langsung berhenti secara aman jika rangkaian eksitasi medan terbuka ketika tegangan jangkar masih tersambung.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 8; IEEE Std 113-1985.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Jenis Belitan Jangkar (Lap dan Wave) dan Pengaruh Jumlah Jalur Paralel (A)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara fungsional belitan jangkar lap dan wave untuk menjelaskan penentuan variabel A di dalam persamaan GGL dan torsi mesin DC.</p>

  <details>
  <summary><h3>A. Arsitektur dasar kumparan jangkar dan pengertian jalur paralel A</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana sejumlah Z konduktor disusun membentuk kelompok jalur paralel tertutup di dalam alur rotor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep pembagian arus total terminal I_a secara merata ke A jalur paralel identik</li>
    <li>Arus di dalam setiap konduktor adalah I_c = I_a / A</li>
    <li>Tegangan terminal internal ditentukan oleh jumlah konduktor seri per jalur (Z / A)</li>
    <li>Trade-off dasar antara tegangan tinggi–arus kecil versus tegangan rendah–arus besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur paralel A adalah jumlah cabang rangkaian ekivalen yang menghubungkan terminal jangkar positif dan negatif di dalam rotor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pembagian: I_c = I_a / A, sedangkan E_jalur = E_terminal = (Z / A) · E_rata-rata_konduktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jangkar berarus terminal 100 A dengan A = 4 jalur paralel mengalirkan 25 A per konduktor; bila disusun ulang menjadi A = 2 jalur, tiap konduktor harus memikul 50 A. Latihan: tentukan batas arus terminal maksimum bila kawat jangkar aman hingga 30 A dan A = 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan diagram bentang lilitan (winding table), back pitch/front pitch manufaktur, maupun desain penyama potensial (equalizer rings).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal-usul parameter A pada persamaan E (Bab 7) dan T_em (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus jangkar I_a dari pelat nama mengalir utuh melewati setiap lilitan kawat tunggal di dalam slot rotor.</p>

  <p><strong>Sumber:</strong> Sen (2014), Principles of Electric Machines and Power Electronics, ed. 3, Bab 4; Chapman (2012), Bab 7.</p>

  </details>

  <details>
  <summary><h3>B. Belitan lap (gelung) simplex: A = P untuk arus besar tegangan rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis ciri utama belitan lap simplex di mana jumlah jalur paralel selalu sama dengan jumlah kutub magnetik mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung akhir tiap kumparan dihubungkan ke segmen berdekatan membentuk gelung tumpang tindih</li>
    <li>Nilai A = m · P dengan m = 1 untuk simplex sehingga A = P</li>
    <li>Kesesuaian belitan lap untuk mesin DC berarus besar dan tegangan rendah hingga menengah</li>
    <li>Risiko arus sirkulasi jika terdapat sedikit ketidakseimbangan fluks antar-kutub</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada belitan lap simplex: A = P (bilangan genap ≥ 2), sehingga rasio P / A = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan E untuk lap simplex tereduksi menjadi E = (Φ · Z · N) / 60; torsi menjadi T_em = (Φ · Z · I_a) / (2π).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin 6-kutub dengan Φ = 0,02 Wb, Z = 600, N = 1.000 rpm, belitan lap (A = 6) menghasilkan E = (0,02 × 600 × 1.000)/60 = 200 V dan pada I_a = 120 A tiap konduktor hanya memikul 20 A. Latihan: bandingkan jumlah jalur paralel untuk mesin 8-kutub lap simplex.</p>

  <h4>Batas Cakupan</h4>
  <p>Topologi koneksi mekanis riser ke segmen komutator dirinci pada Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman perbandingan terhadap belitan wave pada Subbab 12.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus A = 2 pada mesin belitan lap 4-kutub atau 6-kutub sehingga tegangan terhitung dua atau tiga kali terlalu tinggi.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; Chapman (2012), Bab 7.</p>

  </details>

  <details>
  <summary><h3>C. Belitan wave (gelombang) simplex: A = 2 untuk tegangan tinggi arus rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis ciri utama belitan wave simplex di mana seluruh konduktor terbagi tepat menjadi dua jalur paralel berapa pun jumlah kutubnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koneksi kumparan melompati pasangan kutub secara bergelombang mengelilingi rotor</li>
    <li>Nilai A = 2·m dengan m = 1 untuk simplex sehingga A = 2 terlepas dari nilai P</li>
    <li>Kesesuaian belitan wave untuk mesin DC bertegangan tinggi dan arus relatif kecil</li>
    <li>Keunggulan alami: setiap jalur paralel melintasi semua kutub sehingga kebal ketidakseimbangan fluks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada belitan wave simplex: A = 2 untuk semua P genap ≥ 2, sehingga rasio P / A = P / 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan E untuk wave simplex: E = (P · Φ · Z · N) / 120; torsi: T_em = (P · Φ · Z · I_a) / (4π).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin 6-kutub identik dengan contoh sebelumnya (Φ = 0,02 Wb, Z = 600, N = 1.000 rpm) tetapi memakai belitan wave (A = 2) menghasilkan E = (6 × 0,02 × 600 × 1.000)/120 = 600 V (3× lebih tinggi dari lap). Latihan: hitung rasio tegangan wave terhadap lap untuk mesin 8-kutub.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus langkah komutator y_c = (C ± 1)/(P/2) untuk pembuat belitan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan alternatif langsung terhadap belitan lap pada analisis desain prinsip mesin DC.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah sikat atau jalur paralel belitan wave wajib ikut bertambah ketika jumlah kutub P ditambah dari 2 ke 6.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan kuantitatif kapasitas tegangan, arus, dan daya lap vs wave</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa perubahan belitan dari lap ke wave pada rotor yang sama menukar tegangan dan arus sambil menjaga daya nominal total tetap sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio tegangan E_wave / E_lap = P / 2</li>
    <li>Rasio arus terminal maksimum I_a,lap / I_a,wave = P / 2 (untuk ukuran kawat sama)</li>
    <li>Kesamaan daya nominal total P_em = E · I_a untuk kedua jenis belitan</li>
    <li>Rasio resistansi jangkar internal R_a,wave / R_a,lap = (P / 2)²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi satu jalur dengan (Z/A) konduktor seri sebanding dengan 1/A; memparalelkan A jalur memberi R_a ∝ 1/A².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan resistansi jangkar: R_a,wave / R_a,lap = (A_lap / A_wave)² = (P / 2)².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin 4-kutub (P/2 = 2) dengan belitan lap R_a = 0,20 Ω, rating 240 V dan 100 A (24 kW); bila dikonversi ke wave dengan kawat identik, rating menjadi 480 V, 50 A (tetap 24 kW), dan R_a naik menjadi 0,20 × 2² = 0,80 Ω. Latihan: hitung rating V, I, dan R_a untuk mesin 6-kutub yang dikonversi dari lap (R_a = 0,10 Ω, 200 V, 150 A) ke wave.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi panjang konduktor total dan ukuran penampang kawat tetap konstan saat membandingkan kedua tipe.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan pembaca memahami konsekuensi parameter A pada rangkaian ekivalen Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengganti belitan dari lap ke wave otomatis memperbesar daya keluaran maksimum sebuah rangka mesin DC.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; Pyrhönen et al. (2014), Bab 2.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh jumlah jalur paralel terhadap ketidakseimbangan arus internal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas secara ringkas alasan munculnya arus sirkulasi internal pada belitan multi-jalur (A > 2) dan mitigasi dasarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab ketidakseimbangan GGL antar-jalur: eksentrisitas rotor atau celah udara tak rata</li>
    <li>Munculnya arus sirkulasi tertutup bahkan saat mesin berjalan tanpa beban</li>
    <li>Keunggulan alami belitan wave dalam merata-ratakan fluks seluruh kutub</li>
    <li>Penggunaan konsep cincin penyama (equalizer) sebagai solusi konseptual pada lap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus sirkulasi I_sirk = ΔE_jalur / (2 · R_jalur) mengalir antar-jalur paralel di dalam rotor tanpa tampak pada terminal luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih GGL 1% saja antar-jalur dapat memicu arus sirkulasi besar bila resistansi jalur R_jalur sangat kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua jalur paralel lap masing-masing memiliki R_jalur = 0,1 Ω dan mengalami selisih tegangan 2 V akibat celah udara tak rata, arus sirkulasi yang mengalir mencapai 2 / (2 × 0,1) = 10 A tambahan pemanasan kontinu. Latihan: jelaskan mengapa belitan wave simplex terhindar dari masalah ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan prosedur mekanis penyetelan celah udara atau pemasangan fisik cincin equalizer.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan struktur belitan sebelum memasuki interaksi fluks jangkar (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penunjukan amperemeter terminal nol berarti tidak ada arus pemanas yang berputar di dalam jangkar lap.</p>

  <p><strong>Sumber:</strong> Sen (2014), Principles of Electric Machines and Power Electronics, ed. 3, Bab 4; IEEE Std 113-1985.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Reaksi Jangkar Dasar: Distorsi Fluks dan Pergeseran Bidang Netral</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan efek magnetik dasar arus beban jangkar terhadap fluks medan utama (magnetisasi silang & demagnetisasi) pada tingkat prinsip, tanpa memasuki rekayasa komutasi fisik.</p>

  <details>
  <summary><h3>A. Pembentukan medan magnet jangkar yang tegak lurus fluks utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana arus yang mengalir pada seluruh konduktor jangkar saat berbeban menciptakan medan magnet kedua pada sumbu kuadratur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Orientasi sumbu medan utama (direct axis / d-axis) dari kutub utara ke selatan</li>
    <li>Orientasi sumbu medan jangkar (quadrature axis / q-axis) tegak lurus sumbu utama</li>
    <li>Superposisi vektor fluks utama Φ_f dan fluks jangkar Φ_a pada kondisi berbeban</li>
    <li>Hilangnya simetri kerapatan fluks celah udara antara ujung masuk dan ujung keluar kutub</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reaksi jangkar (armature reaction) adalah interaksi magnetik antara MMF jangkar ℱ_a dan MMF medan utama ℱ_f di celah udara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Superposisi dasar (daerah tak jenuh): B_total(θ) = B_f(θ) + B_a(θ). Pada salah satu ujung kutub keduanya menguatkan, pada ujung lainnya melemahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika B_f seragam sebesar 0,80 T dan B_a mencapai ±0,25 T di tepi sepatu kutub, maka satu ujung kutub naik menjadi 1,05 T sedangkan ujung seberangnya turun menjadi 0,55 T. Latihan: tentukan sisi ujung kutub mana yang mengalami penguatan dan pelemahan pada generator.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau prinsip superposisi medan; pemodelan numerik FEA dan detail kutub bantu diserahkan ke literatur desain lanjut dan Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran fluks celah udara Bab 4 untuk kondisi mesin berbeban nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fluks celah udara selalu seragam dan simetris persis seperti kondisi tanpa beban saat arus jangkar naik.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>B. Efek magnetisasi silang (cross-magnetizing) dan pergeseran bidang netral magnetik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan bidang netral geometris (GNA) dari bidang netral magnetik (MNA) yang bergeser akibat arus jangkar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi GNA sebagai garis simetri mekanis tegak lurus poros kutub utama</li>
    <li>Definisi MNA sebagai lokasi aktual tempat kerapatan fluks resultan tepat bernilai nol</li>
    <li>Arah pergeseran MNA: searah putaran rotor untuk generator, berlawanan arah putaran untuk motor</li>
    <li>Keterkaitan besar pergeseran sudut α dengan besarnya arus beban I_a</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut pergeseran bidang netral α_n (derajat listrik) menyatakan deviasi posisi MNA terhadap GNA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada mode generator, MNA bergeser searah ω; pada mode motor, MNA bergeser berlawanan ω. Saat I_a = 0, MNA berimpit tepat dengan GNA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin yang berputar searah jarum jam sebagai generator, MNA bergeser maju searah jarum jam seiring beban naik; begitu mesin yang sama berubah ke mode motor (putar tetap searah jarum jam), arah arus jangkar berbalik sehingga MNA bergeser mundur berlawanan jarum jam. Latihan: jelaskan efek ini bagi mesin dua arah mode.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan teknik mekanis penggeseran dudukan sikat atau prosedur pemeliharaan permukaan kontak (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konsekuensi langsung perbedaan arah arus generator vs motor pada Bab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arah pergeseran MNA sama persis antara generator dan motor selama arah putar rotornya sama.</p>

  <p><strong>Sumber:</strong> Hughes & Drury (2019), Electric Motors and Drives, ed. 5, Bab 3; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>C. Efek pelemahan fluks (demagnetisasi) akibat saturasi lokal sepatu kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa penguatan di satu tepi kutub dan pelemahan di tepi lainnya tidak saling meniadakan secara sempurna pada inti besi nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidaklinearan kurva B–H pada ujung kutub yang mengalami penumpukan fluks</li>
    <li>Penurunan kerapatan fluks yang lebih besar di ujung lemah dibanding kenaikan di ujung jenuh</li>
    <li>Hasil neto berupa pengurangan fluks total per kutub Φ_net < Φ_0 saat berbeban penuh</li>
    <li>Dampak penurunan Φ_net terhadap penurunan GGL generator dan kecenderungan naik kecepatan motor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan fluks neto akibat saturasi lokal: ΔΦ_demag = Φ_0 − Φ_net (Wb).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan integral non-linear: jika +ΔB masuk daerah jenuh hanya menaikkan rapat fluks +0,12 T sementara −ΔB di daerah linear menurunkan −0,25 T, maka rata-rata B turun neto sebesar 0,065 T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin tanpa beban memiliki Φ_0 = 0,0200 Wb; akibat reaksi jangkar dan saturasi lokal pada beban penuh, fluks neto turun 3% menjadi 0,0194 Wb sehingga GGL turun dari 240 V menjadi 232,8 V pada kecepatan konstan. Latihan: jelaskan dampak penurunan Φ_net 3% pada kecepatan motor DC bila E_b tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan metode pengukuran langsung MMF demagnetisasi pada generator kompon (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali kurva saturasi Bab 4.C dengan performa beban mesin DC.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan efek cross-magnetizing murni tidak pernah menurunkan fluks rata-rata per kutub pada mesin besi nyata.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>D. Peran prinsip belitan kompensasi dalam menjaga keseragaman medan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal fungsi elektromagnetik kumparan kompensasi di sepatu kutub untuk meniadakan MMF jangkar secara lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan konduktor kompensasi di alur sepatu kutub yang dialiri arus jangkar berlawanan arah</li>
    <li>Pembatalan lokal MMF jangkar tepat di bawah busur sepatu kutub</li>
    <li>Kapan prinsip kompensasi diperlukan (mesin berdaya besar atau beban kejut tinggi)</li>
    <li>Pembedaan fungsi singkat antara belitan kompensasi (di wajah kutub) dan prinsip interpol (di zona netral)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MMF kompensasi ideal memenuhi ℱ_komp = −ℱ_a,bawah_kutub sehingga fluks celah udara tetap simetris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio jumlah konduktor kompensasi per kutub terhadap konduktor jangkar per kutub: Z_c / pole = ψ_p · (Z / (P · A)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin 4-kutub lap (A = 4), Z = 600, rasio busur kutub ψ_p = 0,70 memerlukan konduktor kompensasi per kutub ideal sebesar 0,70 × 600 / (4 × 4) = 26,25 (dibulatkan 26 konduktor/kutub). Latihan: hitung ulang bila A = 2 (wave).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi manufaktur, isolasi, dan sambungan mekanis belitan bantu tidak diuraikan (rujuk Buku 04 dan desain lanjut).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman mitigasi elektromagnetik reaksi jangkar tanpa melanggar batas cakupan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira belitan kompensasi dihubungkan paralel dengan sumber medan eksternal; seharusnya seri dengan jangkar agar pembatalan selalu proporsional dengan I_a.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>E. Keterkaitan reaksi jangkar terhadap kestabilan mode generator vs motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum konsekuensi makroskopik reaksi jangkar terhadap penurunan tegangan generator dan potensi kenaikan kecepatan motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada generator: Φ turun sedikit → E_g ikut turun → memperbesar regulasi tegangan</li>
    <li>Pada motor: Φ turun sedikit → E_b turun sesaat → dapat menaikkan kecepatan motor pada beban tinggi</li>
    <li>Kenaikan rugi inti besi lokal akibat puncak kerapatan fluks yang lebih tinggi di satu tepi kutub</li>
    <li>Cara mengenali gejala reaksi jangkar dalam pengujian beban dasar (Bab 18)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor distorsi fluks δ_B = (B_max − B_min) / (2 · B_avg) menggambarkan tingkat ketidaksimetrian medan celah udara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan B_avg = 0,80 T, B_max = 1,05 T, dan B_min = 0,55 T, faktor distorsi δ_B = (1,05 − 0,55) / 1,60 = 0,3125 (31,3%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena rugi arus eddy sebanding dengan B_m², penumpukan fluks lokal di tepi kutub menaikkan pemanasan gigi jangkar meskipun fluks rata-rata sedikit turun. Latihan: sebutkan dua gejala kinerja yang mengindikasikan reaksi jangkar kuat saat arus beban dinaikkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis stabilitas kecepatan lengkap motor shunt/seri dengan reaksi jangkar diselesaikan di Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar identifikasi rugi beban tambahan (stray load loss) pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap reaksi jangkar hanya memengaruhi kualitas kontak sikat tanpa mengubah nilai GGL maupun rugi besi.</p>

  <p><strong>Sumber:</strong> IEC 60034-2-1:2014; Pyrhönen et al. (2014), Bab 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Karakteristik Sumber Rugi-Rugi Dasar pada Mesin DC</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengklasifikasikan rugi-rugi internal mesin DC menjadi rugi tembaga (variabel), rugi inti besi (histeresis dan arus eddy), serta rugi mekanis/gesekan sebagai prasyarat perhitungan efisiensi.</p>

  <details>
  <summary><h3>A. Rugi tembaga (I²·R) pada belitan jangkar dan pengaruh temperatur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rugi Joule pada belitan jangkar serta mengoreksi kenaikan nilai resistansi tembaga akibat pemanasan kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi tembaga jangkar P_cu,a = I_a² · R_a yang meningkat kuadratis terhadap beban</li>
    <li>Koefisien suhu resistansi tembaga (α_Cu ≈ 0,00393 /°C pada 20 °C)</li>
    <li>Perbedaan nilai R_a dingin (suhu ruang) versus R_a panas (suhu kerja kelas isolasi)</li>
    <li>Pembedaan terhadap rugi tembaga rangkaian medan (P_cu,f)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi panas R_2 pada suhu T_2 (°C) dihitung dari resistansi acuan R_1 pada T_1 (°C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus koreksi suhu tembaga: R_2 = R_1 · [(234,5 + T_2) / (234,5 + T_1)]. Rugi tembaga: P_cu,a = I_a² · R_a,panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika R_a terukur 0,32 Ω pada 25 °C, saat bekerja pada suhu belitan 75 °C nilai R_a naik menjadi 0,32 × (234,5 + 75)/(234,5 + 25) = 0,382 Ω (+19,3%). Pada I_a = 50 A, rugi panas menjadi 955 W (bukan 800 W). Latihan: hitung R_a pada 95 °C untuk data yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan kelas isolasi termal secara rinci atau desain ventilasi pendingin mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan komponen rugi listrik utama untuk neraca daya Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hasil ohmmeter suhu ruang langsung untuk menghitung efisiensi mesin pada beban penuh suhu kerja.</p>

  <p><strong>Sumber:</strong> IEEE Std 113-1985; IEC 60034-2-1:2014.</p>

  </details>

  <details>
  <summary><h3>B. Rugi inti besi: pemisahan rugi histeresis dan rugi arus eddy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme fisik dan ketergantungan frekuensi antara rugi histeresis dan rugi arus eddy di dalam inti jangkar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi histeresis P_h akibat pembalikan orientasi domain magnetik besi setiap siklus</li>
    <li>Rugi arus eddy P_e akibat arus pusar induksi Faraday-Lenz di dalam laminasi baja</li>
    <li>Eksponen ketergantungan frekuensi: P_h ∝ f_e sedangkan P_e ∝ f_e²</li>
    <li>Dominasi rugi inti di gigi dan teras jangkar yang mengalami perubahan fluks kontinu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi inti besi total P_core = P_h + P_e (W) merupakan bagian utama dari rugi konstan saat fluks dan kecepatan tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model Steinmetz: P_core = K_h · B_m^n · f_e + K_e · B_m² · f_e² (n ≈ 1,6–2,0). Untuk fluks tetap, P_core / f_e = A + B · f_e.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu mesin memiliki P_h = 180 W dan P_e = 120 W pada kecepatan 1.000 rpm (total 300 W). Jika kecepatan naik menjadi 1.500 rpm (1,5×) pada fluks sama, P_h menjadi 270 W dan P_e menjadi 120 × 1,5² = 270 W (total 540 W). Latihan: hitung total P_core pada 800 rpm.</p>

  <h4>Batas Cakupan</h4>
  <p>Formula terperinci pengukuran pemisahan kurva inti standar baja IEC 60404-2 tidak disalin utuh di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas pengenalan arus eddy pada Bab 3.D ke dalam perhitungan kuantitatif rugi besi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rugi inti besi mesin DC bernilai nol karena sumber listrik eksternalnya adalah arus searah.</p>

  <p><strong>Sumber:</strong> IEC 60404-2; Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 1 & 7.</p>

  </details>

  <details>
  <summary><h3>C. Rugi mekanis: gesekan bantalan dan hambatan udara (windage)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi sumber rugi mekanis putar dan sifat pertumbuhannya terhadap kecepatan rotor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gesekan mekanis bantalan yang meningkat mendekati linear hingga pangkat 1,5 terhadap N</li>
    <li>Hambatan aerodinamis udara (windage) dan kipas pendingin yang meningkat tajam (~N³)</li>
    <li>Penggabungan P_core + P_mech menjadi rugi rotasi (rotational losses, P_rot)</li>
    <li>Perbedaan besar P_rot pada mesin kecepatan rendah versus kecepatan tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi rotasi total P_rot = P_core + P_fric + P_wind (W) merupakan daya tanpa beban yang diperlukan hanya untuk mempertahankan putaran nominal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aproksimasi variasi kecepatan: P_fric ≈ k_1 · N dan P_wind ≈ k_2 · N³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rugi windage bernilai 100 W pada 1.000 rpm, menaikkan kecepatan menjadi 2.000 rpm melambungkan rugi windage menjadi 100 × 2³ = 800 W (naik 8 kali lipat). Latihan: bandingkan rugi windage pada 1.200 rpm vs 1.500 rpm.</p>

  <h4>Batas Cakupan</h4>
  <p>Rugi gesekan sikat mekanis tidak dirinci dalam rumus tribologi (diserahkan ke Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan komponen P_rot yang telah dipakai dalam perhitungan T_rot pada Bab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kenaikan tajam rugi kipas dan angin ketika mengevaluasi operasi mesin DC jauh di atas kecepatan nominal.</p>

  <p><strong>Sumber:</strong> IEC 60034-2-1:2014; Chapman (2012), Bab 7.</p>

  </details>

  <details>
  <summary><h3>D. Rugi beban tambahan (stray load losses) dan pendekatan standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal kelompok rugi minor yang tumbuh seiring arus beban tetapi sulit dipisahkan satu per satu secara langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab utama: distorsi fluks reaksi jangkar, arus eddy di konduktor slot, dan harmonik pulsa</li>
    <li>Pendekatan klasik IEEE/IEC bila pengukuran langsung tidak dilakukan (sekitar 1% daya keluaran)</li>
    <li>Pengaruh rugi tambahan terhadap akurasi prediksi efisiensi beban penuh</li>
    <li>Mengapa pendekatan 1% hanya berlaku sebagai konvensi estimasi awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stray load loss P_LL (W) adalah selisih antara rugi total terukur aktual dan jumlah rugi tembaga, inti, serta mekanis standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi konvensional awal (bila data uji beban tidak tersedia): P_LL ≈ 0,01 · P_out (pada beban penuh; bervariasi sebanding I_a²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada generator keluaran nominal 11.000 W, estimasi awal rugi beban tambahan adalah sekitar 0,01 × 11.000 = 110 W; pada setengah beban turun menjadi sekitar 110 × 0,5² = 27,5 W. Latihan: estimasi P_LL pada motor keluaran 20 kW beban penuh dan beban 75%.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode regresi pengujian rugi tambahan presisi IEEE Std 113-1985 hanya diringkas pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan klasifikasi rugi sebelum menghitung efisiensi lengkap di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka tetap 1% untuk semua beban parsial tanpa menyesuaikannya terhadap kuadrat arus beban.</p>

  <p><strong>Sumber:</strong> IEEE Std 113-1985; IEC 60034-2-1:2014.</p>

  </details>

  <details>
  <summary><h3>E. Pengelompokan rugi tetap (konstan) vs rugi variabel dan syarat efisiensi puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa efisiensi mesin DC mencapai nilai maksimum ketika rugi variabel sama persis dengan rugi tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi tetap P_k = P_core + P_mech (+ P_cu,f pada eksitasi konstan)</li>
    <li>Rugi variabel P_v = I_a² · R_a yang berubah terhadap kuadrat arus beban</li>
    <li>Penurunan syarat dη/dI_a = 0 menghasilkan P_v = P_k</li>
    <li>Penerapan praktis untuk menilai apakah sebuah mesin bekerja optimal di sekitar beban nominal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi efisiensi maksimum terjadi pada arus optimal I_a,opt = √(P_k / R_a) (A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari η = (V·I_a) / (V·I_a + P_k + I_a²·R_a), meminimumkan (P_k/I_a + I_a·R_a) menghasilkan I_a²·R_a = P_k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rugi tetap mesin adalah P_k = 640 W dan resistansi jangkar R_a = 0,4 Ω, efisiensi maksimum tercapai pada I_a,opt = √(640 / 0,4) = 40 A (di mana P_v = 40² × 0,4 = 640 W = P_k). Latihan: hitung I_a,opt jika P_k = 1.000 W dan R_a = 0,25 Ω.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan sedikit perubahan tegangan terminal dan rugi beban tambahan dalam penurunan analitis dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan optimasi langsung menuju perhitungan neraca daya Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi mesin DC selalu tertinggi tepat pada 100% beban atau pada 10% beban ringan.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; Sen (2014), Bab 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Neraca Daya, Aliran Energi, dan Efisiensi pada Mode Generator dan Motor</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan diagram aliran daya langkah demi langkah untuk generator dan motor DC serta menghitung efisiensi secara akurat tanpa kesalahan arah rugi.</p>

  <details>
  <summary><h3>A. Diagram aliran daya generator DC: dari poros mekanik ke terminal listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri secara berurutan pengurangan rugi daya dari input mekanik poros (P_in) hingga daya listrik keluaran terminal (P_out).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: P_in dikurangi rugi rotasi (P_core + P_mech) menghasilkan daya konversi P_em = E_g · I_a</li>
    <li>Tahap 2: P_em dikurangi rugi tembaga jangkar (I_a² · R_a) dan rugi kontak sikat menghasilkan P_t</li>
    <li>Tahap 3: Penempatan rugi medan P_cu,f apabila eksitasi berasal dari mesin sendiri</li>
    <li>Identifikasi jelas titik daya poros, celah udara, dan terminal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi generator η_gen = P_out / P_in = P_out / (P_out + ∑P_rugi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aljabar: P_em = P_out + I_a²·R_a + P_sikat; P_in = P_em + P_rot + P_LL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Generator menyalurkan P_out = 220 × 50 = 11.000 W dengan I_a²·R_a = 50² × 0,4 = 1.000 W, sehingga P_em = 12.000 W. Dengan P_rot = 1.500 W, maka P_in = 13.500 W dan η_gen = 11.000 / 13.500 = 81,48%. Latihan: hitung η_gen bila P_rot hanya 900 W.</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkaian eksitasi self-excited shunt/kompon dibahas penuh pada Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonkretkan skema transisi ideal ke nyata yang dimulai di Bab 9.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan rugi tembaga dari P_in sebelum mendapatkan P_em pada generator (urutan terbalik).</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; IEC 60034-2-1:2014.</p>

  </details>

  <details>
  <summary><h3>B. Diagram aliran daya motor DC: dari terminal listrik ke poros beban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri urutan pengurangan daya dari input listrik terminal (P_in) hingga daya mekanik berguna pada poros motor (P_out).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: P_in dikurangi rugi tembaga jangkar (I_a²·R_a) menghasilkan daya konversi P_em = E_b · I_a</li>
    <li>Tahap 2: P_em dikurangi rugi rotasi (P_core + P_mech) dan stray loss menghasilkan P_out</li>
    <li>Hubungan langsung P_out terhadap torsi poros T_shaft = P_out / ω</li>
    <li>Kontras urutan pemotongan rugi terhadap generator pada Subbab 15.A</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi motor η_mot = P_out / P_in = (P_in − ∑P_rugi) / P_in.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aljabar: P_em = P_in − I_a²·R_a − P_sikat; P_out = P_em − P_rot − P_LL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor menarik 60 A pada 220 V (P_in = 13.200 W) dengan R_a = 0,3 Ω (P_cu = 1.080 W) dan P_rot = 520 W. Maka P_em = 12.120 W dan P_out = 12.120 − 520 = 11.600 W, sehingga η_mot = 11.600 / 13.200 = 87,88%. Latihan: hitung T_shaft pada 1.200 rpm.</p>

  <h4>Batas Cakupan</h4>
  <p>Efisiensi daya kontrol elektronik eksternal (drive) tidak dicampurkan dalam perhitungan efisiensi mesin DC murni.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan simetris dari aliran daya generator pada Subbab 15.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi daya keluaran P_out dengan P_em alih-alih P_in sehingga rugi tembaga jangkar hilang dari penyebut efisiensi.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; Chapman (2012), Bab 8.</p>

  </details>

  <details>
  <summary><h3>C. Pembandingan efisiensi listrik, efisiensi mekanik, dan efisiensi total</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah efisiensi total menjadi perkalian dua faktor efisiensi parsial untuk melokalisasi sumber pemborosan energi terbesar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada motor: η_e = P_em / P_in dan η_m = P_out / P_em</li>
    <li>Pada generator: η_m = P_em / P_in dan η_e = P_out / P_em</li>
    <li>Verifikasi η_total = η_e · η_m di kedua mode operasi</li>
    <li>Penggunaan dekomposisi ini untuk diagnosis cepat perbaikan desain atau kondisi operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi parsial elektrik (η_e) mengukur keberhasilan melewati rugi tembaga; efisiensi parsial mekanik-inti (η_m) mengukur rugi rotasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti perkalian (motor): η_e · η_m = (P_em / P_in) · (P_out / P_em) = P_out / P_in = η_total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh motor 13.200 W di atas: η_e = 12.120 / 13.200 = 91,82% dan η_m = 11.600 / 12.120 = 95,71%; hasil kalinya 0,9182 × 0,9571 = 87,88%, tepat sama dengan efisiensi total. Latihan: hitung η_e dan η_m untuk contoh generator pada Subbab 15.A.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan daya eksitasi terpisah; bila dimasukkan, daya medan wajib dijumlahkan ke P_in total.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas posisi rugi pada Bab 14 secara numerik dan mudah diaudit.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan (bukan mengalikan) persentase efisiensi parsial untuk mencari efisiensi total.</p>

  <p><strong>Sumber:</strong> Sen (2014), Principles of Electric Machines and Power Electronics, ed. 3, Bab 4; IEC 60034-2-1.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan tidak langsung efisiensi dari uji tanpa beban dan resistansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi mesin DC pada berbagai tingkat beban hanya dari pengukuran daya tanpa beban dan resistansi jangkar tanpa memerlukan dinamometer penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan daya uji sangat kecil dibanding beban penuh (menghemat energi uji)</li>
    <li>Pengukuran P_0 (daya masukan tanpa beban) sebagai pendekatan P_rot</li>
    <li>Penghitungan rugi tembaga secara analitis untuk setiap arus beban target I_a</li>
    <li>Evaluasi ketidakpastian akibat mengabaikan kenaikan rugi beban tambahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode tidak langsung (segregated losses) merupakan prosedur baku standar uji IEEE Std 113-1985.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada uji motor tanpa beban: P_rot ≈ V_0 · I_0 − I_0² · R_a. Kemudian pada arus beban I_a: η ≈ (V_t·I_a − I_a²·R_a − P_rot) / (V_t·I_a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika uji tanpa beban pada 220 V menarik 3 A dengan R_a = 0,4 Ω, maka P_rot ≈ 660 − 3,6 = 656,4 W. Pada arus beban 50 A (P_in = 11.000 W, P_cu = 1.000 W), estimasi efisiensi η ≈ (11.000 − 1.000 − 656,4)/11.000 = 84,94%. Latihan: hitung estimasi efisiensi pada arus 25 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan kelas akurasi dan protokol uji formal penuh dikhususkan pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori neraca daya dengan prosedur pengujian laboratorium nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pengurangan I_0²·R_a saat mengekstrak P_rot dari pengukuran daya tanpa beban.</p>

  <p><strong>Sumber:</strong> IEEE Std 113-1985; IEC 60034-2-1:2014.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi efisiensi parsial pada beban 25%, 50%, 75%, dan 100%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel profil efisiensi lintas beban untuk membuktikan perilaku melengkung efisiensi mesin DC dari beban ringan hingga beban penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi rugi tetap (P_rot) yang menjatuhkan efisiensi pada beban ringan (25%)</li>
    <li>Daerah efisiensi tinggi datar di rentang 60%–90% beban nominal</li>
    <li>Penurunan perlahan efisiensi di atas beban puncak akibat lonjakan kuadratis I_a²·R_a</li>
    <li>Implikasi pemilihan kapasitas daya mesin agar operasi harian jatuh di dekat puncak efisiensi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor beban α_L = I_a / I_a,nom menyatakan fraksi pembebanan relatif terhadap rating arus jangkar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total rugi sebagai fungsi faktor beban: P_rugi(α_L) = P_k + α_L² · P_cu,nom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin 220 V, I_nom = 50 A (P_in = 11 kW), P_k = 500 W, dan P_cu,nom = 800 W: pada α_L = 0,5 (25 A, P_in = 5,5 kW), P_rugi = 500 + 200 = 700 W → η = 87,27%. Pada α_L = 1,0, P_rugi = 1.300 W → η = 88,18%. Latihan: hitung efisiensi pada α_L = 0,25 dan α_L = 0,75.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan efisiensi tahunan berbasis siklus beban industri tidak dibahas di buku ini (lihat Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan efisiensi dan mengantar ke model rangkaian ekivalen Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap efisiensi pelat nama (beban penuh) tetap berlaku konstan saat mesin hanya dibebani 20%.</p>

  <p><strong>Sumber:</strong> IEC 60034-2-1:2014; Hughes & Drury (2019), Bab 3.</p>

  </details>

  <details>
  <summary><h3>F. Analisis batas rugi termal dan kenaikan suhu belitan sebagai pembatas daya kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan total rugi daya mesin DC (∑P_rugi) dengan kenaikan suhu tunak yang membatasi rating daya kontinu pada pelat nama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh rugi tembaga, inti besi, dan mekanis pada akhirnya berubah menjadi energi termal</li>
    <li>Hubungan kesetimbangan antara daya rugi (W) dan laju pembuangan panas konveksi-radiasi</li>
    <li>Dampak penurunan efisiensi terhadap lonjakan beban termal pada daya keluaran yang sama</li>
    <li>Mengapa mesin berefisiensi lebih tinggi mampu bekerja lebih dingin dan lebih awet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kondisi tunak termal, kenaikan suhu rata-rata ΔT (°C) sebanding dengan daya rugi total dibagi koefisien disipasi termal C_th (W/°C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ΔT = P_rugi,total / C_th. Bila efisiensi turun dari 90% ke 82% pada P_out = 10 kW, rugi naik dari 1.111 W menjadi 2.195 W (hampir dua kali lipat panas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua motor keluaran 10 kW memiliki η_1 = 88% (P_rugi = 1.364 W) dan η_2 = 80% (P_rugi = 2.500 W). Meski daya mekaniknya identik, motor kedua harus membuang panas 83,3% lebih besar. Latihan: hitung persentase penurunan rugi jika efisiensi ditingkatkan dari 85% menjadi 90% pada P_out tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Model jaringan termal nodal (LPTN) dan kelas isolasi IEC 60034-18 tidak dijabarkan rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat analisis efisiensi Bab 15 dengan konsep keandalan jangka panjang mesin listrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai penghematan efisiensi beberapa persen sebagai hal sepele tanpa memperhitungkan lonjakan panas yang memperpendek umur isolasi.</p>

  <p><strong>Sumber:</strong> IEC 60034-1:2022; IEC 60034-2-1:2014.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Parameter Rangkaian Ekivalen Jangkar Dasar dan Penurunan Tegangan Internal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun model rangkaian ekivalen kondisi tunak jangkar (sumber E, resistansi R_a, dan jatuh tegangan kontak V_b) untuk mempermudah perhitungan tegangan terminal serta perbandingan mode.</p>

  <details>
  <summary><h3>A. Elemen penyusun rangkaian ekivalen jangkar kondisi tunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan bagian jangkar mesin DC sebagai hubungan seri sumber tegangan ideal E dan resistansi total R_a.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber tegangan dependen kecepatan dan fluks: E = K_a · Φ · ω</li>
    <li>Resistansi internal R_a yang merepresentasikan seluruh konduktor tembaga jangkar</li>
    <li>Jatuh tegangan kontak V_bd yang bersifat mendekati tetap (umumnya 1–2 V total untuk pasangan sikat karbon)</li>
    <li>Alasan induktansi jangkar L_a diabaikan dalam model kondisi tunak DC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model ekivalen jangkar dasar terdiri atas cabang seri E, R_a (Ω), dan V_bd (V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mode generator: V_t = E_g − I_a · R_a − V_bd. Mode motor: V_t = E_b + I_a · R_a + V_bd.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah motor 220 V dengan R_a = 0,4 Ω, V_bd = 2 V, dan I_a = 50 A memiliki back-EMF E_b = 220 − (50 × 0,4) − 2 = 198 V. Latihan: hitung V_t jika mesin bekerja sebagai generator dengan E_g = 240 V, I_a = 50 A, R_a = 0,4 Ω, dan V_bd = 2 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan kimiawi-tribologis kontak karbon dan pemilihan grade sikat berada di luar cakupan (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan persamaan sederhana Bab 5.C dan Bab 10.B dengan memasukkan V_bd secara presisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan reaktansi induktif jangkar ω·L_a pada analisis DC tunak sehingga persamaan tegangan menjadi keliru.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7 & 8; IEEE Std 113-1985.</p>

  </details>

  <details>
  <summary><h3>B. Karakteristik jatuh tegangan kontak V_bd dibanding drop resistif I_a·R_a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sifat non-linear jatuh tegangan kontak (hampir konstan terhadap arus) dari jatuh tegangan ohmik yang naik lurus terhadap arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi relatif V_bd pada mesin DC tegangan rendah (mis. 12 V atau 24 V)</li>
    <li>Pengabaian wajar V_bd pada mesin DC tegangan tinggi (mis. 440 V atau 600 V)</li>
    <li>Pengaruh polaritas terhadap arah V_bd (selalu mengurangi V_t generator dan mengurangi E_b motor)</li>
    <li>Pemisahan komponen V_bd dari resistansi murni R_a saat membaca hasil uji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio signifikan jatuh tegangan kontak adalah r_b = V_bd / V_t (dalam persen).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada motor 24 V dengan V_bd = 2 V, persentase drop kontak mencapai 8,33%; sedangkan pada motor 240 V hanya 0,83%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Generator 12 V yang memasok arus 20 A dengan R_a = 0,05 Ω dan V_bd = 1,6 V membutuhkan E_g = 12 + 1,0 + 1,6 = 14,6 V—di mana V_bd lebih besar daripada I_a·R_a itu sendiri. Latihan: hitung r_b untuk sistem 48 V dan 480 V dengan V_bd = 2 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan fenomena percikan api maupun kurva V-I lapisan film oksida tembaga (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kapan penyederhanaan V_bd = 0 masih akurat secara rekayasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jatuh tegangan kontak V_bd dapat diukur akurat memakai ohmmeter arus mikro saat rotor diam.</p>

  <p><strong>Sumber:</strong> IEEE Std 113-1985; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>C. Pemodelan transien singkat L_a·(dI_a/dt) saat perubahan beban mendadak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran kualitatif induktansi jangkar L_a dalam menghambat lonjakan arus seketika ketika tegangan suplai atau beban berubah mendadak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan KVL dinamis lengkap: V_t = E + I_a · R_a + L_a · (dI_a / dt)</li>
    <li>Konstanta waktu listrik jangkar τ_a = L_a / R_a (umumnya dalam milidetik)</li>
    <li>Perbandingan τ_a (cepat) terhadap konstanta waktu mekanik rotor τ_m (jauh lebih lambat)</li>
    <li>Alasan arus sesaat tidak melonjak dari 0 ke nilai puncak secara vertikal dalam nol detik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi jangkar L_a (H) menghasilkan tegangan induksi diri v_L = L_a · (dI_a/dt) yang menentang laju perubahan arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada momen awal step tegangan V_t ketika rotor masih diam (ω = 0, E = 0): laju awal kenaikan arus adalah (dI_a/dt)_0 = V_t / L_a (A/s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika motor 220 V memiliki R_a = 0,4 Ω dan L_a = 8 mH, konstanta waktu listriknya adalah τ_a = 0,008 / 0,4 = 20 ms, dan laju kenaikan arus awal mencapai 220 / 0,008 = 27.500 A/s. Latihan: hitung τ_a bila L_a = 12 mH dan R_a = 0,6 Ω.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi alih Laplace lengkap maupun desain kontroler arus (rujuk Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas berlakunya model tunak Bab 16.A terhadap gangguan transien cepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan induktansi L_a saat mengevaluasi arus hubung singkat seketika pada sistem DC berkapasitas besar.</p>

  <p><strong>Sumber:</strong> Krause et al. (2013), Analysis of Electric Machinery, ed. 3, Bab 2; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan resistansi internal R_a terhadap regulasi tegangan generator dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis secara kuantitatif bagaimana besar kecilnya R_a menyebabkan selisih tegangan terminal antara kondisi tanpa beban dan beban penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi regulasi tegangan VR = [(V_NL − V_FL) / V_FL] × 100%</li>
    <li>Sumbangan murni drop ohmik I_a·R_a terhadap penurunan tegangan pada fluks tetap</li>
    <li>Pembedaan penurunan akibat R_a dari penurunan akibat reaksi jangkar (Bab 13.C)</li>
    <li>Keterbatasan daya keluaran listrik maksimum bila R_a terlalu besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_NL adalah tegangan terminal tanpa beban (V), sedangkan V_FL adalah tegangan terminal pada beban penuh (V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika eksitasi dan kecepatan dijaga konstan serta reaksi jangkar diabaikan: V_NL = E_g dan V_FL = E_g − I_a,FL · R_a, sehingga VR = (I_a,FL · R_a / V_FL) × 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Generator dengan E_g = 240 V konstan, R_a = 0,4 Ω, dan arus beban penuh 50 A memiliki V_FL = 220 V sehingga VR = [(240 − 220) / 220] × 100% = 9,09%. Latihan: hitung nilai R_a maksimum agar regulasi tegangan tidak melampaui 5% pada V_FL = 220 V dan I_a,FL = 50 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Kurva regulasi tegangan terperinci untuk generator shunt, seri, dan kompon dibahas khusus pada Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan parameter R_a langsung ke metrik kinerja praktis generator.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi selisih (V_NL − V_FL) dengan V_NL (bukan V_FL) saat menghitung persentase regulasi tegangan.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; IEC 60034-1:2022.</p>

  </details>

  <details>
  <summary><h3>E. Validasi model ekivalen terhadap diagram arus dan tanda daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji konsistensi model rangkaian ekivalen melalui persamaan KVL dan neraca daya terminal vs internal pada kedua mode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian KVL generator dengan I_a: V_t·I_a = E_g·I_a − I_a²·R_a − V_bd·I_a</li>
    <li>Perkalian KVL motor dengan I_a: V_t·I_a = E_b·I_a + I_a²·R_a + V_bd·I_a</li>
    <li>Pembuktian kesesuaian tanda suku daya rugi selalu positif (disipasi panas)</li>
    <li>Pengecekan batas konsistensi ketika arus berubah tanda melewati nol</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Neraca daya listrik loop jangkar memastikan seluruh energi yang disuplai sumber terbagi habis ke P_em dan panas rugi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kedua mode, suku rugi selalu bernilai positif: P_rugi,e = I_a²·R_a + V_bd·|I_a| ≥ 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk motor (V_t = 220 V, I_a = 50 A, R_a = 0,4 Ω, V_bd = 2 V): daya masuk 11.000 W terbagi tepat menjadi E_b·I_a = 198 × 50 = 9.900 W, I_a²·R_a = 1.000 W, dan V_bd·I_a = 100 W (jumlah = 11.000 W). Latihan: lakukan pengecekan neraca serupa untuk generator E_g = 240 V, I_a = 50 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup keseimbangan daya listrik loop jangkar; rugi inti dan mekanis berada di sisi mekanik (Bab 15).</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci pemahaman model rangkaian ekivalen sebelum masuk ke transisi mode (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada suku V_bd saat membalik arah arus sehingga seolah kontak sikat menghasilkan daya listrik.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; Sen (2014), Bab 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Transisi Mode Operasi: Pengereman Regeneratif Dasar dan Pembalikan Arah Daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini memanfaatkan prinsip reversibilitas mesin DC untuk menjelaskan bagaimana satu unit motor secara alami beralih menjadi generator saat mengalami pengereman regeneratif maupun penurunan beban gravitasi.</p>

  <details>
  <summary><h3>A. Syarat fisis peralihan spontan dari mode motor ke mode generator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kondisi eksak ketika back-EMF mesin yang sedang berputar melampaui tegangan sumber suplai V_t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan awal motor: E_b < V_t sehingga arus I_a mengalir dari rel suplai menuju jangkar</li>
    <li>Mekanisme kenaikan E_b melebihi V_t akibat percepatan eksternal rotor atau penurunan V_t</li>
    <li>Pembalikan tanda arus jangkar secara alami tanpa membalik kabel atau putaran</li>
    <li>Terbentuknya torsi hambat elektromagnetik yang mengerem kecepatan rotor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang transisi mode terjadi tepat pada E = V_t (titik arus jangkar nol, I_a = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam konvensi motor: I_a = (V_t − E) / R_a. Bila E > V_t, maka I_a < 0 sehingga mesin bekerja sebagai generator yang memompa daya kembali ke rel DC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin DC dengan R_a = 0,4 Ω pada rel 220 V awalnya bermotor pada 1.100 rpm (E_b = 200 V, I_a = +50 A). Ketika beban menurun curam mendorong rotor naik ke 1.298 rpm (E = 236 V), arus berbalik menjadi (220 − 236)/0,4 = −40 A (daya balik 8,8 kW ke rel). Latihan: hitung kecepatan tepat saat I_a melintasi nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modul chopper pengereman atau sistem SCADA kendaraan listrik secara menyeluruh (lihat Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan secara dinamis kesetaraan mode Bab 9–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira motor DC harus dimatikan dulu dan disambung ulang dengan sakelar khusus agar dapat membalik daya secara regeneratif.</p>

  <p><strong>Sumber:</strong> Hughes & Drury (2019), Electric Motors and Drives, ed. 5, Bab 3; Chapman (2012), Bab 8.</p>

  </details>

  <details>
  <summary><h3>B. Konsep empat kuadran torsi–kecepatan pada mesin DC ideal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan empat kemungkinan kombinasi tanda kecepatan (ω) dan torsi (T_em) ke dalam aksi motor maju/mundur dan pengereman regeneratif maju/mundur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadran I (+ω, +T_em): mode motor arah maju (P_em > 0)</li>
    <li>Kuadran II (+ω, −T_em): mode generator/regeneratif arah maju (P_em < 0)</li>
    <li>Kuadran III (−ω, −T_em): mode motor arah mundur (P_em > 0)</li>
    <li>Kuadran IV (−ω, +T_em): mode generator/regeneratif arah mundur (P_em < 0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian T_em · ω menentukan apakah mesin sedang mengonsumsi daya listrik (> 0, motor) atau mengembalikan daya listrik (< 0, generator).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kuadran: T_em dan ω bertanda sama ⇒ mode motor; T_em dan ω berlawanan tanda ⇒ mode generator/pengereman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika sebuah lokomotif DC melaju maju (+ω) menuruni bukit dan mesin mengerem dengan torsi negatif (−T_em), mesin bekerja di Kuadran II (generator maju) dan mengirim daya listrik kembali ke jaringan. Latihan: tentukan kuadran kerja saat rotor berputar mundur (−ω) tetapi direm oleh torsi positif (+T_em).</p>

  <h4>Batas Cakupan</h4>
  <p>Skema elektronika daya penyearah H-bridge 4-kuadran dibahas pada bidang Elektronika Daya, bukan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas dikotomi biner generator vs motor (Bab 10) ke dalam peta operasi kontinu empat kuadran.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kuadran mundur (−ω) selalu sebagai mode generator tanpa memeriksa tanda torsinya.</p>

  <p><strong>Sumber:</strong> Sen (2014), Principles of Electric Machines and Power Electronics, ed. 3, Bab 4 & 9; Hughes & Drury (2019), Bab 3.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip pengereman regeneratif vs pengereman dinamis (reostatik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan aliran energi saat mesin DC bertindak sebagai rem generator: dikembalikan ke sumber vs dibuang sebagai panas di resistor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengereman regeneratif: daya dikirim kembali ke sumber DC (menuntut sumber mampu menyerap arus balik)</li>
    <li>Pengereman dinamis: jangkar diputus dari sumber dan dihubungkan ke resistor beban eksternal R_br</li>
    <li>Keunggulan penghematan energi regeneratif vs kesederhanaan pengereman dinamis</li>
    <li>Kelemahan regeneratif ketika tegangan rel tidak boleh naik (sistem tanpa baterai/beban lain)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya pengereman dinamis P_br = E_b² / (R_a + R_br) (W) seluruhnya diubah menjadi energi termal di resistor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pengereman dinamis dengan arus awal pengereman dibatasi I_br,max: R_br = (E_b / I_br,max) − R_a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika motor berputar dengan E_b = 200 V, R_a = 0,4 Ω, dan diputus ke resistor pengereman R_br = 3,6 Ω, arus pengereman awal adalah 200 / (0,4 + 3,6) = 50 A dan daya pengereman sesaat mencapai 200 × 50 = 10.000 W (9.000 W terbuang di R_br, 1.000 W di R_a). Latihan: bandingkan besar arus balik jika mesin tersebut melakukan pengereman regeneratif ke rel 180 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain termal bank resistor pengereman industri derek/katrol tidak dibahas rinci (lihat Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan dua konsekuensi praktis langsung dari prinsip generator pada motor DC.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan pengereman regeneratif ke penyearah dioda satu arah tanpa jalur penyerap energi sehingga tegangan bus melonjak berbahaya.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 8; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>D. Perubahan arah arus balik dan implikasi terhadap kemampuan penggerak/sumber</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi risiko teknis apabila sumber DC tidak dirancang menerima arus balik saat terjadi transisi regeneratif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber baterai isi ulang mampu menyerap arus balik selama di bawah batas pengisian</li>
    <li>Sumber penyearah dioda satu arah memblokir arus balik sehingga E memicu kenaikan tegangan kapasitor bus</li>
    <li>Peran proteksi tegangan lebih (overvoltage) saat energi kinetik besar diubah kembali ke listrik</li>
    <li>Pemantauan besar arus balik agar tidak melebihi batas termal maupun mekanis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi kinetik rotor yang dilepas selama perlambatan dari ω_1 ke ω_2 adalah ΔW_k = ½ · J · (ω_1² − ω_2²) (J).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi listrik yang harus diserap sumber pada pengereman ideal: W_regen = ΔW_k − W_rugi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rotor dengan momen inersia J = 2,5 kg·m² yang diperlambat dari 1.200 rpm (125,66 rad/s) ke 600 rpm (62,83 rad/s) melepaskan energi kinetik ½ × 2,5 × (125,66² − 62,83²) = 14.804 J. Jika waktu pengereman 2 s, daya rata-rata pengereman adalah 7,40 kW. Latihan: hitung energi kinetik jika rotor direm hingga berhenti total.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan topologi konverter regeneratif aktif maupun sistem manajemen baterai (BMS).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan hukum kekekalan energi (Bab 3.B) dengan keselamatan sistem kelistrikan saat transisi mode.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan energi kinetik inersia rotor dan mengasumsikan daya pengereman langsung nol sesaat setelah sakelar sumber dibuka.</p>

  <p><strong>Sumber:</strong> IEC 60034-1:2022; Hughes & Drury (2019), Bab 3.</p>

  </details>

  <details>
  <summary><h3>E. Contoh diagnostik transisi mode pada kasus penurunan tegangan rel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembaca memprediksi besaran arus dan torsi balik ketika tegangan rel suplai turun mendadak di bawah E_b motor yang sedang berputar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan langsung E_b sebelum gangguan tegangan</li>
    <li>Penghitungan arus transisi sesaat I_a = (V_t,baru − E_b) / R_a</li>
    <li>Tanda arus negatif membuktikan mesin seketika menyuplai rel yang melemah</li>
    <li>Pengecekan batas arus aman sebelum rotor sempat melambat ke kecepatan baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan rel turun dari V_t1 ke V_t2; sesaat setelah penurunan, E_b tetap bernilai awal karena inersia mekanik menahan kecepatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>I_a,sesaat = (V_t2 − E_b) / R_a. Bila V_t2 < E_b, timbul lonjakan arus generator sesaat yang berbanding lurus dengan selisih penurunan tegangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor bekerja tunak pada V_t1 = 220 V, I_a = 50 A, R_a = 0,4 Ω (E_b = 200 V). Bila tegangan rel turun mendadak ke V_t2 = 180 V akibat gangguan sistem, arus sesaat berbalik menjadi (180 − 200)/0,4 = −50 A (menyuplai 9 kW kembali ke rel). Latihan: hitung arus sesaat bila V_t2 anjlok ke 160 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan fluks medan Φ tetap konstan pada saat tegangan rel turun (kasus eksitasi terpisah/PM).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan transisi mode dengan contoh keselamatan nyata sebelum masuk ke pengujian (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus motor otomatis melandai ke nol jika tegangan suplai diturunkan lebih rendah daripada E_b.</p>

  <p><strong>Sumber:</strong> Sen (2014), Principles of Electric Machines and Power Electronics, ed. 3, Bab 4; IEEE Std 113-1985.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pengujian dan Pengukuran Parameter Dasar Prinsip Mesin DC</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan prosedur pengukuran laboratorium dan lapangan sesuai acuan IEEE Std 113-1985 dan IEC 60034-2-1 untuk memverifikasi konstanta K_a·Φ, resistansi R_a, kurva tanpa beban, serta rugi rotasi.</p>

  <details>
  <summary><h3>A. Pengukuran resistansi jangkar R_a metode voltmeter–amperemeter DC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur resistansi internal jangkar R_a secara akurat dan mengoreksinya ke suhu acuan kerja 75 °C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan ohmmeter biasa kurang akurat untuk R_a bernilai pecahan ohm</li>
    <li>Penggunaan sumber arus DC terkendali pada kisaran 10–25% arus nominal dengan rotor terkunci</li>
    <li>Pembacaan tegangan langsung di segmen komutator vs di terminal sikat untuk memisahkan drop kontak</li>
    <li>Pencatatan suhu ruang belitan saat pengujian untuk koreksi suhu standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi terukur R_ukur = V_dc / I_dc (Ω) pada suhu awal T_ukur (°C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi standar ke suhu kerja acuan (mis. 75 °C): R_75 = R_ukur · [(234,5 + 75) / (234,5 + T_ukur)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengujian pada 28 °C menggunakan sumber 6 V DC mengalirkan arus 20 A sehingga R_ukur = 6/20 = 0,30 Ω. Dikonversi ke 75 °C: R_75 = 0,30 × (309,5 / 262,5) = 0,354 Ω. Latihan: hitung nilai R_75 jika pengukuran 0,30 Ω diambil pada suhu 20 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan prosedur perawatan mekanis atau pembersihan permukaan kontak sebelum pengujian (Buku 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan nilai numerik R_a yang tervalidasi bagi Bab 14, 15, dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pengujian R_a terlalu lama pada arus tinggi sehingga suhu kawat naik selama pengukuran berlangsung.</p>

  <p><strong>Sumber:</strong> IEEE Std 113-1985, Clause 3; IEC 60034-2-1:2014.</p>

  </details>

  <details>
  <summary><h3>B. Uji karakteristik tanpa beban (OCC) untuk memetakan E_0 terhadap N dan I_f</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi linearitas tegangan induksi terhadap kecepatan serta mengenali titik saturasi kurva magnetisasi Φ–I_f.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan penggerak awal pada kecepatan nominal konstan N_0</li>
    <li>Pengukuran tegangan terminal terbuka E_0 saat I_f dinaikkan bertahap dari nol ke maksimum</li>
    <li>Pencatatan adanya tegangan residu E_r saat I_f = 0</li>
    <li>Skalasi hasil kurva ke kecepatan lain memakai perbandingan linear E_0(N) = E_0(N_0) · (N / N_0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>OCC (Open-Circuit Characteristic) memplot E_0 (V) terhadap arus eksitasi I_f (A) pada kecepatan putar konstan N_0 (rpm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konstanta mesin aktual di tiap titik I_f dapat dihitung langsung dari data OCC: K_a · Φ = E_0 / ω_0 (V·s/rad).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada kecepatan konstan 1.200 rpm (ω_0 = 125,66 rad/s) dan I_f = 1,2 A terbaca E_0 = 240 V, maka K_a·Φ aktual = 240 / 125,66 = 1,91 V·s/rad. Pada 1.500 rpm dengan I_f sama, prediksi E_0 = 240 × (1.500/1.200) = 300 V. Latihan: tentukan E_0 pada 900 rpm.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan OCC untuk menentukan titik kerja self-excited generator shunt dibahas rinci di Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan secara eksperimental hukum Faraday (Bab 2) dan kurva saturasi (Bab 4.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menjaga kecepatan penggerak tetap konstan selama menaikkan I_f sehingga kurva OCC melenceng dari kurva magnetisasi asli.</p>

  <p><strong>Sumber:</strong> IEEE Std 113-1985; Chapman (2012), Bab 7.</p>

  </details>

  <details>
  <summary><h3>C. Uji putar bebas tanpa beban untuk ekstraksi rugi rotasi P_rot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur daya rugi rotasi total (P_core + P_fric + P_wind) dengan menjalankan mesin DC sebagai motor tanpa beban mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan mesin tanpa beban pada poros dan penyesuaian tegangan agar E_b ≈ E nominal</li>
    <li>Pencatatan tegangan V_0, arus tanpa beban I_0, dan kecepatan putar stabil N_0</li>
    <li>Pengurangan rugi tembaga kecil I_0² · R_a untuk mendapatkan P_rot murni</li>
    <li>Pengulangan pada beberapa kecepatan untuk memisahkan tren rugi gesekan vs rugi inti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_rot adalah daya yang dibutuhkan untuk mengatasi gesekan bantalan, hambatan udara, dan pembalikan fluks inti besi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus ekstraksi: P_rot = V_0 · I_0 − I_0² · R_a − V_bd · I_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor tanpa beban pada V_0 = 220 V dan R_a = 0,4 Ω menarik I_0 = 3,2 A (dengan V_bd = 2 V). Maka P_in,0 = 704 W, rugi tembaga = 3,2² × 0,4 = 4,1 W, drop kontak = 6,4 W, sehingga P_rot = 704 − 4,1 − 6,4 = 693,5 W. Latihan: hitung P_rot bila V_bd diabaikan dan bandingkan selisih persennya.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode perlambatan (retardation test) untuk mesin raksasa tidak dijabarkan langkah penuh di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan data P_rot terukur langsung untuk perhitungan efisiensi tidak langsung (Bab 15.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji tanpa beban pada motor tanpa memastikan eksitasi medan penuh aktif sehingga memicu bahaya runaway.</p>

  <p><strong>Sumber:</strong> IEC 60034-2-1:2014; IEEE Std 113-1985.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi eksperimental konstanta torsi K_t melalui uji rotor terkunci ringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi kesetaraan teoritis K_t = K_a·Φ = E_0/ω_0 dengan mengukur torsi statis poros pada arus rendah terkendali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penahanan poros dengan lengan tuas dan timbangan gaya (atau sensor torsi statis)</li>
    <li>Pemberian arus jangkar rendah I_a (mis. 20–30% nominal) singkat agar tidak memanas berlebih</li>
    <li>Pengukuran torsi statis T_stat = F_ukur · L_lengan</li>
    <li>Pembandingan nilai K_t,ukur = T_stat / I_a terhadap K_e,ukur = E_0 / ω_0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L_lengan (m) adalah jarak tegak lurus dari sumbu poros ke titik ukur gaya F_ukur (N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesetaraan SI: hitung persentase deviasi = |(K_t,ukur − K_e,ukur) / K_e,ukur| × 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji fluks nominal dengan lengan 0,5 m dan I_a = 20 A, terbaca gaya F = 75,6 N sehingga T_stat = 37,8 N·m dan K_t,ukur = 37,8 / 20 = 1,89 N·m/A. Dibanding K_a·Φ dari OCC sebesar 1,91 V·s/rad, selisih hanya 1,05%. Latihan: hitung gaya yang diharapkan bila I_a dinaikkan ke 30 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur uji beban penuh kontinu berbasis dinamometer ganda (back-to-back Hopkinson test).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus verifikasi empiris bagi identitas SI Bab 8.B dan Bab 9.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan arus nominal mengalir lama saat rotor terkunci sehingga memicu kerusakan lokal pada konduktor yang diam di bawah sikat.</p>

  <p><strong>Sumber:</strong> IEEE Std 113-1985; Hughes & Drury (2019), Bab 3.</p>

  </details>

  <details>
  <summary><h3>E. Prosedur keselamatan kerja dan isolasi sebelum pengujian mesin DC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun langkah keselamatan kelistrikan dan mekanik dasar yang wajib dijalankan sebelum mengukur mesin DC di laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tahanan isolasi (megger) minimal antar-belitan dan terhadap rangka ground</li>
    <li>Pemasangan pengaman putaran mekanik dan pemeriksaan kekuatan kopling poros</li>
    <li>Verifikasi rangkaian medan terhubung erat sebelum memberi tegangan jangkar (cegah runaway)</li>
    <li>Pengosongan muatan energi dan prosedur lockout-tagout (LOTO) saat mengubah sambungan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahanan isolasi R_iso (MΩ) dinilai terhadap batas minimum acuan IEEE Std 43 untuk mesin bertegangan rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist urutan aman: (1) uji visual & isolasi → (2) kunci eksitasi medan → (3) beri tegangan jangkar bertahap dari nol → (4) pantau suhu, arus, dan arah putar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum menyambung suplai 220 V ke jangkar, operator memastikan amperemeter medan menunjukkan arus eksitasi nominal dan arah putar bebas hambatan mekanik. Latihan: urutkan prioritas tindakan saat tiba-tiba arus medan turun menjadi nol pada motor yang sedang berputar.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketentuan detail arc flash dan klasifikasi APD tegang tinggi mengacu pada cabang Keselamatan Listrik dan NFPA 70E.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan seluruh eksperimen verifikasi prinsip Bab 18 dapat dijalankan dengan risiko minimum.</p>

  <h4>Kesalahan umum</h4>
  <p>Memutuskan sakelar rangkaian medan terlebih dahulu saat menghentikan motor DC ketika tegangan jangkar masih aktif.</p>

  <p><strong>Sumber:</strong> IEEE Std 43-2013; IEC 60034-1:2022; NFPA 70E.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Perbandingan Generator vs Motor dan Studi Kasus Terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh prinsip kerja mesin DC melalui satu studi kasus mesin identik yang diuji sebagai generator maupun motor, dilengkapi checklist diagnostik dan peta transisi ke buku berikutnya.</p>

  <details>
  <summary><h3>A. Studi kasus terpadu: satu mesin DC 4-kutub sebagai generator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung secara menyeluruh tegangan E_g, arus konduktor I_c, torsi hambat T_em, daya poros input, dan efisiensi pada mode generator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi tetap: P = 4, Z = 600, lap (A = 4), Φ = 0,02 Wb, R_a = 0,4 Ω, V_bd = 2 V, P_rot = 600 W</li>
    <li>Operasi pada N = 1.200 rpm dan arus beban I_a = 40 A</li>
    <li>Perhitungan lengkap E_g, V_t, P_em, P_out, P_in, T_in, dan η_gen</li>
    <li>Verifikasi silang neraca daya P_in = P_out + ∑P_rugi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh parameter geometri dan rugi diambil konsisten agar pembaca dapat membandingkannya tepat 1-ke-1 dengan mode motor pada Subbab 19.B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: E_g = (P·Φ·Z·N)/(60·A) → V_t = E_g − I_a·R_a − V_bd → P_out = V_t·I_a → P_in = E_g·I_a + P_rot → η_gen = P_out/P_in.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil verifikasi: E_g = 240,0 V; I_c = 10 A; V_t = 240 − 16 − 2 = 222,0 V; P_em = 9.600 W; P_out = 8.880 W; P_in = 10.200 W; T_em = 76,39 N·m; T_in = 81,17 N·m; η_gen = 87,06%. Latihan: hitung ulang seluruh besaran bila I_a naik menjadi 50 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan perhitungan rugi eksitasi shunt/kompon agar murni menunjukkan prinsip jangkar (lihat Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum rumus Bab 7, 8, 9, 12, 15, dan 16 dalam satu lembar kerja terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan P_rot ke P_em ketika mencari P_in pada mode generator.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 7; Fitzgerald et al. (2014), Bab 7.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus terpadu: mesin DC identik yang sama sebagai motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan mesin DC pada contoh 19.A sebagai motor pada tegangan suplai V_t = 220 V dan arus I_a = 40 A untuk dibandingkan langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan geometri dan parameter identik: P = 4, Z = 600, A = 4, Φ = 0,02 Wb, R_a = 0,4 Ω, V_bd = 2 V, P_rot = 600 W</li>
    <li>Perhitungan E_b, kecepatan putar aktual N, P_in, P_em, P_out, T_em, T_shaft, dan η_mot</li>
    <li>Kontras nilai E_b vs E_g, kecepatan, serta arah torsi terhadap Subbab 19.A</li>
    <li>Verifikasi silang P_in = P_out + ∑P_rugi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena V_t = 220 V dan I_a = 40 A, tegangan internal E_b lebih rendah dari E_g sehingga kecepatan turun di bawah 1.200 rpm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: E_b = V_t − I_a·R_a − V_bd → N = (60·A·E_b)/(P·Φ·Z) → P_em = E_b·I_a → P_out = P_em − P_rot → η_mot = P_out/P_in.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil verifikasi: E_b = 220 − 16 − 2 = 202,0 V; N = 1.010 rpm (ω = 105,77 rad/s); P_in = 8.800 W; P_em = 8.080 W; P_out = 7.480 W; T_em = 76,39 N·m; T_shaft = 70,72 N·m; η_mot = 85,00%. Latihan: berapa tegangan V_t yang harus disuplai agar motor berputar tepat 1.200 rpm pada I_a = 40 A?</p>

  <h4>Batas Cakupan</h4>
  <p>Karakteristik variasi kecepatan terhadap beban untuk tipe eksitasi tertentu tidak dibahas (Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan simetri matematis dan perbedaan arah angka secara transparan bersama Subbab 19.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira motor pada contoh di atas memiliki torsi T_em berbeda dari generator padahal Φ dan I_a sama persis.</p>

  <p><strong>Sumber:</strong> Chapman (2012), Electric Machinery Fundamentals, ed. 5, Bab 8; Sen (2014), Bab 4.</p>

  </details>

  <details>
  <summary><h3>C. Tabel sintesis perbedaan konseptual dan matematis generator vs motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonsolidasi seluruh pembeda utama antara mode generator dan motor ke dalam satu rujukan ringkas siap pakai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan energi masuk/keluar, kaidah Fleming, dan persamaan KVL</li>
    <li>Perbandingan peran E (E_g vs E_b), arah arus I_a, dan arah torsi T_em</li>
    <li>Perbandingan arah pergeseran bidang netral magnetik (MNA)</li>
    <li>Perbandingan urutan pemotongan rugi daya dari input ke output</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel sintesis menyandingkan 10 atribut inti secara berdampingan pada satu basis konvensi SI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pemeriksaan cepat: verifikasi apakah setiap besaran yang saling berlawanan tanda benar-benar berpindah tanda sesuai konvensi motor/generator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari kasus 19.A dan 19.B: pada Φ = 0,02 Wb dan I_a = 40 A, torsi elektromagnetik tepat sama (76,39 N·m), namun pada generator berfungsi sebagai torsi lawan (T_in = 81,17 N·m) sedangkan pada motor berfungsi sebagai torsi penggerak (T_shaft = 70,72 N·m). Latihan: isi baris perbandingan efisiensi parsial η_e dan η_m untuk kedua kasus.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada domain prinsip mesin DC konvensional; modifikasi khusus mesin brushless DC (BLDC) berada di luar rumpun ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman akhir terpadu untuk seluruh Bab 1–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan persamaan KVL generator dengan diagram aliran daya motor saat memeriksa hasil perhitungan.</p>

  <p><strong>Sumber:</strong> Hughes & Drury (2019), Electric Motors and Drives, ed. 5, Bab 3; IEC 60034-1:2022.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa kesalahan konseptual utama sebelum pindah ke buku lanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca mengaudit pemahaman sendiri terhadap miskonsepsi paling sering muncul pada teori dasar mesin DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan arus AC internal konduktor dari arus DC terminal</li>
    <li>Membedakan jumlah lilitan (coil) dari jumlah konduktor aktif Z</li>
    <li>Membedakan A = P (lap) dari A = 2 (wave) tanpa bergantung tebakan</li>
    <li>Memastikan tanda negatif hukum Lenz dan arah kaidah Fleming tidak tertukar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kesiapan konsep menuntut pembaca mampu menyelesaikan tiga soal konversi mode tanpa membuka catatan rumus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit mandiri: (1) periksa satuan SI (rpm → rad/s); (2) periksa rasio P/A; (3) periksa tanda ΔV = E − V_t; (4) cek P_em = E·I_a = T·ω.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang mahasiswa menghitung efisiensi motor sebesar 104%, langkah audit mandiri pertama adalah memeriksa apakah P_rot atau P_cu justru ditambahkan ke daya keluaran alih-alih dikurangkan. Latihan: rancang satu soal uji silang E·I_a = T·ω dengan parameter P = 6, Z = 480, wave, Φ = 0,015 Wb.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti ujian sertifikasi kelistrikan; hanya alat bantu verifikasi konseptual buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan fondasi pembaca kokoh sebelum melangkah ke Buku 02 dan Buku 03.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal rumus akhir tanpa pernah memverifikasi konsistensi dimensi dan keseimbangan daya.</p>

  <p><strong>Sumber:</strong> Fitzgerald et al. (2014), Electric Machinery, ed. 7, Bab 7; Chapman (2012), Bab 7 & 8.</p>

  </details>

  <details>
  <summary><h3>E. Peta kelanjutan belajar ke Buku 02–06 rumpun Mesin Arus Searah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca secara sistematis ke buku lanjutan yang tepat sesuai kebutuhan desain, operasi, atau pemeliharaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuju Buku 02: konfigurasi dan karakteristik beban generator DC seri, shunt, dan kompon</li>
    <li>Menuju Buku 03: kurva torsi–kecepatan, metode starting, dan regulasi kecepatan motor DC</li>
    <li>Menuju Buku 04: desain, geometri, sikat karbon, dan pemeliharaan komutator</li>
    <li>Menuju Buku 05 & 06: mesin penguat terpisah/magnet permanen serta aplikasi katrol, derek, dan industri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta kelanjutan menyatukan Buku 01 sebagai prasyarat fondasi bersama bagi seluruh seri Mesin Arus Searah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur rekomendasi belajar: Buku 01 (prinsip) → Buku 02 (generator) atau Buku 03 (motor) → Buku 04 (komutator) → Buku 05/06 (aplikasi & varian khusus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembaca yang ingin mendiagnosis percikan api sikat karbon pada generator pabrik langsung diarahkan dari Bab 13 dan 16 buku ini ke Buku 04, sedangkan pembaca yang ingin menghitung rasio gearbox derek diarahkan ke Buku 06. Latihan: susun urutan baca tiga buku yang paling sesuai untuk teknisi pemeliharaan motor derek pelabuhan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang isi maupun daftar pustaka spesifik dari buku-buku lanjutan tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 01 secara utuh dan menyambungkan benang merah kurikulum rumpun Mesin Arus Searah.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke pemeliharaan komutator atau kendali kecepatan tanpa menguasai keseimbangan E·I_a = T·ω.</p>

  <p><strong>Sumber:</strong> Peta Kurikulum Rumpun Mesin Arus Searah (Buku 01–06), Bidang 04 Kelistrikan.</p>

  </details>

</details>
