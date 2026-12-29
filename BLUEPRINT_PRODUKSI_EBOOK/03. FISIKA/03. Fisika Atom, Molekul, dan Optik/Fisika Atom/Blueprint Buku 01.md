<h1>Atom Hidrogen: Dari Garis Balmer ke Model Bohr</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Bidang:</strong> 03. FISIKA<br>
<strong>Cabang:</strong> 03. Fisika Atom, Molekul, dan Optik<br>
<strong>Rumpun:</strong> Fisika Atom<br>
<strong>Identitas Buku:</strong> No. 103 — <em>Blueprint Buku 01.md</em><br>
<strong>Bahasa:</strong> Bahasa Indonesia baku (istilah teknis asli dipertahankan bila diperlukan)</p>

<p><strong>Batas Cakupan:</strong> Spektrum garis hidrogen (Lyman, Balmer, Paschen, Brackett, Pfund, Humphreys); rumusan Balmer dan Rydberg; prinsip kombinasi Ritz; postulat model Bohr; penurunan jari-jari orbit <em>a_0</em> dan energi tingkat <em>E_n</em>; ion serupa-hidrogen; koreksi massa tereduksi; prinsip korespondensi; eksperimen Franck–Hertz; interpretasi gelombang de Broglie; perluasan Bohr–Sommerfeld; aplikasi astrofisika; serta keterbatasan model semiklasik. TIDAK membahas perumusan Schrödinger 3D atom hidrogen (dibahas di <em>Buku 03</em>), TIDAK membahas atom banyak elektron (dibahas di <em>Buku 05</em>), dan TIDAK membahas eksperimen sinar katoda serta hamburan Rutherford pra-kuantum (dibahas di <em>Buku 02</em>).</p>

<p><strong>Sumber Primer &amp; Otoritatif Utama:</strong> NIST CODATA 2022, <em>Fundamental Physical Constants</em> (<a href="https://physics.nist.gov/cuu/pdf/wall_2022.pdf">NIST SP 961 PDF</a>; <a href="https://physics.nist.gov/cuu/Constants/Table/allascii.txt">Tabel ASCII CODATA 2022</a>); Griffiths, D. J. (2017), <em>Introduction to Electrodynamics</em>, 4th ed., Cambridge University Press.</p>

<details>
<summary><h2>Bab 1: Mengapa Atom Hidrogen Menjadi Kunci Fisika Atom Modern</h2></summary>
<p><strong>Catatan:</strong> Menempatkan atom hidrogen sebagai sistem paling sederhana untuk menguji teori struktur materi dan radiasi.</p>
  <details>
  <summary><h3>A. Kesederhanaan Sistem Dua Benda (Proton–Elektron)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan mengapa hidrogen dipilih sebagai batu uji pertama teori kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan hidrogen (Z = 1, satu elektron) dibanding atom berat.</p>
  <h4>Poin bahasan</h4><p>Massa proton m_p ≈ 1836 m_e; gaya tarik Coulomb pusat; minimnya gangguan tolak-menolak antar-elektron.</p>
  <h4>Definisi &amp; notasi</h4><p>Z = 1; m_e = 9,109 × 10^-31 kg; e = 1,602 × 10^-19 C.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi muatan inti (+e) dan elektron (-e). 2. Tuliskan potensial tarik Coulomb V(r) = -e^2/(4·pi·eps_0·r). 3. Bandingkan dengan atom helium yang sudah melibatkan tiga benda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: interaksi Coulomb tunggal pada hidrogen memungkinkan solusi analitik eksak tanpa aproksimasi elektron banyak. Latihan: berapa kira-kira rasio massa proton terhadap massa elektron? (Kunci: sekitar 1.836 kali). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup kesederhanaan sistem dua benda (proton–elektron) berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah kesederhanaan sistem dua benda (proton–elektron) sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal kesederhanaan sistem dua benda (proton–elektron) secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Kontinu vs Spektrum Garis Diskret</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pancaran benda hitam dari garis tajam gas hidrogen encer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti fisis garis terang (emisi) dan garis gelap (absorpsi).</p>
  <h4>Poin bahasan</h4><p>Benda padat panas memancarkan seluruh panjang gelombang; tabung lucutan hidrogen hanya memancarkan panjang gelombang spesifik tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>lambda = c / nu; E_foton = h·nu = h·c / lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lewatkan cahaya matahari atau lampu pijar melalui prisma (spektrum kontinu). 2. Lewatkan cahaya tabung hidrogen melalui kisi difraksi untuk mengamati garis diskret. 3. Catat panjang gelombang tiap garis tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lampu hidrogen menghasilkan empat garis tampak utama pada 656 nm (merah), 486 nm (biru-hijau), 434 nm (biru-ungu), dan 410 nm (ungu). Latihan: apakah garis emisi hidrogen acak atau membentuk pola matematis teratur? (Kunci: membentuk pola teratur yang dijelaskan rumus Balmer dan Rydberg). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis spektrum kontinu vs spektrum garis diskret memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian spektrum kontinu vs spektrum garis diskret sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada spektrum kontinu vs spektrum garis diskret.</p>
  </details>
  <details>
  <summary><h3>C. Kegagalan Model Klasik Tata Surya Rutherford</h3></summary>
  <p><strong>Catatan:</strong> Merangkum paradoks radiasi Larmor dan keruntuhan atom dalam 10^-11 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dua kegagalan fatal fisika klasik pada atom hidrogen.</p>
  <h4>Poin bahasan</h4><p>Elektron mengorbit inti mengalami percepatan sentripetal sehingga menurut elektrodinamika klasik harus memancarkan radiasi terus-menerus dan jatuh ke inti sambil memancarkan spektrum kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya Larmor P = (e^2·a^2)/(6·pi·eps_0·c^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung percepatan sentripetal a = v^2/r pada radius atom ~5 × 10^-11 m. 2. Tunjukkan bahwa laju kehilangan energi membuat atom klasik runtuh dalam orde 10^-11 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paradoks klasik bertentangan langsung dengan fakta bahwa atom hidrogen stabil dan memancarkan garis diskret. Latihan: mengapa model Rutherford gagal menjelaskan kestabilan atom? (Kunci: muatan dipercepat memancarkan energi elektromagnetik terus-menerus). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup kegagalan model klasik tata surya rutherford berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah kegagalan model klasik tata surya rutherford sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal kegagalan model klasik tata surya rutherford secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>D. Batas Cakupan Buku 01 terhadap Buku 02, 03, dan 05</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi Buku 01 di dalam rumpun Fisika Atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fokus spektrum hidrogen dan Bohr dari model pra-kuantum dan Schrödinger.</p>
  <h4>Poin bahasan</h4><p>Buku 02 membahas Thomson/Rutherford pra-kuantum; Buku 01 membahas deret spektrum hingga model Bohr; Buku 03 membahas persamaan Schrödinger 3D; Buku 05 membahas atom banyak elektron.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta alur: Buku 02 → Buku 01 → Buku 03 → Buku 05.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan Buku 01 untuk memahami kuantisasi awal, energi tingkat, dan deret spektrum. 2. Lanjutkan ke Buku 03 saat membutuhkan orbital s/p/d/f dan bilangan kuantum l, m_l.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung panjang gelombang garis H-alpha (656 nm) adalah inti Buku 01, sedangkan bentuk fungsi gelombang 2p termasuk Buku 03. Latihan: di buku mana atom berelektron banyak (seperti natrium dan besi) dibahas? (Kunci: Buku 05). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis batas cakupan buku 01 terhadap buku 02, 03, dan 05 memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian batas cakupan buku 01 terhadap buku 02, 03, dan 05 sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada batas cakupan buku 01 terhadap buku 02, 03, dan 05.</p>
  </details>
  <details>
  <summary><h3>E. Konstanta Fundamental NIST CODATA 2022 yang Dipakai</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan nilai acuan resmi untuk seluruh perhitungan numerik buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan nilai h, c, e, m_e, R_∞, dan a_0 secara konsisten.</p>
  <h4>Poin bahasan</h4><p>R_∞ = 10.973.731,568 157 m^-1; a_0 = 5,291 772 105 × 10^-11 m; h·c ≈ 1.239,84 eV·nm; energi ionisasi hidrogen ideal ≈ 13,6057 eV.</p>
  <h4>Definisi &amp; notasi</h4><p>1 eV = 1,602 176 634 × 10^-19 J.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversikan seluruh energi dari joule ke eV dengan membagi 1,602 × 10^-19. 2. Gunakan h·c = 1.239,84 eV·nm untuk mengonversi delta E (eV) langsung ke lambda (nm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: foton 1,89 eV memiliki panjang gelombang lambda = 1.239,84 / 1,89 = 656 nm (merah H-alpha). Latihan: berapa energi foton (eV) pada panjang gelombang 121,6 nm? (Kunci: 1.239,84 / 121,6 ≈ 10,2 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup konstanta fundamental nist codata 2022 yang dipakai berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah konstanta fundamental nist codata 2022 yang dipakai sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal konstanta fundamental nist codata 2022 yang dipakai secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Spektrum Cahaya, Emisi, dan Absorpsi Gas Hidrogen</h2></summary>
<p><strong>Catatan:</strong> Memahami pengukuran spektroskopi dasar dan hubungan panjang gelombang, frekuensi, bilangan gelombang, dan energi.</p>
  <details>
  <summary><h3>A. Panjang Gelombang, Frekuensi, dan Bilangan Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan tiga besaran utama yang lazim dipakai spektroskopis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi antara lambda (nm), nu (Hz), dan wavenumber (cm^-1 atau m^-1).</p>
  <h4>Poin bahasan</h4><p>Hubungan c = lambda·nu; bilangan gelombang sigma_bar = 1/lambda; energi foton E = h·nu = h·c·sigma_bar.</p>
  <h4>Definisi &amp; notasi</h4><p>1 m^-1 = 0,01 cm^-1; c = 299.792.458 m/s (eksak).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah lambda dari nm ke meter (kali 10^-9). 2. Hitung frekuensi nu = c / lambda. 3. Hitung bilangan gelombang 1/lambda untuk langsung dibandingkan terhadap konstanta Rydberg.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: garis H-alpha 656,28 nm memiliki wavenumber 1,5237 × 10^6 m^-1 dan frekuensi 4,568 × 10^14 Hz. Latihan: berapa bilangan gelombang garis 500 nm dalam m^-1? (Kunci: 2,00 × 10^6 m^-1). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan panjang gelombang, frekuensi, dan bilangan gelombang tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik panjang gelombang, frekuensi, dan bilangan gelombang langsung ke latihan perhitungan terpadu dan studi kasus di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada panjang gelombang, frekuensi, dan bilangan gelombang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Emisi Tabung Lucutan Gas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana tegangan tinggi mengeksitasi atom hidrogen hingga bercahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi urutan proses tumbukan elektron → eksitasi → pancaran foton.</p>
  <h4>Poin bahasan</h4><p>Elektron bebas dipercepat listrik menumbuk atom H; elektron terikat melompat ke tingkat atas lalu turun kembali memancarkan foton E = E_atas - E_bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta E = E_foton (emisi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hubungkan gas hidrogen tekanan rendah pada tabung kaca ke tegangan tinggi. 2. Arahkan cahaya melalui celah sempit dan kisi difraksi. 3. Ukur sudut difraksi untuk menghitung lambda tiap garis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: warna magenta khas tabung lucutan hidrogen berasal dari paduan garis merah H-alpha dan garis biru H-beta/H-gamma. Latihan: mengapa gas harus bertekanan rendah saat mengamati spektrum garis tajam? (Kunci: agar tumbukan antar-atom tidak melebarkan atau mengaburkan garis emisi). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian spektrum emisi tabung lucutan gas memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 1 agar keterkaitan konsep spektrum emisi tabung lucutan gas tampak utuh menuju bahasan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>C. Spektrum Absorpsi dan Garis Fraunhofer Matahari</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa gas hidrogen dingin menyerap tepat panjang gelombang yang sama dengan yang dipancarkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan garis gelap absorpsi di atmosfer bintang terhadap garis emisi laboratorium.</p>
  <h4>Poin bahasan</h4><p>Foton kontinu melewati gas dingin; hanya foton berenergi cocok dengan beda tingkat energi yang diserap; foton re-emisi menyebar ke segala arah sehingga garis tampak gelap.</p>
  <h4>Definisi &amp; notasi</h4><p>lambda_absorpsi = lambda_emisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan daftar panjang gelombang garis gelap spektrum bintang dengan katalog garis hidrogen. 2. Identifikasi unsur penyerap di fotosfer bintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: garis Fraunhofer C pada spektrum Matahari tepat berada di 656,3 nm, membuktikan keberadaan atom hidrogen melimpah di atmosfer Matahari. Latihan: mengapa garis gelap pada spektrum absorpsi tidak benar-benar 100% hitam mutlak? (Kunci: karena sebagian kecil foton tetap terpancar ulang searah garis pandang pengamat). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan spektrum absorpsi dan garis fraunhofer matahari tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik spektrum absorpsi dan garis fraunhofer matahari langsung ke latihan perhitungan terpadu dan studi kasus di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada spektrum absorpsi dan garis fraunhofer matahari keliru.</p>
  </details>
  <details>
  <summary><h3>D. Ketajaman Garis dan Pengukuran Kisi Difraksi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan eksperimen laboratorium fisika dasar dengan persamaan kisi d·sin(theta) = m·lambda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang gelombang garis Balmer dari sudut deviasi kisi.</p>
  <h4>Poin bahasan</h4><p>Jarak celah kisi d = 1/N_goresan; orde difraksi m = 1, 2; ketelitian pengukuran sudut theta menentukan presisi nilai konstanta Rydberg.</p>
  <h4>Definisi &amp; notasi</h4><p>d·sin(theta) = m·lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak antar-goresan kisi d dari spesifikasi (mis. 600 garis/mm → d = 1,667 um). 2. Ukur sudut theta garis terang orde pertama (m = 1). 3. Hitung lambda = d·sin(theta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan kisi 600 garis/mm (d = 1.667 nm), garis H-alpha (656 nm) orde 1 muncul pada sin(theta) = 0,3935 atau sudut theta = 23,2°. Latihan: garis warna mana yang membelok lebih besar oleh kisi difraksi: merah (656 nm) atau ungu (410 nm)? (Kunci: merah karena lambda lebih besar). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian ketajaman garis dan pengukuran kisi difraksi memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 1 agar keterkaitan konsep ketajaman garis dan pengukuran kisi difraksi tampak utuh menuju bahasan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>E. Energi Foton dan Spektrum Elektromagnetik</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan deret hidrogen di peta UV, tampak, dan inframerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan jenis deret hidrogen dengan daerah spektrum elektromagnetik.</p>
  <h4>Poin bahasan</h4><p>Ultraviolet (kurang dari 400 nm) → Lyman; cahaya tampak (400–700 nm) → Balmer; inframerah (lebih dari 700 nm) → Paschen, Brackett, Pfund.</p>
  <h4>Definisi &amp; notasi</h4><p>UV (lebih dari 3,1 eV); tampak (1,77–3,10 eV); IR (kurang dari 1,77 eV).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung energi foton transisi dalam eV. 2. Bandingkan terhadap rentang energi cahaya tampak 1,77–3,10 eV untuk menentukan terlihat tidaknya garis tersebut oleh mata manusia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh garis deret Lyman memiliki energi ≥ 10,2 eV (UV jauh), sehingga tidak terlihat mata tanpa detektor khusus. Latihan: di daerah spektrum mana foton berenergi 0,66 eV berada? (Kunci: inframerah karena kurang dari 1,77 eV). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan energi foton dan spektrum elektromagnetik tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik energi foton dan spektrum elektromagnetik langsung ke latihan perhitungan terpadu dan studi kasus di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada energi foton dan spektrum elektromagnetik keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Rumus Empiris Balmer (1885)</h2></summary>
<p><strong>Catatan:</strong> Menelusuri bagaimana seorang guru matematika Swiss menemukan pola aljabar luar biasa pada empat garis tampak hidrogen.</p>
  <details>
  <summary><h3>A. Empat Garis Tampak H-alpha, H-beta, H-gamma, H-delta</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan data panjang gelombang presisi yang dipakai Johann Balmer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali notasi huruf Yunani deret Balmer dan posisi warnanya.</p>
  <h4>Poin bahasan</h4><p>H-alpha (656,28 nm, merah, n=3); H-beta (486,13 nm, sian/biru-hijau, n=4); H-gamma (434,05 nm, biru-ungu, n=5); H-delta (410,17 nm, ungu, n=6).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas deret (series limit) di 364,51 nm saat n → tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun tabel n = 3, 4, 5, 6 bersama lambda eksperimen. 2. Amati jarak antar-garis makin merapat saat n bertambah menuju batas UV 364,5 nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih antara H-alpha dan H-beta adalah 170 nm, sedangkan antara H-gamma dan H-delta menyempit menjadi hanya 24 nm. Latihan: ke mana arah panjang gelombang deret Balmer saat n mendekati tak hingga? (Kunci: konvergen menuju 364,5 nm di daerah ultraviolet dekat). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Kajian empat garis tampak h-alpha, h-beta, h-gamma, h-delta dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai empat garis tampak h-alpha, h-beta, h-gamma, h-delta yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan empat garis tampak h-alpha, h-beta, h-gamma, h-delta.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Asli Rumus Balmer lambda = B · n^2 / (n^2 - 4)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan panjang gelombang keempat garis dari konstanta empiris B = 364,51 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lambda garis Balmer untuk sembarang bilangan bulat n ≥ 3.</p>
  <h4>Poin bahasan</h4><p>Nilai konstanta B = 364,506 nm (3,6451 × 10^-7 m); peran faktor n^2 / (n^2 - 2^2); pembuktian kesesuaian luar biasa dengan pengukuran Ångström.</p>
  <h4>Definisi &amp; notasi</h4><p>lambda = B · [n^2 / (n^2 - 4)], n = 3, 4, 5, ...</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih nilai bulat n ≥ 3. 2. Hitung rasio n^2 / (n^2 - 4). 3. Kalikan dengan B = 364,51 nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 3, rasio = 9/5 = 1,80 → lambda = 364,51 × 1,80 = 656,1 nm (cocok sangat dekat dengan H-alpha!). Latihan: hitung prediksi lambda untuk n = 4 (H-beta). (Kunci: 364,51 × 16/12 = 486,0 nm). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan bentuk asli rumus balmer lambda = b · n^2 / (n^2 - 4) berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 2) dan model tingkat energi (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada bentuk asli rumus balmer lambda = b · n^2 / (n^2 - 4) sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah Rumus Balmer ke Bentuk Bilangan Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Mengubah bentuk pecahan Balmer agar memunculkan selisih dua suku kuadrat terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kesetaraan antara rumus Balmer dan bentuk 1/lambda = R(1/2^2 - 1/n^2).</p>
  <h4>Poin bahasan</h4><p>Ambil kebalikan lambda: 1/lambda = (4/B)·(1/4 - 1/n^2); identifikasi konstanta R = 4/B ≈ 1,097 × 10^7 m^-1.</p>
  <h4>Definisi &amp; notasi</h4><p>1/lambda = R · (1/2^2 - 1/n^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Balik kedua ruas persamaan Balmer. 2. Pecah (n^2 - 4)/n^2 menjadi 1 - 4/n^2 = 4·(1/4 - 1/n^2). 3. Definisikan R = 4/B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4 / (3,6451 × 10^-7 m) = 1,09736 × 10^7 m^-1, tepat nilai konstanta Rydberg! Latihan: mengapa bentuk 1/lambda lebih berguna daripada bentuk lambda? (Kunci: karena 1/lambda berbanding lurus langsung dengan energi foton!). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Kajian mengubah rumus balmer ke bentuk bilangan gelombang dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai mengubah rumus balmer ke bentuk bilangan gelombang yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan mengubah rumus balmer ke bentuk bilangan gelombang.</p>
  </details>
  <details>
  <summary><h3>D. Batas Deret Balmer (Series Limit) pada n → ∞</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang gelombang terpendek yang mungkin dipancarkan deret Balmer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan energi minimum untuk membebaskan elektron dari tingkat n = 2.</p>
  <h4>Poin bahasan</h4><p>Saat n → ∞, suku 1/n^2 → 0 sehingga lambda_min = B = 364,51 nm; energi foton batas ≈ 3,40 eV.</p>
  <h4>Definisi &amp; notasi</h4><p>lambda_min (Balmer) = 4 / R_∞ ≈ 364,5 nm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan 1/n^2 = 0 ke rumus Balmer-Rydberg. 2. Hitung lambda_min = 4/R_∞ dan E = h·c/lambda_min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektron di tingkat n = 2 membutuhkan energi minimal 3,40 eV (cahaya UV 364,5 nm) agar terlepas menjadi elektron bebas (terionisasi). Latihan: apakah garis dengan n = 7 (397 nm) masih terlihat jelas oleh mata manusia? (Kunci: berada di perbatasan ungu-UV sehingga sangat redup bagi mata manusia). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan batas deret balmer (series limit) pada n → ∞ berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 2) dan model tingkat energi (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada batas deret balmer (series limit) pada n → ∞ sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>E. Arti Penting Historis: Pola Matematika Mendahului Teori</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa Balmer menemukan rumus murni dari data sebelum mekanika atom lahir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan hukum empiris (deskripsi pola) dari teori fisika (penjelasan mekanisme).</p>
  <h4>Poin bahasan</h4><p>Balmer tidak mengetahui adanya elektron atau orbital pada 1885; rumusnya menjadi petunjuk emas yang membimbing Niels Bohr 28 tahun kemudian (1913).</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum empiris vs model teoretis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan ketepatan angka Balmer (1885) terhadap model kuantisasi Bohr (1913). 2. Catat peran presisi data eksperimen dalam memicu revolusi fisika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keakuratan empat desimal data Ångström membuat kebetulan matematis mustahil terjadi sehingga fisikawan yakin ada hukum alam mendalam di balik bilangan bulat n. Latihan: siapa yang menggeneralisasi rumus Balmer menjadi rumus untuk semua deret spektrum hidrogen? (Kunci: Johannes Rydberg pada tahun 1888). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Kajian arti penting historis: pola matematika mendahului teori dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai arti penting historis: pola matematika mendahului teori yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan arti penting historis: pola matematika mendahului teori.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Rumus Rydberg dan Prinsip Kombinasi Ritz</h2></summary>
<p><strong>Catatan:</strong> Memperluas rumus Balmer ke seluruh deret spektrum hidrogen menggunakan pasangan bilangan bulat (n_f, n_i).</p>
  <details>
  <summary><h3>A. Persamaan Umum Rydberg (1888)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua garis spektrum hidrogen ke dalam satu rumus universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bilangan gelombang dan panjang gelombang untuk transisi sembarang n_i → n_f.</p>
  <h4>Poin bahasan</h4><p>Penggantian angka 2^2 menjadi n_f^2; syarat emisi n_i lebih dari n_f; nilai konstanta R_∞ CODATA 2022.</p>
  <h4>Definisi &amp; notasi</h4><p>1/lambda = R_H · (1/n_f^2 - 1/n_i^2); n_f = 1,2,3,...; n_i lebih dari n_f.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tingkat akhir n_f dan tingkat awal n_i. 2. Hitung selisih (1/n_f^2 - 1/n_i^2). 3. Kalikan dengan R_H untuk mendapat 1/lambda lalu balikkan menjadi lambda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n_f = 3, n_i = 4 (Paschen-alpha), 1/9 - 1/16 = 7/144 → lambda = 1.875 nm (inframerah dekat). Latihan: hitung panjang gelombang transisi Lyman-alpha (n_i = 2 → n_f = 1). (Kunci: 1/lambda = R·3/4 → lambda = 121,6 nm, UV jauh). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis persamaan umum rydberg (1888) memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian persamaan umum rydberg (1888) sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada persamaan umum rydberg (1888).</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Kombinasi Ritz (1908)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa bilangan gelombang satu garis adalah jumlah atau selisih dua garis lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hubungan aditif sigma_bar(3→1) = sigma_bar(3→2) + sigma_bar(2→1).</p>
  <h4>Poin bahasan</h4><p>Bukti awal keberadaan 'term spektral' T(n) = R/n^2; secara fisis ini langsung berarti selisih energi antar tingkat tetap (Hukum Kekekalan Energi).</p>
  <h4>Definisi &amp; notasi</h4><p>nu_ac = nu_ab + nu_bc.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih tiga tingkat energi a lebih dari b lebih dari c. 2. Hitung frekuensi atau bilangan gelombang untuk c→a, b→a, dan c→b. 3. Pastikan penjumlahan keduanya persis sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada hidrogen, frekuensi Lyman-beta (3→1) tepat sama dengan jumlah Lyman-alpha (2→1) dan Balmer-alpha (3→2). Latihan: jika Lyman-alpha = 10,20 eV dan Lyman-beta = 12,09 eV, berapa energi Balmer-alpha? (Kunci: 12,09 - 10,20 = 1,89 eV). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup prinsip kombinasi ritz (1908) berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah prinsip kombinasi ritz (1908) sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal prinsip kombinasi ritz (1908) secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>C. Deret Lyman, Balmer, Paschen, Brackett, Pfund, Humphreys</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh keluarga deret berdasarkan tingkat akhir n_f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi nama deret dan wilayah spektrum untuk n_f = 1 hingga 6.</p>
  <h4>Poin bahasan</h4><p>n_f = 1 (Lyman, UV); n_f = 2 (Balmer, tampak/UV dekat); n_f = 3 (Paschen, IR dekat); n_f = 4 (Brackett, IR); n_f = 5 (Pfund, IR jauh); n_f = 6 (Humphreys, IR jauh).</p>
  <h4>Definisi &amp; notasi</h4><p>Nama deret ditentukan oleh tingkat akhir n_f (untuk emisi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan tingkat akhir n_f dari transisi. 2. Cocokkan dengan tabel nama deret. 3. Hitung batas terpendek deret (n_i → ∞) sebagai lambda_min = n_f^2 / R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batas terpendek deret Paschen (n_f = 3) berada di 9 / (1,0974 × 10^7) = 820,4 nm (IR dekat). Latihan: deret mana yang memiliki panjang gelombang paling pendek? (Kunci: deret Lyman karena jarak energi menuju n_f = 1 paling besar). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis deret lyman, balmer, paschen, brackett, pfund, humphreys memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian deret lyman, balmer, paschen, brackett, pfund, humphreys sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada deret lyman, balmer, paschen, brackett, pfund, humphreys.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Panjang Gelombang dari Tiga Deret Utama</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan komparatif garis terpanjang (alpha) tiap deret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan energi dan panjang gelombang transisi pertama n_f+1 → n_f.</p>
  <h4>Poin bahasan</h4><p>Lyman-alpha (121,6 nm, 10,20 eV); Balmer-alpha (656,3 nm, 1,89 eV); Paschen-alpha (1.875 nm, 0,66 eV).</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi pertama (alpha) selalu memiliki energi terendah dan panjang gelombang terpanjang di deretnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung 1/n_f^2 - 1/(n_f+1)^2. 2. Kalikan R_∞ dan balikkan hasilnya menjadi nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbandingan lambda Lyman-alpha : Balmer-alpha : Paschen-alpha adalah 121,6 : 656,3 : 1.875 nm (masing-masing membesar drastis). Latihan: garis mana dalam deret Balmer yang berenergi paling tinggi? (Kunci: batas deret n = ∞ → n = 2 pada 364,5 nm, 3,40 eV). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup menghitung panjang gelombang dari tiga deret utama berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah menghitung panjang gelombang dari tiga deret utama sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal menghitung panjang gelombang dari tiga deret utama secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan R_∞ (Inti Tak Hingga) vs R_H (Massa Proton Berhingga)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan koreksi massa tereduksi (reduced mass) terhadap konstanta Rydberg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan selisih tipis 0,05% antara R_∞ dan R_H aktual atom hidrogen.</p>
  <h4>Poin bahasan</h4><p>R_∞ = 10.973.731,568 m^-1; massa tereduksi mu = m_e·m_p/(m_e+m_p); R_H = R_∞ / (1 + m_e/m_p) ≈ 10.967.758 m^-1.</p>
  <h4>Definisi &amp; notasi</h4><p>R_H ≈ 0,9994557 · R_∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio m_e / m_p ≈ 1 / 1836,15. 2. Bagi R_∞ dengan (1 + m_e/m_p) untuk memperoleh R_H. 3. Perhatikan pengaruh serupa pada deuterium yang menggeser sedikit garis spektrumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbedaan massa inti hidrogen (H) dan deuterium (D) menggeser garis H-alpha sekitar 0,18 nm—buktinya deuterium ditemukan lewat spektroskopi (Urey, 1932)! Latihan: bagaimana pergeseran nilai konstanta Rydberg untuk atom deuterium dibanding hidrogen biasa? (Kunci: lebih besar karena massa inti deuterium ~2× proton sehingga makin mendekati R_∞). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis perbedaan r_∞ (inti tak hingga) vs r_h (massa proton berhingga) memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian perbedaan r_∞ (inti tak hingga) vs r_h (massa proton berhingga) sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada perbedaan r_∞ (inti tak hingga) vs r_h (massa proton berhingga).</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Batas Pengamatan Spektroskopi Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pengamatan garis saja belum menjawab pertanyaan 'mengapa hanya n bulat yang boleh?'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan pertanyaan sentral yang dijawab oleh postulat Bohr pada Bab 5.</p>
  <h4>Poin bahasan</h4><p>Spektroskopi memberi angka akurat luar biasa namun tanpa mekanisme fisis kuantisasi momentum sudut; perlunya menjembatani konstanta Planck h dengan orbit elektron.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Planck h = 6,626 070 15 × 10^-34 J·s (eksak).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat bahwa R_∞ belum bisa diturunkan dari konstanta dasar e, m_e, c, dan h sebelum Bohr. 2. Siapkan transisi ke Bab 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bohr (1913) berhasil menghitung nilai R_∞ hanya dari kombinasi m_e, e, eps_0, c, dan h dan langsung cocok dengan data eksperimen! Latihan: berapa orde magnitudo energi transisi tampak pada spektrum atom hidrogen? (Kunci: sekitar 1,8–3,1 eV). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup ringkasan batas pengamatan spektroskopi klasik berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah ringkasan batas pengamatan spektroskopi klasik sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal ringkasan batas pengamatan spektroskopi klasik secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Postulat Model Atom Bohr (1913)</h2></summary>
<p><strong>Catatan:</strong> Membedah empat postulat revolusioner Niels Bohr yang menggabungkan mekanika klasik dengan kuantisasi awal.</p>
  <details>
  <summary><h3>A. Postulat 1: Orbit Stasioner Tanpa Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan adanya orbit khusus tempat elektron tidak memancarkan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana Bohr menghindari paradoks keruntuhan Larmor.</p>
  <h4>Poin bahasan</h4><p>Gerak melingkar di bawah gaya Coulomb; larangan radiasi saat berada di keadaan stasioner.</p>
  <h4>Definisi &amp; notasi</h4><p>F_Coulomb = F_sentripetal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tuliskan keseimbangan gaya k·e^2/r^2 = m·v^2/r. 2. Nyatakan bahwa energi total E tetap konstan selama di orbit n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: atom hidrogen dapat bertahan miliaran tahun dalam keadaan dasar n = 1 tanpa kehilangan energi. Latihan: mengapa Bohr harus menetapkan postulat ini secara paksa? (Kunci: karena elektrodinamika klasik melarang orbit dipercepat bebas radiasi). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian postulat 1: orbit stasioner tanpa radiasi memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 4 agar keterkaitan konsep postulat 1: orbit stasioner tanpa radiasi tampak utuh menuju bahasan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>B. Postulat 2: Kuantisasi Momentum Sudut (L = n·ħ)</h3></summary>
  <p><strong>Catatan:</strong> Membatasi jari-jari orbit yang diizinkan melalui bilangan bulat n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan rumus kuantisasi momentum sudut Bohr.</p>
  <h4>Poin bahasan</h4><p>ħ = h / (2·pi); n = 1, 2, 3, ... (bilangan kuantum utama).</p>
  <h4>Definisi &amp; notasi</h4><p>L = m_e·v·r = n·ħ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan L = n·ħ sebagai syarat pemilihan orbit. 2. Hubungkan dengan hukum gaya Coulomb untuk mengeliminasi kecepatan v.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada n = 1 momentum sudut elektron tepat 1·ħ = 1,055 × 10^-34 J·s. Latihan: bolehkah elektron memiliki momentum sudut 1,5·ħ dalam model Bohr? (Kunci: tidak, n harus bilangan bulat positif). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan postulat 2: kuantisasi momentum sudut (l = n·ħ) tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik postulat 2: kuantisasi momentum sudut (l = n·ħ) langsung ke latihan perhitungan terpadu dan studi kasus di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada postulat 2: kuantisasi momentum sudut (l = n·ħ) keliru.</p>
  </details>
  <details>
  <summary><h3>C. Postulat 3: Transisi Energi dan Frekuensi Bohr</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan lompatan antar-orbit dengan emisi atau absorpsi satu foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi dan panjang gelombang foton dari selisih energi orbit.</p>
  <h4>Poin bahasan</h4><p>Foton hanya dipancarkan saat elektron turun (E_i lebih dari E_f); diserap saat elektron naik (E_i kurang dari E_f).</p>
  <h4>Definisi &amp; notasi</h4><p>h·nu = |E_i - E_f|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung E_i dan E_f. 2. Ambil selisih mutlaknya. 3. Bagi dengan h untuk mendapat frekuensi nu atau pakai 1239,84 / delta E (eV) untuk nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lompatan n = 3 (-1,51 eV) ke n = 2 (-3,40 eV) memancarkan foton 1,89 eV (656 nm). Latihan: apakah frekuensi foton sama dengan frekuensi putar elektron di orbitnya? (Kunci: tidak pada n kecil, keduanya baru mendekati sama pada n sangat besar — prinsip korespondensi). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian postulat 3: transisi energi dan frekuensi bohr memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 4 agar keterkaitan konsep postulat 3: transisi energi dan frekuensi bohr tampak utuh menuju bahasan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Energi Kinetik dan Potensial (Teorema Virial)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan rasio K = -U/2 pada gaya tarik 1/r^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung K, U, dan E_total pada tiap tingkat Bohr.</p>
  <h4>Poin bahasan</h4><p>Energi kinetik selalu positif, energi potensial negatif bernilai 2× besar energi kinetik; energi total E = -K = U/2.</p>
  <h4>Definisi &amp; notasi</h4><p>K = -E; U = 2·E; E = K + U.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dari m·v^2/r = k·e^2/r^2, peroleh K = k·e^2/(2·r). 2. Tambahkan U = -k·e^2/r untuk mendapat E = -k·e^2/(2·r).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada n = 1 (E = -13,6 eV), energi kinetik elektron +13,6 eV dan energi potensialnya -27,2 eV. Latihan: jika E = -3,4 eV (n = 2), berapa K dan U? (Kunci: K = +3,4 eV dan U = -6,8 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hubungan energi kinetik dan potensial (teorema virial) tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik hubungan energi kinetik dan potensial (teorema virial) langsung ke latihan perhitungan terpadu dan studi kasus di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada hubungan energi kinetik dan potensial (teorema virial) keliru.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Keberhasilan Awal Model Bohr</h3></summary>
  <p><strong>Catatan:</strong> Menilai dampak ilmiah makalah trilogi Bohr tahun 1913.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana Bohr menurunkan konstanta Rydberg dari konstanta dasar.</p>
  <h4>Poin bahasan</h4><p>Penjelasan eksak spektrum hidrogen dan ion He+; pengenalan pertama angka kuantum n.</p>
  <h4>Definisi &amp; notasi</h4><p>R_∞ = (m_e·e^4) / (8·eps_0^2·h^3·c).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gabungkan syarat gaya Coulomb dan L = n·ħ. 2. Dapatkan E_n lalu samakan |E_i - E_f| / (h·c) dengan rumus Rydberg.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil hitung teoretis Bohr atas R_∞ cocok hingga lebih dari 99,9% dengan pengukuran spektroskopi laboratorium! Latihan: berapa kali lebih kecil jari-jari orbit elektron dibanding ukuran molekul besar? (Kunci: sekitar 0,053 nm vs beberapa nm). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian ringkasan keberhasilan awal model bohr memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 4 agar keterkaitan konsep ringkasan keberhasilan awal model bohr tampak utuh menuju bahasan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Penurunan Jari-Jari Bohr (a_0) dan Skala Ukuran Atom</h2></summary>
<p><strong>Catatan:</strong> Menghitung ukuran orbit dasar dan pertumbuhannya secara kuadratik r_n = n^2·a_0.</p>
  <details>
  <summary><h3>A. Penurunan Analitik Jari-Jari Orbit ke-n</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keseimbangan gaya Coulomb dengan kuantisasi momentum sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus r_n = (4·pi·eps_0·n^2·ħ^2) / (m_e·e^2).</p>
  <h4>Poin bahasan</h4><p>Variabel konstanta fundamental; ketergantungan kuadratik terhadap n^2; ketergantungan terbalik terhadap nomor atom Z.</p>
  <h4>Definisi &amp; notasi</h4><p>r_n = (n^2 / Z) · a_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selesaikan v = n·ħ/(m_e·r). 2. Substitusikan ke m_e·v^2/r = e^2/(4·pi·eps_0·r^2). 3. Selesaikan untuk r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 1, Z = 1 memberi r_1 = a_0 = 0,05292 nm (52,92 pm). Latihan: berapa jari-jari orbit n = 3 pada atom hidrogen? (Kunci: 9 × 0,0529 nm = 0,476 nm). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penurunan analitik jari-jari orbit ke-n berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 5) dan model tingkat energi (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada penurunan analitik jari-jari orbit ke-n sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>B. Jari-Jari Bohr a_0 (CODATA 2022) sebagai Satuan Panjang Atom</h3></summary>
  <p><strong>Catatan:</strong> Memakai a_0 sebagai tolok ukur alami di fisika atom dan kimia kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti fisis satuan panjang atomik (atomic units).</p>
  <h4>Poin bahasan</h4><p>a_0 = 5,291 772 105 × 10^-11 m; diameter atom hidrogen dasar ≈ 2·a_0 ≈ 0,106 nm.</p>
  <h4>Definisi &amp; notasi</h4><p>1 a_0 ≈ 0,529 Å.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversikan panjang ikatan molekul ke satuan a_0. 2. Bandingkan ukuran atom tereksitasi terhadap atom keadaan dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jarak antar-atom H2 sekitar 0,074 nm ≈ 1,40 a_0. Latihan: mengapa satuan ångström (0,1 nm) begitu populer di fisika atom? (Kunci: karena nilainya sangat dekat dengan diameter atom hidrogen dasar). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Kajian jari-jari bohr a_0 (codata 2022) sebagai satuan panjang atom dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai jari-jari bohr a_0 (codata 2022) sebagai satuan panjang atom yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan jari-jari bohr a_0 (codata 2022) sebagai satuan panjang atom.</p>
  </details>
  <details>
  <summary><h3>C. Pertumbuhan Cepat Ukuran Orbit (n = 1 sampai n = 10)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa atom Rydberg (n besar) berukuran raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung r_n untuk n tinggi dan dampaknya di ruang antarbintang.</p>
  <h4>Poin bahasan</h4><p>n = 10 → 100·a_0 (5,3 nm); n = 100 → 10.000·a_0 (0,53 um, seukuran bakteri!).</p>
  <h4>Definisi &amp; notasi</h4><p>r_n ~ n^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kuadratkan bilangan kuantum n. 2. Kalikan dengan 0,0529 nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di nebula ruang angkasa yang sangat jarang, atom hidrogen tereksitasi hingga n = 100 bisa bertahan lama tanpa bertabrakan. Latihan: berapa kali lipat luas penampang atom hidrogen saat naik dari n = 1 ke n = 4? (Kunci: r naik 16× sehingga luas pi·r^2 naik 256×). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pertumbuhan cepat ukuran orbit (n = 1 sampai n = 10) berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 5) dan model tingkat energi (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada pertumbuhan cepat ukuran orbit (n = 1 sampai n = 10) sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Elektron dan Konstanta Struktur Halus (alpha)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju orbit elektron v_n dan membandingkannya dengan laju cahaya c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan makna alpha = v_1 / c ≈ 1/137.</p>
  <h4>Poin bahasan</h4><p>v_n = (Z/n)·alpha·c; alpha = e^2/(4·pi·eps_0·ħ·c) ≈ 1/137,036; bukti bahwa hidrogen dasar bersifat non-relativistik.</p>
  <h4>Definisi &amp; notasi</h4><p>v_1 ≈ 2,188 × 10^6 m/s (0,73% c).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan r_n ke v = n·ħ/(m_e·r). 2. Bandingkan v_1 terhadap c = 3,00 × 10^8 m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada n = 1 hidrogen, v_1/c ≈ 0,0073 sehingga koreksi massa relativistik sangat kecil (~0,003%). Latihan: makin tinggi tingkat orbit n, apakah elektron bergerak makin cepat atau makin lambat? (Kunci: makin lambat karena v_n berbanding terbalik terhadap 1/n). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Kajian kecepatan elektron dan konstanta struktur halus (alpha) dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai kecepatan elektron dan konstanta struktur halus (alpha) yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan kecepatan elektron dan konstanta struktur halus (alpha).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Skala Ruang dan Waktu Atom Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Menghitung periode orbit T_n dan frekuensi putar f_n elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan periode revolusi elektron terhadap skala waktu kehidupan sehari-hari.</p>
  <h4>Poin bahasan</h4><p>T_n = 2·pi·r_n / v_n ~ n^3; pada n = 1, T_1 ≈ 1,52 × 10^-16 s (sekitar 6,6 × 10^15 putaran/detik!).</p>
  <h4>Definisi &amp; notasi</h4><p>T_n ~ n^3 / Z^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung keliling orbit 2·pi·r_n. 2. Bagi dengan kecepatan v_n untuk memperoleh periode T_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam satu nanodetik (10^-9 s), elektron dasar hidrogen sudah mengitari inti lebih dari 6,5 juta kali! Latihan: naik berapa kali periode orbit elektron saat berpindah dari n = 1 ke n = 2? (Kunci: 2^3 = 8 kali lebih lama). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ringkasan skala ruang dan waktu atom hidrogen berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 5) dan model tingkat energi (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada ringkasan skala ruang dan waktu atom hidrogen sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Energi Tingkat Kuantum dan Diagram Grotrian</h2></summary>
<p><strong>Catatan:</strong> Memetakan tangga energi negatif E_n = -13,6 eV / n^2 dan energi ionisasi atom.</p>
  <details>
  <summary><h3>A. Penurunan Energi Total E_n = -13,6 eV / n^2</h3></summary>
  <p><strong>Catatan:</strong> Menyubstitusikan r_n ke energi total E = -k·e^2/(2·r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi tingkat n = 1 hingga n = 6 dalam satuan eV.</p>
  <h4>Poin bahasan</h4><p>Tanda negatif berarti elektron terikat ke inti; E = 0 adalah batas elektron bebas; jarak antar-tingkat makin rapat saat n naik.</p>
  <h4>Definisi &amp; notasi</h4><p>E_n = -13,6057 · (Z^2 / n^2) eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi -13,6057 eV dengan n^2. 2. Urutkan nilainya dari dasar (-13,61 eV) naik menuju 0 eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: E_1 = -13,61 eV, E_2 = -3,40 eV, E_3 = -1,51 eV, E_4 = -0,85 eV, E_5 = -0,54 eV. Latihan: berapa beda energi antara tingkat n = 1 dan n = 2? (Kunci: 10,21 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup penurunan energi total e_n = -13,6 ev / n^2 berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah penurunan energi total e_n = -13,6 ev / n^2 sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal penurunan energi total e_n = -13,6 ev / n^2 secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>B. Keadaan Dasar (Ground State) vs Keadaan Tereksitasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan posisi paling stabil atom dari keadaan sementara berenergi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa hampir semua atom hidrogen pada suhu kamar berada di n = 1.</p>
  <h4>Poin bahasan</h4><p>Energi termal k_B·T pada 300 K hanya ~0,026 eV — jauh di bawah celah 10,2 eV menuju n = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>k_B·T (300 K) ≈ 0,0259 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan k_B·T terhadap E_2 - E_1 = 10,2 eV. 2. Hitung secara kualitatif mengapa eksitasi termal baru penting pada suhu ribuan kelvin di permukaan bintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di permukaan Matahari (~5.800 K), k_B·T ≈ 0,5 eV sehingga sebagian atom mulai tereksitasi ke n = 2 dan menciptakan garis absorpsi Balmer kuat. Latihan: mengapa garis Balmer jarang muncul dari tabung gas hidrogen dingin? (Kunci: karena hampir tidak ada elektron yang berada di tingkat n = 2 untuk menyerap cahaya tampak). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis keadaan dasar (ground state) vs keadaan tereksitasi memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian keadaan dasar (ground state) vs keadaan tereksitasi sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada keadaan dasar (ground state) vs keadaan tereksitasi.</p>
  </details>
  <details>
  <summary><h3>C. Energi Ionisasi dan Keadaan Kontinu (E ≥ 0)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ambang pelepasan elektron sepenuhnya dari atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi kinetik elektron bebas saat atom disinari foton melebihi 13,6 eV.</p>
  <h4>Poin bahasan</h4><p>Jika E_foton lebih dari 13,61 eV, kelebihan energi berubah menjadi energi kinetik elektron bebas (K = E_foton - 13,61 eV).</p>
  <h4>Definisi &amp; notasi</h4><p>K_e = h·nu - 13,61 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan energi foton ≥ 13,61 eV (lambda ≤ 91,1 nm). 2. Kurangkan energi ikat 13,61 eV untuk memperoleh energi kinetik elektron yang lepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: foton UV 20,0 eV mengionisasi atom hidrogen dasar dan melepaskan elektron bebas berenergi kinetik 20,0 - 13,61 = 6,39 eV. Latihan: berapa panjang gelombang maksimum foton untuk mengionisasi hidrogen dari n = 1? (Kunci: 1.239,84 / 13,61 ≈ 91,1 nm). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup energi ionisasi dan keadaan kontinu (e ≥ 0) berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah energi ionisasi dan keadaan kontinu (e ≥ 0) sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal energi ionisasi dan keadaan kontinu (e ≥ 0) secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Diagram Tingkat Energi (Diagram Grotrian)</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan seluruh transisi emisi (panah turun) dan absorpsi (panah naik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar tangga energi hidrogen beserta panah deret Lyman, Balmer, dan Paschen.</p>
  <h4>Poin bahasan</h4><p>Sumbu vertikal adalah energi (eV); jarak panah sebanding energi foton; panjang panah terpanjang ada di deret Lyman.</p>
  <h4>Definisi &amp; notasi</h4><p>Panah turun = emisi; panah naik = absorpsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambarkan garis mendatar pada -13,6, -3,4, -1,51, -0,85, -0,54, dan 0 eV. 2. Tarik panah vertikal antar-tingkat untuk merepresentasikan transisi tiap deret.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panah dari -1,51 eV ke -3,40 eV berpanjang 1,89 eV dan merepresentasikan garis merah H-alpha. Latihan: apakah transisi dari -0,85 eV ke -13,61 eV termasuk deret Lyman atau Balmer? (Kunci: deret Lyman karena berakhir di n = 1). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis membaca diagram tingkat energi (diagram grotrian) memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian membaca diagram tingkat energi (diagram grotrian) sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada membaca diagram tingkat energi (diagram grotrian).</p>
  </details>
  <details>
  <summary><h3>E. Transisi Bertingkat (Cascade) Saat Elektron Turun</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana elektron di n = 3 dapat turun lewat jalur 3→2→1 maupun langsung 3→1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah kemungkinan garis emisi berbeda dari tingkat atas n_max.</p>
  <h4>Poin bahasan</h4><p>Rumus kombinatorika jumlah garis unik = n_max·(n_max - 1) / 2.</p>
  <h4>Definisi &amp; notasi</h4><p>N_garis = n·(n - 1) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan tingkat eksitasi tertinggi n_max. 2. Substitusikan ke n_max·(n_max - 1) / 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sekelompok atom hidrogen yang tereksitasi ke n = 4 dapat memancarkan hingga 4×3/2 = 6 garis spektrum berbeda saat meluruh kembali ke n = 1. Latihan: berapa banyak garis unik jika tereksitasi hingga n = 3? (Kunci: 3 garis yaitu 3→1, 3→2, dan 2→1). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup transisi bertingkat (cascade) saat elektron turun berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah transisi bertingkat (cascade) saat elektron turun sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal transisi bertingkat (cascade) saat elektron turun secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ion Serupa-Hidrogen (He+, Li2+, Be3+)</h2></summary>
<p><strong>Catatan:</strong> Memperluas keberhasilan model Bohr ke seluruh ion satu-elektron bermuatan inti +Z·e.</p>
  <details>
  <summary><h3>A. Efek Nomor Atom Z terhadap Energi dan Jari-Jari</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penguatan ikatan elektrostatik secara kuadratik Z^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung r_n dan E_n untuk ion He+ (Z = 2) dan Li2+ (Z = 3).</p>
  <h4>Poin bahasan</h4><p>Jari-jari mengecil sebesar 1/Z; energi ikat menguat sebesar Z^2; elektron terikat makin cepat dan makin dekat ke inti.</p>
  <h4>Definisi &amp; notasi</h4><p>r_n = (n^2/Z)·a_0; E_n = -13,61·(Z^2/n^2) eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi nomor atom Z. 2. Kalikan energi hidrogen dengan Z^2 dan bagi jari-jari dengan Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ion He+ (Z = 2) pada n = 1 memiliki jari-jari 0,0265 nm dan energi ionisasi 4 × 13,61 = 54,42 eV. Latihan: berapa energi ionisasi ion Li2+ (Z = 3)? (Kunci: 9 × 13,61 = 122,5 eV). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan efek nomor atom z terhadap energi dan jari-jari tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik efek nomor atom z terhadap energi dan jari-jari langsung ke latihan perhitungan terpadu dan studi kasus di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada efek nomor atom z terhadap energi dan jari-jari keliru.</p>
  </details>
  <details>
  <summary><h3>B. Deret Pickering pada Ion He+</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teka-teki historis garis spektrum bintang yang menyerupai Balmer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kesamaan garis He+ (n genap → n = 4) dengan garis hidrogen.</p>
  <h4>Poin bahasan</h4><p>Rasio n^2 / Z^2 pada Z = 2 menyamakan transisi 6→4 milik He+ dengan 3→2 milik hidrogen (sedikit tergeser akibat massa tereduksi inti He vs H).</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi He+: 4→2, 6→4, 8→4.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung Z^2·(1/4^2 - 1/6^2) = 4·(1/16 - 1/36) = 1/4 - 1/9 (mirip Balmer-alpha!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergeseran tipis antara garis He+ 6→4 dan H-alpha berasal dari perbedaan massa inti helium (4× massa proton) terhadap proton tunggal. Latihan: mengapa model Bohr untuk He+ tidak bisa langsung dipakai pada atom He netral? (Kunci: karena He netral memiliki dua elektron yang saling menolak). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian deret pickering pada ion he+ memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 7 agar keterkaitan konsep deret pickering pada ion he+ tampak utuh menuju bahasan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Relativistik untuk Ion Berat Satu-Elektron</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan di mana kecepatan v_1 = Z·alpha·c mulai mendekati laju cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai batas keabsahan model non-relativistik pada Z tinggi.</p>
  <h4>Poin bahasan</h4><p>Pada Z = 10, v_1 ≈ 7,3% c; pada Z = 92 (U91+), v_1/c ≈ 0,67 sehingga mekanika non-relativistik gagal total.</p>
  <h4>Definisi &amp; notasi</h4><p>v_1 / c = Z · alpha ≈ Z / 137.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalikan Z dengan alpha = 1/137. 2. Bila hasilnya melampaui ~0,1, koreksi relativistik Dirac wajib diperhitungkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ion besi H-like (Fe25+, Z = 26) sudah memiliki v_1/c ≈ 0,19 sehingga pergeseran energi relativistiknya sangat nyata. Latihan: pada ion Z berapa v_1 secara kasar mencapai separuh laju cahaya? (Kunci: sekitar Z ≈ 68–69). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan koreksi relativistik untuk ion berat satu-elektron tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik koreksi relativistik untuk ion berat satu-elektron langsung ke latihan perhitungan terpadu dan studi kasus di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada koreksi relativistik untuk ion berat satu-elektron keliru.</p>
  </details>
  <details>
  <summary><h3>D. Atom Eksotik: Positronium dan Atom Muonik</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus massa tereduksi Bohr pada pasangan partikel non-proton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi ionisasi positronium (e+ + e-) dan hidrogen muonik.</p>
  <h4>Poin bahasan</h4><p>Positronium memiliki mu = m_e/2 sehingga energi ikat separuh hidrogen (-6,8 eV) dan jari-jari 2× lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>E_n = -13,61 · (mu / m_e) / n^2 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung massa tereduksi mu = m_1·m_2 / (m_1 + m_2). 2. Kalikan energi Bohr biasa dengan rasio mu / m_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muon bermassa ~207·m_e sehingga atom hidrogen muonik berukuran ~200× lebih kecil dari atom hidrogen biasa! Latihan: berapa energi ionisasi positronium pada keadaan dasar n = 1? (Kunci: sekitar 6,80 eV). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian atom eksotik: positronium dan atom muonik memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 7 agar keterkaitan konsep atom eksotik: positronium dan atom muonik tampak utuh menuju bahasan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Jangkauan Hukum Bohr</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan kesuksesan luar biasa Bohr untuk seluruh sistem dua benda bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum tiga kondisi tempat rumus Bohr berlaku tepat tanpa koreksi besar.</p>
  <h4>Poin bahasan</h4><p>Satu elektron terikat (Z kecil-sedang), kecepatan non-relativistik, tanpa interaksi medan luar kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain validitas dua-benda Bohr.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa jumlah elektron (= 1). 2. Periksa Z·alpha kurang dari 0,1. 3. Terapkan skala Z dan massa tereduksi mu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model Bohr berhasil menjelaskan hidrogen, deuterium, He+, dan positronium dengan rumus yang persis sama. Latihan: apakah model Bohr berhasil memprediksi panjang gelombang spektrum atom litium netral (3 elektron)? (Kunci: tidak akurat karena tolakan antar-elektron dan perisai inti). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan jangkauan hukum bohr tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik ringkasan jangkauan hukum bohr langsung ke latihan perhitungan terpadu dan studi kasus di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada ringkasan jangkauan hukum bohr keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Koreksi Massa Inti Tereduksi (Reduced Mass)</h2></summary>
<p><strong>Catatan:</strong> Memperbaiki asumsi inti diam tak hingga agar sesuai dengan data presisi spektroskopi tinggi.</p>
  <details>
  <summary><h3>A. Gerak Bersama Elektron dan Inti Mengelilingi Pusat Massa</h3></summary>
  <p><strong>Catatan:</strong> Mengganti gambaran 'inti diam' dengan sistem dua benda yang sama-sama mengorbit pusat massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan massa tereduksi mu = (m_e·M)/(m_e + M).</p>
  <h4>Poin bahasan</h4><p>M = massa inti (proton, deuteron, alfa); pusat massa berada sangat dekat dengan inti tetapi tidak tepat di pusat inti.</p>
  <h4>Definisi &amp; notasi</h4><p>mu = m_e / (1 + m_e/M).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tuliskan M sebagai kelipatan m_e (untuk proton M ≈ 1836,15 m_e). 2. Hitung rasio mu / m_e ≈ 0,999456.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: koreksi massa tereduksi menurunkan besar energi ionisasi hidrogen dari 13,6057 eV (R_∞) menjadi 13,5983 eV (R_H). Latihan: bagaimana arah perubahan jari-jari Bohr saat inti diizinkan ikut bergerak? (Kunci: jari-jari efektif sedikit membesar sebesar faktor m_e/mu ≈ 1,00054). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Kajian gerak bersama elektron dan inti mengelilingi pusat massa dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai gerak bersama elektron dan inti mengelilingi pusat massa yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan gerak bersama elektron dan inti mengelilingi pusat massa.</p>
  </details>
  <details>
  <summary><h3>B. Penemuan Deuterium melalui Pergeseran Isotop (1932)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih kecil panjang gelombang garis H-alpha antara protium dan deuterium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kepekaan luar biasa spektroskopi dalam membedakan isotop unsur.</p>
  <h4>Poin bahasan</h4><p>Deuteron memiliki massa ~2× proton sehingga R_D ≈ 10.970.742 m^-1 vs R_H ≈ 10.967.758 m^-1; selisih H-alpha ≈ 0,18 nm.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta lambda / lambda ≈ -Delta R / R.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung R_H dan R_D dari R_∞. 2. Hitung lambda masing-masing untuk n = 3 → 2. 3. Ambil selisihnya (~0,18 nm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Harold Urey mengamati garis merah pendamping redup tepat 0,18 nm di sisi pendek garis H-alpha biasa, membuktikan adanya isotop hidrogen berat (deuterium). Latihan: mengapa garis deuterium memiliki panjang gelombang sedikit lebih pendek dibanding hidrogen biasa? (Kunci: karena konstanta R_D sedikit lebih besar dari R_H). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penemuan deuterium melalui pergeseran isotop (1932) berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 8) dan model tingkat energi (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada penemuan deuterium melalui pergeseran isotop (1932) sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Serupa pada He+ vs H (Pergeseran Halus Pickering)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan garis He+ 6→4 dari garis H-alpha dengan presisi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan massa tereduksi untuk mengonfirmasi asal-usul garis bintang.</p>
  <h4>Poin bahasan</h4><p>Massa inti He (~4× proton) membuat R_He+ berbeda sekitar 0,04% dari R_H.</p>
  <h4>Definisi &amp; notasi</h4><p>R_He+ / R_H ≈ 1,000408.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan 4·R_He+ terhadap R_H pada pasangan transisi sebanding. 2. Hitung selisih panjang gelombangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spektroskopi presisi memisahkan garis 6→4 He+ (656,01 nm) dari H-alpha (656,28 nm) dengan jelas sebesar 0,27 nm. Latihan: apakah efek massa tereduksi makin besar atau makin kecil untuk inti atom yang lebih berat? (Kunci: makin kecil karena rasio m_e/M mendekati nol). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Kajian koreksi serupa pada he+ vs h (pergeseran halus pickering) dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai koreksi serupa pada he+ vs h (pergeseran halus pickering) yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan koreksi serupa pada he+ vs h (pergeseran halus pickering).</p>
  </details>
  <details>
  <summary><h3>D. Menaksir Ketelitian Pengukuran Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Memahami seberapa besar resolusi spektrometer agar koreksi massa tereduksi teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya pisah R_spec = lambda / Delta lambda minimum.</p>
  <h4>Poin bahasan</h4><p>Untuk memisahkan H dan D pada 656 nm (Delta lambda = 0,18 nm), butuh daya pisah R_spec ≥ 656 / 0,18 ≈ 3.650.</p>
  <h4>Definisi &amp; notasi</h4><p>R_spec = lambda / Delta lambda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan beda panjang gelombang yang ingin dipisahkan. 2. Bagi lambda dengan Delta lambda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spektrometer kisi meja sederhana (R_spec ~ 500) tidak bisa memisahkan H dan D; dibutuhkan kisi echelle atau interferometer resolusi tinggi. Latihan: berapa daya pisah minimal untuk memisahkan garis He+ dan H pada 656 nm (Delta = 0,27 nm)? (Kunci: sekitar 2.430). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menaksir ketelitian pengukuran laboratorium berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 8) dan model tingkat energi (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada menaksir ketelitian pengukuran laboratorium sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pengaruh Massa Inti pada Model Bohr</h3></summary>
  <p><strong>Catatan:</strong> Menutup koreksi pertama yang sangat presisi terhadap model Bohr asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan bahwa satu konstanta saja (mu menggantikan m_e) menjelaskan pergeseran isotop.</p>
  <h4>Poin bahasan</h4><p>Substitusi m_e → mu adalah aturan umum yang juga tetap dipakai di dalam persamaan Schrödinger atom hidrogen (Buku 03).</p>
  <h4>Definisi &amp; notasi</h4><p>m_e → mu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan R_∞ untuk taksiran cepat tiga angka penting. 2. Gunakan R_H (dengan mu) bila soal meminta ketelitian empat hingga lima angka penting.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk analisis bintang presisi tinggi, penggunaan R_H wajib agar tidak keliru mengidentifikasi isotop. Latihan: jika massa proton seandainya sama dengan massa elektron, berapa kali lebih kecil nilai R_H dibanding R_∞? (Kunci: separuhnya, yaitu 0,5·R_∞). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Kajian ringkasan pengaruh massa inti pada model bohr dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai ringkasan pengaruh massa inti pada model bohr yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan ringkasan pengaruh massa inti pada model bohr.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Prinsip Korespondensi Bohr</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana hukum kuantum berubah mulus menjadi hukum fisika klasik saat bilangan kuantum n menjadi sangat besar.</p>
  <details>
  <summary><h3>A. Membandingkan Frekuensi Foton vs Frekuensi Orbit pada n Besar</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan konvergensi frekuensi transisi Delta n = 1 menuju frekuensi putar klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan secara aljabar bahwa nu_kuantum → nu_klasik saat n → ∞.</p>
  <h4>Poin bahasan</h4><p>Transisi n → n - 1 memberi (1/(n-1)^2 - 1/n^2) ≈ 2/n^3 saat n sangat besar; frekuensi putar klasik elektron juga sebanding 1/n^3.</p>
  <h4>Definisi &amp; notasi</h4><p>nu_foton(n → n-1) ≈ nu_orbit(n) untuk n sangat besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung frekuensi foton untuk n = 1.000 → 999. 2. Hitung frekuensi putar elektron di n = 1.000. 3. Bandingkan rasio keduanya yang mendekati 1,000.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada n = 100, perbedaan antara frekuensi orbit dan frekuensi foton turun di bawah 1,5%. Latihan: pada n = 2 → 1, apakah frekuensi foton sama dengan frekuensi putar? (Kunci: berbeda jauh, sebab berada di rezim kuantum murni). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis membandingkan frekuensi foton vs frekuensi orbit pada n besar memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian membandingkan frekuensi foton vs frekuensi orbit pada n besar sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada membandingkan frekuensi foton vs frekuensi orbit pada n besar.</p>
  </details>
  <details>
  <summary><h3>B. Batas Klasik pada Benda Makroskopik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa bola atau planet tidak memperlihatkan lompatan tingkat energi diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung orde bilangan kuantum n bagi benda sehari-hari.</p>
  <h4>Poin bahasan</h4><p>Nilai L = m·v·r bagi benda makro jauh melampaui ħ sehingga jarak antar-tingkat energi tak terdeteksi oleh instrumen mana pun.</p>
  <h4>Definisi &amp; notasi</h4><p>n ≈ L / ħ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung momentum sudut L sebuah benda (mis. elektron di tabung TV atau planet). 2. Bagi dengan ħ ≈ 1,055 × 10^-34 J·s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kelereng bermassa 10 g berputar pada r = 0,1 m dengan laju 1 m/s memiliki n ≈ 10^31 sehingga spektrumnya praktis kontinu. Latihan: mengapa prinsip korespondensi penting sebagai uji validitas teori baru? (Kunci: setiap teori fisika baru wajib mereproduksi hasil teori lama yang sudah teruji di batas berlakunya). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup batas klasik pada benda makroskopik berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah batas klasik pada benda makroskopik sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal batas klasik pada benda makroskopik secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Seleksi Awal dari Korespondensi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan harmonik gerak klasik dengan transisi kuantum yang diperbolehkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif mengapa transisi Delta n = 1 sangat dominan di n tinggi.</p>
  <h4>Poin bahasan</h4><p>Gerak melingkar murni hanya memiliki satu frekuensi harmonik dasar sehingga memancarkan foton di frekuensi orbitnya (Delta n = 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Harmonik orbit → perubahan bilangan kuantum.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati spektrum emisi atom Rydberg di radioastronomi (n = 110 → 109). 2. Bandingkan kekuatannya terhadap lompatan besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teleskop radio mendeteksi garis hidrogen transisi n = 110 → 109 di daerah gelombang radio sekitar 5 GHz (λ ≈ 6 cm!). Latihan: mengapa garis transisi n sangat besar berada di daerah gelombang mikro/radio, bukan UV? (Kunci: karena jarak energi antar-tingkat makin sempit sebanding 1/n^3). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis aturan seleksi awal dari korespondensi memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian aturan seleksi awal dari korespondensi sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada aturan seleksi awal dari korespondensi.</p>
  </details>
  <details>
  <summary><h3>D. Atom Rydberg dalam Radioastronomi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep korespondensi dengan pengamatan nebula modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung orde panjang gelombang transisi radio hidrogen (RRL).</p>
  <h4>Poin bahasan</h4><p>Radio Recombination Lines (RRL) digunakan astronom untuk memetakan suhu dan gerak gas terionisasi di galaksi.</p>
  <h4>Definisi &amp; notasi</h4><p>H109alpha: transisi n = 110 → 109.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung 1/109^2 - 1/110^2. 2. Kalikan R_∞ untuk memperoleh lambda dalam cm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: transisi H109alpha menghasilkan gelombang radio ~6 cm yang menembus debu antarbintang tanpa terhalang. Latihan: mengapa atom Rydberg sulit diamati di udara padat laboratorium? (Kunci: ukurannya sangat besar sehingga mudah hancur bertabrakan dengan molekul udara). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup atom rydberg dalam radioastronomi berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah atom rydberg dalam radioastronomi sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal atom rydberg dalam radioastronomi secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Filosofi Prinsip Korespondensi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan jembatan konseptual yang menjaga kesinambungan fisika klasik dan kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan dua sisi korespondensi: batas energi kontinu dan aturan seleksi.</p>
  <h4>Poin bahasan</h4><p>Bohr memakainya bukan sekadar untuk hidrogen, melainkan sebagai kompas membangun mekanika kuantum matriks bersama Heisenberg.</p>
  <h4>Definisi &amp; notasi</h4><p>Jembatan klasik ↔ kuantum.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan rumus kuantum baru diuji pada limit n → ∞. 2. Bandingkan hasilnya dengan prediksi mekanika dan elektrodinamika klasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumus periode klasik T ~ n^3 muncul kembali sebagai kebalikan frekuensi foton kuantum pada n besar. Latihan: apakah prinsip korespondensi menyatakan fisika klasik itu salah total? (Kunci: tidak, fisika klasik adalah batas akurat untuk bilangan kuantum sangat besar). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis ringkasan filosofi prinsip korespondensi memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian ringkasan filosofi prinsip korespondensi sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada ringkasan filosofi prinsip korespondensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Bukti Eksperimen Franck–Hertz (1914)</h2></summary>
<p><strong>Catatan:</strong> Mengonfirmasi secara langsung dari percobaan tumbukan elektron bahwa tingkat energi atom benar-benar terkuantisasi.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Tabung Franck–Hertz (Uap Merkuri)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan percobaan tumbukan tak-elastik elektron terhadap atom gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi katoda, grid pemercepat, dan anoda penahan.</p>
  <h4>Poin bahasan</h4><p>Elektron dipercepat tegangan V; di bawah ambang 4,9 V tumbukan bersifat elastik (arus naik); tepat di 4,9 V elektron kehilangan energi mengeksitasi atom Hg (arus anjlok tajam).</p>
  <h4>Definisi &amp; notasi</h4><p>E_eksitasi pertama Hg ≈ 4,89 eV (lambda = 253,7 nm UV).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati grafik arus anoda terhadap tegangan pemercepat V. 2. Tandai setiap penurunan tajam berkala. 3. Ukur jarak tegangan antar-puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan arus muncul tepat pada V = 4,9 V, 9,8 V, dan 14,7 V (kelipatan bulat 4,9 V!). Latihan: jika atom Hg meluruh kembali ke keadaan dasar setelah menyerap 4,89 eV, di daerah spektrum mana fotonnya terpancar? (Kunci: ultraviolet pada 253,7 nm). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian prinsip kerja tabung franck–hertz (uap merkuri) memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 10 agar keterkaitan konsep prinsip kerja tabung franck–hertz (uap merkuri) tampak utuh menuju bahasan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Pengamatan 253,7 nm Mengunci Bukti Kuantisasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan data kelistrikan (volt) langsung dengan data optik (nm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kesesuaian 4,89 eV dengan panjang gelombang pancaran UV.</p>
  <h4>Poin bahasan</h4><p>Ketika tegangan V kurang dari 4,9 V tidak ada cahaya UV 253,7 nm; tepat saat melewati 4,9 V garis emisi 253,7 nm langsung muncul.</p>
  <h4>Definisi &amp; notasi</h4><p>lambda = 1.239,84 / 4,89 = 253,5 nm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung h·c / (e·Delta V). 2. Bandingkan hasil terhadap panjang gelombang spektrometer optik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesesuaian antara listrik (4,9 V) dan cahaya (253,7 nm) menjadikan Franck–Hertz bukti independen di luar spektrum hidrogen. Latihan: mengapa eksperimen awal Franck–Hertz memakai uap merkuri, bukan gas hidrogen? (Kunci: karena uap merkuri monoatomik mudah dibuat murni, sementara gas hidrogen berwujud molekul H2). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan mengapa pengamatan 253,7 nm mengunci bukti kuantisasi tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik mengapa pengamatan 253,7 nm mengunci bukti kuantisasi langsung ke latihan perhitungan terpadu dan studi kasus di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada mengapa pengamatan 253,7 nm mengunci bukti kuantisasi keliru.</p>
  </details>
  <details>
  <summary><h3>C. Tumbukan Elastik vs Tak-Elastik pada Skala Atom</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pantulan tanpa kehilangan energi dari serapan energi diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa elektron berenergi 3,0 eV tidak bisa diserap sebagian oleh atom Hg.</p>
  <h4>Poin bahasan</h4><p>Karena tidak ada tingkat energi atom Hg di 3,0 eV, elektron memantul elastik dengan hampir seluruh energinya utuh.</p>
  <h4>Definisi &amp; notasi</h4><p>E kurang dari E_1 → tumbukan elastik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan energi kinetik elektron terhadap celah energi eksitasi pertama. 2. Simpulkan apakah energi dapat berpindah ke dalam atom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektron 4,0 eV hanya memantul pada atom Hg karena belum cukup mencapai ambang 4,89 eV. Latihan: apa yang terjadi pada elektron berenergi 6,0 eV setelah menumbuk atom Hg secara tak-elastik? (Kunci: elektron menyerahkan 4,89 eV ke atom dan melanjutkan gerak dengan sisa energi kinetik 1,11 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian tumbukan elastik vs tak-elastik pada skala atom memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 10 agar keterkaitan konsep tumbukan elastik vs tak-elastik pada skala atom tampak utuh menuju bahasan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir Konstanta Planck h dari Grafik Arus–Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan eksperimen Franck–Hertz sebagai praktikum klasik pengukur h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai h dari Delta V puncak dan lambda emisi UV.</p>
  <h4>Poin bahasan</h4><p>Rumus h = (e · Delta V · lambda) / c.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta V rata-rata dari selisih 3–4 puncak berurutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca jarak tegangan rata-rata antar-lembah arus. 2. Substitusikan bersama lambda emisi terukur ke rumus h.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Delta V = 4,90 V dan lambda = 253,7 nm memberi h ≈ 6,63 × 10^-34 J·s (cocok dekat dengan nilai eksak!). Latihan: mengapa puncak pertama terkadang tampak sedikit bergeser dari 4,9 V (mis. di 6,0 V)? (Kunci: akibat perbedaan potensial kontak/fungsi kerja antara logam katoda dan grid). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan menaksir konstanta planck h dari grafik arus–tegangan tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik menaksir konstanta planck h dari grafik arus–tegangan langsung ke latihan perhitungan terpadu dan studi kasus di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada menaksir konstanta planck h dari grafik arus–tegangan keliru.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Peran Eksperimen Independen</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bagaimana fisika menguji satu hipotesis dari dua jalur berbeda (optik dan listrik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum sinergi model Bohr dengan percobaan Franck–Hertz.</p>
  <h4>Poin bahasan</h4><p>Bohr (1913) memprediksi tingkat energi diskret dari spektrum cahaya; Franck–Hertz (1914) membuktikannya langsung lewat arus listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Konfirmasi lintas fenomena.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cocokkan teori kuantisasi terhadap dua jenis eksperimen. 2. Catat alasan mengapa keduanya dianugerahi Hadiah Nobel Fisika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa bukti Franck–Hertz, skeptisisme bahwa garis spektrum hanyalah efek optik masih bisa bertahan. Latihan: mengapa jarak antar-puncak ke-2 dan ke-3 lebih akurat dipakai daripada posisi puncak ke-1 saja? (Kunci: karena efek potensial kontak katoda-grid saling tereliminasi saat mengambil selisih antar-puncak). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian ringkasan peran eksperimen independen memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 10 agar keterkaitan konsep ringkasan peran eksperimen independen tampak utuh menuju bahasan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Interpretasi Gelombang de Broglie atas Orbit Bohr (1924)</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan alasan fisis terdalam mengapa momentum sudut Bohr harus terkuantisasi sebagai n·ħ.</p>
  <details>
  <summary><h3>A. Hipotesis Gelombang Materi de Broglie</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan panjang gelombang lambda = h / p untuk setiap partikel bermassa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang gelombang de Broglie elektron pada orbit Bohr.</p>
  <h4>Poin bahasan</h4><p>Elektron bergerak berperilaku sebagai gelombang dengan lambda = h/(m·v).</p>
  <h4>Definisi &amp; notasi</h4><p>lambda = h / (m_e · v).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung momentum p = m_e·v. 2. Bagi konstanta Planck h dengan p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektron n = 1 hidrogen (v = 2,19 × 10^6 m/s) memiliki lambda = 0,332 nm, tepat sama dengan keliling orbit 2·pi·a_0 = 0,332 nm! Latihan: berapa panjang gelombang de Broglie elektron pada orbit n = 2? (Kunci: v separuh sehingga lambda dua kali, yaitu 0,665 nm). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hipotesis gelombang materi de broglie berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 11) dan model tingkat energi (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada hipotesis gelombang materi de broglie sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Gelombang Berdiri (Standing Wave) pada Keliling Orbit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa hanya jumlah bulat panjang gelombang yang mampu membentuk orbit stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan L = n·ħ dari syarat interferensi konstruktif 2·pi·r = n·lambda.</p>
  <h4>Poin bahasan</h4><p>Bila keliling bukan kelipatan bulat lambda, gelombang berinterferensi merusak dan saling meniadakan; kelipatan bulat membentuk gelombang berdiri stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>2·pi·r = n·(h / (m·v)) → m·v·r = n·ħ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tuliskan syarat keliling lingkaran = n·lambda. 2. Ganti lambda dengan h/(m·v). 3. Pindahkan m·v ke kiri dan 2·pi ke kanan untuk memperoleh L = n·ħ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada n = 3, keliling orbit memuat tepat 3 panjang gelombang de Broglie penuh secara tertutup tanpa putus fase. Latihan: apa yang terjadi secara fisis pada gelombang elektron bila keliling orbit memuat 2,5 panjang gelombang? (Kunci: puncak dan lembah gelombang saling bertabrakan dan lenyap akibat interferensi destruktif). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Kajian syarat gelombang berdiri (standing wave) pada keliling orbit dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai syarat gelombang berdiri (standing wave) pada keliling orbit yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan syarat gelombang berdiri (standing wave) pada keliling orbit.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah Paradigma: Dari Planet Kecil ke Gelombang Terikat</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani model semiklasik Bohr menuju mekanika gelombang Schrödinger (Buku 03).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan menggambar lintasan lingkaran kaku seperti tata surya.</p>
  <h4>Poin bahasan</h4><p>Konsep de Broglie membuktikan bahwa elektron tidak bisa lagi dianggap titik kaku semata, membuka jalan ke fungsi gelombang psi(r, theta, phi).</p>
  <h4>Definisi &amp; notasi</h4><p>Dualisme gelombang–partikel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan gambar orbit Bohr (garis tipis) terhadap pola gelombang berdiri tertutup. 2. Catat bagaimana jumlah simpul terkait dengan bilangan kuantum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: visualisasi gelombang melingkar 1D adalah batu loncatan intuitif terbaik sebelum mempelajari harmonik bola 3D di Buku 03. Latihan: mengapa objek besar seperti bola tenis tidak menampakkan pola gelombang berdiri saat bergerak? (Kunci: panjang gelombang de Broglie-nya luar biasa kecil, jauh di bawah ukuran inti atom). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mengubah paradigma: dari planet kecil ke gelombang terikat berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 11) dan model tingkat energi (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada mengubah paradigma: dari planet kecil ke gelombang terikat sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Panjang Gelombang pada Perbedaan Tegangan Pemercepat</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori de Broglie dengan difraksi elektron dan mikroskop elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lambda ≈ 1,226 / sqrt(V) nm untuk elektron non-relativistik.</p>
  <h4>Poin bahasan</h4><p>Hubungan p = sqrt(2·m_e·e·V); penerapan pada eksperimen Davisson–Germer (1927).</p>
  <h4>Definisi &amp; notasi</h4><p>lambda (nm) ≈ 1,226 / sqrt(V dalam volt).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan tegangan pemercepat V. 2. Ambil akar kuadratnya dan bagi 1,226 untuk memperoleh lambda dalam nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektron dipercepat tegangan 54 V memiliki lambda = 1,226 / 7,35 = 0,167 nm — seukuran jarak antar-atom kristal nikel sehingga teramati difraksinya! Latihan: berapa lambda elektron bila dipercepat pada 100 V? (Kunci: 0,123 nm). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Kajian menghitung panjang gelombang pada perbedaan tegangan pemercepat dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai menghitung panjang gelombang pada perbedaan tegangan pemercepat yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan menghitung panjang gelombang pada perbedaan tegangan pemercepat.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Jembatan de Broglie–Bohr</h3></summary>
  <p><strong>Catatan:</strong> Menutup penjelasan intuitif kuantisasi momentum sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum alasan mengapa postulat ke-2 Bohr tidak lagi tampak 'dipaksakan'.</p>
  <h4>Poin bahasan</h4><p>Postulat L = n·ħ terbukti ekuivalen langsung dengan syarat resonansi gelombang berdiri tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>n = jumlah panjang gelombang penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tunjukkan penurunan tiga baris 2·pi·r = n·lambda → L = n·ħ. 2. Siapkan transisi ke pembahasan perluasan Sommerfeld dan batas model Bohr.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: persamaan de Broglie menyatukan gagasan Bohr (1913) dan mengantar Schrödinger merumuskan persamaan gelombang (1926). Latihan: siapa yang mengonfirmasi eksperimen difraksi gelombang elektron pada kristal nikel tahun 1927? (Kunci: Davisson dan Germer, serta G. P. Thomson secara terpisah). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ringkasan jembatan de broglie–bohr berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 11) dan model tingkat energi (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada ringkasan jembatan de broglie–bohr sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perluasan Bohr–Sommerfeld dan Orbit Elips</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan upaya klasik akhir menambahkan bilangan kuantum azimut untuk menjelaskan struktur halus garis spektrum.</p>
  <details>
  <summary><h3>A. Dari Lingkaran ke Elips: Dua Bilangan Kuantum (n dan k)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan generalisasi kuantisasi Wilson–Sommerfeld ke gerak 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ukuran sumbu semi-mayor (n) dari kelonjongan elips (k/n).</p>
  <h4>Poin bahasan</h4><p>Energi total tetap bergantung hanya pada n (degenerasi); rasio sumbu b/a = k/n untuk k = 1, 2, ..., n.</p>
  <h4>Definisi &amp; notasi</h4><p>b / a = k / n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan nilai n (mis. n = 3). 2. Daftarkan bentuk orbit yang diizinkan: k = 1 (elips pipih), k = 2 (elips sedang), k = 3 (lingkaran).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada n = 3 terdapat satu orbit lingkaran (k=3) dan dua orbit elips (k=1,2) yang semuanya memiliki energi sama dalam batas non-relativistik. Latihan: mengapa model elips murni belum memecahkan garis spektrum menjadi beberapa garis tipis terpisah? (Kunci: karena energi non-relativistik tetap sama/degenerat bagi semua nilai k pada n sama). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup dari lingkaran ke elips: dua bilangan kuantum (n dan k) berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah dari lingkaran ke elips: dua bilangan kuantum (n dan k) sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal dari lingkaran ke elips: dua bilangan kuantum (n dan k) secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Relativistik dan Struktur Halus (Fine Structure)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemisahan tipis garis H-alpha akibat variasi kecepatan elektron di perihelion vs aphelion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung orde magnitudo pemisahan struktur halus (~alpha^2 ≈ 5 × 10^-5).</p>
  <h4>Poin bahasan</h4><p>Saat elektron melesat dekat inti di orbit elips pipih, massa relativistiknya sedikit bertambah sehingga energi turun sedikit; memicu presesi elips (rosette).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta E_fine / E ~ Z^2 · alpha^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalikan energi tingkat dengan kuadrat konstanta struktur halus alpha^2 ≈ (1/137)^2. 2. Bandingkan selisih tipisnya (~10^-4 eV) terhadap energi garis utama (~1,9 eV).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: garis H-alpha ternyata merupakan beberapa garis yang sangat berdekatan dengan celah orde 0,014 nm (hanya terlihat pada spektrometer resolusi tinggi). Latihan: mengapa pemisahan struktur halus lebih besar pada ion He+ dibanding hidrogen biasa? (Kunci: karena sebanding dengan Z^4 untuk energi mutlak atau Z^2 secara relatif). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis koreksi relativistik dan struktur halus (fine structure) memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian koreksi relativistik dan struktur halus (fine structure) sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada koreksi relativistik dan struktur halus (fine structure).</p>
  </details>
  <details>
  <summary><h3>C. Kuantisasi Ruang dan Pengantar Efek Zeeman Normal</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bilangan kuantum magnetik m untuk orientasi bidang orbit di medan magnet luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara singkat pemecahan garis spektrum saat tabung gas diletakkan di dalam medan B.</p>
  <h4>Poin bahasan</h4><p>Momen dipol magnetik orbital mu_L = -(e/(2·m_e))·L; energi tambahan U = -mu_L·B bergantung pada proyeksi L_z = m·ħ.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta E_Zeeman = mu_B · B (mu_B = magneton Bohr).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan nilai magneton Bohr mu_B = 5,788 × 10^-5 eV/T. 2. Kalikan dengan medan magnet B untuk menaksir besar pemisahan garis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di medan magnet kuat B = 1,0 T, pemisahan energi Zeeman normal adalah 5,79 × 10^-5 eV (sekitar 0,02 nm pada cahaya merah 656 nm). Latihan: mengapa model Bohr–Sommerfeld akhirnya gagal menjelaskan Efek Zeeman Anomali? (Kunci: karena belum mengenal konsep spin intrinsik elektron s = 1/2). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup kuantisasi ruang dan pengantar efek zeeman normal berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah kuantisasi ruang dan pengantar efek zeeman normal sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal kuantisasi ruang dan pengantar efek zeeman normal secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Bilangan Kuantum Sommerfeld (k) vs Kuantum (l)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebingungan saat pembaca berpindah dari Buku 01 ke Buku 03.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan langsung bahwa l = k - 1.</p>
  <h4>Poin bahasan</h4><p>Model lama: k = 1, 2, ..., n (tidak ada L = 0 karena orbit garis lurus akan menabrak inti!). Model kuantum: l = 0, 1, ..., n - 1 (orbital s memiliki L = 0!).</p>
  <h4>Definisi &amp; notasi</h4><p>l = 0 (orbital s) vs k = 1 (elips pipih).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat bahwa model Bohr–Sommerfeld tidak mengizinkan momentum sudut nol. 2. Tandai pergeseran definisi ini sebagai koreksi penting saat memasuki Buku 03.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada n = 1, Bohr menyatakan L = 1·ħ, sedangkan mekanika kuantum membuktikan keadaan dasar 1s memiliki L = 0! Latihan: berapa nilai bilangan kuantum momentum sudut l untuk keadaan dasar atom hidrogen menurut mekanika kuantum? (Kunci: l = 0). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Analisis perbedaan bilangan kuantum sommerfeld (k) vs kuantum (l) memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian perbedaan bilangan kuantum sommerfeld (k) vs kuantum (l) sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada perbedaan bilangan kuantum sommerfeld (k) vs kuantum (l).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Batas Akhir Model Semiklasik</h3></summary>
  <p><strong>Catatan:</strong> Menutup evolusi sejarah model atom Bohr–Sommerfeld pada awal dekade 1920-an.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai mengapa teori kuantum penuh tidak lagi bisa ditunda.</p>
  <h4>Poin bahasan</h4><p>Meski sangat sukses pada hidrogen, teori semiklasik tetap gagal pada helium, intensitas garis, spin elektron, dan ikatan kimia.</p>
  <h4>Definisi &amp; notasi</h4><p>Akhir era teori kuantum lama (Old Quantum Theory).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun daftar keberhasilan dan daftar kegagalan model semiklasik. 2. Jadikan daftar kegagalan itu sebagai motivasi mempelajari persamaan Schrödinger di Buku 03.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kegagalan memprediksi energi ionisasi atom helium (24,6 eV) adalah lonceng penutup bagi model orbit elips. Latihan: siapa yang merumuskan persamaan gelombang penuh atom hidrogen tahun 1926? (Kunci: Erwin Schrödinger). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup ringkasan batas akhir model semiklasik berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah ringkasan batas akhir model semiklasik sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal ringkasan batas akhir model semiklasik secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Intensitas Garis, Umur Keadaan, dan Pelebaran Spektrum</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan aspek praktis spektrum nyata: mengapa beberapa garis jauh lebih terang dan tidak berlebar nol sempurna.</p>
  <details>
  <summary><h3>A. Populasi Tingkat Energi dan Probabilitas Transisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa H-alpha selalu tampak paling terang di deret Balmer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor relatif kecerahan secara kualitatif dari populasi dan laju transisi.</p>
  <h4>Poin bahasan</h4><p>Kecerahan garis sebanding dengan jumlah atom di tingkat awal N_i dikalikan probabilitas transisi spontan A_if (koefisien Einstein).</p>
  <h4>Definisi &amp; notasi</h4><p>I_if ~ N_i · A_if · h·nu_if.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi faktor penentu intensitas: suhu gas, kepadatan atom di n_i, dan laju peluruhan spontan A_if. 2. Catat bahwa model Bohr sendiri tidak dapat menghitung nilai A_if secara eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: garis H-alpha (3→2) sangat terang karena populasi tingkat n = 3 jauh lebih tinggi daripada n = 6 (H-delta). Latihan: apakah model Bohr murni dapat menghitung rasio kecerahan H-alpha terhadap H-beta? (Kunci: tidak, perhitungan laju transisi memerlukan mekanika kuantum penuh). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan populasi tingkat energi dan probabilitas transisi tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik populasi tingkat energi dan probabilitas transisi langsung ke latihan perhitungan terpadu dan studi kasus di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada populasi tingkat energi dan probabilitas transisi keliru.</p>
  </details>
  <details>
  <summary><h3>B. Umur Keadaan Tereksitasi dan Pelebaran Alami</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ketidakpastian energi-waktu Heisenberg dengan ketebalan sangat tipis garis spektrum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar energi Delta E ≈ ħ / tau dari umur hidup keadaan ~10^-8 s.</p>
  <h4>Poin bahasan</h4><p>Keadaan tereksitasi bersifat sementara (~1–10 ns); semakin singkat umur hidupnya, semakin lebar pita energinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta E · Delta t ≥ ħ / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Masukkan umur rata-rata tau ≈ 10^-8 s ke Delta E ≈ ħ / tau. 2. Konversikan ke lebar panjang gelombang Delta lambda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk tau = 10^-8 s, pelebaran alami hanya ~6,6 × 10^-8 eV (sangat tajam, tak terlihat oleh spektrometer biasa). Latihan: mana yang memiliki garis spektrum alami lebih tajam: keadaan berumur panjang atau keadaan berumur sangat singkat? (Kunci: keadaan berumur panjang). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian umur keadaan tereksitasi dan pelebaran alami memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 13 agar keterkaitan konsep umur keadaan tereksitasi dan pelebaran alami tampak utuh menuju bahasan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>C. Pelebaran Doppler Akibat Gerak Termal Atom</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa gas hidrogen panas memiliki garis spektrum lebih lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung taksiran pergeseran Doppler Delta lambda / lambda ≈ v_rms / c.</p>
  <h4>Poin bahasan</h4><p>Atom yang bergerak mendekati/menjauhi pengamat menggeser frekuensi cahaya sedikit ke biru/merah sesuai distribusi kecepatan Maxwell–Boltzmann.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta lambda / lambda ~ sqrt(k_B·T / (m·c^2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung laju termal atom hidrogen pada suhu T. 2. Bagi dengan c untuk memperoleh fraksi pelebaran garis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu 5.800 K di permukaan Matahari, atom H bergerak ~12 km/s sehingga garis H-alpha melebar sekitar 0,026 nm (jauh lebih besar dari pelebaran alami!). Latihan: mengapa pelebaran Doppler hidrogen lebih lebar daripada unsur berat seperti besi pada suhu sama? (Kunci: karena massa atom hidrogen jauh lebih ringan sehingga laju termalnya lebih tinggi). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan pelebaran doppler akibat gerak termal atom tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik pelebaran doppler akibat gerak termal atom langsung ke latihan perhitungan terpadu dan studi kasus di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada pelebaran doppler akibat gerak termal atom keliru.</p>
  </details>
  <details>
  <summary><h3>D. Pelebaran Tekanan (Tumbukan Antar-Atom)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara astronom membedakan bintang raksasa bertekanan rendah dari katai putih yang sangat rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami gangguan tingkat energi saat atom saling bertabrakan rapat.</p>
  <h4>Poin bahasan</h4><p>Pada kepadatan tinggi, medan listrik tetangga menggeser tingkat energi (efek Stark acak) sehingga sayap garis spektrum melebar drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar garis ~ kerapatan gas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati bentuk sayap (wings) garis Balmer pada spektrum bintang. 2. Bandingkan ketajaman garis antara tekanan rendah dan tekanan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang katai putih memiliki garis Balmer sangat lebar akibat gravitasi dan tekanan permukaan yang ekstrem. Latihan: kondisi gas mana yang menghasilkan garis spektrum paling tajam: gas dingin bertekanan rendah atau gas panas bertekanan tinggi? (Kunci: gas dingin bertekanan rendah). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Uraian pelebaran tekanan (tumbukan antar-atom) memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 13 agar keterkaitan konsep pelebaran tekanan (tumbukan antar-atom) tampak utuh menuju bahasan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Faktor Fisika pada Spektrum Laboratorium Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan semua efek pelebaran dalam pembacaan data nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pelebaran instrumen (kisi/celah) dari pelebaran fisika sejati gas.</p>
  <h4>Poin bahasan</h4><p>Lebar total terukur dipengaruhi resolusi celah spektrometer, suhu gas (Doppler), dan tekanan gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga sumber pelebaran: Alami, Doppler, Tekanan (+ Instrumen).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kalibrasi resolusi instrumen terlebih dahulu. 2. Perhatikan profil garis untuk menaksir suhu atau kerapatan gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di laboratorium kuliah, lebar garis tampak hampir seluruhnya didominasi oleh lebar celah spektrometer, bukan pelebaran alami. Latihan: fenomena mana yang dimanfaatkan astronom untuk mengukur suhu permukaan bintang dari ketebalan garis hidrogen? (Kunci: pelebaran Doppler termal). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Cakupan ringkasan faktor fisika pada spektrum laboratorium nyata tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik ringkasan faktor fisika pada spektrum laboratorium nyata langsung ke latihan perhitungan terpadu dan studi kasus di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada ringkasan faktor fisika pada spektrum laboratorium nyata keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Astrofisika: Hidrogen sebagai Penanda Alam Semesta</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan bagaimana transisi sederhana atom hidrogen memungkinkan manusia memahami bintang dan galaksi.</p>
  <details>
  <summary><h3>A. Nebula Emisi H II dan Pendaran Merah H-alpha</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal warna merah-magenta khas nebula pembentuk bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan ionisasi UV bintang muda panas dengan rekombinasi ke tingkat n = 2.</p>
  <h4>Poin bahasan</h4><p>Bintang kelas O/B mengionisasi awan hidrogen; saat elektron bergabung kembali (rekombinasi) dan turun melintasi n = 3→2, awan berpendar merah terang 656 nm.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis penanda H-alpha = 656,28 nm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Filter teleskop dengan filter pita sempit H-alpha (656 nm). 2. Petakan wilayah pembentukan bintang baru di galaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: foto Nebula Orion menampilkan warna merah merona yang sebagian besar berasal dari pancaran garis Balmer-alpha atom hidrogen. Latihan: apakah nebula H II memancarkan spektrum kontinu atau garis emisi? (Kunci: dominan garis emisi diskret). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Kajian nebula emisi h ii dan pendaran merah h-alpha dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai nebula emisi h ii dan pendaran merah h-alpha yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan nebula emisi h ii dan pendaran merah h-alpha.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Spektrum Bintang dan Kekuatan Garis Balmer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bintang kelas A (~10.000 K) menampilkan garis absorpsi Balmer terkuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan suhu fotosfer dengan populasi tingkat n = 2.</p>
  <h4>Poin bahasan</h4><p>Bintang terlalu dingin (M/K): hampir semua atom di n = 1 (tak ada serapan Balmer). Bintang terlalu panas (O): hampir semua atom terionisasi penuh. Bintang ~10.000 K (A, seperti Vega/Sirius): populasi n = 2 puncak!</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu puncak Balmer ≈ 9.500–10.000 K.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan kekuatan garis Balmer terhadap kelas spektrum O-B-A-F-G-K-M. 2. Gunakan rasio populasi n = 2 terhadap n = 1 sebagai termometer bintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang Sirius (kelas A1V, ~9.900 K) memiliki garis absorpsi Balmer jauh lebih tebal dibanding Matahari (kelas G2V, ~5.800 K). Latihan: mengapa bintang super panas kelas O (35.000 K) justru menampilkan garis hidrogen lemah? (Kunci: karena hampir seluruh atom hidrogennya sudah kehilangan elektron/terionisasi). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan klasifikasi spektrum bintang dan kekuatan garis balmer berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 14) dan model tingkat energi (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada klasifikasi spektrum bintang dan kekuatan garis balmer sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran Merah Kosmologis (Redshift z) pada Garis Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Mengukur laju menjauhnya galaksi jauh dengan melacak pergeseran garis Lyman-alpha dan Balmer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung redshift z = (lambda_amati - lambda_lab) / lambda_lab.</p>
  <h4>Poin bahasan</h4><p>Ekspansi alam semesta meregangkan panjang gelombang foton selama perjalanan menuju Bumi; garis H-alpha 656 nm bergeser ke inframerah pada galaksi jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>1 + z = lambda_amati / lambda_lab.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi pola khas rasio garis hidrogen pada spektrum galaksi. 2. Hitung z dari perbandingan lambda teramati terhadap nilai laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila garis Lyman-alpha (121,6 nm di lab) teramati di 486,4 nm (daerah biru tampak!), berarti 1 + z = 4 → redshift z = 3,0. Latihan: bila H-alpha teramati di 721,9 nm, berapa nilai redshift z galaksi tersebut? (Kunci: (721,9 - 656,3) / 656,3 = 0,10). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Kajian pergeseran merah kosmologis (redshift z) pada garis hidrogen dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai pergeseran merah kosmologis (redshift z) pada garis hidrogen yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan pergeseran merah kosmologis (redshift z) pada garis hidrogen.</p>
  </details>
  <details>
  <summary><h3>D. Sekilas Garis 21 cm Hidrogen Netral (Spin-Flip)</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung transisi energi luar biasa halus yang memetakan lengan spiral galaksi Bima Sakti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan transisi elektron antar-n (eV) dari transisi spin-flip hiperhalus (ueV).</p>
  <h4>Poin bahasan</h4><p>Interaksi magnetik spin elektron dan spin proton membelah keadaan dasar n = 1 menjadi sejajar vs berlawanan (Delta E ≈ 5,9 × 10^-6 eV → lambda = 21,1 cm, 1.420 MHz).</p>
  <h4>Definisi &amp; notasi</h4><p>nu_21cm = 1.420,405 MHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Amati bahwa gelombang radio 21 cm menembus debu tebal galaksi. 2. Gunakan pergeseran Doppler garis 21 cm untuk mengukur kurva rotasi galaksi (bukti materi gelap!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemetaan garis 21 cm mengungkap struktur lengan spiral Bima Sakti dan kecepatan rotasi luar galaksi yang datar. Latihan: mengapa garis 21 cm tidak dapat dijelaskan oleh model Bohr murni? (Kunci: karena model Bohr tidak mencakup spin elektron maupun spin proton). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sekilas garis 21 cm hidrogen netral (spin-flip) berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 14) dan model tingkat energi (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada sekilas garis 21 cm hidrogen netral (spin-flip) sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Peran Hidrogen dalam Kosmologi</h3></summary>
  <p><strong>Catatan:</strong> Menutup bahasan astrofisika dengan gambaran utuh dari laboratorium ke alam semesta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa hidrogen adalah unsur paling banyak diteliti sepanjang sejarah.</p>
  <h4>Poin bahasan</h4><p>Sekitar 74% massa materi biasa alam semesta adalah hidrogen; hampir setiap bintang dan galaksi diidentifikasi melalui tanda tangan spektrumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Unik, melimpah, dan terhitung eksak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hubungkan rumus Rydberg di meja belajar dengan analisis cahaya bintang miliaran tahun cahaya jauhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konstanta R_∞ yang sama di laboratorium Bumi berlaku di kuasar sejauh 12 miliar tahun cahaya. Latihan: sebutkan dua kegunaan utama pengamatan garis hidrogen pada astronomi. (Kunci: mengukur suhu/komposisi bintang serta menghitung kecepatan/pergeseran merah galaksi). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Kajian ringkasan peran hidrogen dalam kosmologi dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai ringkasan peran hidrogen dalam kosmologi yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan ringkasan peran hidrogen dalam kosmologi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Keterbatasan Model Bohr dan Daftar Alasan Beralih ke Kuantum</h2></summary>
<p><strong>Catatan:</strong> Menyusun evaluasi jujur dan objektif tentang empat kegagalan utama model Bohr.</p>
  <details>
  <summary><h3>A. Kegagalan pada Atom Berelektron Banyak (Helium dst.)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa Bohr gagal total saat ada gaya tolak antar-elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi munculnya masalah tiga-benda yang tak bisa diselesaikan dengan orbit melingkar tetap.</p>
  <h4>Poin bahasan</h4><p>Atom helium netral memiliki 2 elektron; model orbit tetap meleset lebih dari 1 eV pada energi ionisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Diperlukan metode variasional/perturbasi Schrödinger (Buku 05).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Coba perkirakan energi He secara kasar dengan mengabaikan tolakan elektron (-108,8 eV vs eksperimen -79,0 eV). 2. Perlihatkan selisih hampir 30 eV yang gagal ditangani Bohr.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: efek saling menolak dan perisai inti membuat orbit lingkaran independen tidak berlaku pada atom lebih berat dari hidrogen. Latihan: mengapa prediksi Bohr pada ion He+ sangat akurat sedangkan pada He netral meleset? (Kunci: karena He+ hanya memiliki satu elektron). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis kegagalan pada atom berelektron banyak (helium dst.) memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian kegagalan pada atom berelektron banyak (helium dst.) sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada kegagalan pada atom berelektron banyak (helium dst.).</p>
  </details>
  <details>
  <summary><h3>B. Ketidakmampuan Menjelaskan Ikatan Kimia dan Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa dua atom hidrogen tidak dapat membentuk molekul H2 dalam orbit planar Bohr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kebutuhan fungsi gelombang tumpang-tindih (orbital) untuk ikatan kovalen.</p>
  <h4>Poin bahasan</h4><p>Elektron yang terkurung di jalur lingkaran kaku gagal menghasilkan distribusi muatan bersama stabil di antara dua proton.</p>
  <h4>Definisi &amp; notasi</h4><p>Ikatan kimia membutuhkan distribusi probabilitas 3D.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan orbit 2D datar dengan kerapatan muatan 3D di tengah dua inti pada molekul H2. 2. Rujuk kimia kuantum untuk detail ikatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bentuk molekul air bengkok (104,5°) dan ikatan tetrahedral karbon mustahil dijelaskan dari model orbit Bohr. Latihan: apa yang menggantikan jalur lintasan lingkaran kaku di mekanika kuantum penuh? (Kunci: fungsi gelombang/orbital yang menyatakan rapat peluang keberadaan elektron). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup ketidakmampuan menjelaskan ikatan kimia dan molekul berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah ketidakmampuan menjelaskan ikatan kimia dan molekul sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal ketidakmampuan menjelaskan ikatan kimia dan molekul secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>C. Pelanggaran Prinsip Ketidakpastian Heisenberg</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara konseptual bahwa lintasan (r dan v eksak serentak) tidak ada pada skala atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa definisi lintasan lingkaran tepat bertentangan dengan Delta r · Delta p ≥ ħ/2.</p>
  <h4>Poin bahasan</h4><p>Bila jari-jari r diketahui eksak di orbit Bohr dan momentum radial p_r = 0 eksak, maka hasil kali ketidakpastian menjadi nol — melanggar hukum alam!</p>
  <h4>Definisi &amp; notasi</h4><p>Delta x · Delta p_x ≥ ħ / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan ketajaman lintasan klasik terhadap skala kabur de Broglie. 2. Simpulkan bahwa elektron tidak memiliki lintasan garis tipis di dalam atom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika posisi elektron dibatasi seukuran atom (0,05 nm), ketidakpastian momentumnya otomatis seorde momentum orbitnya sendiri! Latihan: mengapa konsep orbit lingkaran masih tetap diajarkan meski tidak eksak secara kuantum? (Kunci: karena akurat memprediksi energi tingkat hidrogen dan menjadi jembatan intuisi yang sangat baik). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis pelanggaran prinsip ketidakpastian heisenberg memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian pelanggaran prinsip ketidakpastian heisenberg sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada pelanggaran prinsip ketidakpastian heisenberg.</p>
  </details>
  <details>
  <summary><h3>D. Tidak Memuat Spin Elektron dan Efek Zeeman Anomali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan absennya momentum sudut intrinsik s = 1/2 di dalam model Bohr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kegagalan garis kembar natrium dan Zeeman anomali dengan ketiadaan spin.</p>
  <h4>Poin bahasan</h4><p>Pemisahan doublet kuning natrium (589,0 dan 589,6 nm) memerlukan kopling spin–orbit yang tidak ada pada Bohr.</p>
  <h4>Definisi &amp; notasi</h4><p>Spin s = 1/2; m_s = ±1/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat seluruh fenomena magnetik halus yang tidak terjelaskan tanpa spin. 2. Tandai perlunya mekanika kuantum Dirac/Pauli pada tingkat lanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: eksperimen Stern–Gerlach (1922) membuktikan adanya pembelahan berkas atom perak menjadi dua berkas diskret akibat spin 1/2. Latihan: berapa banyak kemungkinan arah proyeksi spin elektron di dalam medan magnet? (Kunci: dua, yaitu spin-up dan spin-down). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup tidak memuat spin elektron dan efek zeeman anomali berhenti pada perumusan semiklasik Bohr–Sommerfeld tanpa memakai operator diferensial Schrödinger 3D (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memperkuat benang merah tidak memuat spin elektron dan efek zeeman anomali sebelum pembaca melangkah ke konsekuensi fisis yang diuraikan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta R_∞ padahal soal tidak memuat spin elektron dan efek zeeman anomali secara khusus menuntut koreksi massa inti tereduksi R_H.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Evaluasi Objektif Model Bohr</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Bohr secara adil: salah secara gambaran geometris, namun revolusioner secara energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan 'Tepat di Bohr' vs 'Harus ke Schrödinger'.</p>
  <h4>Poin bahasan</h4><p>Tepat: rumus E_n, R_∞, skala a_0, deret spektrum H/He+. Harus ke Schrödinger: orbital 3D, L=0 di 1s, intensitas garis, atom banyak elektron, ikatan kimia.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua kolom perbandingan: Bohr vs Kuantum Penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan model Bohr saat hanya membutuhkan energi dan panjang gelombang spektrum satu-elektron. 2. Gunakan model Schrödinger saat membutuhkan bentuk ruang, spin, atau atom majemuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak fisikawan tetap memakai '13,6/n^2 eV' di kepala setiap hari karena nilainya persis sama dengan solusi eksak Schrödinger! Latihan: nilai besaran fundamental mana pada atom hidrogen yang TIDAK berubah dari Bohr ke Schrödinger? (Kunci: rumus energi tingkat utama E_n = -13,61/n^2 eV). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Analisis ringkasan evaluasi objektif model bohr memakai pendekatan non-relativistik awal; koreksi Dirac baru wajib saat nomor atom Z tinggi mendekati α⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian ringkasan evaluasi objektif model bohr sebagai prasyarat langsung untuk memahami ketelitian spektrum pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menaruh bilangan kuantum tingkat awal dan akhir saat menghitung energi foton pada ringkasan evaluasi objektif model bohr.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu dan Studi Kasus Perhitungan Spektrum</h2></summary>
<p><strong>Catatan:</strong> Memantapkan penguasaan rumus Rydberg, energi tingkat, dan identifikasi garis melalui tiga kasus numerik penuh.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Mengidentifikasi Transisi Tak Dikenal 434 nm</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai n_i dan n_f dari satu garis spektrum biru-ungu misterius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan Rydberg secara mundur untuk mencari bilangan bulat n_i.</p>
  <h4>Poin bahasan</h4><p>Garis 434,05 nm berada di rentang tampak sehingga pasti deret Balmer (n_f = 2); energi foton = 1239,84 / 434,05 = 2,856 eV; E_i = -3,401 + 2,856 = -0,545 eV → n_i = sqrt(13,606/0,545) = 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi teridentifikasi: n = 5 → 2 (H-gamma).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan deret berdasarkan wilayah spektrum. 2. Konversikan lambda ke energi foton E (eV). 3. Jumlahkan ke E_f lalu cari n_i = sqrt(-13,61 / E_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil n_i = 5,00 mengonfirmasi garis tersebut adalah H-gamma. Latihan: identifikasi transisi untuk garis 102,6 nm di daerah UV! (Kunci: UV → n_f = 1, E = 12,09 eV, E_i = -1,51 eV → n_i = 3, Lyman-beta). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian studi kasus 1: mengidentifikasi transisi tak dikenal 434 nm memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 16 agar keterkaitan konsep studi kasus 1: mengidentifikasi transisi tak dikenal 434 nm tampak utuh menuju bahasan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Eksitasi Maksimum oleh Berkas Elektron 12,5 eV</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tingkat energi tertinggi dan seluruh garis emisi yang dapat dihasilkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan energi tembakan 12,5 eV terhadap celah energi dari n = 1.</p>
  <h4>Poin bahasan</h4><p>Celah ke n = 2: 10,21 eV; ke n = 3: 12,09 eV; ke n = 4: 12,75 eV (terlalu besar!). Jadi elektron tertinggi hanya mencapai n = 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah garis emisi unik: 3×2/2 = 3 garis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung energi eksitasi dari dasar (E_n - E_1). 2. Cari n terbesar dengan selisih ≤ energi elektron datang. 3. Daftarkan seluruh kombinasi penurunan yang mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketiga garis emisi yang muncul adalah 3→1 (102,6 nm), 2→1 (121,6 nm), dan 3→2 (656,3 nm). Latihan: bagaimana jika energi elektron ditingkatkan sedikit menjadi 12,8 eV? (Kunci: elektron bisa mencapai n = 4 sehingga muncul hingga 6 garis emisi unik). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan studi kasus 2: eksitasi maksimum oleh berkas elektron 12,5 ev tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik studi kasus 2: eksitasi maksimum oleh berkas elektron 12,5 ev langsung ke latihan perhitungan terpadu dan studi kasus di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada studi kasus 2: eksitasi maksimum oleh berkas elektron 12,5 ev keliru.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Spektrum Ion He+ vs Atom Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Membedakan garis emisi dua spesies berbeda di daerah UV dan tampak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang gelombang garis 4→3 pada He+ dan membandingkannya dengan H.</p>
  <h4>Poin bahasan</h4><p>He+ (Z = 2): E_4→3 = 13,61 × 4 × (1/9 - 1/16) = 2,646 eV → lambda = 468,6 nm (biru tampak!).</p>
  <h4>Definisi &amp; notasi</h4><p>Penggeseran oleh faktor Z^2 = 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung selisih (1/n_f^2 - 1/n_i^2). 2. Kalikan 13,606·Z^2. 3. Ubah eV ke nm dengan 1.239,84 / E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: transisi Paschen-alpha (4→3) yang berada di inframerah jauh (1.875 nm) pada hidrogen bergeser ke biru tampak (468,6 nm) pada He+! Latihan: berapa energi foton (eV) transisi 2→1 pada He+? (Kunci: 4 × 10,20 = 40,8 eV, UV ekstrem). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian studi kasus 3: spektrum ion he+ vs atom hidrogen memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 16 agar keterkaitan konsep studi kasus 3: spektrum ion he+ vs atom hidrogen tampak utuh menuju bahasan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Menghitung Sifat Foton untuk Ionisasi dari n = 2</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan energi ikat pada atom yang sedang tereksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kecepatan elektron bebas setelah fotoionisasi dari tingkat n = 2.</p>
  <h4>Poin bahasan</h4><p>Energi ikat di n = 2 adalah 3,40 eV; disinari foton 5,00 eV → sisa energi kinetik elektron = 1,60 eV (2,56 × 10^-19 J).</p>
  <h4>Definisi &amp; notasi</h4><p>v = sqrt(2·K / m_e).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kurangkan 3,40 eV dari energi foton 5,00 eV. 2. Ubah sisa energi ke joule. 3. Hitung kecepatan elektron v = sqrt(2K/m_e).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: K = 1,60 eV memberi v = sqrt(2×2,56×10^-19 / 9,11×10^-31) = 7,50 × 10^5 m/s. Latihan: apakah foton cahaya biru 450 nm (2,76 eV) sanggup mengionisasi atom hidrogen dari n = 2? (Kunci: tidak, karena 2,76 eV kurang dari energi ikat 3,40 eV). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Cakupan studi kasus 4: menghitung sifat foton untuk ionisasi dari n = 2 tidak menjangkau konfigurasi elektron majemuk pada atom berat maupun ikatan kovalen molekul (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi serta nilai numerik studi kasus 4: menghitung sifat foton untuk ionisasi dari n = 2 langsung ke latihan perhitungan terpadu dan studi kasus di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif pada energi terikat atom sehingga penjumlahan beda tingkat pada studi kasus 4: menghitung sifat foton untuk ionisasi dari n = 2 keliru.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Strategi Cepat Menyelesaikan Soal Atom Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alur empat langkah anti-keliru untuk ujian dan praktikum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rumus tercepat antara E_n, 1/lambda = R(...), dan h·c = 1.239,84 eV·nm.</p>
  <h4>Poin bahasan</h4><p>Cek apakah atom H atau ion Z lebih dari 1; cek apakah butuh ketelitian R_H atau cukup R_∞; pakai satuan eV &amp; nm untuk hitung cepat bebas salah pangkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalan pintas aman: 1.239,84 eV·nm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis Z, n_awal, dan n_akhir. 2. Hitung E_n = -13,606·Z^2/n^2 eV. 3. Ambil |Delta E| lalu ubah ke nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cara energi eV mengurangi risiko salah ketik orde 10^-34 dan 10^-19 saat memakai kalkulator. Latihan: apakah rumus lambda = 1239,84 / E berlaku untuk satuan E dalam joule? (Kunci: tidak, hanya berlaku untuk E dalam elektronvolt dan lambda dalam nanometer). (Sumber: NIST CODATA 2022 (SP 961, Mei 2024), Fundamental Physical Constants).</p>
  <h4>Batas Cakupan</h4><p>Uraian daftar periksa strategi cepat menyelesaikan soal atom hidrogen memusatkan perhatian pada energi dan panjang gelombang transisi; laju emisi spontan dihitung lewat aturan seleksi kuantum.</p>
  <h4>Keterkaitan</h4><p>Meneruskan fondasi dari Bab 16 agar keterkaitan konsep daftar periksa strategi cepat menyelesaikan soal atom hidrogen tampak utuh menuju bahasan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan panjang gelombang dalam nanometer bersama konstanta Rydberg dalam satuan per meter tanpa konversi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Akhir dan Transisi ke Persamaan Schrödinger</h2></summary>
<p><strong>Catatan:</strong> Merangkum kompetensi inti Buku 01 dan mengarahkan pembaca melangkah menuju Buku 03.</p>
  <details>
  <summary><h3>A. Daftar Periksa 10 Poin Penguasaan Buku 01</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemahaman menyeluruh dari garis Balmer hingga koreksi massa tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi kesiapan pembaca sebelum masuk ke mekanika kuantum 3D.</p>
  <h4>Poin bahasan</h4><p>Sepuluh poin: spektrum diskret vs kontinu; rumus Balmer &amp; Rydberg; deret Lyman–Paschen; kombinasi Ritz; 4 postulat Bohr; r_n = n^2 a_0; E_n = -13,6/n^2 eV; ion Z; koreksi massa tereduksi; korespondensi, Franck–Hertz, &amp; de Broglie.</p>
  <h4>Definisi &amp; notasi</h4><p>Target mandiri: 10/10 terjelaskan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kerjakan satu contoh angka untuk tiap poin tanpa membuka catatan. 2. Ulangi bab terkait bila ada konsep yang ragu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kemampuan menjelaskan mengapa L = n·ħ setara 2·pi·r = n·lambda menunjukkan pemahaman mendalam melampaui hafalan. Latihan: perbedaan terbesar apa antara spektrum benda padat panas dan gas hidrogen dingin encer? (Kunci: kontinu vs garis diskret tajam). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan daftar periksa 10 poin penguasaan buku 01 berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 17) dan model tingkat energi (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada daftar periksa 10 poin penguasaan buku 01 sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan Konseptual Menuju Buku 03 (Schrödinger Atom Hidrogen)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan perubahan besar saat orbit 1D diganti fungsi gelombang 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui konsep baru yang akan ditemui di Buku 03 (orbital s,p,d,f dan bilangan kuantum n, l, m_l).</p>
  <h4>Poin bahasan</h4><p>Energi tetap bergantung pada n, tetapi bentuk ruang diatur l dan m_l; hilangnya lintasan lingkaran tetap; kemunculan awan probabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi: (n) → (n, l, m_l).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pertahankan pemahaman E_n dan transisi foton dari Buku 01. 2. Lepaskan gambaran lintasan kaku planet saat mulai membaca Buku 03.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada n = 2, Bohr hanya punya satu orbit lingkaran; Schrödinger memiliki satu orbital bola 2s dan tiga orbital cuping 2p! Latihan: mengapa rumus energi utama -13,6/n^2 eV tetap bertahan di Buku 03? (Kunci: karena simetri khusus potensial Coulomb 1/r menghasilkan degenerasi energi penuh pada n yang sama). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Kajian jembatan konseptual menuju buku 03 (schrödinger atom hidrogen) dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai jembatan konseptual menuju buku 03 (schrödinger atom hidrogen) yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan jembatan konseptual menuju buku 03 (schrödinger atom hidrogen).</p>
  </details>
  <details>
  <summary><h3>C. Hubungan ke Buku 02 (Pra-Kuantum) dan Buku 05 (Banyak Elektron)</h3></summary>
  <p><strong>Catatan:</strong> Mempertegas posisi Buku 01 di tengah rangkaian sejarah dan teori rumpun Fisika Atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari celah maupun pengulangan saat membaca seluruh seri rumpun Fisika Atom.</p>
  <h4>Poin bahasan</h4><p>Buku 02 (Thomson, Rutherford, e/m) → Buku 01 (Balmer, Rydberg, Bohr) → Buku 03 (Schrödinger H) → Buku 05 (banyak elektron, tabel periodik).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan seri rumpun Fisika Atom.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tinjau Buku 02 jika ingin mendalami eksperimen sinar katoda dan hamburan Rutherford. 2. Lanjut ke Buku 03 setelah menuntaskan checklist Buku 01.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alur historis dan logis dari penemuan elektron (1897) ke inti (1911) ke orbit Bohr (1913) ke gelombang Schrödinger (1926). Latihan: di buku mana eksperimen hamburan partikel alfa Rutherford dibahas tuntas? (Kunci: Buku 02). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hubungan ke buku 02 (pra-kuantum) dan buku 05 (banyak elektron) berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 17) dan model tingkat energi (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada hubungan ke buku 02 (pra-kuantum) dan buku 05 (banyak elektron) sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Konstanta Penting Satu Halaman</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel acuan akhir berdasarkan NIST CODATA 2022.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca selalu merujuk satu sumber standar resmi.</p>
  <h4>Poin bahasan</h4><p>c, h, ħ, e, m_e, m_p, R_∞, R_H, a_0, alpha, mu_B, dan faktor konversi eV–J–nm.</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan resmi: NIST SP 961 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan nilai terbulat 3–4 angka signifikan untuk soal latihan rutin. 2. Gunakan nilai CODATA penuh untuk perhitungan spektroskopi presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R_∞ = 10.973.731,568 157 m^-1 dan a_0 = 5,291 772 105 × 10^-11 m. Latihan: berapa ketidakpastian relatif R_∞ dalam penyesuaian CODATA 2022? (Kunci: sekitar 1,1 × 10^-12, salah satu konstanta paling presisi yang pernah diukur manusia). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Kajian daftar konstanta penting satu halaman dibatasi pada spektroskopi garis atom encer dan tidak mencakup efek tekanan plasma padat maupun medan eksternal ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisis mengenai daftar konstanta penting satu halaman yang kelak diterjemahkan ulang dalam bahasa fungsi gelombang di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas deret Balmer tampak dengan batas deret Lyman ultraviolet saat menafsirkan daftar konstanta penting satu halaman.</p>
  </details>
  <details>
  <summary><h3>E. Penutup: Pelajaran Abadi dari Atom Paling Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengakhiri Buku 01 dengan refleksi metode ilmiah fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghargai dialog antara ketelitian data eksperimen dan keberanian hipotesis teori.</p>
  <h4>Poin bahasan</h4><p>Dari empat garis cahaya merah-ungu di tabung kaca, fisikawan berhasil membongkar rahasia kuantisasi alam semesta.</p>
  <h4>Definisi &amp; notasi</h4><p>Data presisi → pola matematis → model konseptual.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jadikan studi atom hidrogen sebagai teladan berpikir ilmiah: sederhana, terukur, dan selalu terbuka untuk dikoreksi oleh eksperimen yang lebih tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penutup: keberanian Bohr menerima kegagalan fisika klasik pada skala atom membuka jalan bagi seluruh teknologi semikonduktor, laser, dan pencitraan medis modern. Latihan: sebutkan satu teknologi modern sehari-hari yang lahir dari pemahaman tingkat energi diskret atom. (Kunci: laser, LED, lampu fluoresen, atau jam atom). (Sumber: Griffiths, D. J. (2017), Introduction to Electrodynamics, 4th ed., Cambridge University Press).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penutup: pelajaran abadi dari atom paling sederhana berlaku khusus untuk hidrogen dan ion satu-elektron; efek spin-orbit penuh dikaji pada fisika kuantum lanjut.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai simpul konseptual antara pengamatan empiris garis spektrum (Bab 17) dan model tingkat energi (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit melingkar Bohr pada penutup: pelajaran abadi dari atom paling sederhana sebagai lintasan kaku nyata yang lolos dari ketidakpastian Heisenberg.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>NIST. (2024). <em>CODATA Recommended Values of the Fundamental Physical Constants: 2022</em> (NIST Special Publication 961). Gaithersburg: National Institute of Standards and Technology. Tersedia di: https://physics.nist.gov/cuu/pdf/wall_2022.pdf dan https://physics.nist.gov/cuu/Constants/Table/allascii.txt</li>
  <li>Griffiths, D. J. (2017). <em>Introduction to Electrodynamics</em> (4th ed.). Cambridge: Cambridge University Press.</li>
  <li>Tong, D. (2015). <em>Lectures on Electromagnetism</em>. Department of Applied Mathematics and Theoretical Physics, University of Cambridge. Tersedia di: https://www.damtp.cam.ac.uk/user/tong/em/em.pdf</li>
</ul>